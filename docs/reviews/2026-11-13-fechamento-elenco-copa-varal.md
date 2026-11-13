# Fechamento — elenco, Copa do Aterro e Varal

Implementação integrada em `7cac26b`, na branch local `main`, em `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. Nenhum novo worktree ou ambiente Docker foi criado para esta produção.

## Entrega

- Dora, Iara, Lia, Guto, Dona Nair, Seu Ademar e Nina receberam 42 sprites: duas roupas e três gestos por roupa, usados nos encontros. Retratos remotos foram preservados; colega da República reaparece fisicamente no jantar.
- O 15º favor, **A tabela também joga**, tem quatro encontros, site ficcional operável, escolhas, publicação versionada, confirmações, recompensas e retornos. Tomás, Danilo e Renato têm 18 sprites esportivos, duas CGs, ícone e cartão. A mesa da Copa usa fundos secos próprios de dia e noite.
- As fotos de Iara agora acompanham a corda real nos enquadramentos de cena e navegação. Os gates continuam oferecendo três fotos, uma ou nenhuma conforme as decisões. A folha existente permite examinar a série sem custo adicional.
- Catálogos integral, de favores e de navegação atualizados, com fontes, proveniência e separação entre referência estática, reserva e execução amostrada.

## Verificação final do coordenador

| Verificação | Resultado |
|---|---|
| `python -B -m unittest discover -s tools -p 'test_*.py'` | 431 testes, zero falhas, um opcional pulado; 150,205 s |
| Ren'Py 8.5.3 lint | exit 0; 6.354 blocos de diálogo, 384 menus, 565 imagens e 135 telas; sem problemas listados |
| Inventário integral | regenerado e `--check` aprovado |
| Atlas de localidades | 858 arquivos/hashes, 2.931 links, 83 movimentos históricos conferidos |
| Preservação | 543 verificações; originais e revisões explícitas preservados |
| Arquivos preexistentes | 63 arquivos conferidos por hash, sem alteração; prévia externa de áudio excluída do commit |

As falhas da bateria anterior foram investigadas contra o HEAD: carregamento de módulos nas fixtures, imports, expectativas antigas de CGs/figurinos/quarto, âncoras de áudio deslocadas e contrato histórico de preservação. Correções e testes negativos estão nos relatórios abaixo. Não foram removidas asserções para ocultar falhas.

As suítes do motor foram executadas pelos integradores sobre fontes estáveis: Varal 44 casos/196 asserções, Copa 28/207, corpos 62/308, isolamento 11/36, avatares 16/79 e colega no jantar 12/70, além das regressões registradas. Não se extrapola essa amostragem para uma campanha completa.

Logs finais do coordenador ficam em `X:/dev-tmp/requirements-whisper/continuidade-qa/cpu-final-13nov.txt`, `lint-final-13nov.txt` e `lint-final-result.json`. Capturas selecionadas e resultados estruturados estão nos documentos versionados abaixo. O `git diff --check` convencional aponta espaços de contexto em patches históricos e duas linhas finais vazias; não foram adulterados esses registros. A verificação de espaços no restante do conteúdo passou.

## Evidências e acompanhamento visual

- [Catálogo integral](../catalogo/integral.html), [favores](../catalogo/sidequests.html) e [navegação](../catalogo/navegacao.html).
- [Elenco: QA e gestos](../arte/corpos-favores-2026-11-13/qa-integracao.md).
- [Copa: QA](../arte/campeonato-2026-11-13/integracao/qa-motor.md), [fundos secos e áudio](../arte/campeonato-2026-11-13/integracao/fundo-seco-mesa-copa.md).
- [Varal: capturas, alinhamento e estados](../arte/varal-serie-2026-11-13/integracao/qa-motor.md).
- [Triagem CPU](2026-11-13-triagem-tools-cpu.md) e [preservação reconciliada](../arte/catalogo-final-elenco-copa-2026-11-13/preservacao-reconciliada.md).

## Limites e recursos preservados

O reflexo de Iara nas fotos ainda pode parecer uma pessoa atrás do vidro. O roteiro explica a série, mas a imagem isolada não torna essa leitura inequívoca. Não foi realizado percurso integral das três campanhas, teste Web, nova distribuição executável ou audição artística. Os ambientes da Copa reutilizam áudio existente coerente com tempo seco; nenhuma trilha nova foi gerada nesta rodada. Resultados e capturas históricos não receberam checks atuais automaticamente.

Logs, capturas adicionais e originais nativos com proveniência permanecem no X: para revisão, sob responsabilidade do coordenador. Saves de `X:/dev-tmp/requirements-whisper/campeonato-13nov/integracao/sdk/saves` foram preservados porque a revisão automática bloqueou a remoção; a ferramenta não informou motivo específico. Não houve tentativa de contornar o bloqueio. Arquivos avulsos de origem não comprovada, incluindo `game/II'`, também foram preservados.

A limpeza dedicada removeu a baseline integrada `continuidade-compat-base` e pacote Git redundante, liberando cerca de 3,5 GB no X:. Nenhuma branch não comprovadamente integrada foi removida. A limpeza Docker anterior removeu seletivamente 18 containers temporários, 24 imagens sem consumidores e nove volumes de dependências/cache; bancos foram preservados. Às 16:09 havia 29 containers, 27 em execução, sem faltantes. A compactação do VHDX não ocorreu: elevação cancelada, tamanho 197.783.453.696 bytes. A outra sessão assumiu exclusividade de Docker/WSL às 16:53; não se fazem novas operações nem afirmações sobre seu estado atual aqui.

Última leitura antes do commit: aproximadamente 11,3 GB livres no C: e 142 GB no X:. Esses valores são instantâneos e podem mudar com a limpeza conduzida pela outra sessão. Relatórios globais, alvos removidos e exceções ficam em `X:/dev-tmp/requirements-whisper/limpeza-global-13nov/`.
