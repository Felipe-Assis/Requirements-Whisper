# Revisão de continuidade, Joice e atuação

Data: 09/11/2026. Revisão independente no worktree de continuidade visual, comparando as alterações com `76dda90`. O contrato de preservação usa sua própria base, `d6b9403b341b700b5cc899c1b53a4928ea640cfa`. Esta revisão não altera o contrato nem seus hashes.

## Preservação das oito fontes

Execução: `python -B tools/check_catalog_preservation.py --report -`.

Resultado: **REVIEW, 482 verificações, zero erros e oito diferenças para revisão**. O código de saída 1 corresponde ao estado REVIEW. A inspeção do diff encontrou as seguintes mudanças intencionais; não foi encontrada remoção involuntária do conteúdo anterior nestes oito arquivos.

| Arquivo | Diferença revisada | Conclusão |
| --- | --- | --- |
| `game/data/intermissoes_saude.rpy` | Acrescenta retornos opcionais de Ivo e Célia nas semanas 4–8. | O conteúdo de `76dda90` permanece como prefixo integral; não remove agendas, pistas ou conquistas. |
| `game/data/intermissoes_startup.rpy` | Acrescenta retornos opcionais de Ítalo nas semanas 6–8. | O conteúdo anterior permanece como prefixo integral; o clube original continua. |
| `game/logic/intermissao.rpy` | Separa noites em `im_blocos`, migra registros antigos, mantém `im_feitas` agregado, limita custos e recompensas repetidas e integra campus e presença de Joice. | Alteração funcional intencional, não apenas arte. Nenhuma função anterior foi removida; as rotas de conteúdo original permanecem. A revisão estática não substitui save/load no motor. |
| `game/data/character_names.rpy` | Centraliza nomes dos seis participantes antes declarados nas cenas de mentoria. | Conteúdo anterior preservado integralmente, seguido das novas definições. |
| `game/data/characters.rpy` | Acrescenta personagens e expressões dos seis participantes. | Conteúdo anterior preservado integralmente. Não troca os sprites canônicos anteriores. |
| `game/data/routes.rpy` | `final_saude()` passa a usar `projeto_nota_compat("saude")`. | Mudança deliberada para separar avaliação técnica de amizade; não muda o identificador nem o ponto de entrada da rota. |
| `game/story/intermissoes/startup/mentoria.rpy` | Centraliza declarações de personagens, registra encontros e adiciona entradas, saídas e expressões. | Sequência das falas, narrações e textos de menus idêntica à base. |
| `game/story/intermissoes/saude/mentoria_encontros.rpy` | Centraliza declarações de personagens, registra encontros e acrescenta encenação. | Sequência das falas, narrações e textos de menus idêntica à base. |

Os três primeiros aparecem como `source.review_drift`; os cinco restantes, como `manifest.reference_drift`. Esses achados continuam visíveis para o fechamento do catálogo pelo coordenador. Não são apresentados como PASS automático.

Hashes SHA-256 das fontes no momento desta revisão, para delimitar o que foi inspecionado:

```text
93f995ad0a58340787c5b62a14494d7da8ece1389bb93c856f4b9539262eff19  game/data/intermissoes_saude.rpy
84ace380ac331db863429d7edf95630f5f8157e2e5030cae740c0e306672e993  game/data/intermissoes_startup.rpy
ef09b326cd3412d8b3c8a32e955032319d3038bbd85ffc897c02a58701a77418  game/logic/intermissao.rpy
d454214596ce89ef0f470a506240964913acaf646b05148c1aaecc7ed30efc69  game/data/character_names.rpy
8a8f272963a47c2a41643ef690fef572dee183ad9259922820d4a858c92da957  game/data/characters.rpy
510690ea238368a1dc45e0fae15d447c9de3a0eb80d948fba44fbe5ce8d7f5ee  game/data/routes.rpy
9ff9f5806ba76f1c44da3476a403d249a9528d15aa733278b1d6f0f8da2c8f49  game/story/intermissoes/startup/mentoria.rpy
c83886c9f02e975b58948d681fa71ee60b82380f8bb9cfc4c9a8d8c2e8c33d17  game/story/intermissoes/saude/mentoria_encontros.rpy
```

## Joice: continuidade e conversa

A revisão identificou e encaminhou três problemas de continuidade já corrigidos: adiar o áudio inicial deixava de estabelecer uma amizade que o texto já afirmava; o retorno da semana 4 lembrava uma confidência não necessariamente ouvida; e o encontro tardio da semana 2 podia mencionar atendimento de café estando no campus.

Na rodada editorial aprovada foram feitas dez trocas pontuais em `game/story/joice.rpy`, reduzindo explicações do narrador e falas em tom de orientação. Os pedidos sobre desenhos, prazos, companhia e comemoração continuam no mesmo lugar, com os mesmos menus e estados. Também foi trocado “aquela mensagem do café” por “aquela mensagem que te mostrei”, válido nos dois locais do encontro anterior. A preferência persistente por encontros fora de casa foi preservada.

Verificação após as trocas: `python -B -m unittest tools.test_joice tools.test_universidade tools.test_chat_contextual -v` — **43 testes passaram**. Não houve necessidade de alterar expectativas verbais dos testes. A primeira tentativa usou por engano o nome inexistente `tools.test_chat_context`; a execução acima corrigiu o nome e terminou sem falhas.

Os testes exercitam amizade ao adiar áudio, migração sem inventar encontros, callback condicionado à escolha, presença e convite, compartilhamento explícito de fatos, integração das três rotas e separação entre aula, aplicação e evidência técnica. Não demonstram naturalidade por si só; esta veio da leitura dos diálogos. Não foi executado SDK por este revisor nesta rodada: o coordenador mantém a execução serial.

## Revisão visual das expressões

Fonte: 108 capturas reais do SDK em `X:/dev-tmp/requirements-whisper/continuidade-qa/capturas/continuidade/atuacao_*.png`.

Foram inspecionadas **62 capturas representativas**: para cada uma das 23 identidades, a expressão pensativa em fundo claro e a positiva em fundo escuro; para as oito novas expressões de roupa original, os dois fundos. Também foram comparadas as referências e variações de corpo inteiro, e abertas quatro capturas completas para conferir escala, moldura e gestos largos.

Não foram encontrados defeitos materiais de alpha, halo, recorte de cabeça ou mãos, troca involuntária de roupa, paleta ou identidade. Os rostos e os gestos permanecem acima da caixa de diálogo; a parte inferior do corpo fica atrás da moldura translúcida existente. A expressão original conserva a roupa original, distinta do figurino de retorno. O recorte foi observado em composição renderizada, não apenas no preview transparente do arquivo.

Exemplos completos conferidos: `atuacao_co_dev_retorno_positive_escuro.png`, `atuacao_st_ceo_retorno_positive_claro.png`, `atuacao_developer_management_base_positive_escuro.png` e `atuacao_co_mentora_retorno_thinking_claro.png`.

Limites: as capturas genéricas usam a fala de narrador da fixture de abertura. Demonstram composição, mas não comprovam nome do falante, foco durante diálogo, múltiplos corpos em cada cena nem pertinência emocional de cada fala. O coordenador informou uma suíte separada de cenas reais com 46 casos e 184 asserções; este documento não apresenta essa execução como realizada pelo revisor. Joice e suas referências privadas não fazem parte deste lote. A revisão técnica também não equivale à validação do usuário.

Foram criadas somente montagens de QA em `X:/dev-tmp/requirements-whisper/continuidade-qa/revisao-visual-atuacao/`: seis folhas de capturas e seis folhas de comparação com referências. Nenhuma arte foi editada. Essas montagens são temporárias e seguem a limpeza da pasta de QA pelo coordenador, após preservar as evidências necessárias.

## Leitura editorial dos três arcos

Leitura sem alteração das cenas: café/social, almoço e comemoração de cada rota; retorno para casa da semana 3; e os três encerramentos. As aberturas foram preservadas. A leitura não equivale a percorrer todos os ramos no motor.

A rota Saúde concentra a repetição de conclusões sobre colaboração depois de a própria cena já mostrar a amizade. Cabem trocas curtas por ações observáveis na saída da festa e no quarto. No café, a frase sobre apagar uma base de teste “achando que era produção” inverte o engano que a anedota parece querer contar; foi encaminhada como correção editorial localizada, sem mudar a escolha.

Startup e Corporativo já têm detalhes concretos que sustentam a voz dos personagens: o bolo sem dono, o tênis com guaraná, o comentário antigo no código e a caneca de 2008. A recomendação é conservar esses momentos. Na Startup, duas falas repetem que funcionar no celular mais barato garante funcionar em qualquer um; convém manter a preferência por testar nesse aparelho sem transformar isso em garantia universal. No final, o elogio de amizade “Você sempre trouxe evidência” pode se referir à companhia e ao trabalho conjunto, evitando que amizade alta pareça comprovação técnica. No Corporativo, o gracejo que promete convencer o jogador “até a semana 8” pode dizer “até o fim do estágio”, mais natural entre colegas.

Após aprovação do coordenador, foram aplicadas oito trocas de frases nos seis arquivos: `scene_8_cafe_informal.rpy`, `scene_15_aniversario_surpresa.rpy`, `st_07_social.rpy`, `st_10_almoco.rpy`, `st_18_lancamento.rpy` e `co_07_cafe.rpy`. Menus, condições, estados e recompensas foram preservados. Ao conferir o contexto da comemoração da Saúde, foi omitida da proposta a promessa de voltar à arquitetura “amanhã”: a frase final apenas fecha o notebook, sem inventar expediente no fim de semana nem antecipar a próxima cena.

## Segunda revisão de riscos e chat

Foram suavizados sete retornos de texto em `joice_chat_resposta`, com autorização do coordenador. Foram preservados os testes condicionais de amizade conhecida, posse da caneta, convite, local e fatos explicitamente compartilhados. A resposta sem fatos continua dizendo que o protagonista ainda não contou o ocorrido; a resposta com fatos continua citando somente o tema registrado. Nenhuma frase concede aprovação técnica ou altera disponibilidade.

Foram lidos os caminhos de convite legado, presença e saída dos encontros; as telas da aula, apoio e caderno; a exploração dos interiores; a retomada de notas em conversa; e os custos e recompensas da intermissão. Não foi encontrado bug confirmado de duplicação de recompensa, acesso à casa sem convite/presença ou vazamento de fatos de outra rota. A rotina de aula mantém a primeira ocorrência e registra aplicação somente após a operação permitida; notas de interiores exigem a fonte observada e a resposta só aparece com o interlocutor presente. Os testes de save desta rodada usam cópia do estado em Python; a leitura das telas não substitui save/load no SDK.

Achado confirmado e corrigido após aprovação do coordenador: no ramo do campus da semana 3, a frase “A visita em casa ficou para outra ocasião” também aparecia após `joice_prefere_fora=True`, ou no primeiro encontro tardio sem convite. Isso interpretava recusa como adiamento. Foi retirada somente essa oração, mantendo a pasta e os desenhos no campus.

Também foram relidos os encontros tardios das semanas 6 e 8. O desenho antigo é apresentado ao lado do novo na própria cena; a fala explica a decisão de Joice sem afirmar que o protagonista acompanhou o primeiro desenho. Na comemoração, ela informa o que terminou e mostra quais desenhos quer guardar. Não foi encontrada referência a participação anterior obrigatória nesses dois encontros. O caderno só menciona a observação do ombro/cintura ou a comparação com uma tela quando a escolha correspondente da semana 1 está registrada; o callback de sobrecarga da semana 4 exige ter ouvido a confidência na semana 2.

Verificação após as oito trocas e o chat: `python -B -m unittest tools.test_joice tools.test_universidade tools.test_interiores_exploracao tools.test_agenda_semanal tools.test_world_routine tools.test_chat_contextual -v` — **88 testes passaram**. Nenhuma execução paralela do SDK foi feita.

Após a correção textual da semana 3: `python -B -m unittest tools.test_joice -v` — **10 testes passaram**. `git diff --check` também passou nos arquivos desta rodada.

## Rótulos do mapa

Foram inspecionadas as três capturas reais anteriores ao ajuste, em `X:/dev-tmp/requirements-whisper/continuidade-qa/capturas/ciclo8/`: `mapa_casa_joice_startup.png`, `mapa_casa_joice_saude.png` e `mapa_casa_joice_corporativo.png`. Elas mostram o mapa com foco na casa de Joice, na sexta-feira da semana 3, às 15h. Essas imagens documentam o problema; não são evidência da correção.

O nome completo do prédio da equipe era parcialmente coberto pela arte da Praça, porque cada rótulo era desenhado antes do prédio seguinte. Na Startup, os nomes da Praça e do Bandejão quase se juntavam. O nome da Orla começava em y=949, sob o rodapé que começa em y=940.

Após aprovação, `mapa_cidade.rpy` recebeu os rótulos visuais curtos “Prédio da equipe” e “Bandejão”, com deslocamento do nome da equipe 48 px à esquerda e da Orla 48 px acima em 1920×1080. Os deslocamentos acompanham a escala do mapa. `mapa_screen.rpy` desenha todos os nomes depois dos edifícios. Os nomes completos permanecem nos dados, painel, lista e descrição acessível. Não foram alteradas as âncoras, larguras ou áreas clicáveis dos edifícios, as posições dos NPCs, os balões, a ordem de foco ou as ações de teclado.

Verificação: `python -B -m unittest tools.test_mapa_rotulos tools.test_world_routine -v` — **14 testes passaram**. Os três novos testes verificam geometria dos 12 lugares existentes, nomes completos preservados, ausência de mutação dos dados, fallback do nome e deslocamentos exclusivos dos rótulos. A primeira execução apontou `overlay_screens` ausente no stub do teste; somente a fixture foi completada antes da execução válida. `git diff --check` passou nos arquivos alterados. O coordenador fará as capturas após o patch e a verificação visual no SDK; estes testes Python não comprovam renderização nem navegação no motor.
