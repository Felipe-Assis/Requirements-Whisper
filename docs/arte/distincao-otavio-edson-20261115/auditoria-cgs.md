# Auditoria de CGs e impacto das âncoras

A folha `cgs-inventario.png` contém os 40 arquivos atuais em `game/images/cgs/`, inspecionados como triagem. Foram também lidos `docs/design/cgs-momentos-auditoria.md`, `docs/arte/cgs-gerados/startup-corporativo.json`, os registros de CGs de convivência, os scripts de campanha e `game/data/emotes_cabecas.json`. Não foi encontrada CG ativa nessa pasta que identifique inequivocamente o rosto de Otávio ou Edson. Essa conclusão é limitada aos arquivos e registros examinados: figurantes pequenos ou de costas não são prova de identidade, nem uma busca por nomes sozinha prova ausência.

| ID / arquivo | Personagens ou conteúdo e evidência | Rosto de Otávio/Edson | Decisão |
| --- | --- | --- | --- |
| U1 `game/images/cgs/u1.png` | Tainá no coworking, `st_01_chegada`; referências e prompt em `startup-corporativo.json` | Nenhum | Manter |
| U2 `game/images/cgs/u2.png` | Bia, Tainá e Vinícius, `st_05_entrevista`; manifesto de CGs | Nenhum | Manter |
| U5 `game/images/cgs/u5.png` | Bia no palco, plateia sem rostos identificados, `st_18_lancamento`; manifesto | Nenhum | Manter |
| C1 `game/images/cgs/c1.png` | Valéria com tela, `co_01_chegada`; manifesto | Nenhum | Manter |
| C2 `game/images/cgs/c2.png` | Jorge, Valéria, Kauã e Ingrid; `co_14_comemoracao`; manifesto de CGs e convivência | Nenhum | Manter |
| C3 `game/images/cgs/c3.png` | Valéria e Ingrid, `co_18_implantacao_avaliacao`; manifesto | Nenhum | Manter |
| S4 `game/images/cgs/s4.png` | Joseph, Emily e colegas em comemoração; rosto careca de terno marrom é Joseph, não Otávio | Nenhum dos dois | Manter Joseph e a CG |
| `favor_animais.png` | Bento e cão Pingo, `game/story/favores/14_animais.rpy` | Nenhum | Manter |
| U4 / U9 `game/images/bg/startup_terraco_noite.png` | Plano de CG propõe equipe e Otávio; roteiro `st_14_comemoracao` usa fundo e sprites separados. O fundo tem cinco pessoas pequenas de costas sem rosto identificável | Não visível/incorporado | Manter fundo; conferir sprites no motor |
| U6 | Momento proposto em `docs/design/cgs-momentos-auditoria.md`; `st_18_lancamento` usa sprites para despedida | Nenhuma CG U6 ativa localizada | Não gerar sem contrato de cena |
| C8 `game/images/artifacts/co_farol_consulta.png` | Momento proposto com Edson e equipe; o arquivo é artefato de consulta, não retrato | Nenhum | Manter artefato |

Nenhuma edição de CG foi aplicada: não há, nos itens confirmados, rosto incorporado dos dois que justifique regeneração. Caso nova auditoria identifique uma CG com rosto antigo, preparar alvo e referências verificadas, editar apenas a cabeça, preservar composição, personagens, objetos e Joseph, e conferir resultado antes de trocar bytes; não aplicar esse procedimento a U4/U6/U9/C8 apenas por constarem da proposta.

Os 12 sprites de corpo têm as mesmas dimensões 1024×1536 RGBA, pés completos e `bbox alpha>128` inferior alterado em 0–2 px; topo alterado entre -8 e +9 px em relação à versão-base. Os dois retratos permanecem 520×430 RGBA. A âncora de emote em `game/data/emotes_cabecas.json` permanece sem alteração: precisa de verificação real em cada pose, pois medidas globais do bbox não provam o encaixe visual. Não houve teste no motor.
