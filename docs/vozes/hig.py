"""Gera tomadas com Higgs a partir de uma fila, no Python do MOSS-TTS."""

import os
from pathlib import Path
import re
import sys

from confere import le_json


def main(entrada, pasta):
    dados = le_json(entrada)
    motor = dados["motor"]
    os.environ.update(HF_HOME=dados["caminhos"]["cache_hf"], HF_HUB_OFFLINE="1")
    import torch
    import soundfile as sf
    from huggingface_hub import snapshot_download
    from transformers import AutoModelForCausalLM, AutoTokenizer

    local = snapshot_download(motor["repositorio"], revision=motor["revisao"], local_files_only=True)
    tokenizer = AutoTokenizer.from_pretrained(local, local_files_only=True)
    # Tag que o modelo não conhece é lida em voz alta, como aconteceu com <|reset|>.
    conhecidas = tokenizer.get_vocab()
    estranhas = {t for f in dados["falas"] for t in re.findall(r"<\|[^|]*\|>", f["t"]) if t not in conhecidas}
    if estranhas:
        raise SystemExit(f"O modelo não conhece: {', '.join(sorted(estranhas))}")
    modelo = AutoModelForCausalLM.from_pretrained(
        local, trust_remote_code=True, dtype=torch.bfloat16, local_files_only=True
    ).to("cuda").eval()
    codigo = sys.modules[type(modelo).__module__]
    referencias = {}

    def referencia(caminho):
        if caminho not in referencias:
            onda, taxa = sf.read(caminho, dtype="float32", always_2d=True)
            tokens = modelo._encode_reference(torch.from_numpy(onda.mean(1)[None].copy()), taxa)
            referencias[caminho] = codigo.apply_delay_pattern(tokens.cpu())
        return referencias[caminho]

    @torch.inference_mode()
    def lote(fala):
        torch.manual_seed(fala["semente"])
        ref = referencia(fala["ref"])
        ids = modelo._build_prompt_ids(
            tokenizer, fala["t"], num_ref_tokens=ref.shape[0], reference_text=fala["rt"]
        )
        quantidade = motor["tentativas"]
        emb = modelo._prefill_embeds(ids, ref).expand(quantidade, -1, -1)
        saida = modelo.model(inputs_embeds=emb, use_cache=True)
        pos = emb.shape[1]
        n = modelo.num_codebooks
        estados = [codigo._SamplerState(num_codebooks=n) for _ in range(quantidade)]
        tomadas = [[] for _ in estados]
        ultimos = [None for _ in estados]
        for _ in range(fala["max"]):
            logits = modelo.audio_head(saida.last_hidden_state[:, -1, :]).to(torch.float32)
            for i, estado in enumerate(estados):
                if estado.generation_done:
                    continue
                amostra = codigo._sampler_step(
                    logits[i], estado, temperature=motor["temperatura"], top_p=None, top_k=motor["top_k"]
                )
                if not estado.generation_done:
                    tomadas[i].append(amostra)
                    ultimos[i] = amostra
            if all(estado.generation_done for estado in estados):
                break
            ativo = next(amostra for amostra in ultimos if amostra is not None)
            tokens = torch.stack([amostra if amostra is not None else torch.zeros_like(ativo)
                                  for amostra in ultimos])
            x = modelo.audio_embedding(tokens).unsqueeze(1).to(emb.dtype)
            saida = modelo.model(inputs_embeds=x, past_key_values=saida.past_key_values, use_cache=True,
                                 cache_position=torch.tensor([pos], device=emb.device))
            pos += 1
        for i, (estado, tokens) in enumerate(zip(estados, tomadas)):
            if estado.generation_done and len(tokens) > n:
                onda = modelo._decode_codes(codigo.reverse_delay_pattern(torch.stack(tokens).cpu()))
                sf.write(pasta / f"{fala['id']}-{i}.wav", onda.numpy(), modelo.config.sample_rate)

    for fala in dados["falas"]:
        lote(fala)
        print(f"{fala['id']}: geração concluída.", flush=True)


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
