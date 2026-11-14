"""Executa os lotes; cada arquivo tem metadados próprios e pode ser retomado."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time

import numpy as np
import soundfile as sf
from audio_edit import inspect_audio, prepare_loop, prepare_music_loop, prepare_one_shot, prepare_vocalization, tone, write_delivery
from voice_bank import build_voice_jobs

REPO = Path(__file__).resolve().parents[2]
QWEN_REVISIONS = {
    "VoiceDesign": "5ecdb67327fd37bb2e042aab12ff7391903235d3",
    "Base": "fd4b254389122332181a7c3db7f27e918eec64e3",
}


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def job_is_complete(root, job):
    meta = root / "metadata" / (job["id"] + ".json")
    dest = root / job["path"]
    if not meta.exists() or not dest.exists():
        return False
    old = json.loads(meta.read_text(encoding="utf-8"))
    if old.get("sha256") != digest(dest):
        return False
    if job['kind'] in {'voice_base', 'vocalization'}:
        if not job.get('reference_sha256') or old.get('reference_sha256') != job['reference_sha256']:
            return False
        if job['kind'] == 'vocalization':
            keys = ('text', 'temperature', 'max_seconds', 'target_rms', 'target_peak')
            return all(old.get('job', {}).get(key) == job.get(key) for key in keys)
        return True
    if job.get('src_audio'):
        keys = ('src_audio', 'src_audio_sha256', 'audio_cover_strength', 'task_type',
                'prompt', 'seed', 'bpm', 'seconds')
        return (old.get('conditioning_reference_sha256') == job.get('src_audio_sha256')
                and all(old.get('job', {}).get(key) == job.get(key) for key in keys))
    return True


def clone_batch(jobs, index, size):
    first = jobs[index]
    batch = []
    for job in jobs[index:index + size]:
        if (job['character'], job['reference_id']) != (first['character'], first['reference_id']):
            break
        batch.append(job)
    return batch


def run(args):
    producer_hash = digest(Path(__file__))
    editor_hash = digest(Path(__file__).with_name("audio_edit.py"))
    plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))
    if args.kind in {"voice_base", "vocalization"}:
        choices = json.loads((REPO / "docs/design/audio-casting-escolhas.json").read_text(encoding="utf-8"))
        plan["jobs"] += build_voice_jobs(plan, choices)
    root = Path(plan["output"])
    chars = set(filter(None, (args.characters or "").split(",")))
    jobs = [j for j in plan["jobs"] if j["kind"] == args.kind and (not chars or j.get("character") in chars)]
    pending = []
    for job in jobs:
        if job.get('src_audio') and digest(job['src_audio']) != job.get('src_audio_sha256'):
            raise ValueError(f"Referência musical modificada: {job['src_audio']}")
        if job_is_complete(root, job):
            continue
        pending.append(job)
    if args.limit:
        pending = pending[:args.limit]
    print("PENDING", args.kind, len(pending), flush=True)
    if not pending:
        return
    model = None
    model_id = "numpy-synthesis"
    if args.kind in {"voice_design", "voice_base"}:
        import torch
        from qwen_tts import Qwen3TTSModel
        torch.set_num_threads(4)
        variant = "VoiceDesign" if args.kind == "voice_design" else "Base"
        model_id = "Qwen/Qwen3-TTS-12Hz-1.7B-" + variant
        model = Qwen3TTSModel.from_pretrained(model_id, revision=QWEN_REVISIONS[variant],
            device_map="cuda:0", dtype=torch.bfloat16, attn_implementation="sdpa")
    elif args.kind == "vocalization":
        import torch
        from chatterbox.tts_turbo import ChatterboxTurboTTS
        torch.set_num_threads(4)
        model_id = "ResembleAI/chatterbox-turbo"
        model = ChatterboxTurboTTS.from_pretrained(device="cuda")
    elif args.kind in {"sfx", "ambience"}:
        from stable_audio_3 import StableAudioModel
        model_id = "stabilityai/stable-audio-3-small-sfx"
        model = StableAudioModel.from_pretrained("small-sfx", device="cuda", model_half=True)
    elif args.kind == "music":
        os.environ.setdefault("ACESTEP_PROJECT_ROOT", "X:/audio-local/repos/ACE-Step-1.5")
        from acestep.handler import AceStepHandler
        from acestep.llm_inference import LLMHandler
        from acestep.inference import GenerationParams, GenerationConfig, generate_music
        from loguru import logger
        log = Path(getattr(args, 'log_path', None) or "X:/dev-tmp/Requirements-Whisper/audio-producao/logs/music.log")
        log.parent.mkdir(parents=True, exist_ok=True)
        logger.remove()
        logger.add(str(log), level="INFO")
        model_id = "ACE-Step/Ace-Step1.5/acestep-v15-turbo"
        model = AceStepHandler()
        message, ok = model.initialize_service(
            project_root="X:/audio-local/repos/ACE-Step-1.5", config_path="acestep-v15-turbo",
            device="cuda", use_flash_attention=False, compile_model=False,
            offload_to_cpu=True, offload_dit_to_cpu=True,
        )
        if not ok:
            raise RuntimeError(message)
    reference_cache = {}
    voice_cache = {}
    current_reference = None
    for index, job in enumerate(pending, 1):
        started = time.time()
        print("START", index, len(pending), job["id"], flush=True)
        raw = root / "raw" / (job["id"] + ".wav")
        raw.parent.mkdir(parents=True, exist_ok=True)
        if args.kind == "ui":
            sr = 48000
            # Os avisos longos usam ataques sucessivos; cliques curtos usam um timbre composto.
            if job["seconds"] >= 0.3:
                piece = job["seconds"] / len(job["frequencies"])
                audio = np.concatenate([tone(sr, piece, [f, f * 2], job["peak"]) for f in job["frequencies"]])
            else:
                audio = tone(sr, job["seconds"], job["frequencies"], job["peak"])
        elif args.kind == "voice_design":
            import torch
            if job['id'] not in voice_cache:
                batch = pending[index - 1:index - 1 + args.voice_batch_size]
                batch_seed = batch[0]['seed']
                torch.manual_seed(batch_seed)
                torch.cuda.reset_peak_memory_stats()
                batch_started = time.time()
                wavs, sr = model.generate_voice_design(text=[j['text'] for j in batch], language="Portuguese",
                    instruct=[j['prompt'] for j in batch], max_new_tokens=256)
                if len(wavs) != len(batch):
                    raise ValueError('Lote de vozes incompleto')
                print('VOICE_BATCH', len(batch), 'seconds', round(time.time() - batch_started, 2),
                      'peak_reserved_gib', round(torch.cuda.max_memory_reserved() / 1024**3, 2), flush=True)
                for position, (item, wav) in enumerate(zip(batch, wavs)):
                    voice_cache[item['id']] = (np.asarray(wav), sr, batch_seed, [j['id'] for j in batch], position)
            audio, sr, batch_seed, batch_ids, position = voice_cache.pop(job['id'])
            job = dict(job, seed=batch_seed, batch_job_ids=batch_ids, batch_index=position)
        elif args.kind in {"voice_base", "vocalization"}:
            import torch
            reference = root / job["reference"]
            reference_meta = json.loads((root / "metadata" / (job["reference_id"] + ".json")).read_text(encoding="utf-8"))
            if digest(reference) != reference_meta["sha256"] or reference_meta["sha256"] != job['reference_sha256']:
                raise ValueError(f"Referência modificada: {reference}")
            torch.manual_seed(job["seed"])
            if args.kind == "voice_base":
                if job["reference_id"] not in reference_cache:
                    reference_cache[job["reference_id"]] = model.create_voice_clone_prompt(
                        ref_audio=str(reference), ref_text=job["reference_text"])
                if job['id'] not in voice_cache:
                    batch = clone_batch(pending, index - 1, getattr(args, 'voice_batch_size', 1))
                    batch_seed = batch[0]['seed']
                    torch.manual_seed(batch_seed)
                    torch.cuda.reset_peak_memory_stats()
                    batch_started = time.time()
                    wavs, sr = model.generate_voice_clone(text=[j['text'] for j in batch], language="Portuguese",
                        voice_clone_prompt=reference_cache[job["reference_id"]], max_new_tokens=64)
                    if len(wavs) != len(batch):
                        raise ValueError('Lote de interjeições incompleto')
                    print('CLONE_BATCH', len(batch), 'seconds', round(time.time() - batch_started, 2),
                          'peak_reserved_gib', round(torch.cuda.max_memory_reserved() / 1024**3, 2), flush=True)
                    for position, (item, wav) in enumerate(zip(batch, wavs)):
                        voice_cache[item['id']] = (np.asarray(wav), sr, batch_seed, [j['id'] for j in batch], position)
                    torch.cuda.empty_cache()
                audio, sr, batch_seed, batch_ids, position = voice_cache.pop(job['id'])
                job = dict(job, seed=batch_seed, batch_job_ids=batch_ids, batch_index=position)
            else:
                if current_reference != job["reference_id"]:
                    model.prepare_conditionals(str(reference))
                    current_reference = job["reference_id"]
                audio = model.generate(job["text"], temperature=job.get('temperature', .8)).detach().float().cpu().numpy().squeeze()
                sr = model.sr
                print('VOCAL_GPU_RESERVED_GIB', round(torch.cuda.max_memory_reserved() / 1024**3, 2), flush=True)
        elif args.kind in {"sfx", "ambience"}:
            generated = model.generate(prompt=job["prompt"], duration=job["seconds"], steps=8,
                cfg_scale=1.0, seed=job["seed"], batch_size=1)
            audio = generated[0].detach().float().cpu().numpy().T
            sr = model.model.sample_rate
        else:
            params = GenerationParams(caption=job["prompt"], lyrics="", instrumental=True,
                bpm=job["bpm"], timesignature=job.get('timesignature', ''),
                duration=job["seconds"], inference_steps=8, thinking=False,
                task_type=job.get('task_type', 'text2music'), src_audio=job.get('src_audio'),
                audio_cover_strength=job.get('audio_cover_strength', 1.0))
            config = GenerationConfig(batch_size=1, audio_format="wav", use_random_seed=False, seeds=[job["seed"]])
            result = generate_music(model, LLMHandler(), params, config, save_dir=str(root / "raw" / job["id"]))
            if not result.success:
                raise RuntimeError(result.error or result.status_message)
            raw = Path(result.audios[0]["path"])
            audio, sr = sf.read(raw)
        inspect_audio(audio, sr)
        if args.kind != "music":
            sf.write(raw, audio, sr, subtype="FLOAT")
        if args.kind == "music":
            edited = prepare_music_loop(audio, sr, job["bpm"], beats_per_bar=job.get('beats_per_bar', 4))
        elif args.kind == 'vocalization' and job.get('max_seconds'):
            edited = prepare_vocalization(audio, sr, job['max_seconds'], job['target_rms'], job['target_peak'])
        elif job.get("loop"):
            edited = prepare_loop(audio, sr)
        else:
            edited = prepare_one_shot(audio, sr, fade_seconds=0.003 if args.kind == "ui" else 0.008)
        if args.kind == "voice_design":
            rms = float(np.sqrt(np.mean(edited * edited)))
            edited *= min(0.065 / max(rms, 1e-12), 0.79 / max(float(np.max(np.abs(edited))), 1e-12))
        dest = root / job["path"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        write_delivery(dest, edited, sr)
        decoded, decoded_sr = sf.read(dest)
        info = inspect_audio(decoded, decoded_sr)
        if job.get("loop"):
            info["seam_wav_delta"] = float(np.max(np.abs(edited[0] - edited[-1])))
            info["seam_encoded_delta"] = float(np.max(np.abs(decoded[0] - decoded[-1])))
        meta = {"job": job, "model": model_id, "raw": str(raw), "file": str(dest),
                "sha256": digest(dest), "audio": info, "editing": "trim+fade" if not job.get("loop") else "overlap crossfade+local seam correction",
                "human_review": "pending", "runtime_integrated": False,
                "elapsed_seconds": round(time.time() - started, 2)}
        if args.kind in {"voice_design", "voice_base"}:
            meta["model_revision"] = QWEN_REVISIONS[variant]
        elif args.kind in {"sfx", "ambience", "vocalization"}:
            ref = Path(os.environ['HF_HOME']) / 'hub' / ('models--' + model_id.replace('/', '--')) / 'refs/main'
            meta['model_revision'] = ref.read_text(encoding='utf-8').strip()
        elif args.kind == 'music':
            meta['model_revision'] = '19671f406d603126926c1b7e2adc169acbcade22'
        if model_id != 'numpy-synthesis':
            card = 'ACE-Step/Ace-Step1.5' if args.kind == 'music' else model_id
            meta['model_card_and_license'] = 'https://huggingface.co/' + card
        if args.kind in {"voice_base", "vocalization"}:
            meta["reference_sha256"] = reference_meta["sha256"]
            meta["reference_selected_by_author"] = job.get('selection_authority', 'author') == 'author'
            meta['reference_selection_authority'] = job.get('selection_authority', 'author')
        meta["producer_sha256"] = producer_hash
        if args.kind == 'vocalization' and job.get('max_seconds'):
            meta['vocalization_processing'] = {k: job[k] for k in ('max_seconds', 'target_rms', 'target_peak', 'temperature')}
        meta["editor_sha256"] = editor_hash
        if job.get('src_audio'):
            meta['conditioning_reference_sha256'] = job['src_audio_sha256']
        write_json(root / "metadata" / (job["id"] + ".json"), meta)
        print("DONE", job["id"], info["seconds"], "seconds", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--kind", required=True, choices=["voice_design", "voice_base", "vocalization", "ui", "music", "ambience", "sfx"])
    parser.add_argument('--plan', type=Path, default=REPO / 'docs/design/audio-producao-jobs.json')
    parser.add_argument("--characters")
    parser.add_argument("--limit", type=int)
    parser.add_argument('--log-path', type=Path, help='Log exclusivo desta execução musical.')
    parser.add_argument("--voice-batch-size", type=int, choices=[1, 2, 4, 8], default=1)
    run(parser.parse_args())
