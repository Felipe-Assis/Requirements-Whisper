# Créditos da tela Sobre (screens.rpy). O mesmo conteúdo vai na página da loja: docs/itch/descricao.html.
# Origem, licença e onde conferir cada item: docs/itch/creditos.md. As frases em inglês da Boson AI são
# da licença do modelo (game/licencas/higgs-audio-v3.txt, seção IV.a) e não se traduzem.

define CREDITOS_BOSON = ("Built with Higgs Audio v3 licensed from Boson AI USA, Inc.",
    _("As falas das cenas são vozes sintéticas, feitas com IA."),
    "Boson Higgs Audio v3 is licensed under the Boson Higgs Audio v3 Research and Non-Commercial License, Copyright (c) Boson AI USA, Inc. All Rights Reserved.")

# Cada página cabe na tela nos dois tamanhos de texto. Ao somar uma linha, rode evo_sobre.
define CREDITOS = (
    ("jogo", _("O jogo"), (
        (_("Quem fez"), _("Roteiro e programação de Felipe Assis. Personagens e história inspirados em vivências reais.")),
        (_("Onde nasceu"), _("Na disciplina de Game Design da Universidade Federal do Rio de Janeiro (UFRJ).")),
        (_("Feito com IA"), _("As imagens, as vozes, parte das músicas e parte dos efeitos. Personagens, cenários e ilustrações saíram da ferramenta de imagens do Codex, da OpenAI, com descrições e referências do projeto.")),
        (_("Conversas"), _("Foram escritas antes, inclusive as do celular. O jogo não usa IA enquanto você joga.")),
    )),
    ("vozes", _("Vozes"), (
        (_("Falas das cenas"), _("Higgs Audio v3, da Boson AI, com licença para pesquisa e uso sem fim comercial.")),
        (_("Áudios da Claire"), _("Maya1, da Maya Research. Licença Apache 2.0.")),
        (_("Reações curtas"), _("Qwen3-TTS, da equipe Qwen (Apache 2.0), e Chatterbox Turbo, da Resemble AI (MIT).")),
        (_("Vozes sintéticas"), _("As vozes do elenco começaram por uma descrição escrita, no Qwen3-TTS ou no VoxCPM2, da OpenBMB (Apache 2.0). A da Claire foi descrita direto no Maya1. Nenhuma imita uma pessoa real.")),
    )),
    ("sons", _("Música e sons"), (
        (_("Trilhas do jogo"), _("Geradas com ACE-Step 1.5 (MIT).")),
        (_("Outras músicas"), _("“A Poem for You”, Ziggy · “This Will Work Out”, Shinto · “Closer”, Ian Post · “Crossing”, Kyle Preston · “Elastic Vibe”, Ziv Moran · “Stay Focused”, Evgeny Bardyuzha · “Polaroid Pictures”, Evert Z · “Tech No Ledge”, Peter Spacey · “Moving On (As Long as in the Heart Remix)”, Loya · “Opening”, Magiksolo")),
        (_("Ambientes e efeitos"), _("Gerados com Stable Audio 3 Small-SFX (Powered by Stability AI) ou criados por programas do próprio projeto.")),
    )),
    ("programas", _("Letras e programas"), (
        (_("Motor"), _("Feito com {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only]. O motor traz programas livres com várias licenças, entre elas a MIT e a LGPL. A lista e o código de cada um estão {a=https://www.renpy.org/l/license}nesta página{/a}, em inglês.")),
        (_("Letras"), _("DejaVu Sans (licença Bitstream Vera). Atkinson Hyperlegible Next, RWTela (adaptação de Source Sans 3, da Adobe), Quicksand, de Andrew Paglinawan, e Young Serif, de The Young Serif Project Authors (SIL Open Font License 1.1). A letra à mão foi desenhada para o jogo.")),
        (_("Licenças"), _("Os textos completos vêm com o jogo para computador, nas pastas game/licencas e game/fonts.")),
    )),
)

init python:
    def creditos_linhas(pagina):
        """Linhas da página. A da Claire só aparece quando a gravação dela está no jogo."""
        linhas = [p for p in CREDITOS if p[0] == pagina][0][2]
        claire = renpy.loadable("audio/voz/st_claire/st_15_audio_claire_72158326.ogg")
        return [l for l in linhas if claire or l[0] != "Áudios da Claire"]

    def creditos_alt(pagina):
        """O que o leitor de tela diz ao chegar à página: o nome e o conteúdo dela."""
        partes = [__(t) for t in CREDITOS_BOSON] if pagina in ("jogo", "vozes") else []
        partes += [__(rotulo) + ": " + renpy.substitute(texto) for rotulo, texto in creditos_linhas(pagina)]
        return renpy.filter_text_tags(" ".join(partes), allow=[])
