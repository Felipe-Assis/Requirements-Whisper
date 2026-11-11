"""Executa os lotes; cada arquivo tem metadados próprios e pode ser retomado."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time

import numpy as np
import soundfile as sf
from audio_edit import inspect_audio, prepare_loop, prepare_one_shot, tone

REPO = Path(__file__).resolve().parents[2]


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


def run(args):
    plan = json.loads((REPO / "docs/design/audio-producao-jobs.json").read_text(encoding="utf-8"))
    root = Path(plan["output"])
    chars = set(filter(None, (args.characters or "").split(",")))
    jobs = [j for j in plan["jobs"] if j["kind"] == args.kind and (not chars or j.get("character") in chars)]
    pending = []
    for job in jobs:
        meta = root / "metadata" / (job["id"] + ".json")
        dest = root / job["path"]
        if meta.exists() and dest.exists():
            old = json.loads(meta.read_text(encoding="utf-8"))
            if old.get("sha256") == digest(dest):
                continue
        pending.append(job)
    if args.limit:
        pending = pending[:args.limit]
    print("PENDING", args.kind, len(pending), flush=True)
    if not pending:
        return
    model = None
    model_id = "numpy-synthesis"
    if args.kind == "voice_design":
        import torch
        from qwen_tts import Qwen3TTSModel
        model_id = "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"
        model = Qwen3TTSModel.from_pretrained(model_id, device_map="cuda:0", dtype=torch.bfloat16, attn_implementation="sdpa")
    elif args.kind in {"sfx", "ambience"}:
        from stable_audio_3 import StableAudioModel
        model_id = "stabilityai/stable-audio-3-small-sfx"
        model = StableAudioModel.from_pretrained("small-sfx", device="cuda", model_half=True)
    elif args.kind == "music":
        from acestep.handler import AceStepHandler
        from acestep.llm_inference import LLMHandler
        from acestep.inference import GenerationParams, GenerationConfig, generate_music
        from loguru import logger
        log = Path("X:/dev-tmp/Requirements-Whisper/audio-producao/logs/music.log")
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
            torch.manual_seed(job["seed"])
            wavs, sr = model.generate_voice_design(text=job["text"], language="Portuguese",
                instruct=job["prompt"], max_new_tokens=384)
            audio = np.asarray(wavs[0])
        elif args.kind in {"sfx", "ambience"}:
            generated = model.generate(prompt=job["prompt"], duration=job["seconds"], steps=8,
                cfg_scale=1.0, seed=job["seed"], batch_size=1)
            audio = generated[0].detach().float().cpu().numpy().T
            sr = model.model.sample_rate
        else:
            params = GenerationParams(caption=job["prompt"], lyrics="", instrumental=True,
                bpm=job["bpm"], duration=job["seconds"], inference_steps=8, thinking=False)
            config = GenerationConfig(batch_size=1, audio_format="wav", use_random_seed=False, seeds=[job["seed"]])
            result = generate_music(model, LLMHandler(), params, config, save_dir=str(root / "raw" / job["id"]))
            if not result.success:
                raise RuntimeError(result.error or result.status_message)
            raw = Path(result.audios[0]["path"])
            audio, sr = sf.read(raw)
        inspect_audio(audio, sr)
        if args.kind != "music":
            sf.write(raw, audio, sr, subtype="FLOAT")
        if job.get("loop"):
            edited = prepare_loop(audio, sr)
        else:
            edited = prepare_one_shot(audio, sr, fade_seconds=0.003 if args.kind == "ui" else 0.008)
        if args.kind == "voice_design":
            rms = float(np.sqrt(np.mean(edited * edited)))
            edited *= min(0.065 / max(rms, 1e-12), 0.79 / max(float(np.max(np.abs(edited))), 1e-12))
        dest = root / job["path"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        fmt, subtype = ("OGG", "VORBIS") if dest.suffix == ".ogg" else ("WAV", "PCM_16")
        tmp = dest.with_suffix(".tmp")
        sf.write(tmp, edited, sr, format=fmt, subtype=subtype)
        os.replace(tmp, dest)
        decoded, decoded_sr = sf.read(dest)
        info = inspect_audio(decoded, decoded_sr)
        if job.get("loop"):
            info["seam_wav_delta"] = float(np.max(np.abs(edited[0] - edited[-1])))
            info["seam_encoded_delta"] = float(np.max(np.abs(decoded[0] - decoded[-1])))
        meta = {"job": job, "model": model_id, "raw": str(raw), "file": str(dest),
                "sha256": digest(dest), "audio": info, "editing": "trim+fade" if not job.get("loop") else "overlap crossfade+local seam correction",
                "human_review": "pending", "runtime_integrated": False,
                "elapsed_seconds": round(time.time() - started, 2)}
        write_json(root / "metadata" / (job["id"] + ".json"), meta)
        print("DONE", job["id"], info["seconds"], "seconds", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--kind", required=True, choices=["voice_design", "ui", "music", "ambience", "sfx"])
    parser.add_argument("--characters")
    parser.add_argument("--limit", type=int)
    run(parser.parse_args())
