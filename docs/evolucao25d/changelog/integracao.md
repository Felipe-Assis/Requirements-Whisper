# Changelog da integração

- Branch: `evolucao25d-integracao`, criada de `e6563980` (`main`) em 22/12/2026.
- As branches de produção partem de `26e1753e`. O que vier depois está em "Depois da base das branches".
- Um commit não contém o próprio SHA: a linha de cada mudança entra no commit seguinte, só de registro.

## Juntado

| Data e hora (-03) | SHA | O quê |
|---|---|---|
| 2026-12-22 21:35 | `ce9e4b97` | `evolucao25d-rostos` (`16d9abe4`): rostos vivos, com a última correção da linha do queixo |
| 2026-12-22 21:37 | `785c611f` | `evolucao25d-profundidade` (`b30e6fb7`): sala de estudo e chegada na Saúde |
| 2026-12-22 21:37 | `a785b4e9` | `evolucao25d-prof-escritorios` (`833200d7`): chegada na startup e no corporativo |
| 2026-12-22 21:38 | `e071cd52` | `evolucao25d-prof-casa` (`93d8d2cf`): quarto da manhã e avenida à noite |
| 2026-12-22 21:38 | `bba70475` | `evolucao25d-prof-cafes` (`d716416c`): café da empresa e refeitório da Saúde |
| 2026-12-22 21:38 | `444aec0d` | `evolucao25d-prof-reuniao` (`c0c7070e`): entrevista na torre |

## Conflitos resolvidos

- `docs/APRENDIZADOS.md` e `processo.md`: ficaram os dois lados.
- `tools/cenarios/planos.py` existia em três versões diferentes: viraram `planos.py`, `planos_escritorios.py` e `planos_casa.py`.
- As camadas "mesa" e "meio" faziam o mesmo papel: ficou só `meio` (`cenario_frente.rpy`, `camera25d.rpy`, `vida_transforms.rpy`, `universidade.rpy` e testes).
- `rostos_vivos.rpy`: os limites de cada branch foram combinados. `rostos.json` e `emotes_cabecas.json` foram unidos por chave.

## Retirado (`a2b8234b`, 2026-12-22 22:44)

A primeira rodada (`evolucao25d-cenarios`) foi recusada. Saíram da árvore, mas continuam no histórico das junções:

- 17 fundos repintados: o lugar ou horário voltou à arte original;
- 18 arquivos de `game/images/bg/profundidade/`, 13 de `game/images/frente/` e os prompts deles;
- os registros de primeiro plano dessa rodada e o suporte a "tom" em `cenario_frente.rpy`.

A lista de lugares com camada é a do teste `cenario_frente.sem_barreira_no_resto`. A situação de cada cenário está em `../processo.md`.

## Corrigido

| Data e hora (-03) | SHA | O quê | Arquivos compartilhados |
|---|---|---|---|
| 2026-12-22 23:44 | `aa35b165` | Os avisos esperam a ilustração (CG): cobriam o rosto de Valéria no corte corporativo | `hud_faixa.rpy` |
| 2026-12-22 23:45 | `8819187a` | Volta a câmera 2.5D das cenas 14, 20 e co_18, retirada por engano em `a2b8234b` | roteiros das três cenas, `emotes_cenas.json` |
| 2026-12-22 23:52 | `50e1a136` | Atendentes dos três cafés de rua (dez horários) e passageiros da avenida no traço do elenco | dez `game/images/bg/cafe_*.png`, `transito_noite_meio.webp`, `tools/cenarios/figurantes.py` |
| 2026-12-23 00:00 | `9f1889d3` | Bloco e garrafa pousados na escrivaninha nova do quarto de dia | `interiores_exploracao.rpy` (dados e tela) |
| 2026-12-23 00:02 | `26e1753e` | Teste dos avisos na ilustração | `hud_modal.rpy` (testes) |

## Depois da base das branches (`26e1753e`)

- Só teste, sem mudar o jogo: `tools/test_hud_resumo.py` passa a conhecer a ilustração ativa.

## Pendências

- `campus_sala_noite` continua em imagem única, sem mesa na frente das pessoas. Fica com o grupo das cenas paralelas.
- Com "Transições: desligadas", a troca de plano é um corte seco, sem quebrar nada. Manter o plano aberto nesse modo exigiria outra versão das poses e dos objetos do plano próximo.
