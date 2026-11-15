# Re-revisão independente — Sol `e4823e3..9f25f90`

**I3: ADDRESSED.** Em `game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:172`, a primeira orientação explica preservar autosave/escalas e adiar a investigação da integração. A segunda, em `:184`, explica investigar API, autorizações e esforço agora, adiar a primeira entrega e renegociar a data sem garantir viabilidade; a explicação corresponde ao acordo e sua confirmação. Ambas continuam traduzíveis e identificadas como soluções possíveis. O teste editorial confere diferenças, ordem e custo; o teste SDK percorre as duas escolhas e confirma cada acordo, com texto normal e maior, sem gravar tentativa ao pedir orientação.

**Minor de whitespace: ADDRESSED.** Executei `git diff --check 8c7d0d4 9f25f90`, incluindo logs e evidências: saída vazia e exit 0. Os achados I1, I2 e clipping permanecem **ADDRESSED**, conforme revisão anterior; este diff não altera as respectivas correções.

**SPEC do lote: APROVADO para o escopo revisado. QUALIDADE: APROVADA para esta rodada.** Não identifiquei nova quebra no diff. Isso não aprova campanha integral, integração entre frentes ou suíte global.

Inspecionei as capturas reais dos dois motivos em texto normal/maior e das Preferências sem componente do guia. Os dois motivos ficam legíveis na posição de rolagem mostrada; ao rolar até o fim, parte das opções sai da janela, como esperado pela composição. O hook em `game/screens.rpy:1015` usa `renpy.has_screen` e `use expression` sem duplicar a tela; conferi que Sonnet declara `tutorial_rever_botao` e `pref_rever_guia`, mas presença, sensibilidade e acionamento reais ainda precisam ser testados após integração E8.

As saídas registram 64 testes Python direcionados, 36 casos/148 asserções SDK em `revisao_aprendizagem`, 23/87 em `ajuda_desafios` e lint final sem diagnósticos. São resultados do autor; não reexecutei essas suítes. Li também o resultado ampliado: 523 testes, três falhas, sete erros e um skipped; testes/manifests de áudio e revisão de catálogo seguem com os respectivos owners, e não há alegação de baseline verde. O teste de chat corrigido por Sonnet e a integração E8 também permanecem pendentes.

O contrato acordado para save continua sendo restaurar o estado do slot: carregar um save anterior à ajuda restaura a ausência desse apoio, sem mecanismo global antirrecarregamento. Não houve nesta revisão audição, campanha integral, uso de saves reais, modificação de código ou limpeza. Os diretórios de teste preservados após bloqueio automático seguem sob responsabilidade da coordenação.
