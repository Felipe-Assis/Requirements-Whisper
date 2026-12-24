"""Ícones das conquistas na retrospectiva (game/gui/finais/icones/<id>.svg), planos como os dos favores.

Uso: python tools/finais/icones.py
"""
from pathlib import Path

SAIDA = Path(__file__).resolve().parents[2] / "game" / "gui" / "finais" / "icones"
PAPEL, CREME, OCRE, AMAR, AZUL, MAR, ROSA, VINHO, VERDE, MATA, VERM, CINZA, TINTA = (
    "#FBF3E2", "#F2D9A8", "#D98B3A", "#F2C14E", "#7FADBF", "#3E6B85", "#E27A9F", "#8E3B5E",
    "#8DB87A", "#47704A", "#C9543F", "#9AA6AE", "#3A3036")


def r(x, y, w, h, cor, raio=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{raio}" fill="{cor}"/>'


def c(x, y, raio, cor):
    return f'<circle cx="{x}" cy="{y}" r="{raio}" fill="{cor}"/>'


def p(d, cor):
    return f'<path d="{d}" fill="{cor}"/>'


def l(d, cor=TINTA, w=5):
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{w}"/>'


def folha(cor=PAPEL, x=22, y=10, w=52, h=74):
    return r(x, y, w, h, cor)


def linhas(x=32, ys=(28, 40, 52), w=32, cor=AZUL):
    return "".join(l(f"M{x} {y}h{w}", cor) for y in ys)


def certo(x=30, y=50, cor=MATA, w=8, e=1.0):
    return l(f"M{x} {y}l{12*e:g} {13*e:g} {24*e:g}-{28*e:g}", cor, w)


def coracao(x=48, y=50, e=1.0, cor=ROSA):
    q = lambda *n: " ".join(f"{v*e:g}" for v in n)
    return p(f"M{x} {y+22*e:g}c{q(-26,-16,-30,-30,-22,-40)}c{q(8,-8,20,-4,22,6)}c{q(2,-10,14,-14,22,-6)}c{q(8,10,4,24,-22,40)}Z", cor)


def pessoa(x, y, cor, pele="#C98B62", e=1.0):
    return c(x, y, 9 * e, pele) + p(f"M{x-15*e:g} {y+32*e:g}c0-{26*e:g} {30*e:g}-{26*e:g} {30*e:g} 0Z", cor)


def lupa(x=42, y=40, raio=22, cor=MAR):
    a = x + raio * 0.72
    b = y + raio * 0.72
    return f'<circle cx="{x}" cy="{y}" r="{raio}" fill="#DCEBF0" stroke="{cor}" stroke-width="6"/>' + l(f"M{a:g} {b:g}L{a+22:g} {b+22:g}", TINTA, 9)


def balao(x, y, w, h, cor):
    return r(x, y, w, h, cor, 10) + p(f"M{x+12} {y+h-2}v14l14-14Z", cor)


def joaninha(x=48, y=52, e=1.0):
    return (l(f"M{x-24*e:g} {y-8*e:g}h{48*e:g}M{x-24*e:g} {y+10*e:g}h{48*e:g}", TINTA, 4) + c(x, y - 16 * e, 9 * e, TINTA)
            + f'<ellipse cx="{x}" cy="{y}" rx="{17*e:g}" ry="{20*e:g}" fill="{VERM}"/>' + l(f"M{x} {y-19*e:g}v{38*e:g}", TINTA, 3)
            + c(x - 8 * e, y - 4 * e, 3 * e, TINTA) + c(x + 8 * e, y + 5 * e, 3 * e, TINTA))


def escudo(cor=MAR):
    return p("M48 8 80 20v24c0 24-16 36-32 44C32 80 16 68 16 44V20Z", cor)


def tela(cor=MAR, dentro=PAPEL):
    return r(10, 16, 76, 52, cor, 6) + r(17, 23, 62, 38, dentro, 2) + r(38, 68, 20, 8, CINZA, 0) + r(28, 76, 40, 6, CINZA)


def celular(x=30, cor=TINTA, dentro="#DCEBF0"):
    return r(x, 8, 38, 80, cor, 8) + r(x + 5, 16, 28, 60, dentro, 2)


def cadeado(x=48, y=46, cor=AMAR):
    return l(f"M{x-11} {y}v-9c0-15 22-15 22 0v9", TINTA, 6) + r(x - 18, y, 36, 28, cor, 5) + c(x, y + 13, 4, TINTA)


def lampada(x=48, y=38, cor=AMAR):
    return c(x, y, 20, cor) + r(x - 8, y + 18, 16, 14, CINZA, 3)


ICONES = {
    # percurso da saúde
    "selo_codigo_sem_bugs": tela() + l("M34 34 26 42l8 8M62 34l8 8-8 8", MAR) + c(74, 72, 16, MATA) + certo(66, 71, PAPEL, 5, 0.45),
    "conquista_guardiao_privacidade": escudo() + cadeado(48, 42),
    "badge_devops": l("M48 42c-12-22-32-16-32 0s20 22 32 0 32-16 32 0-20 22-32 0Z", MAR, 9) + r(22, 68, 16, 14, OCRE, 2) + r(40, 68, 16, 14, AMAR, 2) + r(58, 68, 16, 14, OCRE, 2),
    "badge_bug_buster": joaninha(44, 52, 1.1) + l("M16 16 78 82", VERM, 8),
    "badge_team_work": pessoa(26, 30, AZUL) + pessoa(70, 30, OCRE, "#8A5A3C") + pessoa(48, 42, ROSA, "#E8B98F", 1.15),
    "badge_resiliencia": l("M74 30A32 32 0 1 0 80 52", MATA, 9) + p("M80 14v24H56Z", MATA) + coracao(48, 48, 0.55),
    "conquista_bug_vuln": joaninha(40, 40, 0.8) + l("M56 56 78 80", TINTA, 9) + '<circle cx="40" cy="40" r="27" fill="none" stroke="#3E6B85" stroke-width="6"/>',
    "medalha_estudioso": p("M30 6h14l8 30H38ZM66 6H52l-8 30h14Z", VERM) + c(48, 58, 25, AMAR) + p("m48 42 5 10 11 1-8 8 2 11-10-5-10 5 2-11-8-8 11-1Z", PAPEL),
    "checklist_qualidade": folha() + "".join(certo(29, y, MATA, 4, 0.35) + l(f"M48 {y+2}h18", CINZA) for y in (26, 44, 62)),
    "badge_codigo_limpo": folha() + l("M40 30 32 38l8 8M56 30l8 8-8 8", MAR) + p("M70 48l4 10 10 4-10 4-4 10-4-10-10-4 10-4Z", AMAR),
    "badge_demo_colaborativa": r(12, 12, 72, 44, MAR, 4) + l("M24 44l12-14 12 8 20-18", AMAR) + pessoa(30, 66, OCRE, e=0.75) + pessoa(66, 66, ROSA, "#8A5A3C", 0.75),
    "badge_pr_transparente": l("M28 26v44M68 70V44c0-12-8-18-20-18", MAR, 6) + c(28, 20, 10, VERDE) + c(28, 76, 10, VERDE) + c(68, 76, 10, OCRE) + p("M54 14v24L38 26Z", MAR),
    "mindfulness_dev": p("M62 14c-30 0-46 20-40 42 6 20 30 28 50 14-26 0-34-34-10-56Z", AMAR) + l("M58 34h14L58 50h14M76 18h9l-9 10h9", MAR, 4),
    "mentoria_conq_saude": l("M26 12v22c0 22 32 22 32 0V12M42 52v12c0 22 32 20 32 0v-8", MAR, 6) + c(74, 48, 10, CINZA) + c(74, 48, 4, PAPEL),
    "sa_conq_fio": c(38, 48, 26, ROSA) + l("M18 40c14-10 28-10 42 0M16 52c16-10 30-8 44 4M26 68c4-20 12-32 22-40", VINHO, 4) + l("M60 62c14 14 4 24 26 20", ROSA, 5),
    # percurso da startup
    "st_conq_escuta": balao(10, 14, 58, 36, AZUL) + l("M22 27h34M22 37h22", PAPEL) + balao(40, 46, 46, 28, OCRE),
    "st_conq_criterio": c(20, 48, 13, AZUL) + c(48, 48, 13, AMAR) + c(76, 48, 13, VERDE) + l("M20 76h56M20 70v12M48 70v12M76 70v12", TINTA, 4),
    "st_conq_inspetor": folha(PAPEL, 14, 8, 50, 70) + linhas(22, (22, 34), 32) + lupa(56, 54, 17),
    "st_conq_rascunho": folha() + linhas(30, (24, 36), 30, CINZA) + p("m40 74 4-16 32-32 12 12-32 32Z", OCRE) + p("m40 74 4-14 10 10Z", TINTA),
    "st_conq_acordo": p("M6 34 26 26l28 22-10 12Z", AZUL) + p("M90 34 70 26 42 46l14 18Z", OCRE) + l("M30 60l10 10M40 54l12 14M52 52l10 12", CREME, 6),
    "st_conq_foco": c(48, 48, 36, VERM) + c(48, 48, 25, PAPEL) + c(48, 48, 14, VERM) + c(48, 48, 5, PAPEL) + l("M48 48 82 14", TINTA),
    "st_conq_revisor": escudo(VERDE) + l("M38 34 28 46l10 12M58 34l10 12-10 12", PAPEL, 6),
    "st_conq_guardiao": celular(18) + cadeado(62, 48),
    "st_conq_lancamento": p("M48 6c18 14 20 34 14 56H34C28 40 30 20 48 6Z", PAPEL) + c(48, 34, 9, AZUL) + p("M34 46 20 66l14-4ZM62 46l14 20-14-4Z", VERM) + p("M40 64h16l-8 24Z", AMAR),
    "st_conq_equipe": "".join(pessoa(x, y, k, s, 0.85) for x, y, k, s in ((28, 18, AZUL, "#8A5A3C"), (68, 18, OCRE, "#E8B98F"), (28, 58, AMAR, "#C98B62"), (68, 58, VERDE, "#C98B62"))),
    "mentoria_conq_startup": lupa(38, 38, 22, VINHO) + certo(27, 37, MATA, 6, 0.6) + r(60, 10, 24, 34, TINTA, 5) + r(64, 15, 16, 22, "#DCEBF0", 1),
    "st_conq_mao": celular(34) + p("M14 60c0-10 10-10 12 0l8 8V52h34v24c0 10-8 14-18 14H36C24 90 14 74 14 60Z", "#C98B62"),
    # percurso corporativo
    "co_conq_arqueologia": r(12, 58, 72, 26, OCRE, 3) + r(12, 58, 72, 9, MATA, 3) + r(38, 66, 22, 14, CINZA, 2) + l("M42 72h14", TINTA, 3) + l("M62 12 40 50", OCRE, 7) + l("M46 10c12-4 26 2 32 14", CINZA, 8),
    "co_conq_escuta": balao(14, 10, 68, 48, MAR) + '<path d="M40 28c0-12 18-12 18 0 0 8-9 7-9 15" fill="none" stroke="#FBF3E2" stroke-width="6"/>' + c(49, 51, 3.5, PAPEL),
    "co_conq_inspetor": r(18, 12, 60, 74, OCRE) + folha(PAPEL, 25, 20, 46, 58) + r(36, 6, 24, 14, CINZA) + certo(33, 50, MATA, 7, 0.8),
    "co_conq_acordo": folha() + linhas(32, (24, 36), 32) + l("M32 62c6-10 8 8 14 0s8 4 18-4", VINHO, 4) + c(70, 74, 12, VERM),
    "co_conq_transicao": p("M8 54 60 34l22-20c8-2 10 4 6 10L68 44 52 88l-8 2 4-34-20 8-4 14-6 1-1-17Z", AZUL),
    "co_conq_rede": l("M12 24h72M12 48h72M12 72h72M24 12v72M48 12v72M72 12v72", MAR, 4) + c(48, 48, 13, VERDE) + certo(41, 47, PAPEL, 4, 0.4),
    "co_conq_trilha": l("M20 82c0-24 56-10 56-32S30 40 34 14", OCRE, 8) + c(34, 14, 9, VERM) + c(20, 82, 8, MATA) + c(60, 38, 6, MAR),
    "co_conq_janela": r(12, 12, 72, 72, OCRE) + r(20, 20, 56, 56, "#24405A", 0) + l("M48 20v56M20 48h56", OCRE) + p("M62 24c-10 2-10 16 2 18-14 4-20-16-2-18Z", AMAR),
    "co_conq_memoria": r(16, 14, 30, 68, VINHO, 3) + r(48, 22, 16, 60, OCRE, 3) + r(66, 14, 16, 68, MAR, 3) + coracao(31, 42, 0.4) + l("M12 86h74", TINTA),
    "mentoria_conq_corporativo": balao(10, 12, 62, 40, CREME) + linhas(20, (26, 38), 40, OCRE) + p("M44 58h34c0 18-6 28-17 28S44 76 44 58Z", MAR) + l("M78 64c12 0 10 14-2 14", MAR),
    "co_conq_plantao": c(48, 50, 34, PAPEL) + '<circle cx="48" cy="50" r="34" fill="none" stroke="#C9543F" stroke-width="7"/>' + l("M48 50 34 64M48 50h22", TINTA, 6) + c(48, 50, 4, TINTA) + l("M18 12 8 22M78 12l10 10", VERM, 7),
    # vida fora do estágio
    "pagina_caneca_conq": p("M22 24h42v36c0 14-42 14-42 0Z", VERM) + l("M64 32c18-2 18 22 0 20", VERM, 7) + folha(AMAR, 30, 66, 42, 20) + l("M36 76h28", OCRE, 4),
    "pagina_painel_conq": tela(TINTA) + r(24, 30, 20, 24, ROSA, 2) + r(52, 30, 20, 24, AZUL, 2) + certo(28, 41, PAPEL, 4, 0.4) + certo(56, 41, PAPEL, 4, 0.4),
    "pagina_robo_conq": l("M48 8v14", TINTA) + c(48, 8, 5, VERM) + r(16, 22, 64, 48, AZUL, 12) + c(35, 44, 7, PAPEL) + c(61, 44, 7, PAPEL) + l("M36 60h24", TINTA) + r(28, 74, 40, 12, MAR),
    "pagina_volta_conq": r(22, 28, 52, 42, AZUL, 10) + c(37, 46, 6, PAPEL) + c(59, 46, 6, PAPEL) + l("M38 60h20", TINTA, 4) + p("M20 24 22 6l14 10L48 4l12 12L74 6l2 18Z", AMAR) + r(30, 74, 36, 12, MAR),
    "pagina_joice_conq": folha() + p("M48 18l8 12-3 10 14 24H29l14-24-3-10Z", ROSA) + l("M32 74c6-8 8 6 14 0s8 2 16-2", TINTA, 4),
    "jc_conq_tapa": r(16, 10, 50, 76, CINZA, 6) + r(24, 18, 34, 14, TINTA, 2) + p("M34 60h16v14c0 6-16 6-16 0Z", PAPEL) + l("M42 40v14", OCRE, 6) + l("M74 26l12-6M76 40h14M74 54l12 6", AMAR, 6),
    "jc_conq_lanterna": r(38, 42, 20, 40, PAPEL, 3) + p("M48 6c14 16 10 32 0 32S34 22 48 6Z", AMAR) + p("M48 20c6 8 4 16 0 16s-6-8 0-16Z", VERM) + l("M22 84h52", OCRE, 7),
    "jc_conq_foto": r(10, 26, 76, 54, TINTA, 8) + r(32, 16, 32, 14, TINTA, 4) + c(48, 53, 20, AZUL) + c(48, 53, 11, PAPEL) + c(74, 37, 4, AMAR),
    "jl_conq_shiu": c(48, 48, 36, "#C98B62") + c(35, 40, 4, TINTA) + c(61, 40, 4, TINTA) + l("M38 62h20", TINTA) + r(44, 50, 9, 36, "#E8B98F", 5),
    "jl_conq_lampada": l("M4 14c30 18 58 18 88 0", TINTA, 4) + "".join(c(x, y, 8, k) for x, y, k in ((20, 32, AMAR), (76, 32, AMAR))) + lampada(48, 48, AMAR),
    "jl_conq_sombra": r(8, 10, 80, 56, CREME) + p("M30 60c-4-20 4-26 8-36l6 12h12l6-12c6 14 8 24 4 36Z", TINTA) + p("M36 90l12-18 12 18Z", OCRE),
    "conq_dois_nomes": folha(PAPEL, 18, 8, 60, 80) + p("M30 34h36c0 14-6 20-18 20S30 48 30 34Z", OCRE) + l("M42 26c-4-4 3-6 0-10M54 26c-4-4 3-6 0-10", CINZA, 4) + l("M28 66h16M52 66h16", ROSA, 6) + l("M36 77h24", CINZA, 4),
    "rede_concluida": c(48, 48, 34, MAR) + l("M24 48h48M48 14c-18 20-18 48 0 68M48 14c18 20 18 48 0 68", AZUL, 4) + cadeado(66, 58),
    "namoro_joice_conq": r(10, 22, 76, 56, VINHO) + r(15, 18, 33, 54, PAPEL, 2) + r(48, 18, 33, 54, PAPEL, 2) + l("M48 20v52", CREME, 3) + coracao(48, 42, 0.75),
    # O ônibus indo embora e o coração no ponto.
    "ponto_joice_conq": r(34, 18, 54, 46, OCRE, 8) + r(41, 27, 17, 16, PAPEL, 3) + r(63, 27, 17, 16, PAPEL, 3) + l("M38 52h46", AMAR, 5) + c(48, 67, 8, TINTA) + c(75, 67, 8, TINTA) + coracao(19, 62, 0.62),
}

if __name__ == "__main__":
    SAIDA.mkdir(parents=True, exist_ok=True)
    for nome, corpo in ICONES.items():
        (SAIDA / f"{nome}.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">\n'
            f'<g stroke-linejoin="round" stroke-linecap="round">{corpo}</g>\n</svg>\n', encoding="utf-8", newline="\n")
    print(len(ICONES), "ícones em", SAIDA)
