# Ranking, finais, retrospectiva e o convite

Branch `romance-finais`, worktree próprio. Regras em [Ranking e finais](../../guia/ranking-e-finais.md) e [Um convite](../../roteiros/favores/22-um-convite.md).

## Commits

| SHA | O que entrou |
|---|---|
| `b76c0b40` | Contas do ranking e dos finais, com testes |
| `71afe608` | Retrospectiva em seis quadros, desfecho, álbum e ícones das conquistas |
| `09e6a623` | Convite aos 10 de afinidade, encontro, celular de quem namora |
| `bda80fae` | 15 ilustrações e o desenho de Joice |
| `3add12f4` | Fala visível durante as escolhas do encontro, medalhas alinhadas, convite sem rolagem, documentação |
| `e8753989` | Convite, finais e retrospectiva citados nos guias |
| `c7794837` | Fundo da retrospectiva mais escuro e a pizza da startup |
| `57cd7454` | Semana em que a afinidade chega a 10, medida por rota |
| `d8956c8a` | Teste do desenho na parede do quarto |
| `6ce1cdd3` e seguintes | Pergunta da equipe junto das respostas, testes e este registro |

## Arquivos compartilhados tocados

`screens.rpy`, `story/joice.rpy` (duas chamadas no fim das semanas 7 e 8), `data/cgs.rpy`, `data/favores.rpy`, `data/favores_historias.rpy`, `data/favores_mundo.rpy`, `data/audio_voice_cues.json`, `logic/chat_roteiro.rpy`, `logic/favores_mundo.rpy`, `chat_screen.rpy`, `contacts_screen.rpy`, `favores_screen.rpy`, `hud_faixa.rpy`, `intermissao_fluxo.rpy`, `mapa_screen.rpy`, `epilogo_vivo.rpy`, `scene_epilogo_conquistas_final.rpy` e os testes que passam pelo resumo do epílogo.

Na junção, `story/joice.rpy` pode bater com `joice-composicao`: ficam as duas mudanças. As chamadas `namoro_palmeiras` e `namoro_brinde` só entram para quem namora.

## Testado

Lint limpo, 745 testes Python e, no jogo: `finais`, `finais_telas`, `namoro`, `namoro_lugares`, epílogo, conquistas, contatos, chat, celular, Joice (três suítes), encontros da semana 7, autosave, interface, retomada, favores (três suítes), quarto, `cgs`, rotas, mecânicas, faixa do HUD, intermissões, laço de amizade, elenco, inspeção e `ponta_a_ponta`. O piloto automático fez seis campanhas completas, duas por rota, sem erro nem cena faltando.

`direcao_cena` falha em `demo_day_telao_e_despedida` e `saude_volta_de_onibus`: o teste não responde a escolhas que já existiam em `evolucao_vinicius.rpy` e `scene_21_avaliacao_final.rpy`. Este lote não mexe nesses arquivos nem na suíte.

`favores_campanha` foi interrompida por durar quase uma hora: passaram o jantar nas três rotas e os conjuntos A a D da saúde.

## Sem verificar

O resto de `favores_campanha` (saúde E a K, startup e corporativo); som de ouvido; ritmo das animações por uma pessoa; saves gravados em versões anteriores, abertos de verdade (há só o teste sem os campos novos); tradução para o inglês; junção com `joice-composicao`.

## Aprendizados

- `assert eval` pode avaliar a expressão mais de uma vez. Função que muda estado vai numa linha `$`, e o `assert` só lê.
- `renpy.display_menu` depois de uma fala comum mostra a caixa vazia. Repetir a fala com `renpy.say(..., interact=False)` antes do menu, ou pôr a fala dentro do `menu`. A instrução `menu` sem legenda esconde a caixa mesmo com a fala repetida.
- `grid min(3, n) (n + 2) // 3` é lido como uma chamada só. Calcular colunas e linhas em `$` antes.
- `hbox` com `box_wrap` espalha a última linha incompleta. Para medalhas em colunas, `grid` com `allow_underfull`.
- Uma conversa por cena e meio ponto por encontro não levam a 10 antes da semana 5. Medir com o piloto antes de escolher um limiar.
- Ilustração de comemoração muda por rota: a frase que a acompanha também precisa mudar (bolo na saúde e no corporativo, pizza na startup).
- Ilustração com roupa fixa só serve ao encontro daquela roupa. O “sim” tem três versões.
- Captura de teste repetida no mesmo nome vira comparação de pixels. Usar `--overwrite-screenshots`.
