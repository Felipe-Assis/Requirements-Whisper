# Avisos durante o resumo do tempo livre

Continuação solicitada pelo coordenador em 15/11/2026. Base local `16cc89e`; os commits anteriores de celular já foram integrados pelo coordenador.

A captura de Terra (`terra_colisao.jpg`, origem e hash em `capturas.json`) mostra Energia +1 sobre o título de `im_resumo`. A causa é explícita: essa tela estava em `HUD_TELAS_COM_AVISOS`, embora não reserve espaço para os cartões. O ajuste apenas move `im_resumo` para `HUD_TELAS_QUE_PAUSAM`. A fila permanece intacta, sem expirar enquanto o resumo está aberto; volta a aparecer após Continuar. Ganhos de energia/amizade não mudam.

Contrato de integração: preservar o ajuste de Terra em `hud_local_dados` que retorna None durante `im_resumo`, além da limpeza de `im_local` em `intermissao_fluxo`. Este commit **não altera esses trechos** e não duplica o patch de Terra. As capturas deste ensaio isolado ainda mostram o chip do local anterior: o objeto desta regressão é a fila de avisos; o ensaio conjunto em main deve conferir também o ajuste de local de Terra. Nenhuma cena ou emote foi alterado nesta continuação.

O helper remoto está em `6a408f7`, e Terra foi avisado de que `cid` deve ser uma string com valor st_mentora, não o objeto Character.

## Verificação

- Python: `python -B -m unittest tools.test_hud_resumo`, **2/2 passaram**; confirma pausa no resumo e permanência dos avisos no mapa/interior.
- SDK 8.5.3: `test celular_feedback::resumo_pausa_avisos_sem_consumir_fila`, **2/2 casos e 14/14 asserções**, fonte normal e maior. Antes da correção, ambos falhavam em `hud_avisos_esperam()`; logs `sdk-antes.txt` e `sdk-depois.txt`.
- A regressão observa ausência real da coluna no resumo, preserva os IDs após 4 segundos (mais que a duração normal do cartão), mantém energia 9 e verifica a coluna visível com os mesmos IDs após Continuar.
- Capturas `resumo_sem_aviso*` e `resumo_aviso_retomado*` inspecionadas no motor. JPEG qualidade 90 sem recorte/redimensionamento; origem PNG e hashes em `capturas.json`.
- Lint SDK exit 0, sem erros/avisos; `git diff --check` passou.

Somente `X:/dev-tmp/requirements-whisper/celular-feedback-20261115/run2/sdk` foi executado, com saves primários em `run2/saves`, secundários em `run2/sdk/game/saves` e `RENPY_PATH_TO_SAVES=run2/secondary`. Assets lidos do worktree; nenhum SDK em checkout real, nenhum Docker. Preparação e runner são os scripts da pasta superior com a constante `/run1` substituída por `/run2`, usando apenas a suíte selecionada acima. O runner registra o filho e o encerra em interrupção, antes de reter os arquivos para arquivamento. Foram conferidos os 396 arquivos-fonte contra o snapshot; `sources.json` registra os arquivos alterados deste complemento.

A exclusão da pasta exclusiva `X:\dev-tmp\requirements-whisper\celular-feedback-20261115\run2` foi bloqueada pela política da ferramenta antes de executar. Nenhuma tentativa alternativa foi feita; tamanho e ausência de processos estão em `limpeza.json`. O coordenador pediu para preservar o worktree, que permanece para integração e ensaio conjunto.
