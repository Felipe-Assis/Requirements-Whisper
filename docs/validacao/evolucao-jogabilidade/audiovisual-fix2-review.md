# Re-revisão — E7 Opus, rodada 2 (P1 câmera + segundo emote)

Revisor: worker Orca `task_32f6556a07df`. Revisão só de leitura: não editei, mesclei, limpei, executei o motor ou abri workers.
Alvo: `Felipe-Assis/jogabilidade-opus`, de `6b31cb3` até `fcea9e1` (`e6d4b95`, `fcea9e1`). O worktree estava limpo antes e depois.
Fontes:
- `opus-fix2-review-diff.txt`;
- a seção "Rodada 2" de `opus-audiovisual-report.md`;
- os arquivos no HEAD: `tools/emotes_camera_evidencia.py`, `docs/validacao/evolucao-jogabilidade/audiovisual/camera/*`, `game/scripts/mechanics/reacoes_visuais.rpy` e `game/tests/reacoes_visuais.rpy`.

Os Minor adiados (M4–M7, N1–N3) ficaram fora do escopo e não foram reabertos.

## Veredictos

| Item | Veredicto |
|---|---|
| **P1 (câmera ativa e emote junto da cabeça)** | **ADDRESSED.** A prova se sustenta pela própria evidência, não só pelo relato (detalhe abaixo). |
| **Correção do segundo emote invisível** | **Correta.** O defeito era real e de severidade Important. Existia desde a rodada 0, e as minhas revisões anteriores não o detectaram. A correção resolve sem regressão que eu tenha encontrado. |
| **SPEC (lote)** | **Atendido.** O P1 está fechado e a afirmação errada da rodada 1 foi retificada, com a captura inválida removida e o texto de `emotes-momentos.md` corrigido. Continuam pendentes, sem condicionar este lote: os hooks de Sonnet (`confirmacao`, ícone no celular, teste `dispositivos`), o catálogo da E8 e a escuta humana. |
| **QUALIDADE (lote)** | **Aprovável.** Nenhum Critical e nenhum Important novo no diff. Há dois Minor novos, para a revisão final. |

## P1: avaliação da prova

**Método (`tools/emotes_camera_evidencia.py`).** Conferi a matemática.
- O mapeamento afim (`camera()`, linhas 35-42) é o inverso exato de `cam_aproxima`, com âncora em (0,5 W; 0,35 H), zoom z e `xoffset` (x−0,5)·W·(1−z).
- `ponto()` (45-48) é a transformação direta.
- A caixa do emote vem da **diferença de pixels entre capturas do mesmo estado de câmera**: `a−b` sem câmera e `d−c` com câmera (63-68). É, portanto, uma medida em tela independente do modelo da camada.

**O que o manifesto comprova.** Abri `camera/camera-manifesto.json`, e os SHA-256 dos dois JPG derivados batem.
- **Estado:** `cam_ativo` é `false` e há 0 transforms em `camera_list` em a/b; `true` e 1 transform em c/d.
- **Câmera ativa na imagem:** o erro médio do fundo cai de **47,99** (identidade) para **1,30** com a câmera prevista. A varredura de zoom tem mínimo nítido exatamente em 1,2: 30,6 em 1,15 e 29,4 em 1,25. Esse ajuste usa toda a área acima da caixa de fala, com cenário e sprites, então os sprites seguem a mesma câmera.
- **Emote sob a mesma câmera:** a caixa medida em `d`, `[504,139,636,298]`, coincide com a caixa de `a` transformada, `[504,0; 138,6; 636,0; 298,2]`, com erro máximo de **0,4 px** numa captura de 2880 × 1620. O tamanho também escala por 1,2: 110 × 133 → 132 × 159.
- **Junto da cabeça:** a razão `dx` de 1,20 decorre do item anterior, porque a cabeça é a medida de alpha da camada levada à tela. Não é uma medição independente da cabeça, mas fica coberta por transitividade: fundo e sprites seguem a câmera, e o emote também.

**Imagens.** Vi as duas.
- `camera_emote_comparacao.jpg`: o lado com câmera está ampliado, e o `!` mantém a mesma posição relativa ao lado do rabo de cavalo, sem cobrir o rosto.
- `camera_fundo_diferenca.jpg`: o deslocamento aparece em todo o cenário e nos três sprites, o que é compatível com a câmera ativa.

**Causa da captura antiga.** O caso `fixture_antigo` registra o diagnóstico de forma reproduzível: o estado muda, mas a cena só é recomposta na interação seguinte. Isso é coerente com o que eu medi na rodada anterior (fundo pixel-idêntico).

**Limites.**
- As capturas brutas não estão no repositório; o manifesto guarda os SHA-256 delas. Não recalculei os números, apenas verifiquei a consistência interna entre método, manifesto, imagens derivadas e hashes.
- O teste de motor `camera_real_leva_sinal_e_personagem_juntos` agora confere `camera_list["master"]` real com `cam_foco` chamado pelo roteiro, mas continua uma prova de estado. A prova em tela é a ferramenta.
- O roteiro não chama `cam_foco`.

## Correção do segundo emote (`reacoes_visuais.rpy`, `vn_emote_mostrar`)

**Diagnóstico.** Concordo: transforms dentro de uma tela recebem o tempo da tela. Com `vn_emotes` aberta desde o primeiro emote, um item novo já nascia com o ciclo de 1,73 s vencido e não aparecia. Na rodada 0, com a tela na camada `screens`, isso valeria para quase todo emote depois do primeiro da sessão. Na rodada 1, em `master`, para todo emote depois do primeiro de cada `scene`. Os testes de lógica não pegavam o defeito.

**Correção.** `hide_screen` + `show_screen` a cada pedido dão uma nova instância e um novo tempo para a tela.

**Prova durável em pixels.** O número de 9.257 px do segundo emote só aparece no relatório. Mesmo assim, a captura `d` do manifesto é o **terceiro emote da mesma cena**, sem `scene` entre eles (`rw_emote_camera_teste`): `a`, depois 2,6 s de pausa, `a2`, depois `d`. Antes da correção, `d` não teria pixels de emote. O manifesto mede uma caixa de 132 × 159 px. É uma evidência durável de que a correção funciona.

**Riscos conferidos.**
- **Vários emotes na mesma fala:** os pedidos chegam antes da renderização, pelo `$` antes da fala ou pelo callback `begin`. Reabrir a tela não reinicia nada já visível, e todos nascem juntos. A captura de três pessoas continua relatada como 11/11 em `inspecao_emotes`.
- **Emotes sequenciais:** cada nova fala remove o item anterior no `begin` e reabre a tela, então cada emote ganha o próprio ciclo.
- **Skip, rollback e load:** `vn_emote_mostrar` retorna antes de mexer na tela, então o comportamento anterior continua igual.
- **`scene`, que apaga a tela:** `get_screen` devolve `None`, e a tela só é mostrada de novo.
- **Ordem de desenho:** zorder 4 em `master` é mantido.
- **Movimento reduzido:** o transform estático também depende do tempo e se beneficia da correção.
- **Corte de redesenho (M2):** agora conta a partir do pedido, como pretendido.

## Novos Minor (para a revisão final)

- **F1.** Chamar `vn_emote_mostrar` **durante** uma interação, por exemplo por uma ação de tela ou um timer com a fala já exibida, reabre a tela e reinicia a animação dos outros emotes visíveis na mesma fala. Hoje não existe chamador assim (só o `$` antes da fala e o callback `begin`). Basta documentar o contrato.
- **F2.** As medidas do segundo emote sem câmera (9.257 px, contra 0 px antes) e o caso `a2` não estão no manifesto. O teste `segundo_emote_da_cena_nasce_com_tempo_proprio` é só de estado: compara a identidade da tela e conta os itens. A prova durável em pixels vem indiretamente da captura `d`, como descrito acima. Se a revisão final quiser prova direta, a ferramenta pode medir também `a2−b`.

## Outros pontos conferidos

- `fcea9e1` substitui o `\x08` por `\b` em `densidade-vozes.md`. Não encontrei caractere de controle nos `.md` de `docs/validacao/evolucao-jogabilidade/audiovisual/`; só os JPG casam, por serem binários.
- No relatório do autor, os caminhos de limpeza estão sem BEL e apontam para `audiovisual-opus-20261114` e `audiovisual-opus-r1-20261114`. Nenhuma pasta `*opus*` existe em `X:\dev-tmp\Requirements-Whisper\`. Não houve remoção nova por parte do autor nesta correção textual.
- Os resultados relatados (`emotes_personagens` 25/25, `reacoes_visuais` 6/6, `inspecao_emotes` 11/11, `inspecao_camera` 2/2, lint e Python OK) **não foram reproduzidos por mim**. Batem com a forma dos arquivos: entrou o testcase novo de segundo emote e `camera_cam_foco` saiu de `inspecao_emotes`, cujos 5 testcases parametrizados dão 11.
- Nenhuma escuta humana foi alegada, nem por mim nem pelo autor.

## Pendências (não condicionam este lote)

Hooks de Sonnet (`confirmacao` no portal, `vn_emote_icone` no celular, contagem em `dispositivos`), catálogo e suíte global da E8, escuta humana, e os Minor adiados M4–M7, N1–N3, F1 e F2 para a revisão final da branch.

## Limpeza

Não criei arquivos além deste relatório. O checkout `jogabilidade-opus` ficou com `git status` vazio.
