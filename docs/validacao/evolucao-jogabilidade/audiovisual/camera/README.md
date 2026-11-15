# Câmera e emotes — evidência (revisão E7, rodada 2)

Gerado em 15/11/2026, sobre `6b31cb3` mais as correções desta rodada.

## Como reproduzir

```powershell
$env:RW_INSPECAO_DIR = "X:/dev-tmp/Requirements-Whisper/<sua-execucao>/capturas"
$env:RW_INSPECAO_FASE = "r2"
& "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test inspecao_camera --savedir "X:/dev-tmp/.../saves" --overwrite-screenshots
py -3 tools/emotes_camera_evidencia.py "X:/dev-tmp/.../capturas/r2" docs/validacao/evolucao-jogabilidade/audiovisual/camera
```

A suíte `inspecao_camera`, em `game/tests/reacoes_visuais.rpy`, fica desligada por padrão. Ela segue o label `rw_emote_camera_teste`, que chama `cam_foco(0.3, z=1.2, t=0)` como o roteiro faria, isto é, num statement antes da fala seguinte. Os sprites entram sem respiração; o movimento só é ligado antes da câmera. Assim a diferença entre capturas isola a câmera e o emote.

## Resultado ([camera-manifesto.json](camera-manifesto.json))

- **A câmera está ativa.** Com câmera, `cam_ativo` é `true` e `camera_list["master"]` tem 1 transform; sem câmera, `false` e 0. Aplicar à captura sem câmera a câmera prevista por `cam_aproxima` (zoom 1,2 em torno de (0,5 W; 0,35 H), `xoffset` (x−0,5)·W·(1−z)) reproduz a captura com câmera: erro médio de 1,30 por canal, contra 47,99 da identidade. Varrendo o zoom de 1,0 a 1,3, o melhor ajuste é exatamente 1,2 ([diferença de fundo](camera_fundo_diferenca.jpg)).
- **O emote fica sob a mesma câmera.** A caixa do emote foi medida em pixels de tela, pela diferença entre capturas no mesmo estado de câmera: `[564, 210, 674, 343]` sem câmera e `[504, 139, 636, 298]` com câmera. A previsão pela câmera é `[504,0, 138,6, 636,0, 298,2]`, com erro máximo de 0,4 px na captura de 2880 × 1620.
- **O emote fica junto da cabeça.** A distância horizontal entre o emote e a lateral da cabeça vai de 20,4 para 24,5 px, razão 1,20, igual ao zoom. A posição relativa se mantém ([recorte com caixas](camera_emote_comparacao.jpg): vermelho = emote, azul = cabeça). A caixa da cabeça vem da medida de alpha da pose levada à tela. Os pixels do sprite seguem a mesma câmera, como mostra o ajuste de fundo, que cobre também os sprites.

## Causa da captura anterior e defeito encontrado

- A captura `emote_camera.jpg` da rodada 1 foi tirada depois de chamar `cam_foco` **pelo teste**, no meio da interação da fala. `camera_list` mudava, mas a cena exibida só é recomposta quando uma interação começa: a diferença no teto foi 0,00 sem `renpy.restart_interaction()` e 16,09 com ele. O motor estava certo; o fixture não. A captura foi removida.
- Durante esta medição apareceu um defeito real, já corrigido: um segundo emote, pedido alguns segundos depois do primeiro na mesma cena, não aparecia, com câmera ou sem ela. A animação contava o tempo desde que a tela foi mostrada pela primeira vez. Agora `vn_emote_mostrar` reabre a tela a cada pedido. Medição: 0 px de emote antes, 9.257 px depois (igual ao primeiro). O teste é `segundo_emote_da_cena_nasce_com_tempo_proprio`.

## Limites

- O roteiro atual não chama `cam_foco`; a câmera é um recurso disponível, exercitado aqui por fixture.
- A comparação de obstáculos da HUD em tela contra a âncora na camada sob câmera (N1) não foi tratada nesta rodada.
- As capturas originais ficaram fora do repositório; o manifesto guarda o SHA-256 delas.
