# Simulação: Caio

Simulação feita por IA (Claude Sonnet 5.6); não é pesquisa com jogadores e não aprova entregas.

**Objetivo:** voltar depois de nove dias ao Corporativo (meio da semana 3), lembrar o que fazia, ver a agenda, chegar à sala escolhida com energia e parar num bom ponto, em 15 minutos de ônibus.
**Visto:** semanas 1 a 5 do piloto automático (sempre a primeira opção) e telas de teste, versão 1.8.2, commit 23a2d497. A persona não carregou um save real; a retomada foi inferida das telas e do código. Caminhos relativos a `a pasta temporária da varredura (apagada ao final)`.

## Conseguiu?
**Em parte.** Ver noites, escolher sala e chegar com energia é fácil. Lembrar a tarefa é o ponto fraco. Parar depende de chegar ao "Fim da semana" ou confiar no salvamento, que funciona, mas não se explica.

**Duração estimada** (falas e opções de `capturas/corporativo/quadros.jsonl`, 180 palavras por minuto, sem contar decidir, navegar ou jogar):

| Semana | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Palavras (mil) | 2,6 | 4,2 | 4,0 | 2,9 | 2,2 |
| Minutos | 14 | 23 | 22 | 16 | 12 |

As semanas 6 a 8 ainda estavam em captura ou fora dela. Do meio da semana 3 restariam uns 11 minutos de leitura: cabe justo, ou não cabe.

## Diário
1. **Carregar** (`telas/catalogo_interacoes_capturas/atual/catalogo_load_slots.png`). Página 1 vazia no cenário de teste; há "Automáticos" embaixo. "Nunca salvei na mão. Sumiu?"
2. **Volta à cena** (`capturas/corporativo/00527.png`). Menu "Lembrar: Três espaços no campo Solução". "Que três espaços? Vou abrir o histórico."
3. **Cartão de noite** (`capturas/corporativo/00632.png`). "Quinta, semana 3, noite no campus. Sei o dia, não o que eu estava fazendo no trabalho."
4. **Agenda** (`telas/catalogo_interacoes_capturas/atual/catalogo_agenda_disponivel.png`; tela de teste, outra rota). "Horários e custos, claro. Mas qual é o assunto da semana?"
5. **Virada de semana** (`capturas/corporativo/00477.png`). "Era isso que eu queria: semana 3, histórias e critérios, fala da Valéria. Só aparece uma vez?"
6. **Mapa e sala** (`capturas/corporativo/00390.png`, `00417.png`). "Dá para ver onde cada pessoa está. 'Depois disso sobram 60 min': perfeito."
7. **Resumo** (`capturas/corporativo/00443.png`). "Energia 10 para 8, 'Alta'. Então tanto faz."
8. **Ponto de parada** (`capturas/corporativo/00478.png`). "Salvar, continuar ou menu. Aqui eu paro sossegado."

## Achados

| Achado | Evidência | Efeito (hipótese) | Gravidade | Como conferir |
|---|---|---|---|---|
| Cada escolha gera um automático, sem nome, na mesma página de 10 espaços dos marcos. Há uns 20 menus na semana 3, então "Semana 2 concluída" sai da lista. Desligar a opção não impede esses saves. | SDK `renpy/exports/menuexports.py:169-170`; `renpy/config.py:328`; `game/logic/autosave_marcos.rpy:6`; `game/screens.rpy:1057` promete guardar semanas | Dez datas parecidas; Caio não acha o marco | alta | Fechar uma semana, fazer 10 escolhas e abrir Automáticos |
| Não há "onde parei": sem resumo ao carregar e sem "Continuar" no menu. O nome "Semana N · empresa" só é definido no fim da semana e não vale para os automáticos. | `game/logic/intermissao.rpy:1241`; `game/screens.rpy:550-556, 931-937` | Gasta os primeiros minutos reconstruindo | alta | Salvar no meio da semana 3, fechar, reabrir e contar ações até saber a tarefa |
| A agenda mostra noites e horários, não o trabalho da semana. Tema e fala da mentora ficam na tela de virada. A Agenda em si abre em 2 ou 3 ações. | `game/logic/agenda_semanal.rpy:288, 358-366`; `capturas/corporativo/00477.png` | "O que é para fazer?" continua sem resposta | média | Carregar no meio da semana e procurar o tema no notebook |
| Uma semana passa de 15 minutos (estimativa) e só o fim dela se anuncia como parada. Salvar no meio funciona: escolhas e saída geram automático. | tabela acima; `renpy/common/00layout.rpy:31, 85-88` | Adia abrir o jogo ou fecha com receio | média | Cronometrar a semana 3; fechar pela janela e reabrir |
| A energia não mudou nenhuma decisão: semanas começam em 10, o tempo livre termina em 8, e o desconto só vem com 3 ou menos. Já diagnosticado e ainda aberto. | `capturas/corporativo/00443.png, 00858.png`; `game/logic/energia.rpy:55-61`; `docs/guia/energia.md` | Caio passa a ignorar o indicador | média | Jogar gastando o máximo e anotar se cai a 3 |
| "Outras salas" mostra duas salas e meia; o resto exige rolagem. "Teto de amizade atingido" quase some no botão em foco. | `capturas/corporativo/00417.png` | Pode não achar a sala no ônibus | baixa | Abrir a sala do arquivo em tela pequena |

## O que Caio adorou
- O mapa com nome, andar e atividade de cada pessoa (`00390.png`).
- Custo e sobra de tempo no próprio botão, antes de confirmar (`00417.png`); trocar de sala não gasta minutos.
- O "Fim da semana" com registros e três saídas claras (`00478.png`).

## Três oportunidades que Caio pediria
1. **"Onde a gente estava?" na voz de alguém (ousada).** Ao carregar depois de alguns dias, Kauã manda um recado no celular. Exemplo: "Semana 3, histórias e critérios. Ficou em aberto quando um chamado conta como reaberto. Hoje é quinta, tem campus." Respostas: "Me lembra do Paulo", "Já sei, segue" e "Abrir a agenda". Sem punição pela ausência.
2. **Semana em episódios com parada anunciada.** Entre blocos, um cartão discreto: "Bom ponto para parar. A seguir: inspeção das histórias, cerca de 8 min." Na semana 3, um antes da noite de terça e outro antes da de quinta, com o mesmo nome no save.
3. **"Esta semana" no topo da Agenda.** Três linhas: "Histórias e critérios · Agora: quinta à noite, campus (opcional) · Depois: tempo livre na sexta", com a fala da Valéria para reler. O mesmo texto daria nome aos saves, como "S3 · qui 18:30 · noite no campus".
