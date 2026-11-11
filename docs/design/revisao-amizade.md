# Revisão da amizade: o que os pontos fazem de verdade

Auditoria **só de leitura** do runtime, 11/11/2026 (base `4470029` + árvore de trabalho, mesmos arquivos do snapshot 2 da auditoria de navegação). Nada foi alterado no jogo. Esta revisão não rodou o SDK. Onde digo "efeito", indico o arquivo e a condição exata. Um nome de variável sozinho não conta como efeito.

## Resposta curta

- **Amizade máxima (10) não dá nenhum benefício próprio.** O único uso do 10 é a cor verde da barra (`friendship_color`, `game/logic/friendship.rpy`). Nenhuma cena testa `>= 10`.
- **Amizade alta muda falas, um convite final e duas conquistas sociais.** Não muda nota, registros, decisões pedagógicas nem a avaliação do projeto.
- **Há duas conquistas que dependem de amizade:** "Time GranaGo" (Startup) e "Memória Viva" (Corporativo). A Saúde não tem conquista de amizade.
- **Amizade não bloqueia nenhuma escolha de menu.** Ela só troca a fala que vem depois da escolha.

## Como os pontos sobem

| Fonte | Quanto | Limite | Arquivo |
| --- | --- | --- | --- |
| Falas e escolhas nas cenas | `add_friendship_point(id, n)`, em geral +0,5 ou +1 | Valor final preso entre 0 e 10 | cenas das rotas |
| Chat do celular | +1 na primeira conversa com cada contato | Uma vez por contato entre dois `set_available` (cada cena zera) | `game/scripts/mechanics/chat_screen.rpy:154` |
| Tempo livre (intermissão) | conversar e observar +0,5; ajudar e mentoria +1 | Por semana: +1,0 por pessoa e +2,0 no total | `game/logic/intermissao.rpy:93`, `im_amizade` em `:780` |
| Favores e histórias de Joice | nenhuma chamada | — | `game/story/favores/`, `game/logic/joice.rpy` |

Nenhuma chamada no runtime usa valor negativo. Os pontos só sobem.

Somando as chamadas fixas (todas as alternativas de menu juntas, um teto acima do que uma partida alcança): Saúde, de 1,5 (Robert) a 12,5 (Joseph, César) por pessoa; Startup, de 10 a 15 na equipe; Corporativo, de 11 a 17,5 na equipe. O chat e o tempo livre somam por cima disso. Script: `X:/dev-tmp/requirements-whisper/auditoria-final/scripts/amizade.py`.

## Onde a amizade tem efeito real

| Rota | Condição exata | Efeito | Arquivo |
| --- | --- | --- | --- |
| Saúde | soma da equipe (8 devs, máx. 80) `>= 50` | Uma fala extra de Robert na avaliação final | `story/act5_implementacao/scene_21_avaliacao_final.rpy:138` |
| Saúde | soma `>= 30` (`projeto_relacoes`) | César diz que quer continuar a conversa; o epílogo usa o texto "o vínculo continua" | `logic/avaliacao_projeto.rpy:94`, `scene_21:132` |
| Saúde | uma pessoa `>= 4` ou `>= 5` | Falas alternativas no almoço (Joseph, Heitor, César, Lucas, Daiana, Mateus, Emily) | `story/act3_especificacao/scene_11_almoco_equipe.rpy:32–212` |
| Startup | todos da equipe `>= 5` no fim | Conquista **Time GranaGo** (`st_conq_equipe`), descrição explícita | `story/rota_startup/estado_startup.rpy:267`, avaliada em `st_18_lancamento.rpy:266` |
| Startup | uma pessoa `>= 6` | Falas de despedida no lançamento | `st_18_lancamento.rpy:287–308` |
| Startup | soma `>= 15` | Epílogo "o vínculo continua" | `logic/avaliacao_projeto.rpy:96` |
| Startup | `>= 4` | Falas no almoço | `st_10_almoco.rpy:57–96` |
| Corporativo | homenagem "wiki" **e** Jorge `>= 5` | Conquista **Memória Viva** (`co_conq_memoria`) | `estado_corporativo.rpy:220`, `co_14_comemoracao.rpy:83` |
| Corporativo | soma da equipe `>= 28` (máx. 40) | Convite para a próxima rodada do Compasso | `co_18_implantacao_avaliacao.rpy:260` |
| Corporativo | Jorge `>= 4`; Ingrid `>= 4` | Falas no almoço e no tempo livre da semana 3 | `co_10_almoco.rpy:93–101`, `story/intermissoes/corporativo/s03.rpy:205` |

**Só exibidos, sem efeito:** a barra e o número "n/10" na grade de contatos (`contacts_screen.rpy:38–79`), os avisos da HUD (`hud_ouvinte_amizade`) e o resumo do tempo livre. Joice tem barra (`default amizade_joice`, `game/data/joice.rpy:6`), mas o vínculo dela usa encontros (`joice_encontros`). O valor só sobe pelo chat e nada o lê.

## Problemas encontrados

1. **"Memória Viva" tem condição escondida e só uma chance** (Corporativo). A descrição diz "Propôs o wiki 'Causos do SGC' e o Jorge aceitou", sem falar em amizade. Mas `co_condicao_conquista` exige Jorge `>= 5`, e `co_conceder("co_conq_memoria")` só é chamada dentro da escolha do wiki em `co_14_comemoracao.rpy:88`. Nada reavalia a condição depois. *Reprodução (leitura):* Corporativo; chegar à cena `co_14_comemoracao` com Jorge em 3,5; escolher o wiki (+1 → 4,5). Jorge responde "Hoje não é dia de prometer nada", a conquista não é concedida e nenhuma cena posterior volta a testá-la. Assim, uma escolha adequada perde a conquista por falta de pontos de amizade. Isso contraria a regra de que amizade não substitui competência, e a descrição não avisa.
2. **O chat ignora o teto semanal do tempo livre.** `im_amizade` limita o ganho a +1/pessoa e +2/semana. O chat soma +1 direto por `add_friendship_point`, uma vez por contato a cada `set_available`. Na prática, abrir o celular em cada cena com o contato disponível é o caminho mais rápido para subir todos. Não é bug de estado, mas os dois sistemas dizem coisas diferentes ao jogador.
3. **(Corrigido pelo núcleo depois do relatório parcial; conferido no código.)** **O resumo do tempo livre podia mostrar ganho que não aconteceu.** Em `im_amizade` (`intermissao.rpy:796–798`), o registro guarda `ganho` antes de `add_friendship_point` prender o valor em 10. Com a pessoa já em 10, o resumo mostra "+1" e a barra não muda. É pequeno, mas o texto informa um ganho que não existiu.
4. **O comentário da Saúde fala em "amizade total máxima"** (`scene_21:137`), mas a condição é 50 de 80. Não é bug de jogo; é documentação enganosa para quem edita.
5. **Joice tem barra de amizade sem função.** Ela aparece no celular de 0 a 10 e só sobe pelo chat. Quem joga pode pensar que conversar com Joice libera algo.

**Rollback, save e eventos repetidos:** não achei inconsistência na leitura. Os pontos são `default` do `store` e voltam com rollback. Nenhuma chamada usa valor negativo, então não há amizade abaixo de 0 (o mínimo também é preso). O chat não repete o +1 antes do próximo `set_available`. Não testei no motor.

## Sugestões proporcionais (não implementadas)

- **Memória Viva:** ou a descrição passa a dizer a condição ("…e o Jorge confiava em você o bastante"), ou a conquista deixa de depender da amizade e passa a depender só da proposta adequada. Se a amizade continuar, oferecer uma segunda chance antes do fim (por exemplo, em `co_18`).
- **Um único teto:** fazer o chat respeitar `im_amizade` quando estiver dentro do tempo livre, ou mostrar no celular "já conversaram nesta cena".
- **Joice:** esconder a barra dela ou mostrar algo coerente com os encontros (por exemplo, "encontros: 3"), sem número que não faz nada.
- **Amizade alta:** se o time quiser um reconhecimento, que seja narrativo (convite, retorno de uma pessoa), nunca nota, registro ou decisão pedagógica. Romance não é necessário e não aparece hoje.
- **Transparência:** no epílogo (`resumo_rota`), uma linha dizendo que amizade muda conversas e convites, mas não a avaliação.

## Limites

Só leitura de código. Os tetos estáticos somam alternativas exclusivas e não dizem quanto uma partida típica alcança. Nenhum valor foi medido no motor nem numa partida.
