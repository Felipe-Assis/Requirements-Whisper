# Registro da branch jogos-ludicos

Base: `86569965` (evolucao25d-final). O mais novo fica no topo. O SHA de cada linha entra no commit seguinte, porque um
commit não contém o próprio SHA.

Data e hora | SHA | o que entrou | arquivos compartilhados tocados | pendências
---|---|---|---|---
2026-12-23 15:30 -03 | `672481ae` | "Sombra na tela": o canto direito do balcão aceita o rolo ou o chapéu, cada um com fala ao encaixar e no fim da imagem | nenhum | as personas não viram esta parte
2026-12-23 14:52 -03 | `12b38ee4` | correção em `st_14` (a fala da lâmpada em casa dava erro) e posição da lâmpada no quarto final | `epilogo_vivo.rpy` | ver "Sem verificar"
2026-12-23 14:10 -03 | `a700131a` | os três jogos, convites, conquistas, lembranças, arte e testes | ver "Arquivos compartilhados" | corrigido na linha acima

## O que entrou

Jogo | onde abre | conquista | lembrança
---|---|---|---
Shiu! | `scene_15_aniversario_surpresa` (saúde), depois da decoração | "Shiu!" | fala de Mateus na festa e legenda da foto no mural do quarto
A lâmpada que apagou | `st_14_comemoracao` (startup), antes da festa seguir | "Metade por vez" | número da lâmpada em casa e a lâmpada na mesa do quarto final
Sombra na tela | favor do cineclube, nas três rotas, depois da sessão ou da roda | "Depois dos créditos" | silhueta de Ademar no verso do programa

Os três são opcionais: recusar o convite segue a cena sem perda. Não mexem nos 8 registros, na amizade nem no final.

Arrastar, clicar na peça e no lugar, ou setas e Enter fazem a mesma jogada. Cada jogada volta da tela para o label, então
o Voltar do jogo desfaz uma de cada vez e um save no meio retoma dali. Com transições ou movimento desligados, nada se
mexe e o resultado é o mesmo.

## Arquivos compartilhados

- `epilogo_vivo.rpy`: legenda da foto s4 e lâmpada na mesa, só para quem jogou.
- `autopiloto.rpy`, `favores_historias.rpy`, `evolucao_favores_06_10.rpy`, `evolucao25d_g3.rpy`: resolvem as telas novas pela
  equipe, com `rw_jogos.piloto()`.
- `intermissoes.rpy`: a contagem de conquistas olha só as da mentoria; `r28_personagens_capturas.rpy` responde ao convite.
- `emotes_cenas.json` e `audio_voice_cues.json`: só o número da linha de três falas.

Som: só efeitos que o jogo já tinha. Arte: seis folhas em `tools/jogos_ludicos/fontes`, montadas por `tools/jogos_ludicos/arte.py`.

## Teste com personas (simulação, só capturas; não aprova a entrega)

"Sombra na tela", com um agente por persona em cada rodada:

Persona | proposta | 1ª versão no jogo | 2ª versão
---|---|---|---
Bia | diversão 3 | diversão 3 | diversão 3, clareza 3
Hugo | diversão 2 | diversão 2 | diversão 2, clareza 4
Lúcia | sem nota | clareza 3 | clareza 3

- Depois da 1ª: a sombra cresce enquanto o objeto é arrastado, a etiqueta saiu de cima da sombra, o guarda-chuva diz
  "está fechado", o painel diz o que está na mão e o contorno escolhido ganhou moldura.
- Depois da 2ª: uma linha liga cada etiqueta ao contorno, e as falas de abertura deixaram de listar os objetos.
- O contorno com duas soluções, pedido por Hugo, entrou depois, na banca de frutas. Imagem livre não foi feita.
- As personas não viram as mudanças feitas depois da 2ª rodada.

## Sem verificar

- Navegador: não gerei o pacote web nem testei toque. A documentação do Ren'Py não aponta restrição para drag e drop na web.
- O convite de "Sombra na tela" dentro da cena do cineclube roda nos testes, mas não foi capturado. O jogo em si foi.
- Leitor de tela e tradução para o inglês não foram conferidos.
- `tools/audio`: 11 erros de coleta por falta do módulo `soundfile`; estes jogos não têm áudio novo.
- `test_joice` (`test_late_week_two_campus_meeting...`) falha igual na base `86569965`; não foi mexido.
- Anterior a esta branch: no quarto do epílogo, o notebook fechado aparece no peitoril da janela, longe da etiqueta.

## Aprendizados

- Em screen language, `lambda` e gerador dentro de expressão não enxergam variável criada com `$` na própria tela
  (`NameError: sel`). A conta vai para uma função de `init python`.
- `"[a[b][c]]"` em texto lê `b` como variável, não como chave: quebraria o quarto final. Use `str(a["b"]["c"])`. O teste
  `cenas_em_volta_startup` passa por ali. A mesma forma estava numa fala de `st_14`, e só o autopiloto pegou: a suíte
  pulava da festa para o quarto final. Teste de cena tem de percorrer também o que vem depois do jogo.
- Saltar para uma cena no teste herda a câmera da anterior e engana no enquadramento. Passe pela cena que zera a câmera
  antes de posicionar objeto por captura.
- `default_focus` não vale logo depois de um clique do mouse; no teste, siga por clique ou use as setas antes do Enter.
- Função local guardada no `store` derruba o save (`Can't get local object`). No teste, troque o estado, não a função.
