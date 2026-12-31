# Vozes: tocador das falas (4B)

O jogo passa a tocar a gravação de uma fala, quando ela existe. Aceite em V01, V03, "V01 Voz" (comportamento aprovado) e T03 de `docs/evolucao-2026-12-28/decisoes.md`, e em **4B** no plano.

**Comportamento**
- Só toca com `persistent.rw_voz_cenas` ligado (desligado por padrão, já está nas Preferências) e com o jogo em português. Em inglês, nada em português toca.
- Avançar ou pular corta a voz. No automático, o jogo espera a fala acabar. Voltar uma fala e carregar ficam em silêncio.
- Botão Repetir fala, com teclado, e Repetir no Histórico. Só aparecem quando a fala tem gravação.
- A reação curta da mesma pessoa não toca junto. A música e o ambiente abaixam durante a voz e voltam depois, com a regra que `logic/audio_local.rpy` já tem (inclusive o canal `rw_gesto`, que chega com `evo/sons`).
- Fala sem gravação segue como hoje, sem aviso. Arquivo listado e ausente não derruba o jogo nem deixa a cena esperando.
- Na ligação do incidente, o fundo e o som param enquanto todos esperam (V03). Com a voz desligada, a cena fica como hoje.
- O botão de teste da Voz das cenas toca uma fala de verdade quando houver.

**Contrato:** `game/data/voz_cena.json`, chave igual ao identificador de tradução da fala, com `quem`, `texto`, `arquivo` e `grupo`. A frente das falas preenche; comece com três entradas de teste e um som sintético curto, só na cópia. Prefira o que o Ren'Py já oferece (voz automática pelo identificador) a criar um canal próprio.

**Reservas:** `game/logic/voz_cena.rpy` (novo), `game/tests/voz_cena.rpy` (novo), `logic/audio_local.rpy` e o Histórico em `screens.rpy`. `evo/sons` já mexeu em `audio_local.rpy`: junte `b1e7b702` antes de começar.

**Prove:** desligada, ligada, inglês, avançar no meio, pular, automático, repetir, voltar, salvar e carregar no meio, trocar a opção durante a fala, arquivo ausente, volume zero e Só o texto. No navegador, nenhuma fala atrasa o texto. Diga o que falta para a leve baixar cada fala só quando precisa.

Quem faz: Astra. Quem revisa: Opus.
