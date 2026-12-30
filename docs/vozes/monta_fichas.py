"""Escreve fichas.md a partir de fichas.json e elenco.json. Rode depois de mudar um dos dois."""

import json
from pathlib import Path

PASTA = Path(__file__).resolve().parent
ROTAS = [("saude", "Saúde"), ("startup", "Startup"), ("corporativo", "Corporativo"), ("", "Cidade, casa e favores")]


def idade(ficha):
    dado = ficha["idade"]
    if dado.get("anos"):
        return f"{dado['anos']} anos"
    return "{} a {} anos, proposta para a voz".format(*dado["faixa"])


def bloco(chave, ficha, voz):
    linhas = [f"### {ficha['nome']} (`{chave}`)", "", f"{ficha['papel']} {idade(ficha)[:1].upper()}{idade(ficha)[1:]}.", "",
              f"- **Como soa:** {ficha['voz']}", f"- **Jeito de falar:** {ficha['jeito_de_falar']}", f"- **Evitar:** {ficha['evitar']}"]
    if ficha.get("sotaque"):
        linhas.append(f"- **De onde é:** {ficha['sotaque']['descricao']}")
    for rodada in (10, 11):
        if ficha.get(f"ajuste_r{rodada}"):
            linhas.append(f"- **Rodada {rodada}:** {ficha[f'ajuste_r{rodada}']}")
    if voz:
        origem = voz["origem"]
        de_onde = "criada por descrição no VoxCPM2" if "semente" in origem else "escolhida no casting de novembro"
        linhas.append(f"- **Gravação:** [{voz['matriz'].split('/')[-1]}]({voz['matriz']}), {de_onde}. Tom entre {voz['tom_hz'][0]} e {voz['tom_hz'][1]} Hz.")
        if voz["emocoes_evitar"]:
            linhas.append(f"- **Marcas que mudam a voz:** {', '.join(voz['emocoes_evitar'])}")
    else:
        linhas.append("- **Gravação:** falta. Criar com os passos do README antes de gravar.")
    return "\n".join(linhas)


def main():
    fichas = json.loads((PASTA / "fichas.json").read_text(encoding="utf-8"))["fichas"]
    vozes = json.loads((PASTA / "elenco.json").read_text(encoding="utf-8"))["vozes"]
    grupos = {chave: [] for chave, _ in ROTAS}
    for chave, ficha in fichas.items():
        grupos[ficha["rotas"][0] if len(ficha["rotas"]) == 1 else ""].append((ficha["nome"], chave, ficha))
    texto = ["# Fichas de voz", "",
             "Gerado por `monta_fichas.py`. Não edite aqui: mude `fichas.json` ou `elenco.json` e rode de novo.", "",
             f"São {len(fichas)} pessoas; {sum(q in vozes for q in fichas)} já têm gravação de referência. "
             "Quem é cada uma está em [personagens](../personagens.md), que manda nos fatos. A idade serve para a voz e não entra na história.", ""]
    for chave, titulo in ROTAS:
        texto += [f"## {titulo}", ""]
        for _, quem, ficha in sorted(grupos[chave]):
            texto += [bloco(quem, ficha, vozes.get(quem)), ""]
    (PASTA / "fichas.md").write_text("\n".join(texto).rstrip() + "\n", encoding="utf-8", newline="\n")
    print(len(fichas), "fichas")


if __name__ == "__main__":
    main()
