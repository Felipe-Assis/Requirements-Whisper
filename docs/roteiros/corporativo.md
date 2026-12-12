# Corporativo — Grupo Vértice / Compasso

O Grupo Vértice mantém o legado SGC enquanto constrói o módulo Compasso. Chamados continuam chegando durante a mudança. Valéria e a equipe precisam ouvir atendimento e solicitantes, preservar histórico e permissões, e implantar sem interromper a rotina. O conflito central é evoluir o sistema sem apagar o conhecimento de quem já trabalha com ele.

**Entrada:** escolha da vaga em `scene_1_quarto`, com `chosen_job="corporativo"`. A abertura comum retorna à cadeia de [game/story/rota_corporativo/rota_corporativo.rpy](../../game/story/rota_corporativo/rota_corporativo.rpy).

## Elenco e relações

Valéria (`co_mentora`), Jorge (`co_legado`), Kauã (`co_dev`) e Ingrid (`co_qualidade`) compõem a equipe. Rosângela (`co_supervisora`) e Edson (`co_solicitante`) são stakeholders.

## Oito semanas, cena a cena

| Semana | Cena / label | Acontecimento |
|---|---|---|
| 1 | [Chegada](#cena-1) · `co_01_chegada` | Chegada ao Grupo Vértice, apresentação da equipe e do sistema SGC. |
| 1 | [Ciclo e legado](#cena-2) · `co_02_ciclo_legado` | Manutenção de legado em serviço: entender antes de substituir e preservar o trabalho de quem já usa. |
| 1 | [Retorno ? casa ? semana 1](#cena-3) · `co_03_casa_sem1` | Primeiros registros em casa e reflexão sobre a chegada. |
| 2 | [Preparação](#cena-4) · `co_04_preparacao` | Preparação de fontes, documentos e perguntas para a elicitação. |
| 2 | [Entrevista](#cena-5) · `co_05_entrevista` | Entrevista com Rosângela e Edson sobre chamados, uso e necessidades em conflito. |
| 2 | [Avaliação de requisitos](#cena-6) · `co_06_avaliacao` | Avaliação de requisitos não funcionais e restrições, com revisão dos distratores. |
| 2 | [Cafe](#cena-7) · `co_07_cafe` | Café e conversas pessoais da equipe. |
| 2 | [Retorno ? casa ? semana 2](#cena-8) · `co_08_casa_sem2` | Retorno ao quarto e consolidação das necessidades vistas. |
| 3 | [Histórias e critérios](#cena-9) · `co_09_historias` | Histórias, critérios e casos de fronteira de resolução e reabertura de chamados. |
| 3 | [Almoço](#cena-10) · `co_10_almoco` | Almoço e escolha de mesa e companhia. |
| 3 | [Inspeção](#cena-11) · `co_11_inspecao` | Inspeção de ausência, ambiguidade e inconsistência; requisito e critério de reabertura escritos pelo jogador. |
| 3 | [Retorno ? casa ? semana 3](#cena-12) · `co_12_casa_sem3` | Continuação da escrita e reflexão em casa. |
| 4 | [Arquitetura](#cena-13) · `co_13_arquitetura` | Evolução gradual do SGC para o Compasso, trilha de auditoria e negociação de integração sem atalhos. |
| 4 | [Comemoração](#cena-14) · `co_14_comemoracao` | Comemoração da equipe e reconhecimento de Jorge; escolhas de contribuição e homenagem. |
| 5 | [Gestão](#cena-15) · `co_15_gestao` | Planejamento, risco, dependências e autorização de mudança (CAB). |
| 6 | [Codificação](#cena-16) · `co_16_codificacao` | Correção e revisão do legado; oficina do Compasso opera sobre chamados de amostra e mantém histórico. |
| 7 | [Testes e segurança](#cena-17) · `co_17_testes_seguranca` | Perfis e permissões, regressão, rotina de 72 horas e reação a exposição de senha. |
| 8 | [Implantação e avaliação](#cena-18) · `co_18_implantacao_avaliacao` | Janela de implantação, demonstração e avaliação da revisão publicada, preservando falhas e pendências. |

## Navegação, rotina e atividades comuns

A campanha alterna trabalho e intermissões. As cadeias de `call` determinam a ordem das cenas; o mapa permite escolher atividades dentro de blocos finitos. Há pontos de parada ao fim das semanas 1–7, agenda de noites de terça/quinta quando declarada e tempo livre dentro de algumas cenas das semanas finais. O jogador não precisa concluir todos os favores para terminar o estágio.

O relógio, energia, horário de sala e presença de pessoas limitam as ações. Viajar é separado de realizar atividade. Noites do campus e bloco principal têm agendas próprias: uma atividade diurna não passa a existir à noite apenas porque o prédio aparece no mapa. Notebook, mochila, contatos e chat consultam e registram o que já ocorreu.

Os encontros opcionais, oficinas e conversas da rota estão listados por semana no apêndice. Aulas, Joice e [favores da cidade](favores/README.md) possuem registros próprios. Amizade apoia a convivência; não substitui resultado de teste na oficina.

## Como o desfecho é formado

A entrega publicada é avaliada por `projeto_avaliar()` sobre a cópia e a revisão efetivamente demonstradas. Quatro resultados são possíveis: **consistente** (todos os casos previstos aprovados), **pendente** (há caso não comprovado, desatualizado ou acordo pendente), **revisão** (falha crítica atual) e **não avaliado** (nenhuma entrega incorporada). Uma declaração no diálogo, um acerto de menu ou um número de amizade não comprovam um caso ainda não ensaiado.

A primeira tentativa pedagógica fica em `aprendizagem`; a revisão orientada não a apaga. Requisito escrito e critério de aceitação têm autoavaliação e memória própria. As conquistas registram acontecimentos específicos. A proximidade da equipe muda despedida e acolhimento, separadamente do resultado técnico. Os nomes antigos de resultado `excelente` / `bom` / `ok` permanecem para compatibilidade e hoje derivam dos estados da entrega.

O [epílogo comum](abertura-e-epilogo.md) mostra painel do projeto, resumo da rota e recordações opcionais dos favores. Replay usa `renpy.full_restart()`; começar outra campanha requer recomeçar o ciclo.

## Leitura dos recursos e das ramificações

O índice abaixo lista cada arquivo de campanha e de intermissão e abre os menus, condições e comandos de recursos. Opções aninhadas conservam o contexto da fonte; efeitos condicionais dentro de uma opção não são simultâneos. Os números de linha ajudam a localizar o trecho, mas não são IDs persistentes de save.

O fundo mostrado pode ser substituído por chegada de prédio, variante de hora ou composição do interior. Os sprites passam pelos figurinos e expressões disponíveis. A direção sonora cruza fundo, rota, label, etapa, momento, atividade e projeção, usando `game/logic/audio_local.rpy` e `game/data/audio_local.json`: a lista de `play music` é a camada literal do roteiro, não a mixagem final completa. As fichas incluem chamadas dinâmicas em vez de inventar um único arquivo para elas.


**Escopo desta entrega:** A oficina demonstra resolução de chamado, RN-07 e três recusas de perfil na amostra do Compasso. Ela verifica os estados e a preservação do histórico, não toda a produção do SGC. Proximidade da equipe exige soma de amizade ≥15; a homenagem a Jorge mantém memória social própria.

## Percurso opcional da rota

As cenas abaixo ficam em `game/story/intermissoes/corporativo/`. Elas podem não ser vistas numa campanha: a escolha de atividade, presença, semana e custo determinam acesso. Os oito arquivos semanais incluem atividades diferentes, não oito eventos obrigatórios. As condições de cada opção estão no apêndice.

| Semana / apoio | Fonte | Labels oferecidos |
|---|---|---|
| mentoria | [game/story/intermissoes/corporativo/mentoria.rpy](../../game/story/intermissoes/corporativo/mentoria.rpy) | `im_corporativo_mentoria_1`, `im_corporativo_mentoria_2`, `im_corporativo_mentoria_3`, `im_corporativo_mentoria_4`, `im_corporativo_mentoria_5` |
| s01 | [game/story/intermissoes/corporativo/s01.rpy](../../game/story/intermissoes/corporativo/s01.rpy) | `im_corporativo_abertura_1`, `im_corporativo_s1_conversar_co_dev`, `im_corporativo_s1_ajudar_co_dev`, `im_corporativo_s1_conversar_co_supervisora`, `im_corporativo_s1_observar_central`, `im_corporativo_s1_conversar_co_mentora`, `im_corporativo_s1_descansar_cafe`, `im_corporativo_s1_descansar_refeitorio`, `im_corporativo_s1_conversar_co_legado`, `im_corporativo_s1_estudar_arquivo` |
| s02 | [game/story/intermissoes/corporativo/s02.rpy](../../game/story/intermissoes/corporativo/s02.rpy) | `im_corporativo_abertura_2`, `im_corporativo_s2_conversar_co_dev`, `im_corporativo_s2_conversar_co_qualidade`, `im_corporativo_s2_conversar_co_supervisora`, `im_corporativo_s2_observar_central`, `im_corporativo_s2_conversar_co_solicitante`, `im_corporativo_s2_descansar_cafe`, `im_corporativo_s2_conversar_co_mentora`, `im_corporativo_s2_descansar_refeitorio`, `im_corporativo_s2_descansar_aterro`, `im_corporativo_s2_conversar_co_legado`, `im_corporativo_s2_estudar_arquivo` |
| s03 | [game/story/intermissoes/corporativo/s03.rpy](../../game/story/intermissoes/corporativo/s03.rpy) | `im_corporativo_abertura_3`, `im_corporativo_s3_conversar_co_mentora`, `im_corporativo_s3_conversar_co_supervisora`, `im_corporativo_s3_conversar_co_solicitante`, `im_corporativo_s3_observar_central`, `im_corporativo_s3_conversar_co_dev`, `im_corporativo_s3_descansar_cafe`, `im_corporativo_s3_conversar_co_qualidade`, `im_corporativo_s3_descansar_refeitorio`, `im_corporativo_s3_descansar_aterro`, `im_corporativo_s3_conversar_co_legado`, `im_corporativo_s3_estudar_arquivo` |
| s04 | [game/story/intermissoes/corporativo/s04.rpy](../../game/story/intermissoes/corporativo/s04.rpy) | `im_corporativo_abertura_4`, `im_corporativo_s4_conversar_co_legado`, `im_corporativo_s4_conversar_co_supervisora`, `im_corporativo_s4_observar_central`, `im_corporativo_s4_conversar_co_mentora`, `im_corporativo_s4_conversar_co_qualidade`, `im_corporativo_s4_conversar_co_dev`, `im_corporativo_s4_estudar_arquivo`, `im_corporativo_s4_descansar_cafe`, `im_corporativo_s4_descansar_refeitorio`, `im_corporativo_s4_descansar_aterro` |
| s05 | [game/story/intermissoes/corporativo/s05.rpy](../../game/story/intermissoes/corporativo/s05.rpy) | `im_corporativo_abertura_5`, `im_corporativo_s5_conversar_co_dev`, `im_corporativo_s5_conversar_co_supervisora`, `im_corporativo_s5_conversar_co_solicitante`, `im_corporativo_s5_observar_central`, `im_corporativo_s5_conversar_co_mentora`, `im_corporativo_s5_conversar_co_legado`, `im_corporativo_s5_estudar_arquivo`, `im_corporativo_s5_conversar_co_qualidade`, `im_corporativo_s5_ajudar_co_qualidade`, `im_corporativo_s5_descansar_cafe`, `im_corporativo_s5_descansar_refeitorio`, `im_corporativo_s5_descansar_aterro` |
| s06 | [game/story/intermissoes/corporativo/s06.rpy](../../game/story/intermissoes/corporativo/s06.rpy) | `im_corporativo_abertura_6`, `im_corporativo_s6_conversar_co_dev`, `im_corporativo_s6_ajudar_co_dev`, `im_corporativo_s6_conversar_co_mentora`, `im_corporativo_s6_conversar_co_supervisora`, `im_corporativo_s6_observar_central`, `im_corporativo_s6_conversar_co_solicitante`, `im_corporativo_s6_conversar_co_legado`, `im_corporativo_s6_estudar_arquivo`, `im_corporativo_s6_conversar_co_qualidade`, `im_corporativo_s6_ajudar_co_qualidade`, `im_corporativo_s6_descansar_cafe`, `im_corporativo_s6_descansar_refeitorio`, `im_corporativo_s6_descansar_aterro` |
| s07 | [game/story/intermissoes/corporativo/s07.rpy](../../game/story/intermissoes/corporativo/s07.rpy) | `im_corporativo_abertura_7`, `im_corporativo_s7_conversar_co_dev`, `im_corporativo_s7_conversar_co_supervisora`, `im_corporativo_s7_observar_central`, `im_corporativo_s7_conversar_co_mentora`, `im_corporativo_s7_descansar_cafe`, `im_corporativo_s7_conversar_co_solicitante`, `im_corporativo_s7_descansar_refeitorio`, `im_corporativo_s7_conversar_co_legado`, `im_corporativo_s7_estudar_arquivo`, `im_corporativo_s7_conversar_co_qualidade`, `im_corporativo_s7_ajudar_co_qualidade`, `im_corporativo_s7_descansar_aterro` |
| s08 | [game/story/intermissoes/corporativo/s08.rpy](../../game/story/intermissoes/corporativo/s08.rpy) | `im_corporativo_abertura_8`, `im_corporativo_s8_conversar_co_dev`, `im_corporativo_s8_conversar_co_qualidade`, `im_corporativo_s8_observar_central`, `im_corporativo_s8_conversar_co_mentora`, `im_corporativo_s8_descansar_cafe`, `im_corporativo_s8_conversar_co_legado`, `im_corporativo_s8_descansar_aterro` |

## Índice de escolhas e recursos por cena

<a id="cena-1"></a>

### Semana 1 · Chegada

Chegada ao Grupo Vértice, apresentação da equipe e do sistema SGC.

Fonte: [game/story/rota_corporativo/co_01_chegada.rpy](../../game/story/rota_corporativo/co_01_chegada.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_01_chegada.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_01_chegada` · linha 131 | "[NOME_CO_LEGADO], como era o SGC quando nasceu?" | `add_friendship_point("co_legado", 1)` |
| `co_01_chegada` · linha 141 | "[NOME_CO_DEV], o que já existe do Compasso?" | `add_friendship_point("co_dev", 1)` |
| `co_01_chegada` · linha 151 | "[NOME_CO_QUALIDADE], o que é esse calendário na parede?" | `add_friendship_point("co_qualidade", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 68 | `co_01_chegada` | `if not cg_mostrar("c1")` |
| 111 | `co_01_chegada` | `if cena_olhar_feito("corporativo_andar", "endireitar")` |
| 117 | `co_01_chegada` | `if cena_olhar_visto("corporativo_andar", "manual")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `play music music_office_motivated fadein 1.5` |
| 10 | `call cenario_chegada("torre_vertice", forcar=True) from _cn_co_chegada` |
| 16 | `scene expression cenario_cobrir(cenario_transicao("elevador", 530, 540))` |
| 21 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 32 | `scene bg compasso_escritorio_manha_ocupado` |
| 38 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 39 | `show co_legado neutral at compasso_posicao(right_zoom)` |
| 47 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 54 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 69 | `show expression "images/artifacts/co_sgc_legado.png" as tela_sgc at artefato_tela` |
| 82 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 88 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 92 | `show co_dev serious at compasso_posicao(right_zoom)` |
| 98 | `show co_qualidade thinking at compasso_posicao(right_zoom)` |
| 112 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 118 | `show co_legado thinking at compasso_posicao(right_zoom)` |
| 133 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 143 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 153 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 7 | `co_01_chegada` | `call im_viagem_inicial("torre_vertice", 8, 50) from _im_viagem_inicial_corporativo` |
| 10 | `co_01_chegada` | `call cenario_chegada("torre_vertice", forcar=True) from _cn_co_chegada` |
| 110 | `co_01_chegada` | `call cena_olhar("corporativo_andar") from _cena_olhar_corporativo_andar` |

</details>

<!-- story-docs:end -->
<a id="cena-2"></a>

### Semana 1 · Ciclo e legado

Manutenção de legado em serviço: entender antes de substituir e preservar o trabalho de quem já usa.

Fonte: [game/story/rota_corporativo/co_02_ciclo_legado.rpy](../../game/story/rota_corporativo/co_02_ciclo_legado.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_02_ciclo_legado.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_02_ciclo_legado` · linha 67 | Reescrever o SGC do zero numa tecnologia nova, para não herdar problemas. | `co_erro("co_ok_manutencao")` |
| `co_02_ciclo_legado` · linha 72 | Entender o que o sistema faz hoje e combinar testes de regressão para o que o Compasso vai tocar. | `co_acerto("co_ok_manutencao")` |
| `co_02_ciclo_legado` · linha 77 | Alterar direto a tela de fechamento; é uma mudança pequena. | `co_erro("co_ok_manutencao")` |
| `co_02_ciclo_legado` · `if not co_ok_manutencao` · linha 87 | Primeiro descobrir o que o sistema faz hoje e como vamos perceber se algo parar de funcionar. | Resposta: co_mentora "Isso. Conhecer o comportamento atual e ter testes que avisam se ele quebrar. Aí a mudança deixa de ser aposta." |
| `co_02_ciclo_legado` · linha 99 | Ao [NOME_CO_LEGADO]: "Como vocês descobrem o que o SGC faz sem documentação?" | `add_friendship_point("co_legado", 1)` |
| `co_02_ciclo_legado` · linha 105 | À [NOME_CO_QUALIDADE]: "Qual mudança já deu mais errado aqui?" | `add_friendship_point("co_qualidade", 1)` |
| `co_02_ciclo_legado` · linha 112 | À [NOME_CO_MENTORA]: "Posso acompanhar você nas conversas com a central?" | `add_friendship_point("co_mentora", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 82 | `co_02_ciclo_legado` | `if not co_ok_manutencao` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_1 fadein 1.5` |
| 11 | `scene bg torre_reuniao_dia` |
| 16 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 36 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 46 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 51 | `show co_legado serious at compasso_posicao(right_zoom)` |
| 59 | `show co_qualidade thinking at compasso_posicao(center_zoom)` |
| 101 | `show co_legado thinking at compasso_posicao(right_zoom)` |
| 107 | `show co_qualidade serious at compasso_posicao(center_zoom)` |
| 118 | `show co_legado neutral at compasso_posicao(right_zoom)` |
| 126 | `scene bg sala_servidores` |
| 133 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 138 | `show co_dev serious at compasso_posicao(right_zoom)` |
| 142 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 149 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 23 | `co_02_ciclo_legado` | `call screen av_documento_tela(anotacoes_documento("co_doc_ciclo_legado"))` |

</details>

<!-- story-docs:end -->
<a id="cena-3"></a>

### Semana 1 · Retorno ? casa ? semana 1

Primeiros registros em casa e reflexão sobre a chegada.

Fonte: [game/story/rota_corporativo/co_03_casa_sem1.rpy](../../game/story/rota_corporativo/co_03_casa_sem1.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_03_casa_sem1.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_03_casa_sem1` · linha 71 | "Valeu! Vou dar uma olhada e anotar as dúvidas." | `add_friendship_point("co_mentora", 1)` |
| `co_03_casa_sem1` · linha 75 | "Preciso ler tudo no fim de semana?" | Resposta: co_mentora "(mensagem) Não. Segunda a gente lê junto. Fim de semana é descanso." |
| `co_03_casa_sem1` · linha 78 | Só curtir a mensagem. | Resposta: "{i}Você curte a mensagem e deixa o celular de lado por um instante.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 7 | `co_03_casa_sem1` | `if im_retorno_apresentado(1)` |
| 9 | `co_03_casa_sem1` | `else` |
| 21 | `co_03_casa_sem1` | `if not im_retorno_apresentado(1)` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 12 | `play music music_streets_focused fadein 1.5` |
| 13 | `scene bg transito_noite` |
| 16 | `play sound "audio/effects/bus.ogg"` |
| 23 | `call cenario_chegada("republica", forcar=True) from _co_s1_casa_legada` |
| 26 | `play music music_home_reflecting fadein 2.0` |
| 27 | `scene bg cozinha_noite` |
| 30 | `show npc_roommate neutral at compasso_posicao(right_zoom)` |
| 35 | `show npc_roommate base_thinking` |
| 38 | `show npc_roommate base_positive` |
| 44 | `scene bg quarto_noite` |
| 48 | `show item notebook_aberto as notebook at notebook_na_mesa` |
| 62 | `show co_mentora portrait at retrato_remoto` |
| 90 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 23 | `co_03_casa_sem1` | `call cenario_chegada("republica", forcar=True) from _co_s1_casa_legada` |
| 33 | `co_03_casa_sem1` | `call convivencia_trocar_contato("npc_roommate")` |
| 53 | `co_03_casa_sem1` | `call screen av_documento_tela(anotacoes_documento("co_doc_anotacoes_sem1"))` |
| 61 | `co_03_casa_sem1` | `call mensagem_recebida_entrada("co_mentora") from _feedback_co_03_casa_sem1_62` |
| 84 | `co_03_casa_sem1` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-4"></a>

### Semana 2 · Preparação

Preparação de fontes, documentos e perguntas para a elicitação.

Fonte: [game/story/rota_corporativo/co_04_preparacao.rpy](../../game/story/rota_corporativo/co_04_preparacao.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_04_preparacao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_04_preparacao` · linha 46 | No manual de 2011; é a documentação oficial. | `co_erro("co_ok_fontes")` |
| `co_04_preparacao` · linha 52 | Cruzar fontes: chamados reais, o código e as rotinas do banco, e quem usa no dia a dia. | `co_acerto("co_ok_fontes")` |
| `co_04_preparacao` · linha 59 | Perguntar só ao [NOME_CO_LEGADO]; ele fez o sistema. | `co_erro("co_ok_fontes")` |
| `co_04_preparacao` · `if not co_ok_fontes` · linha 70 | Comparar o que os dados mostram com o código e com o relato de quem usa. | Resposta: co_mentora "Agora sim. Dados, código e pessoas. Se uma das três discordar, a gente anota a dúvida." |
| `co_04_preparacao` · linha 127 | Me conta como essa regra das 72 h nasceu. | `add_friendship_point("co_legado", 1)` |
| `co_04_preparacao` · linha 134 | Vamos registrar isso no wiki agora, com a data e o motivo. | `add_friendship_point("co_mentora", 1)` |
| `co_04_preparacao` · linha 140 | Anoto e sigo. | Resposta: "{i}Você anota a rotina, o ano e o motivo no notebook e volta para os chamados.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 65 | `co_04_preparacao` | `if not co_ok_fontes` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_2 fadein 1.0` |
| 11 | `scene bg compasso_escritorio_manha_ocupado` |
| 16 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 23 | `show expression "images/artifacts/co_sgc_legado.png" as tela_sgc at artefato_tela` |
| 30 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 35 | `show co_legado neutral at compasso_posicao(right_zoom)` |
| 40 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 48 | `show co_legado serious at compasso_posicao(right_zoom)` |
| 54 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 56 | `show co_legado neutral at compasso_posicao(right_zoom)` |
| 61 | `show co_legado thinking at compasso_posicao(right_zoom)` |
| 66 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 71 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 80 | `scene bg central_atendimento_manha` |
| 90 | `show co_mentora serious at compasso_posicao(left_zoom)` |
| 97 | `scene bg sala_arquivo_tarde` |
| 102 | `show co_legado thinking at compasso_posicao(right_zoom)` |
| 103 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 114 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 117 | `show co_legado serious at compasso_posicao(right_zoom)` |
| 129 | `show co_legado thinking at compasso_posicao(right_zoom)` |
| 136 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 146 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 148 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 150 | `show co_legado neutral at compasso_posicao(right_zoom)` |

</details>

<!-- story-docs:end -->
<a id="cena-5"></a>

### Semana 2 · Entrevista

Entrevista com Rosângela e Edson sobre chamados, uso e necessidades em conflito.

Fonte: [game/story/rota_corporativo/co_05_entrevista.rpy](../../game/story/rota_corporativo/co_05_entrevista.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_05_entrevista.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_05_entrevista` · linha 37 | Pergunto se preferem um aplicativo ou uma página web. | `co_erro("co_ok_episodio")` |
| `co_05_entrevista` · linha 43 | Peço que contem a última vez em que acompanhar um chamado deu errado. | `co_acerto("co_ok_episodio")` |
| `co_05_entrevista` · linha 49 | Pergunto se um aviso automático de chamado resolvido já ajudaria. | `co_erro("co_ok_episodio")` |
| `co_05_entrevista` · `if not co_ok_episodio` · linha 59 | [NOME_CO_SOLICITANTE], quando foi a última vez que você precisou saber de um chamado e não conseguiu? | Resposta: co_mentora "Isso. Agora é ele quem fala." |
| `co_05_entrevista` · linha 78 | Registro "o acompanhamento deve ser fácil". | `co_erro("co_ok_ambiguidade")` |
| `co_05_entrevista` · linha 83 | Troco por "intuitivo e moderno". | `co_erro("co_ok_ambiguidade")` |
| `co_05_entrevista` · linha 88 | Pergunto o que ele precisa conseguir fazer nessa situação. | `co_acerto("co_ok_ambiguidade")` |
| `co_05_entrevista` · `if not co_ok_ambiguidade` · linha 98 | O que precisava acontecer para você não ter ligado três vezes? | Resposta: co_solicitante "Eu abrir o chamado pelo número e ver o estado, quem pegou e o que foi feito. Só isso." |
| `co_05_entrevista` · linha 122 | Pergunto o que cada um quer evitar e busco um dado que os dois aceitem. | `co_acerto("co_ok_conflito")` |
| `co_05_entrevista` · linha 127 | A [NOME_CO_SUPERVISORA] é a gestora do processo; ela decide. | `co_erro("co_ok_conflito")` |
| `co_05_entrevista` · linha 134 | Anoto os dois pedidos como estão e deixo a equipe decidir depois. | `co_erro("co_ok_conflito")` |
| `co_05_entrevista` · `if not co_ok_conflito` · linha 144 | O que cada um de vocês quer evitar? | Resposta: co_supervisora "Fila. E retrabalho, atendente respondendo a mesma coisa três vezes." |
| `co_05_entrevista` · linha 181 | Agradeço à [NOME_CO_SUPERVISORA] pelo dado e peço para observar a central de novo. | `add_friendship_point("co_supervisora", 1)` |
| `co_05_entrevista` · linha 186 | Peço ao [NOME_CO_SOLICITANTE] que teste o protótipo com a equipe de campo. | `add_friendship_point("co_solicitante", 1)` |
| `co_05_entrevista` · linha 191 | Agradeço aos dois juntos e encerro. | Resposta: co_supervisora "Obrigada pelo tempo." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 55 | `co_05_entrevista` | `if not co_ok_episodio` |
| 94 | `co_05_entrevista` | `if not co_ok_ambiguidade` |
| 139 | `co_05_entrevista` | `if not co_ok_conflito` |
| 152 | `co_05_entrevista` | `if "co_p_ligacoes" in pistas_usadas` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_relaxed fadein 1.0` |
| 11 | `scene bg torre_reuniao_dia` |
| 16 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 20 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 26 | `show co_solicitante neutral at compasso_posicao(right_zoom)` |
| 39 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 45 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 51 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 60 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 63 | `show co_solicitante thinking at compasso_posicao(right_zoom)` |
| 68 | `show co_supervisora thinking at compasso_posicao(center_zoom)` |
| 72 | `show co_solicitante neutral at compasso_posicao(right_zoom)` |
| 80 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 85 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 90 | `show co_solicitante thinking at compasso_posicao(right_zoom)` |
| 99 | `show co_solicitante thinking at compasso_posicao(right_zoom)` |
| 102 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 106 | `show co_supervisora thinking at compasso_posicao(center_zoom)` |
| 111 | `show co_solicitante neutral at compasso_posicao(right_zoom)` |
| 129 | `show co_solicitante thinking at compasso_posicao(right_zoom)` |
| 131 | `show co_mentora serious at compasso_posicao(left_zoom)` |
| 136 | `show co_mentora serious at compasso_posicao(left_zoom)` |
| 140 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 145 | `show co_solicitante neutral at compasso_posicao(right_zoom)` |
| 149 | `show co_supervisora thinking at compasso_posicao(center_zoom)` |
| 155 | `show co_solicitante neutral at compasso_posicao(right_zoom)` |
| 157 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 160 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 169 | `show co_solicitante thinking at compasso_posicao(right_zoom)` |
| 175 | `show co_solicitante neutral at compasso_posicao(right_zoom)` |
| 183 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 188 | `show co_solicitante neutral at compasso_posicao(right_zoom)` |
| 203 | `show co_mentora neutral at compasso_posicao(left_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 117 | `co_05_entrevista` | `call pista_lembrar("co_p_ligacoes") from _pl_co05_conflito` |

</details>

<!-- story-docs:end -->
<a id="cena-6"></a>

### Semana 2 · Avaliação de requisitos

Avaliação de requisitos não funcionais e restrições, com revisão dos distratores.

Fonte: [game/story/rota_corporativo/co_06_avaliacao.rpy](../../game/story/rota_corporativo/co_06_avaliacao.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_06_avaliacao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_06_avaliacao` · linha 52 | Funcional: fala da consulta do chamado. | `co_erro("co_ok_class_nf")` |
| `co_06_avaliacao` · linha 58 | Desejo: seria bom, mas não é necessário. | `co_erro("co_ok_class_nf")` |
| `co_06_avaliacao` · linha 63 | Não funcional: define desempenho, com número, carga e momento. | `co_acerto("co_ok_class_nf")` |
| `co_06_avaliacao` · `if not co_ok_class_nf` · linha 72 | Como ele deve se comportar: é não funcional. | Resposta: co_qualidade "Pronto. Vai para a coluna dois, com teste de carga marcado." |
| `co_06_avaliacao` · linha 84 | Restrição: limita a solução e vem do ambiente e da gestão de mudanças. | `co_acerto("co_ok_class_restricao")` |
| `co_06_avaliacao` · linha 89 | Requisito funcional do Compasso. | `co_erro("co_ok_class_restricao")` |
| `co_06_avaliacao` · linha 94 | Desejo da equipe de qualidade. | `co_erro("co_ok_class_restricao")` |
| `co_06_avaliacao` · `if not co_ok_class_restricao` · linha 103 | O ambiente e o CAB; limita a solução, então é restrição. | Resposta: co_qualidade "Isso. Coluna três." |
| `co_06_avaliacao` · linha 123 | Quero entender onde acertei e onde errei. | `add_friendship_point("co_qualidade", 1)` |
| `co_06_avaliacao` · linha 128 | [NOME_CO_MENTORA], você lembra do seu primeiro requisito ruim? | `add_friendship_point("co_mentora", 1)` |
| `co_06_avaliacao` · linha 134 | Classificação parece burocracia. | Resposta: co_qualidade "Parece. Mas lembra do 3 s no pico? Na coluna errada, ninguém marca teste de carga. Cada coluna vira um tipo de teste." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 21 | `co_06_avaliacao` | `if co_ok_episodio` |
| 23 | `co_06_avaliacao` | `else` |
| 26 | `co_06_avaliacao` | `if co_ok_ambiguidade` |
| 28 | `co_06_avaliacao` | `else` |
| 31 | `co_06_avaliacao` | `if co_ok_conflito` |
| 33 | `co_06_avaliacao` | `else` |
| 68 | `co_06_avaliacao` | `if not co_ok_class_nf` |
| 99 | `co_06_avaliacao` | `if not co_ok_class_restricao` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 7 | `$ rw_audio_direct("social")` |
| 11 | `play music music_office_focused fadein 1.0` |
| 12 | `scene bg compasso_escritorio_tarde_ocupado` |
| 17 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 36 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 44 | `show co_qualidade thinking at compasso_posicao(right_zoom)` |
| 45 | `$ rw_audio_direct("foco")` |
| 54 | `show co_qualidade serious at compasso_posicao(right_zoom)` |
| 60 | `show co_qualidade serious at compasso_posicao(right_zoom)` |
| 65 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 73 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 77 | `show co_qualidade thinking at compasso_posicao(right_zoom)` |
| 86 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 91 | `show co_qualidade serious at compasso_posicao(right_zoom)` |
| 96 | `show co_qualidade serious at compasso_posicao(right_zoom)` |
| 104 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 108 | `show co_qualidade thinking at compasso_posicao(right_zoom)` |
| 111 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 117 | `$ rw_audio_direct("social")` |
| 125 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 130 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 135 | `show co_qualidade thinking at compasso_posicao(right_zoom)` |
| 141 | `scene bg compasso_escritorio_noite` |

</details>

<!-- story-docs:end -->
<a id="cena-7"></a>

### Semana 2 · Cafe

Café e conversas pessoais da equipe.

Fonte: [game/story/rota_corporativo/co_07_cafe.rpy](../../game/story/rota_corporativo/co_07_cafe.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_07_cafe.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_07_cafe` · linha 31 | [NOME_CO_LEGADO], como era programar em 2008? | `add_friendship_point("co_legado", 1)` |
| `co_07_cafe` · linha 37 | [NOME_CO_DEV], por que você escolheu trabalhar com legado? | `add_friendship_point("co_dev", 1)` |
| `co_07_cafe` · linha 44 | Qual o código mais estranho que vocês já viram aqui? | `add_friendship_point("co_legado", 1)` |
| `co_07_cafe` · linha 68 | [NOME_CO_DEV], o que você trocaria primeiro, se pudesse? | `add_friendship_point("co_dev", 1)` |
| `co_07_cafe` · linha 74 | [NOME_CO_LEGADO], o que você nunca deixaria mudar sem teste? | `add_friendship_point("co_legado", 1)` |
| `co_07_cafe` · linha 80 | Prefiro ouvir mais antes de opinar. | Resposta: co_legado "Prudente." |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_coffee_break_energized fadein 1.0` |
| 11 | `scene bg copa_torre_tarde` |
| 16 | `show co_dev neutral at compasso_posicao(left_zoom)` |
| 17 | `show co_legado neutral at compasso_posicao(right_zoom)` |
| 23 | `show co_legado thinking at compasso_posicao(right_zoom)` |
| 33 | `show co_legado neutral at compasso_posicao(right_zoom)` |
| 39 | `show co_dev thinking at compasso_posicao(left_zoom)` |
| 41 | `show co_dev neutral at compasso_posicao(left_zoom)` |
| 46 | `show co_legado thinking at compasso_posicao(right_zoom)` |
| 55 | `show co_dev neutral at compasso_posicao(left_zoom)` |
| 57 | `show co_legado neutral at compasso_posicao(right_zoom)` |
| 61 | `show co_dev thinking at compasso_posicao(left_zoom)` |
| 70 | `show co_dev neutral at compasso_posicao(left_zoom)` |
| 76 | `show co_legado serious at compasso_posicao(right_zoom)` |
| 81 | `show co_legado neutral at compasso_posicao(right_zoom)` |

</details>

<!-- story-docs:end -->
<a id="cena-8"></a>

### Semana 2 · Retorno ? casa ? semana 2

Retorno ao quarto e consolidação das necessidades vistas.

Fonte: [game/story/rota_corporativo/co_08_casa_sem2.rpy](../../game/story/rota_corporativo/co_08_casa_sem2.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_08_casa_sem2.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_08_casa_sem2` · linha 53 | Tombado pelo patrimônio. Ninguém mexe. | `add_friendship_point("co_dev", 1)` |
| `co_08_casa_sem2` · linha 57 | Encaminho ao [NOME_CO_LEGADO] pedindo a história completa. | `add_friendship_point("co_legado", 1)`; `call mensagem_recebida_entrada("co_legado") from _feedback_co_08_casa_sem2_60` |
| `co_08_casa_sem2` · linha 69 | Não respondo hoje. | Resposta: "{i}A foto arranca uma risada. Você deixa o celular na mesa e decide responder na segunda.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 8 | `co_08_casa_sem2` | `if im_retorno_apresentado(2)` |
| 10 | `co_08_casa_sem2` | `else` |
| 21 | `co_08_casa_sem2` | `if not im_retorno_apresentado(2)` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 13 | `play music music_streets_focused fadein 1.0` |
| 14 | `scene bg transito_noite` |
| 17 | `play sound "audio/effects/bus.ogg"` |
| 23 | `call cenario_chegada("republica", forcar=True) from _co_s2_casa_legada` |
| 26 | `play music music_home_dreamy fadein 1.5` |
| 27 | `scene bg quarto_noite` |
| 31 | `show item notebook_aberto as notebook at notebook_na_mesa` |
| 44 | `show co_dev portrait at retrato_remoto` |
| 61 | `show co_legado portrait at retrato_remoto` |
| 89 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 23 | `co_08_casa_sem2` | `call cenario_chegada("republica", forcar=True) from _co_s2_casa_legada` |
| 37 | `co_08_casa_sem2` | `call screen av_documento_tela(anotacoes_documento("co_doc_anotacoes_sem2"))` |
| 43 | `co_08_casa_sem2` | `call mensagem_recebida_entrada("co_dev") from _feedback_co_08_casa_sem2_44` |
| 60 | `co_08_casa_sem2` | `call mensagem_recebida_entrada("co_legado") from _feedback_co_08_casa_sem2_60` |
| 79 | `co_08_casa_sem2` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-9"></a>

### Semana 3 · Histórias e critérios

Histórias, critérios e casos de fronteira de resolução e reabertura de chamados.

Fonte: [game/story/rota_corporativo/co_09_historias.rpy](../../game/story/rota_corporativo/co_09_historias.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_09_historias.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_09_historias` · linha 71 | A pessoa solicitante deve receber atendimento de qualidade. | `co_erro("co_ok_criterio")` |
| `co_09_historias` · linha 74 | O atendente deve conseguir clicar no botão Resolver. | `co_erro("co_ok_criterio")` |
| `co_09_historias` · linha 77 | Dado um chamado Em atendimento, quando o suporte registra a solução e muda para Resolvido, a consulta do solicitante mostra Resolvido e o texto registrado. | `co_acerto("co_ok_criterio")` |
| `co_09_historias` · `if not co_ok_criterio` · linha 86 | Registrar a situação inicial, a ação e o resultado que o solicitante confere. | Resposta: co_mentora "Isso. Dado um chamado Em atendimento, quando o suporte registra a solução e muda para Resolvido, a consulta mostra Resolvido e o texto registrado." |
| `co_09_historias` · linha 100 | Preencho automaticamente com 'Resolvido', para não atrasar o atendimento. | `co_erro("co_ok_caso_limite")` |
| `co_09_historias` · linha 103 | Proponho manter Em atendimento e orientar o preenchimento, e confirmo com a [NOME_CO_SUPERVISORA]. | `co_acerto("co_ok_caso_limite")` |
| `co_09_historias` · linha 107 | Mudo o estado e o atendente explica depois por telefone. | `co_erro("co_ok_caso_limite")` |
| `co_09_historias` · `if not co_ok_caso_limite` · linha 115 | Descrição vazia mantém Em atendimento e mostra uma orientação; confirmar com a dona da regra. | Resposta: co_mentora "Isso. O caso fica escrito, o comportamento fica claro, e a [NOME_CO_SUPERVISORA] confirma porque é a equipe dela que vai preencher." |
| `co_09_historias` · linha 157 | Ainda não. Me ajuda a revisar os critérios? Assim você coda uma vez só. | `add_friendship_point("co_dev", 1)` |
| `co_09_historias` · linha 162 | Vamos perguntar à [NOME_CO_MENTORA] o que falta. | `add_friendship_point("co_mentora", 1)` |
| `co_09_historias` · linha 167 | Manda ver. | Resposta: co_dev "Bora!" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 82 | `co_09_historias` | `if not co_ok_criterio` |
| 111 | `co_09_historias` | `if not co_ok_caso_limite` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_1 fadein 1.0` |
| 11 | `scene bg compasso_escritorio_manha_ocupado` |
| 17 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 22 | `show expression "images/artifacts/co_sgc_legado.png" as tela_sgc at artefato_tela` |
| 34 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 45 | `show co_dev thinking at compasso_posicao(right_zoom)` |
| 54 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 56 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 60 | `show co_dev thinking at compasso_posicao(right_zoom)` |
| 62 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 66 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 79 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 87 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 91 | `show co_dev thinking at compasso_posicao(right_zoom)` |
| 105 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 116 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 119 | `show co_mentora serious at compasso_posicao(left_zoom)` |
| 122 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 130 | `scene bg compasso_escritorio_tarde_ocupado` |
| 135 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 145 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 152 | `show co_dev thinking at compasso_posicao(right_zoom)` |
| 159 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 168 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 170 | `show co_mentora serious at compasso_posicao(left_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 42 | `co_09_historias` | `call screen av_documento_tela(anotacoes_documento("co_doc_casos_uso"))` |
| 59 | `co_09_historias` | `call amb_atividade("co_amb_termo") from _amb_co09` |
| 96 | `co_09_historias` | `call pista_lembrar("co_p_vazio") from _pl_co09_caso_limite` |

</details>

<!-- story-docs:end -->
<a id="cena-10"></a>

### Semana 3 · Almoço

Almoço e escolha de mesa e companhia.

Fonte: [game/story/rota_corporativo/co_10_almoco.rpy](../../game/story/rota_corporativo/co_10_almoco.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_10_almoco.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_10_almoco` · linha 21 | Com [NOME_CO_LEGADO] e [NOME_CO_QUALIDADE], perto da janela. | `add_friendship_point("co_legado", 1)`; `add_friendship_point("co_qualidade", 1)`; `co_almoco_mesa = "jorge_ingrid"` |
| `co_10_almoco` · linha 25 | Com [NOME_CO_MENTORA] e [NOME_CO_DEV], na mesa do meio. | `add_friendship_point("co_mentora", 1)`; `add_friendship_point("co_dev", 1)`; `co_almoco_mesa = "valeria_kaua"` |
| `co_10_almoco` · `if co_almoco_mesa == "jorge_ingrid"` · linha 41 | [NOME_CO_QUALIDADE], qual foi o pior incidente que você já viu? | `add_friendship_point("co_qualidade", 1)` |
| `co_10_almoco` · `if co_almoco_mesa == "jorge_ingrid"` · linha 47 | [NOME_CO_LEGADO], você vai sentir falta daqui? | `add_friendship_point("co_legado", 1)` |
| `co_10_almoco` · `if co_almoco_mesa == "jorge_ingrid"` · linha 53 | O que é um post-mortem sem culpados? | Resposta: co_qualidade "É a reunião depois de um incidente. Conta o que aconteceu, hora a hora, e procura o que falhou no processo, não em quem." |
| `co_10_almoco` · `else` · linha 66 | [NOME_CO_MENTORA], como você saiu da central para a TI? | `add_friendship_point("co_mentora", 1)` |
| `co_10_almoco` · `else` · linha 71 | [NOME_CO_DEV], o que você estuda fora do trabalho? | `add_friendship_point("co_dev", 1)` |
| `co_10_almoco` · `else` · linha 77 | Como vocês decidem o que entra numa versão? | Resposta: co_mentora "Primeiro, o que resolve o problema de quem sofre com ele. Depois, o que cabe no tempo que a equipe tem de verdade." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 30 | `co_10_almoco` | `if co_almoco_mesa == "jorge_ingrid"` |
| 57 | `co_10_almoco` | `else` |
| 94 | `co_10_almoco` | `if get_friendship_point("co_legado") >= 4` |
| 97 | `co_10_almoco` | `else` |
| 102 | `co_10_almoco` | `if get_friendship_point("co_qualidade") >= 4` |
| 104 | `co_10_almoco` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_coffee_break_friendly fadein 1.0` |
| 11 | `scene bg refeitorio_torre_tarde_ocupado` |
| 31 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 32 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 43 | `show co_qualidade serious at compasso_posicao(right_zoom)` |
| 49 | `show co_legado thinking at compasso_posicao(left_zoom)` |
| 58 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 59 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 73 | `show co_dev thinking at compasso_posicao(right_zoom)` |
| 88 | `scene bg compasso_escritorio_tarde_ocupado` |
| 92 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 100 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |

</details>

<!-- story-docs:end -->
<a id="cena-11"></a>

### Semana 3 · Inspeção

Inspeção de ausência, ambiguidade e inconsistência; requisito e critério de reabertura escritos pelo jogador.

Fonte: [game/story/rota_corporativo/co_11_inspecao.rpy](../../game/story/rota_corporativo/co_11_inspecao.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_11_inspecao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_11_inspecao` · linha 37 | Faltam as condições: quem pode reabrir, até quando, se o motivo é obrigatório e o que acontece com a solução anterior. | `co_acerto("co_ok_insp_ausente")` |
| `co_11_inspecao` · linha 41 | Está completo; o desenvolvedor decide os detalhes. | `co_erro("co_ok_insp_ausente")` |
| `co_11_inspecao` · linha 44 | O problema é o verbo: troque 'pode' por 'deve'. | `co_erro("co_ok_insp_ausente")` |
| `co_11_inspecao` · `if not co_ok_insp_ausente` · linha 52 | Quem, até quando, com qual motivo e o que acontece com a solução anterior. | Resposta: co_qualidade "Isso. Cada pergunta sem resposta vira uma decisão tomada às pressas por quem está codando. Agora fica anotada." |
| `co_11_inspecao` · linha 62 | Trocar por 'deve ser muito rápida e eficiente'. | `co_erro("co_ok_insp_ambiguo")` |
| `co_11_inspecao` · linha 65 | Tirar o requisito; desempenho é problema da infraestrutura. | `co_erro("co_ok_insp_ambiguo")` |
| `co_11_inspecao` · linha 68 | Definir tempo, percentual, carga e onde medir, como fizemos na classificação. | `co_acerto("co_ok_insp_ambiguo")` |
| `co_11_inspecao` · `if not co_ok_insp_ambiguo` · linha 77 | 'Rápida' e 'pico': substituir por 3 s, 95%, 1.500 usuários, 9h. | Resposta: co_qualidade "Isso. Ambiguidade se resolve com número que a [NOME_CO_SUPERVISORA] e o [NOME_CO_DEV] leem igual." |
| `co_11_inspecao` · linha 93 | Apagar a RN-07; é regra velha do legado. | `co_erro("co_ok_insp_inconsistente")` |
| `co_11_inspecao` · linha 96 | Apontar o conflito e levar a decisão à [NOME_CO_SUPERVISORA], dona da regra, com uma proposta. | `co_acerto("co_ok_insp_inconsistente")` |
| `co_11_inspecao` · linha 100 | Manter as duas; o código decide qual roda primeiro. | `co_erro("co_ok_insp_inconsistente")` |
| `co_11_inspecao` · `if not co_ok_insp_inconsistente` · linha 108 | Quem é dona do processo: a [NOME_CO_SUPERVISORA]. | Resposta: co_qualidade "Isso. A gente mostra o conflito e uma proposta. Quem decide é quem responde pela central." |
| `co_11_inspecao` · linha 174 | Agradeço o olhar crítico. Achei coisa que eu não veria por conta própria. | `add_friendship_point("co_qualidade", 1)` |
| `co_11_inspecao` · linha 177 | Sinto insegurança com tanto detalhe. Será que um dia acerto tudo? | `add_friendship_point("co_mentora", 1)` |
| `co_11_inspecao` · linha 181 | Acho cansativo, mas entendo o motivo. | Resposta: co_qualidade "Chato hoje, barato amanhã. Defeito achado no papel custa uma conversa. No código, custa uma RFC." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 48 | `co_11_inspecao` | `if not co_ok_insp_ausente` |
| 73 | `co_11_inspecao` | `if not co_ok_insp_ambiguo` |
| 82 | `co_11_inspecao` | `if amb_resultados.get("co_amb_termo", {}).get("concluido")` |
| 104 | `co_11_inspecao` | `if not co_ok_insp_inconsistente` |
| 156 | `co_11_inspecao` | `if co_escrita_status == "rascunho"` |
| 158 | `co_11_inspecao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 7 | `$ rw_audio_direct("social")` |
| 11 | `play music music_office_focused_2 fadein 1.0` |
| 12 | `scene bg compasso_escritorio_tarde_ocupado` |
| 17 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 20 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 24 | `show co_qualidade thinking at compasso_posicao(right_zoom)` |
| 25 | `$ rw_audio_direct("foco")` |
| 39 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 53 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 70 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 78 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 86 | `show co_qualidade serious at compasso_posicao(right_zoom)` |
| 98 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 109 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 118 | `show co_supervisora portrait at retrato_remoto` |
| 125 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 126 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 132 | `show co_qualidade thinking at compasso_posicao(right_zoom)` |
| 133 | `$ rw_audio_direct("social")` |
| 141 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 153 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 154 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 163 | `scene bg compasso_escritorio_noite` |
| 166 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 167 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 179 | `show co_mentora serious at compasso_posicao(left_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 29 | `co_11_inspecao` | `call screen av_documento_tela(checklist_outra_rota("corporativo"))` |
| 117 | `co_11_inspecao` | `call mensagem_recebida_entrada("co_supervisora") from _feedback_co_11_inspecao_118` |
| 129 | `co_11_inspecao` | `call vn_reacao_corporativo from _vn_corporativo_regra` |
| 150 | `co_11_inspecao` | `call exercicio_escrita("co_reabrir", _("A pessoa solicitante precisa reabrir um chamado resolvido quando a solução falhar. Ela deve informar o motivo; o chamado volta a Em atendimento e preserva a solução anterior no histórico."))` |

</details>

<!-- story-docs:end -->
<a id="cena-12"></a>

### Semana 3 · Retorno ? casa ? semana 3

Continuação da escrita e reflexão em casa.

Fonte: [game/story/rota_corporativo/co_12_casa_sem3.rpy](../../game/story/rota_corporativo/co_12_casa_sem3.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_12_casa_sem3.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_12_casa_sem3` · linha 46 | Quem são os outros da foto? | `add_friendship_point("co_legado", 1)` |
| `co_12_casa_sem3` · linha 50 | Dá para colocar essa foto no wiki do SGC? | `add_friendship_point("co_qualidade", 1)`; `call mensagem_recebida_entrada("co_qualidade") from _feedback_co_12_casa_sem3_53` |
| `co_12_casa_sem3` · linha 57 | Curtir a foto. | Resposta: "{i}Você deixa um coração na foto. [NOME_CO_LEGADO] responde com um polegar e mais nada, como bom veterano.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 16 | `co_12_casa_sem3` | `if co_escrita_status == "rascunho"` |
| 21 | `co_12_casa_sem3` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_streets_focused fadein 1.0` |
| 11 | `scene bg transito_noite` |
| 27 | `play music music_home_reflecting fadein 1.5` |
| 28 | `scene bg quarto_noite` |
| 39 | `show co_legado portrait at retrato_remoto` |
| 54 | `show co_qualidade portrait at retrato_remoto` |
| 70 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 38 | `co_12_casa_sem3` | `call mensagem_recebida_entrada("co_legado") from _feedback_co_12_casa_sem3_39` |
| 53 | `co_12_casa_sem3` | `call mensagem_recebida_entrada("co_qualidade") from _feedback_co_12_casa_sem3_53` |
| 66 | `co_12_casa_sem3` | `call presenca_elenco_conversa(3) from _presenca_corporativo_s3` |
| 67 | `co_12_casa_sem3` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-13"></a>

### Semana 4 · Arquitetura

Evolução gradual do SGC para o Compasso, trilha de auditoria e negociação de integração sem atalhos.

Fonte: [game/story/rota_corporativo/co_13_arquitetura.rpy](../../game/story/rota_corporativo/co_13_arquitetura.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_13_arquitetura.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_13_arquitetura` · linha 37 | Construir o Compasso dentro do SGC, acrescentando telas no JSF antigo. | `co_erro("co_ok_arquitetura")` |
| `co_13_arquitetura` · linha 47 | Construir o Compasso ao lado do SGC, atrás de uma camada que traduz os dados, e assumir uma função por vez. | `co_acerto("co_ok_arquitetura")` |
| `co_13_arquitetura` · linha 52 | Reescrever tudo em microsserviços e desligar o SGC num grande dia de virada. | `co_erro("co_ok_arquitetura")` |
| `co_13_arquitetura` · `if not co_ok_arquitetura` · linha 62 | Uma parte por vez, ao lado do sistema velho, com um tradutor no meio. | Resposta: co_legado "Isso. Lembra da figueira mata-pau? Agora tem nome técnico: estrangulamento." |
| `co_13_arquitetura` · linha 92 | Gravar num arquivo de log no servidor. | `co_erro("co_ok_auditoria")` |
| `co_13_arquitetura` · linha 98 | Uma coluna "última alteração" na tabela de chamados. | `co_erro("co_ok_auditoria")` |
| `co_13_arquitetura` · linha 102 | Uma tabela de histórico só de inclusão: quem, perfil, quando, ação, valor anterior e novo; ninguém altera nem apaga. | `co_acerto("co_ok_auditoria")` |
| `co_13_arquitetura` · `if not co_ok_auditoria` · linha 111 | Cada mudança, com autor e horário, sem possibilidade de edição. | Resposta: co_qualidade "Então é uma tabela de histórico só de inclusão: quem, perfil, quando, ação, valor anterior e novo." |
| `co_13_arquitetura` · linha 129 | "Sua ideia de serviços pode ser o destino. O estrangulamento é o caminho até lá." | `add_friendship_point("co_dev", 1)` |
| `co_13_arquitetura` · linha 134 | "[NOME_CO_LEGADO], valeu por mostrar as dependências antes de a gente começar." | `add_friendship_point("co_legado", 1)` |
| `co_13_arquitetura` · linha 138 | Deixar o assunto morrer e voltar para a mesa. | Resposta: co_dev "Tá. Bora almoçar, que eu tô com fome de microsserviço." |
| `co_13_arquitetura` · linha 170 | Incluir o WhatsApp e manter o prazo sem falar de capacidade. | `co_negociacao_sem_atalho = False`; `jump .negociar` |
| `co_13_arquitetura` · linha 176 | Entregar consulta e bloqueio primeiro; investigar o WhatsApp na próxima rodada, sem data. | `co_negociacao_opcao = "base_primeiro"`; `co_negociacao_acordo = __("Entregar primeiro a consulta e o bloqueio sem descrição para todos. {solicitante} e {dev} investigam o aviso por WhatsApp na próxima rodada, antes de estimar uma data.").format(solicitante=NOME_CO_SOLICITANTE, dev=NOME_CO_DEV)` |
| `co_13_arquitetura` · linha 181 | Recusar porque o escopo já foi escrito. | `co_negociacao_sem_atalho = False`; `jump .negociar` |
| `co_13_arquitetura` · linha 187 | Investigar o WhatsApp agora e renegociar a data de liberação. | `co_negociacao_opcao = "investigar_agora"`; `co_negociacao_acordo = __("{dev} investiga agora o aviso por WhatsApp. Na janela da semana 8, o Compasso entra para a central e para o piloto da equipe de {solicitante}; a liberação para todos fica para a janela seguinte, preservando a consulta e o bloqueio.").format(solicitante=NOME_CO_SOLICITANTE, dev=NOME_CO_DEV)` |
| `co_13_arquitetura` · linha 198 | Rever o acordo | `jump .negociar` |
| `co_13_arquitetura` · linha 200 | Confirmar com os dois | `co_negociacao_completa = True`; `co_conceder("co_conq_acordo")` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 58 | `co_13_arquitetura` | `if not co_ok_arquitetura` |
| 107 | `co_13_arquitetura` | `if not co_ok_auditoria` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `play music music_office_concentrated_2 fadein 1.0` |
| 12 | `scene bg torre_reuniao_dia` |
| 18 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 23 | `show co_legado thinking at compasso_posicao(left_zoom)` |
| 30 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 40 | `show co_qualidade serious at compasso_posicao(center_zoom)` |
| 45 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 49 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 54 | `show co_legado serious at compasso_posicao(left_zoom)` |
| 63 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 67 | `show co_dev thinking at compasso_posicao(right_zoom)` |
| 77 | `show expression "images/artifacts/co_farol_arquitetura.png" as co_diagrama at artefato_tela` |
| 84 | `show co_qualidade thinking at compasso_posicao(left_zoom)` |
| 94 | `show co_legado serious at compasso_posicao(right_zoom)` |
| 122 | `show co_dev serious at compasso_posicao(right_zoom)` |
| 123 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 131 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 148 | `scene bg compasso_escritorio_tarde_ocupado` |
| 152 | `show co_solicitante neutral at compasso_posicao(left_zoom)` |
| 157 | `show co_dev thinking at compasso_posicao(right_zoom)` |
| 162 | `show co_solicitante thinking at compasso_posicao(left_zoom)` |
| 202 | `show co_solicitante neutral at compasso_posicao(left_zoom)` |
| 204 | `show co_dev neutral at compasso_posicao(right_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 216 | `co_13_arquitetura` | `call screen av_documento_tela(notebook_documento("co_doc_arquitetura_visual"))` |

</details>

<!-- story-docs:end -->
<a id="cena-14"></a>

### Semana 4 · Comemoração

Comemoração da equipe e reconhecimento de Jorge; escolhas de contribuição e homenagem.

Fonte: [game/story/rota_corporativo/co_14_comemoracao.rpy](../../game/story/rota_corporativo/co_14_comemoracao.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_14_comemoracao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_14_comemoracao` · linha 29 | Ajudar o [NOME_CO_DEV] com o bolo: a tela do SGC em papel de arroz. | `add_friendship_point("co_dev", 1)`; `co_contribuicao_festa = "bolo"` |
| `co_14_comemoracao` · linha 34 | Ajudar a [NOME_CO_MENTORA] com a vaquinha para uma caneca nova. | `add_friendship_point("co_mentora", 1)`; `co_contribuicao_festa = "vaquinha"` |
| `co_14_comemoracao` · linha 39 | Ajudar a [NOME_CO_QUALIDADE] a circular um cartão coletivo pela central. | `add_friendship_point("co_qualidade", 1)`; `co_contribuicao_festa = "cartao"` |
| `co_14_comemoracao` · linha 82 | "Um wiki 'Causos do SGC': o [NOME_CO_LEGADO] conta, a gente grava e registra." | `add_friendship_point("co_legado", 1)`; `co_homenagem_jorge = "wiki"`; `co_conceder("co_conq_memoria")` |
| `co_14_comemoracao` · linha 94 | "Um brinde ao [NOME_CO_LEGADO] e um agradecimento de toda a equipe." | `add_friendship_point("co_legado", 1)`; `co_homenagem_jorge = "brinde"` |
| `co_14_comemoracao` · linha 100 | "E agora a Tia Neide se aposenta junto?" | `co_homenagem_jorge = "piada"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 77 | `co_14_comemoracao` | `if mentoria_passos.get("corporativo", 0) >= 2` |
| 85 | `co_14_comemoracao` | `if get_friendship_point("co_legado") >= 5` |
| 91 | `co_14_comemoracao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_relaxed fadein 1.0` |
| 11 | `scene bg compasso_escritorio_tarde_ocupado` |
| 16 | `show co_mentora thinking at compasso_posicao(left_zoom)` |
| 20 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 23 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 51 | `scene bg compasso_escritorio_festa` |
| 53 | `$ cg_mostrar("c2")` |
| 56 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 59 | `play sound "audio/effects/cell_vibration.ogg"` |
| 63 | `show co_legado serious at compasso_posicao(center_zoom)` |
| 67 | `$ rw_audio_direct("silencio")` |
| 69 | `show co_qualidade thinking at compasso_posicao(right_zoom)` |
| 72 | `show co_mentora serious at compasso_posicao(left_zoom)` |
| 86 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 106 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 107 | `$ rw_audio_direct("celebracao")` |
| 120 | `play music music_home_dreamy fadein 1.0` |
| 121 | `scene bg quarto_noite` |
| 131 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 129 | `co_14_comemoracao` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-15"></a>

### Semana 5 · Gestão

Planejamento, risco, dependências e autorização de mudança (CAB).

Fonte: [game/story/rota_corporativo/co_15_gestao.rpy](../../game/story/rota_corporativo/co_15_gestao.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_15_gestao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_15_gestao` · linha 65 | Registrar uma RFC normal: o que muda, impacto, janela de sábado, testes de regressão, plano de rollback e responsáveis. | `co_acerto("co_ok_cab")` |
| `co_15_gestao` · linha 69 | Pedir como mudança emergencial, para não esperar a reunião de quinta. | `co_erro("co_ok_cab")` |
| `co_15_gestao` · linha 74 | Implantar numa terça às 15h e avisar por e-mail; é um módulo novo. | `co_erro("co_ok_cab")` |
| `co_15_gestao` · `if not co_ok_cab` · linha 84 | O que muda, o impacto, quando, como testamos e como voltamos. | Resposta: co_qualidade "Então é uma RFC normal, com a janela de sábado, os testes de regressão, o plano de rollback e quem responde por cada passo." |
| `co_15_gestao` · linha 103 | Deixar o [NOME_CO_LEGADO] de sobreaviso; ele resolve se der problema. | `co_erro("co_ok_risco")` |
| `co_15_gestao` · linha 107 | Ensaiar a carga numa cópia de produção, definir um critério de parada e testar o script de reversão. | `co_acerto("co_ok_risco")` |
| `co_15_gestao` · linha 112 | Rodar a carga direto na janela; o script funcionou com 50 chamados de teste. | `co_erro("co_ok_risco")` |
| `co_15_gestao` · `if not co_ok_risco` · linha 121 | Ensaiar com dados reais e combinar quando parar e como voltar. | Resposta: co_legado "Isso. Ensaio numa cópia de produção, critério de parada combinado e script de reversão testado." |
| `co_15_gestao` · linha 134 | "Eu fico com você no ensaio." | `co_ensaio_papel = "ensaio"`; `add_friendship_point("co_qualidade", 1)`; `energia_gastar(2, _("ensaio de quarta até tarde"))`; `im_hora_extra_somar(30)` |
| `co_15_gestao` · linha 140 | "Reviso o roteiro de rollback com o [NOME_CO_LEGADO]." | `co_ensaio_papel = "rollback"`; `add_friendship_point("co_legado", 1)`; `energia_gastar(1, _("revisão do rollback depois do expediente"))` |
| `co_15_gestao` · linha 145 | "Vou descansar; tenho prova na quinta." | `co_ensaio_papel = "descanso"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 25 | `co_15_gestao` | `if co_negociacao_opcao == "investigar_agora"` |
| 31 | `co_15_gestao` | `else` |
| 46 | `co_15_gestao` | `if co_plano_cobertura == 2` |
| 50 | `co_15_gestao` | `else` |
| 51 | `co_15_gestao` | `if co_plano_cobertura == 1 and 0 in co_plano_selecionados` |
| 53 | `co_15_gestao` | `elif co_plano_cobertura == 1` |
| 55 | `co_15_gestao` | `else` |
| 80 | `co_15_gestao` | `if not co_ok_cab` |
| 117 | `co_15_gestao` | `if not co_ok_risco` |
| 127 | `co_15_gestao` | `if energia_cansaco()` |
| 175 | `co_15_gestao` | `if co_ok_risco` |
| 177 | `co_15_gestao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `play music music_office_focused fadein 1.0` |
| 12 | `scene bg torre_reuniao_dia` |
| 17 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 21 | `show co_qualidade serious at compasso_posicao(right_zoom)` |
| 26 | `show co_dev thinking at compasso_posicao(left_zoom)` |
| 32 | `show co_dev neutral at compasso_posicao(left_zoom)` |
| 60 | `show co_qualidade thinking at compasso_posicao(right_zoom)` |
| 71 | `show co_qualidade serious at compasso_posicao(right_zoom)` |
| 76 | `show co_qualidade serious at compasso_posicao(right_zoom)` |
| 85 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 93 | `show co_legado serious at compasso_posicao(left_zoom)` |
| 109 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 122 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 155 | `scene bg compasso_escritorio_tarde_ocupado` |
| 159 | `show expression "images/artifacts/co_farol_arquitetura.png" as co_diagrama at artefato_tela` |
| 164 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 172 | `scene bg compasso_escritorio_noite` |
| 182 | `scene bg compasso_escritorio_tarde_ocupado` |
| 189 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 41 | `co_15_gestao` | `call atividade_planejamento("co_plano", CO_PLANO_ITENS, [0, 1], capacidade=2)` |
| 99 | `co_15_gestao` | `call pista_lembrar("co_p_acentos") from _pl_co15_risco` |
| 180 | `co_15_gestao` | `call co_ensaio_registro from _co15_ensaio_registro` |
| 187 | `co_15_gestao` | `call im_intermissao(5) from _im_corporativo_s5` |

</details>

<!-- story-docs:end -->
<a id="cena-16"></a>

### Semana 6 · Codificação

Correção e revisão do legado; oficina do Compasso opera sobre chamados de amostra e mantém histórico.

Fonte: [game/story/rota_corporativo/co_16_codificacao.rpy](../../game/story/rota_corporativo/co_16_codificacao.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_16_codificacao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_16_codificacao` · linha 37 | Aproveitar e refatorar a tela de fechamento do SGC, que é confusa. | `co_erro("co_ok_abordagem")` |
| `co_16_codificacao` · linha 44 | Escrever primeiro testes de caracterização do que o SGC faz hoje, inclusive a rotina das 72 h, e depois fazer a mudança pequena na camada. | `co_acerto("co_ok_abordagem")` |
| `co_16_codificacao` · linha 51 | Copiar a consulta SQL do relatório antigo para ganhar tempo. | `co_erro("co_ok_abordagem")` |
| `co_16_codificacao` · `if not co_ok_abordagem` · linha 65 | Testes que mostram o comportamento atual, inclusive a rotina das 72 h. Depois, a mudança pequena na camada. | Resposta: co_legado "Agora sim. Teste de caracterização registra o que o código faz hoje, mesmo que esteja errado." |
| `co_16_codificacao` · `if pista_tem("co_p_norte")` · linha 90 | Contar o causo do [NOME_CO_LEGADO]: a supervisora de Manaus reclamou disso em 2015 | `pista_usar("co_p_norte")`; `add_friendship_point("co_legado", 0.5)` |
| `co_16_codificacao` · `if pista_tem("co_p_norte")` · linha 99 | Seguir com o [NOME_CO_DEV] | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `co_16_codificacao` · linha 145 | Aprovo: os testes passaram e o [NOME_CO_DEV] tem mais experiência. | `co_erro("co_ok_review")`; `call mensagem_recebida_entrada("co_mentora") from _feedback_co_16_codificacao_147` |
| `co_16_codificacao` · linha 154 | Comento nomes de variáveis e formatação. | `co_erro("co_ok_review")` |
| `co_16_codificacao` · linha 159 | A regra está só na tela. A API também precisa recusar descrição vazia, com um teste para isso. | `co_acerto("co_ok_review")` |
| `co_16_codificacao` · `if not co_ok_review` · linha 173 | Pela API da integração. A validação precisa estar no servidor, com um teste que chame a API com descrição vazia. | Resposta: co_dev "Isso. Eu escrevi a regra onde eu via o botão. Erro meu, sem drama." |
| `co_16_codificacao` · linha 195 | Agradecer e corrigir os dois pontos agora. | `add_friendship_point("co_legado", 1)` |
| `co_16_codificacao` · linha 201 | Pedir pair ao [NOME_CO_DEV] para o caso dos espaços. | `add_friendship_point("co_dev", 1)` |
| `co_16_codificacao` · linha 205 | "Mas funciona." | Resposta: co_legado "Funcionar hoje é o mínimo. O teste é para quem mexer aqui daqui a cinco anos." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 23 | `co_16_codificacao` | `if energia_cansaco()` |
| 58 | `co_16_codificacao` | `if not co_ok_abordagem` |
| 88 | `co_16_codificacao` | `if pista_tem("co_p_norte")` |
| 120 | `co_16_codificacao` | `if rast_lacuna_achada("co_rast_farol")` |
| 123 | `co_16_codificacao` | `else` |
| 166 | `co_16_codificacao` | `if not co_ok_review` |
| 189 | `co_16_codificacao` | `if "co_p_vazio" in pistas` |
| 228 | `co_16_codificacao` | `if co_negociacao_opcao == "investigar_agora"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_1 fadein 1.0` |
| 11 | `scene bg compasso_escritorio_manha_ocupado` |
| 17 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 18 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 30 | `show co_legado thinking at compasso_posicao(left_zoom)` |
| 39 | `show co_legado serious at compasso_posicao(left_zoom)` |
| 46 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 53 | `show co_dev serious at compasso_posicao(right_zoom)` |
| 59 | `show co_legado thinking at compasso_posicao(left_zoom)` |
| 66 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 73 | `show co_dev thinking at compasso_posicao(right_zoom)` |
| 81 | `play sound "audio/effects/teclado.ogg"` |
| 92 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 115 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 127 | `scene bg compasso_escritorio_tarde_ocupado` |
| 130 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 148 | `show co_mentora portrait at retrato_remoto` |
| 161 | `show co_dev thinking at compasso_posicao(right_zoom)` |
| 167 | `show co_dev thinking at compasso_posicao(right_zoom)` |
| 180 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 185 | `show co_legado thinking at compasso_posicao(left_zoom)` |
| 197 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 206 | `show co_legado serious at compasso_posicao(left_zoom)` |
| 211 | `play music music_office_relaxed fadein 1.5` |
| 212 | `scene bg compasso_escritorio_tarde_ocupado` |
| 224 | `show co_legado neutral at compasso_posicao(left_zoom)` |
| 225 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 240 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 108 | `co_16_codificacao` | `call co_oficina_resolucao from _co16_oficina_resolucao` |
| 109 | `co_16_codificacao` | `call screen artefatos_vivos_tela(rota="corporativo", em_cena=True)` |
| 118 | `co_16_codificacao` | `call rast_atividade("co_rast_farol") from _rast_co16` |
| 119 | `co_16_codificacao` | `call screen av_documento_tela(notebook_documento("co_doc_arquitetura_visual"))` |
| 147 | `co_16_codificacao` | `call mensagem_recebida_entrada("co_mentora") from _feedback_co_16_codificacao_147` |
| 238 | `co_16_codificacao` | `call im_intermissao(6) from _im_corporativo_s6` |

</details>

<!-- story-docs:end -->
<a id="cena-17"></a>

### Semana 7 · Testes e segurança

Perfis e permissões, regressão, rotina de 72 horas e reação a exposição de senha.

Fonte: [game/story/rota_corporativo/co_17_testes_seguranca.rpy](../../game/story/rota_corporativo/co_17_testes_seguranca.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_17_testes_seguranca.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_17_testes_seguranca` · linha 47 | Testes negativos por perfil: o atendente tenta abrir a trilha, o solicitante tenta ver chamado de outra pessoa; os dois recebem acesso negado e a tentativa fica registrada. | `co_acerto("co_ok_rbac")` |
| `co_17_testes_seguranca` · linha 54 | Testar com o usuário administrador, que acessa tudo. | `co_erro("co_ok_rbac")` |
| `co_17_testes_seguranca` · linha 61 | Esconder os botões de quem não tem permissão. | `co_erro("co_ok_rbac")` |
| `co_17_testes_seguranca` · `if not co_ok_rbac` · linha 75 | Entrar com cada perfil e tentar o que ele não pode. O esperado é acesso negado, registrado na trilha. | Resposta: co_qualidade "Isso. Teste de permissão pergunta: e se tentar? Anotado no plano." |
| `co_17_testes_seguranca` · linha 104 | Só os testes do Compasso; o SGC não foi alterado. | `co_erro("co_ok_regressao")` |
| `co_17_testes_seguranca` · linha 110 | Os fluxos do SGC que o Compasso toca: abrir, resolver, a rotina das 72 h e o relatório mensal da diretoria, além dos testes novos. | `co_acerto("co_ok_regressao")` |
| `co_17_testes_seguranca` · linha 117 | Testar manualmente em produção depois da janela. | `co_erro("co_ok_regressao")` |
| `co_17_testes_seguranca` · `if not co_ok_regressao` · linha 130 | Tudo que usa as mesmas tabelas ou a rotina das 72 h: abrir, resolver, a rotina e o relatório mensal, mais os testes novos. | Resposta: co_qualidade "Fechado. Lista registrada na RFC." |
| `co_17_testes_seguranca` · linha 151 | Registro como vulnerabilidade e levo para [NOME_CO_QUALIDADE] e [NOME_CO_LEGADO], sem procurar culpados. | `co_senha_relato = "registro"`; `add_friendship_point("co_qualidade", 1)` |
| `co_17_testes_seguranca` · linha 158 | Pergunto ao [NOME_CO_LEGADO] como a senha foi parar ali antes de registrar. | `co_senha_relato = "historia"`; `add_friendship_point("co_legado", 1)`; `call mensagem_recebida_entrada("co_legado") from _feedback_co_17_testes_seguranca_161` |
| `co_17_testes_seguranca` · linha 169 | Posto no grupo geral da TI para todo mundo ver. | `co_senha_relato = "grupo"` |
| `co_17_testes_seguranca` · `visível se pista_tem("co_p_senha")` · linha 175 | Mostrar o registro de sexta: o script de build também lê esse arquivo | `pista_usar("co_p_senha")`; `co_senha_relato = "registro"`; `add_friendship_point("co_qualidade", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 68 | `co_17_testes_seguranca` | `if not co_ok_rbac` |
| 89 | `co_17_testes_seguranca` | `if rast_lacuna_achada("co_rast_farol")` |
| 92 | `co_17_testes_seguranca` | `else` |
| 123 | `co_17_testes_seguranca` | `if not co_ok_regressao` |
| 141 | `co_17_testes_seguranca` | `if pista_tem("co_p_senha")` |
| 187 | `co_17_testes_seguranca` | `if "co_p_senha" in pistas_usadas` |
| 252 | `co_17_testes_seguranca` | `if co_ok_cab` |
| 255 | `co_17_testes_seguranca` | `else` |
| 261 | `co_17_testes_seguranca` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `play music music_office_focused_2 fadein 1.0` |
| 12 | `scene bg compasso_escritorio_manha_ocupado` |
| 17 | `show co_qualidade neutral at compasso_posicao(left_zoom)` |
| 18 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 35 | `show co_qualidade thinking at compasso_posicao(left_zoom)` |
| 49 | `show co_qualidade neutral at compasso_posicao(left_zoom)` |
| 56 | `show co_qualidade serious at compasso_posicao(left_zoom)` |
| 63 | `show co_qualidade serious at compasso_posicao(left_zoom)` |
| 69 | `show co_qualidade thinking at compasso_posicao(left_zoom)` |
| 76 | `show co_qualidade neutral at compasso_posicao(left_zoom)` |
| 106 | `show co_dev serious at compasso_posicao(right_zoom)` |
| 112 | `show co_qualidade neutral at compasso_posicao(left_zoom)` |
| 119 | `show co_qualidade serious at compasso_posicao(left_zoom)` |
| 124 | `show co_qualidade thinking at compasso_posicao(left_zoom)` |
| 131 | `show co_qualidade neutral at compasso_posicao(left_zoom)` |
| 136 | `show co_dev serious at compasso_posicao(right_zoom)` |
| 144 | `show co_qualidade serious at compasso_posicao(left_zoom)` |
| 154 | `show co_qualidade neutral at compasso_posicao(left_zoom)` |
| 162 | `show co_legado portrait at retrato_remoto` |
| 179 | `show co_qualidade neutral at compasso_posicao(left_zoom)` |
| 202 | `scene bg central_atendimento_tarde` |
| 209 | `show co_supervisora neutral at compasso_posicao(left_zoom)` |
| 210 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 219 | `show co_supervisora thinking at compasso_posicao(left_zoom)` |
| 232 | `show co_supervisora neutral at compasso_posicao(left_zoom)` |
| 243 | `scene bg compasso_escritorio_manha_ocupado` |
| 248 | `show co_qualidade neutral at compasso_posicao(left_zoom)` |
| 249 | `show co_dev neutral at compasso_posicao(right_zoom)` |
| 274 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 41 | `co_17_testes_seguranca` | `call pista_lembrar("co_p_botao") from _pl_co17_rbac` |
| 42 | `co_17_testes_seguranca` | `call rast_lembrar("co_rast_farol") from _rl_co17_rbac` |
| 85 | `co_17_testes_seguranca` | `call co_oficina_perfis from _co17_oficina_perfis` |
| 161 | `co_17_testes_seguranca` | `call mensagem_recebida_entrada("co_legado") from _feedback_co_17_testes_seguranca_161` |
| 272 | `co_17_testes_seguranca` | `call im_intermissao(7) from _im_corporativo_s7` |

</details>

<!-- story-docs:end -->
<a id="cena-18"></a>

### Semana 8 · Implantação e avaliação

Janela de implantação, demonstração e avaliação da revisão publicada, preservando falhas e pendências.

Fonte: [game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy](../../game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_18_implantacao_avaliacao` · linha 85 | Corrigir os registros na mão direto no banco de produção. | `co_erro("co_ok_janela")` |
| `co_18_implantacao_avaliacao` · linha 90 | Seguir o plano: reverter só a carga do histórico, que é um passo independente, ligar o Compasso com o que passou nos testes, registrar um problema e reagendar a carga. | `co_acerto("co_ok_janela")` |
| `co_18_implantacao_avaliacao` · linha 97 | Seguir assim; quase ninguém consulta chamado antigo. | `co_erro("co_ok_janela")` |
| `co_18_implantacao_avaliacao` · `if not co_ok_janela` · linha 111 | Passou do critério de parada: volta o passo 4, segue o resto e registra o problema. | Resposta: co_mentora "Isso. A carga é um passo independente. Ela volta sozinha, e o resto segue." |
| `co_18_implantacao_avaliacao` · linha 139 | "Seguimos o roteiro. Foi para isso que ensaiamos." | `add_friendship_point("co_dev", 1)` |
| `co_18_implantacao_avaliacao` · linha 146 | Ajudar a [NOME_CO_MENTORA] a escrever as atualizações para [NOME_CO_SUPERVISORA] e [NOME_CO_SOLICITANTE]. | `add_friendship_point("co_mentora", 1)` |
| `co_18_implantacao_avaliacao` · linha 156 | "Vou dar uma volta para esfriar a cabeça." | Resposta: "{i}Você vai até a copa, toma um copo d'água e volta. [NOME_CO_LEGADO] está do lado de [NOME_CO_DEV], contando a história da Tia Neide pela terceira vez. Parece funcionar.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 31 | `co_18_implantacao_avaliacao` | `if energia_cansaco()` |
| 61 | `co_18_implantacao_avaliacao` | `if co_ok_risco` |
| 66 | `co_18_implantacao_avaliacao` | `else` |
| 75 | `co_18_implantacao_avaliacao` | `if co_ensaio_reversao` |
| 103 | `co_18_implantacao_avaliacao` | `if not co_ok_janela` |
| 165 | `co_18_implantacao_avaliacao` | `if co_negociacao_opcao == "investigar_agora"` |
| 167 | `co_18_implantacao_avaliacao` | `else` |
| 174 | `co_18_implantacao_avaliacao` | `if co_ensaio_reversao == "pausa"` |
| 192 | `co_18_implantacao_avaliacao` | `if energia_cansaco()` |
| 218 | `co_18_implantacao_avaliacao` | `if _co_status == "consistente"` |
| 221 | `co_18_implantacao_avaliacao` | `elif _co_status == "revisao"` |
| 223 | `co_18_implantacao_avaliacao` | `elif _co_status == "pendente"` |
| 225 | `co_18_implantacao_avaliacao` | `else` |
| 234 | `co_18_implantacao_avaliacao` | `if co_negociacao_opcao == "investigar_agora"` |
| 237 | `co_18_implantacao_avaliacao` | `else` |
| 257 | `co_18_implantacao_avaliacao` | `if co_conq_memoria` |
| 263 | `co_18_implantacao_avaliacao` | `if mentoria_conq_corporativo` |
| 269 | `co_18_implantacao_avaliacao` | `if mentoria_conq_corporativo and not co_conq_memoria` |
| 276 | `co_18_implantacao_avaliacao` | `if co_amizade_total >= 28` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 13 | `play music music_office_concentrated_2 fadein 1.0` |
| 14 | `scene bg compasso_escritorio_noite_ocupado` |
| 16 | `$ cg_mostrar("c3")` |
| 21 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 22 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 35 | `scene bg sala_servidores` |
| 39 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 42 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 47 | `scene bg compasso_escritorio_noite_ocupado` |
| 56 | `show co_dev serious at compasso_posicao(right_zoom)` |
| 58 | `$ rw_audio_direct("problema")` |
| 63 | `show co_legado thinking at compasso_posicao(left_zoom)` |
| 68 | `show co_legado serious at compasso_posicao(left_zoom)` |
| 72 | `show co_qualidade serious at compasso_posicao(center_zoom)` |
| 93 | `show co_mentora neutral at compasso_posicao(right_zoom)` |
| 99 | `play sound "audio/effects/phone_rining.ogg"` |
| 105 | `show co_mentora thinking at compasso_posicao(right_zoom)` |
| 112 | `show co_mentora neutral at compasso_posicao(right_zoom)` |
| 126 | `$ rw_audio_direct("recuperacao")` |
| 131 | `show co_dev serious at compasso_posicao(center_zoom)` |
| 141 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 148 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 171 | `show co_qualidade neutral at compasso_posicao(left_zoom)` |
| 172 | `show co_legado neutral at compasso_posicao(right_zoom)` |
| 180 | `play music music_office_motivated fadein 1.5` |
| 182 | `scene bg central_atendimento_tarde` |
| 186 | `show co_supervisora neutral at compasso_posicao(left_zoom)` |
| 187 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 188 | `show co_solicitante neutral at compasso_posicao(right_zoom)` |
| 232 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 258 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 270 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 277 | `show co_mentora neutral at compasso_posicao(left_zoom)` |
| 278 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 279 | `show co_qualidade neutral at compasso_posicao(right_zoom)` |
| 292 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 26 | `co_18_implantacao_avaliacao` | `call objeto_devolver_caneta("co_mentora") from _objeto_caneta_corporativo_implantacao` |
| 80 | `co_18_implantacao_avaliacao` | `call pista_lembrar("co_p_parada") from _pl_co18_janela` |
| 122 | `co_18_implantacao_avaliacao` | `call co_janela_registro_monitor from _co18_janela_registro_monitor` |
| 124 | `co_18_implantacao_avaliacao` | `call co_janela_reversao from _co18_janela_reversao` |
| 208 | `co_18_implantacao_avaliacao` | `call co_oficina_reabertura from _co18_oficina_reabertura` |
| 209 | `co_18_implantacao_avaliacao` | `call screen artefatos_vivos_tela(rota="corporativo", em_cena=True)` |
| 213 | `co_18_implantacao_avaliacao` | `call screen projeto_painel("corporativo", em_cena=True, publicar=True)` |
| 242 | `co_18_implantacao_avaliacao` | `call co_acompanhamento_cena from _co18_acompanhamento` |
| 243 | `co_18_implantacao_avaliacao` | `call co_retrospectiva_fila from _co18_retrospectiva_fila` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · mentoria

Fonte: [game/story/intermissoes/corporativo/mentoria.rpy](../../game/story/intermissoes/corporativo/mentoria.rpy).

<!-- story-docs:begin game/story/intermissoes/corporativo/mentoria.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 13 | `im_corporativo_mentoria_1` | `if im_semana_atual == 4` |
| 15 | `im_corporativo_mentoria_1` | `else` |
| 44 | `im_corporativo_mentoria_1` | `if co_homenagem_jorge == ""` |
| 46 | `im_corporativo_mentoria_1` | `else` |
| 54 | `im_corporativo_mentoria_2` | `if im_semana_atual == 4` |
| 56 | `im_corporativo_mentoria_2` | `else` |
| 80 | `im_corporativo_mentoria_2` | `if im_semana_atual >= 5` |
| 83 | `im_corporativo_mentoria_2` | `else` |
| 93 | `im_corporativo_mentoria_3` | `if im_semana_atual == 4` |
| 95 | `im_corporativo_mentoria_3` | `else` |
| 117 | `im_corporativo_mentoria_3` | `if im_semana_atual == 4` |
| 123 | `im_corporativo_mentoria_3` | `elif im_semana_atual >= 6` |
| 127 | `im_corporativo_mentoria_3` | `else` |
| 135 | `im_corporativo_mentoria_4` | `if im_semana_atual == 4` |
| 137 | `im_corporativo_mentoria_4` | `else` |
| 142 | `im_corporativo_mentoria_4` | `if co_conq_memoria` |
| 146 | `im_corporativo_mentoria_4` | `else` |
| 178 | `im_corporativo_mentoria_5` | `if im_semana_atual == 4` |
| 180 | `im_corporativo_mentoria_5` | `else` |
| 211 | `im_corporativo_mentoria_5` | `if im_semana_atual == 8` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 17 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 27 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 36 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 58 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 70 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 76 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 97 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 105 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 111 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 118 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 139 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 149 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 164 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 182 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 193 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 199 | `show co_legado neutral at compasso_posicao(center_zoom)` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s01

Fonte: [game/story/intermissoes/corporativo/s01.rpy](../../game/story/intermissoes/corporativo/s01.rpy).

<!-- story-docs:begin game/story/intermissoes/corporativo/s01.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 128 | `im_corporativo_s1_observar_central` | `if energia_cansaco()` |
| 130 | `im_corporativo_s1_observar_central` | `else` |
| 165 | `im_corporativo_s1_descansar_cafe` | `if energia_cansaco()` |
| 167 | `im_corporativo_s1_descansar_cafe` | `else` |
| 178 | `im_corporativo_s1_descansar_refeitorio` | `if energia_cansaco()` |
| 180 | `im_corporativo_s1_descansar_refeitorio` | `else` |
| 210 | `im_corporativo_s1_estudar_arquivo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 13 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 17 | `show co_mentora thinking at compasso_posicao(center_zoom)` |
| 20 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 33 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 40 | `show co_dev thinking at compasso_posicao(center_zoom)` |
| 43 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 52 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 59 | `show co_dev thinking at compasso_posicao(center_zoom)` |
| 67 | `show co_dev serious at compasso_posicao(center_zoom)` |
| 70 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 85 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 90 | `show co_supervisora thinking at compasso_posicao(center_zoom)` |
| 93 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 101 | `show co_supervisora neutral at compasso_posicao(right_zoom)` |
| 124 | `show co_supervisora thinking at compasso_posicao(center_zoom)` |
| 142 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 147 | `show co_mentora thinking at compasso_posicao(center_zoom)` |
| 151 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 189 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 195 | `show co_legado neutral at compasso_posicao(center_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 134 | `im_corporativo_s1_observar_central` | `call interior_examinar("farol_atendimento") from _interior_farol_atendimento` |
| 153 | `im_corporativo_s1_conversar_co_mentora` | `call objeto_emprestimo_caneta("co_mentora") from _objeto_caneta_corporativo` |
| 157 | `im_corporativo_s1_conversar_co_mentora` | `call objeto_devolver_caneta("co_mentora") from _objeto_caneta_corporativo_volta` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s02

Fonte: [game/story/intermissoes/corporativo/s02.rpy](../../game/story/intermissoes/corporativo/s02.rpy).

<!-- story-docs:begin game/story/intermissoes/corporativo/s02.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 12 | `im_corporativo_abertura_2` | `if energia_exaustao()` |
| 18 | `im_corporativo_abertura_2` | `elif energia_cansaco()` |
| 108 | `im_corporativo_s2_observar_central` | `if energia_cansaco()` |
| 110 | `im_corporativo_s2_observar_central` | `else` |
| 141 | `im_corporativo_s2_descansar_cafe` | `if energia_cansaco()` |
| 143 | `im_corporativo_s2_descansar_cafe` | `else` |
| 171 | `im_corporativo_s2_descansar_refeitorio` | `if energia_cansaco()` |
| 173 | `im_corporativo_s2_descansar_refeitorio` | `else` |
| 184 | `im_corporativo_s2_descansar_aterro` | `if energia_cansaco()` |
| 186 | `im_corporativo_s2_descansar_aterro` | `else` |
| 217 | `im_corporativo_s2_estudar_arquivo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 13 | `show co_mentora serious at compasso_posicao(center_zoom)` |
| 19 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 31 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 37 | `show co_dev thinking at compasso_posicao(center_zoom)` |
| 40 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 47 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 52 | `show co_qualidade thinking at compasso_posicao(center_zoom)` |
| 55 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 68 | `show co_supervisora thinking at compasso_posicao(center_zoom)` |
| 74 | `show co_supervisora serious at compasso_posicao(center_zoom)` |
| 77 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 85 | `show co_supervisora neutral at compasso_posicao(right_zoom)` |
| 96 | `show co_supervisora thinking at compasso_posicao(right_zoom)` |
| 102 | `show co_supervisora serious at compasso_posicao(right_zoom)` |
| 106 | `show co_supervisora neutral at compasso_posicao(right_zoom)` |
| 121 | `show co_solicitante neutral at compasso_posicao(center_zoom)` |
| 125 | `show co_solicitante thinking at compasso_posicao(center_zoom)` |
| 128 | `show co_solicitante neutral at compasso_posicao(center_zoom)` |
| 131 | `show co_solicitante base_positive at compasso_posicao(center_zoom)` |
| 152 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 158 | `show co_mentora thinking at compasso_posicao(center_zoom)` |
| 162 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 195 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 199 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 203 | `show co_legado neutral at compasso_posicao(center_zoom)` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s03

Fonte: [game/story/intermissoes/corporativo/s03.rpy](../../game/story/intermissoes/corporativo/s03.rpy).

<!-- story-docs:begin game/story/intermissoes/corporativo/s03.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 11 | `im_corporativo_abertura_3` | `if energia_exaustao()` |
| 17 | `im_corporativo_abertura_3` | `elif energia_cansaco()` |
| 23 | `im_corporativo_abertura_3` | `else` |
| 36 | `im_corporativo_s3_conversar_co_mentora` | `if co_escrita_status == "rascunho"` |
| 41 | `im_corporativo_s3_conversar_co_mentora` | `else` |
| 118 | `im_corporativo_s3_observar_central` | `if energia_cansaco()` |
| 120 | `im_corporativo_s3_observar_central` | `else` |
| 151 | `im_corporativo_s3_descansar_cafe` | `if energia_cansaco()` |
| 153 | `im_corporativo_s3_descansar_cafe` | `else` |
| 181 | `im_corporativo_s3_descansar_refeitorio` | `if energia_cansaco()` |
| 183 | `im_corporativo_s3_descansar_refeitorio` | `else` |
| 194 | `im_corporativo_s3_descansar_aterro` | `if energia_cansaco()` |
| 196 | `im_corporativo_s3_descansar_aterro` | `else` |
| 205 | `im_corporativo_s3_conversar_co_legado` | `if get_friendship_point("co_legado") >= 4` |
| 218 | `im_corporativo_s3_conversar_co_legado` | `else` |
| 237 | `im_corporativo_s3_estudar_arquivo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 12 | `show co_mentora serious at compasso_posicao(center_zoom)` |
| 18 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 32 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 38 | `show co_mentora thinking at compasso_posicao(center_zoom)` |
| 42 | `show co_mentora thinking at compasso_posicao(center_zoom)` |
| 45 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 58 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 63 | `show co_supervisora thinking at compasso_posicao(center_zoom)` |
| 67 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 75 | `show co_solicitante retorno at compasso_posicao(center_zoom)` |
| 80 | `show co_solicitante retorno_thinking at compasso_posicao(center_zoom)` |
| 84 | `show co_solicitante retorno_positive at compasso_posicao(center_zoom)` |
| 93 | `show co_supervisora neutral at compasso_posicao(left_zoom)` |
| 94 | `show co_solicitante neutral at compasso_posicao(right_zoom)` |
| 103 | `show co_supervisora thinking at compasso_posicao(left_zoom)` |
| 105 | `show co_solicitante thinking at compasso_posicao(right_zoom)` |
| 112 | `show co_solicitante neutral at compasso_posicao(right_zoom)` |
| 114 | `show co_supervisora neutral at compasso_posicao(left_zoom)` |
| 132 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 137 | `show co_dev thinking at compasso_posicao(center_zoom)` |
| 142 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 162 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 168 | `show co_qualidade thinking at compasso_posicao(center_zoom)` |
| 172 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 206 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 211 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 216 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 219 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 225 | `show co_legado thinking at compasso_posicao(center_zoom)` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s04

Fonte: [game/story/intermissoes/corporativo/s04.rpy](../../game/story/intermissoes/corporativo/s04.rpy).

<!-- story-docs:begin game/story/intermissoes/corporativo/s04.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `im_corporativo_abertura_4` | `if energia_exaustao()` |
| 21 | `im_corporativo_abertura_4` | `elif energia_cansaco()` |
| 101 | `im_corporativo_s4_conversar_co_mentora` | `if co_negociacao_opcao == "investigar_agora"` |
| 104 | `im_corporativo_s4_conversar_co_mentora` | `else` |
| 145 | `im_corporativo_s4_conversar_co_dev` | `if co_negociacao_opcao == "investigar_agora"` |
| 178 | `im_corporativo_s4_descansar_cafe` | `if energia_cansaco()` |
| 180 | `im_corporativo_s4_descansar_cafe` | `else` |
| 187 | `im_corporativo_s4_descansar_refeitorio` | `if energia_cansaco()` |
| 189 | `im_corporativo_s4_descansar_refeitorio` | `else` |
| 195 | `im_corporativo_s4_descansar_aterro` | `if energia_cansaco()` |
| 197 | `im_corporativo_s4_descansar_aterro` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 16 | `show co_mentora serious at compasso_posicao(center_zoom)` |
| 22 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 33 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 39 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 43 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 54 | `show co_supervisora retorno at compasso_posicao(center_zoom)` |
| 62 | `show co_supervisora retorno_thinking at compasso_posicao(center_zoom)` |
| 65 | `show co_supervisora retorno_positive at compasso_posicao(center_zoom)` |
| 74 | `show co_supervisora thinking at compasso_posicao(right_zoom)` |
| 84 | `show co_supervisora neutral at compasso_posicao(right_zoom)` |
| 98 | `show co_mentora retorno at compasso_posicao(center_zoom)` |
| 109 | `show co_mentora retorno_thinking at compasso_posicao(center_zoom)` |
| 112 | `show co_mentora retorno_positive at compasso_posicao(center_zoom)` |
| 120 | `show co_qualidade retorno at compasso_posicao(center_zoom)` |
| 126 | `show co_qualidade retorno_thinking at compasso_posicao(center_zoom)` |
| 129 | `show co_qualidade retorno_positive at compasso_posicao(center_zoom)` |
| 141 | `show co_dev retorno at compasso_posicao(center_zoom)` |
| 148 | `show co_dev retorno_thinking at compasso_posicao(center_zoom)` |
| 152 | `show co_dev retorno_positive at compasso_posicao(center_zoom)` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s05

Fonte: [game/story/intermissoes/corporativo/s05.rpy](../../game/story/intermissoes/corporativo/s05.rpy).

<!-- story-docs:begin game/story/intermissoes/corporativo/s05.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 16 | `im_corporativo_abertura_5` | `if energia_exaustao()` |
| 22 | `im_corporativo_abertura_5` | `elif energia_cansaco()` |
| 36 | `im_corporativo_s5_conversar_co_dev` | `if energia_cansaco()` |
| 77 | `im_corporativo_s5_conversar_co_solicitante` | `if co_negociacao_opcao == "investigar_agora"` |
| 81 | `im_corporativo_s5_conversar_co_solicitante` | `else` |
| 122 | `im_corporativo_s5_conversar_co_mentora` | `if co_plano_cobertura == 2` |
| 125 | `im_corporativo_s5_conversar_co_mentora` | `else` |
| 145 | `im_corporativo_s5_conversar_co_legado` | `if co_homenagem_jorge == "wiki" and co_conq_memoria` |
| 150 | `im_corporativo_s5_conversar_co_legado` | `else` |
| 216 | `im_corporativo_s5_ajudar_co_qualidade` | `if energia_cansaco()` |
| 218 | `im_corporativo_s5_ajudar_co_qualidade` | `else` |
| 231 | `im_corporativo_s5_descansar_cafe` | `if energia_cansaco()` |
| 233 | `im_corporativo_s5_descansar_cafe` | `else` |
| 240 | `im_corporativo_s5_descansar_refeitorio` | `if energia_cansaco()` |
| 242 | `im_corporativo_s5_descansar_refeitorio` | `else` |
| 248 | `im_corporativo_s5_descansar_aterro` | `if energia_cansaco()` |
| 250 | `im_corporativo_s5_descansar_aterro` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 17 | `show co_mentora serious at compasso_posicao(center_zoom)` |
| 23 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 34 | `show co_dev thinking at compasso_posicao(center_zoom)` |
| 42 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 55 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 60 | `show co_supervisora thinking at compasso_posicao(center_zoom)` |
| 64 | `show co_supervisora base_positive at compasso_posicao(center_zoom)` |
| 72 | `show co_solicitante neutral at compasso_posicao(center_zoom)` |
| 76 | `show co_solicitante thinking at compasso_posicao(center_zoom)` |
| 85 | `show co_solicitante neutral at compasso_posicao(center_zoom)` |
| 94 | `show co_supervisora thinking at compasso_posicao(right_zoom)` |
| 104 | `show co_supervisora neutral at compasso_posicao(right_zoom)` |
| 118 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 126 | `show co_mentora thinking at compasso_posicao(center_zoom)` |
| 130 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 142 | `show co_legado arquivo_neutral at compasso_posicao(center_zoom)` |
| 147 | `show co_legado arquivo_thinking at compasso_posicao(center_zoom)` |
| 151 | `show co_legado arquivo_thinking at compasso_posicao(center_zoom)` |
| 156 | `show co_legado arquivo_positive at compasso_posicao(center_zoom)` |
| 178 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 183 | `show co_qualidade thinking at compasso_posicao(center_zoom)` |
| 187 | `show co_qualidade serious at compasso_posicao(center_zoom)` |
| 196 | `show co_qualidade thinking at compasso_posicao(center_zoom)` |
| 208 | `show co_qualidade serious at compasso_posicao(center_zoom)` |
| 212 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s06

Fonte: [game/story/intermissoes/corporativo/s06.rpy](../../game/story/intermissoes/corporativo/s06.rpy).

<!-- story-docs:begin game/story/intermissoes/corporativo/s06.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_corporativo_s6_conversar_co_legado` · linha 179 | "Troquei. Agora o nome diz o comportamento: resolver sem descrição mantém Em atendimento." | Resposta: co_legado "Agora sim. Daqui a cinco anos, alguém vê isso falhar e sabe o que quebrou. Sem me ligar." |
| `im_corporativo_s6_conversar_co_legado` · linha 182 | "Ainda não. Faço segunda, antes de qualquer outra coisa." | Resposta: co_legado "Faz. Teste com nome de número é bilhete sem remetente." |
| `im_corporativo_s6_ajudar_co_qualidade` · linha 232 | "Quanto tempo leva para voltar, se der errado às 3h?" | Resposta: co_qualidade "Boa. Tem plano de volta, mas sem tempo medido. Vou cronometrar cada volta antes da janela e mostrar o número na tela." |
| `im_corporativo_s6_ajudar_co_qualidade` · linha 234 | "Quem decide parar a carga, e até que horas dá para tentar?" | Resposta: co_qualidade "Boa. O critério está escrito, mas o nome de quem decide estava só na minha cabeça. Vou pôr no slide." |
| `im_corporativo_s6_ajudar_co_qualidade` · linha 236 | "O que acontece com a central se o Compasso travar no pico das nove?" | Resposta: co_qualidade "Boa. O Compasso só lê. Se travar, a central segue no SGC. Mas eu tenho que dizer isso logo no começo, não no fim." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `im_corporativo_abertura_6` | `if energia_exaustao()` |
| 21 | `im_corporativo_abertura_6` | `elif energia_cansaco()` |
| 39 | `im_corporativo_s6_conversar_co_dev` | `if co_ok_review` |
| 42 | `im_corporativo_s6_conversar_co_dev` | `else` |
| 73 | `im_corporativo_s6_ajudar_co_dev` | `if energia_cansaco()` |
| 75 | `im_corporativo_s6_ajudar_co_dev` | `else` |
| 152 | `im_corporativo_s6_conversar_co_solicitante` | `if co_negociacao_opcao == "investigar_agora"` |
| 156 | `im_corporativo_s6_conversar_co_solicitante` | `else` |
| 185 | `im_corporativo_s6_conversar_co_legado` | `if "co_p_norte" in pistas_usadas` |
| 187 | `im_corporativo_s6_conversar_co_legado` | `else` |
| 241 | `im_corporativo_s6_ajudar_co_qualidade` | `if not pista_tem("co_p_botao")` |
| 251 | `im_corporativo_s6_ajudar_co_qualidade` | `else` |
| 260 | `im_corporativo_s6_ajudar_co_qualidade` | `if energia_cansaco()` |
| 262 | `im_corporativo_s6_ajudar_co_qualidade` | `else` |
| 274 | `im_corporativo_s6_descansar_cafe` | `if energia_cansaco()` |
| 276 | `im_corporativo_s6_descansar_cafe` | `else` |
| 282 | `im_corporativo_s6_descansar_refeitorio` | `if energia_cansaco()` |
| 284 | `im_corporativo_s6_descansar_refeitorio` | `else` |
| 290 | `im_corporativo_s6_descansar_aterro` | `if energia_cansaco()` |
| 292 | `im_corporativo_s6_descansar_aterro` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 16 | `show co_mentora serious at compasso_posicao(center_zoom)` |
| 22 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 34 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 38 | `show co_dev thinking at compasso_posicao(center_zoom)` |
| 45 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 54 | `show co_dev thinking at compasso_posicao(center_zoom)` |
| 68 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 84 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 89 | `show co_mentora thinking at compasso_posicao(center_zoom)` |
| 93 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 104 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 107 | `show co_supervisora thinking at compasso_posicao(center_zoom)` |
| 111 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 120 | `show co_supervisora serious at compasso_posicao(right_zoom)` |
| 131 | `show co_supervisora thinking at compasso_posicao(right_zoom)` |
| 135 | `show co_supervisora neutral at compasso_posicao(right_zoom)` |
| 147 | `show co_solicitante neutral at compasso_posicao(center_zoom)` |
| 151 | `show co_solicitante thinking at compasso_posicao(center_zoom)` |
| 160 | `show co_solicitante neutral at compasso_posicao(center_zoom)` |
| 172 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 176 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 180 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 208 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 213 | `show co_qualidade thinking at compasso_posicao(center_zoom)` |
| 217 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 225 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 238 | `show co_qualidade thinking at compasso_posicao(center_zoom)` |
| 246 | `show co_qualidade serious at compasso_posicao(center_zoom)` |
| 256 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s07

Fonte: [game/story/intermissoes/corporativo/s07.rpy](../../game/story/intermissoes/corporativo/s07.rpy).

<!-- story-docs:begin game/story/intermissoes/corporativo/s07.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 16 | `im_corporativo_abertura_7` | `if energia_exaustao()` |
| 22 | `im_corporativo_abertura_7` | `elif energia_cansaco()` |
| 43 | `im_corporativo_s7_conversar_co_dev` | `if co_senha_relato == "historia"` |
| 45 | `im_corporativo_s7_conversar_co_dev` | `elif co_senha_relato == "grupo"` |
| 47 | `im_corporativo_s7_conversar_co_dev` | `else` |
| 49 | `im_corporativo_s7_conversar_co_dev` | `if energia_cansaco()` |
| 51 | `im_corporativo_s7_conversar_co_dev` | `else` |
| 72 | `im_corporativo_s7_conversar_co_supervisora` | `if energia_cansaco()` |
| 118 | `im_corporativo_s7_conversar_co_mentora` | `if energia_cansaco()` |
| 120 | `im_corporativo_s7_conversar_co_mentora` | `else` |
| 129 | `im_corporativo_s7_descansar_cafe` | `if energia_cansaco()` |
| 131 | `im_corporativo_s7_descansar_cafe` | `else` |
| 140 | `im_corporativo_s7_conversar_co_solicitante` | `if co_negociacao_opcao == "investigar_agora"` |
| 144 | `im_corporativo_s7_conversar_co_solicitante` | `else` |
| 163 | `im_corporativo_s7_descansar_refeitorio` | `if energia_cansaco()` |
| 165 | `im_corporativo_s7_descansar_refeitorio` | `else` |
| 175 | `im_corporativo_s7_conversar_co_legado` | `if co_senha_relato == "historia"` |
| 180 | `im_corporativo_s7_conversar_co_legado` | `else` |
| 218 | `im_corporativo_s7_conversar_co_qualidade` | `if energia_cansaco()` |
| 252 | `im_corporativo_s7_ajudar_co_qualidade` | `if energia_cansaco()` |
| 254 | `im_corporativo_s7_ajudar_co_qualidade` | `else` |
| 264 | `im_corporativo_s7_descansar_aterro` | `if energia_cansaco()` |
| 266 | `im_corporativo_s7_descansar_aterro` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 17 | `show co_mentora serious at compasso_posicao(center_zoom)` |
| 23 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 33 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 39 | `show co_dev serious at compasso_posicao(center_zoom)` |
| 42 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 60 | `show co_supervisora neutral at compasso_posicao(center_zoom)` |
| 67 | `show co_supervisora thinking at compasso_posicao(center_zoom)` |
| 93 | `show co_supervisora neutral at compasso_posicao(right_zoom)` |
| 106 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 113 | `show co_mentora thinking at compasso_posicao(center_zoom)` |
| 117 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 138 | `show co_solicitante neutral at compasso_posicao(center_zoom)` |
| 150 | `show co_solicitante thinking at compasso_posicao(center_zoom)` |
| 154 | `show co_solicitante neutral at compasso_posicao(center_zoom)` |
| 172 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 186 | `show co_legado thinking at compasso_posicao(center_zoom)` |
| 207 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 214 | `show co_qualidade thinking at compasso_posicao(center_zoom)` |
| 219 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 226 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 238 | `show co_qualidade thinking at compasso_posicao(center_zoom)` |
| 246 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s08

Fonte: [game/story/intermissoes/corporativo/s08.rpy](../../game/story/intermissoes/corporativo/s08.rpy).

<!-- story-docs:begin game/story/intermissoes/corporativo/s08.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 16 | `im_corporativo_abertura_8` | `if energia_exaustao()` |
| 22 | `im_corporativo_abertura_8` | `elif energia_cansaco()` |
| 44 | `im_corporativo_s8_conversar_co_dev` | `if energia_cansaco()` |
| 46 | `im_corporativo_s8_conversar_co_dev` | `else` |
| 66 | `im_corporativo_s8_conversar_co_qualidade` | `if energia_cansaco()` |
| 109 | `im_corporativo_s8_conversar_co_mentora` | `if energia_cansaco()` |
| 111 | `im_corporativo_s8_conversar_co_mentora` | `else` |
| 120 | `im_corporativo_s8_descansar_cafe` | `if energia_cansaco()` |
| 122 | `im_corporativo_s8_descansar_cafe` | `else` |
| 133 | `im_corporativo_s8_conversar_co_legado` | `if mentoria_conq_corporativo` |
| 137 | `im_corporativo_s8_conversar_co_legado` | `elif mentoria_feitos() > 0` |
| 140 | `im_corporativo_s8_conversar_co_legado` | `else` |
| 154 | `im_corporativo_s8_descansar_aterro` | `if energia_cansaco()` |
| 156 | `im_corporativo_s8_descansar_aterro` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 17 | `show co_mentora serious at compasso_posicao(center_zoom)` |
| 23 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 33 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 39 | `show co_dev thinking at compasso_posicao(center_zoom)` |
| 43 | `show co_dev neutral at compasso_posicao(center_zoom)` |
| 53 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 63 | `show co_qualidade thinking at compasso_posicao(center_zoom)` |
| 67 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |
| 97 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 103 | `show co_mentora thinking at compasso_posicao(center_zoom)` |
| 108 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 129 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 143 | `show co_legado thinking at compasso_posicao(center_zoom)` |

</details>

<!-- story-docs:end -->
### Semanas 5 e 8 · Ensaio e reversão

O ensaio revela por que parte da carga foi rejeitada. A decisão de reversão tem consequências na segunda-feira. Na retrospectiva, o jogador pode comparar a ordem dos chamados e rever a triagem sem alterar a nota da entrega.

Fonte: [game/story/rota_corporativo/co_ensaio.rpy](../../game/story/rota_corporativo/co_ensaio.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_ensaio.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_ensaio_registro` · `visível se "carga" not in co_ensaio_dados_vistos` · linha 269 | A carga: o que foi rejeitado e por quê. | `co_ensaio_dados_vistos.append("carga")`; `jump .abrir` |
| `co_ensaio_registro` · `visível se "restauracao" not in co_ensaio_dados_vistos` · linha 279 | A reversão A: restaurar a tabela de antes da carga. | `co_ensaio_dados_vistos.append("restauracao")`; `jump .abrir` |
| `co_ensaio_registro` · `visível se "marca" not in co_ensaio_dados_vistos` · linha 284 | A reversão B: apagar só as linhas com a marca da carga. | `co_ensaio_dados_vistos.append("marca")`; `jump .abrir` |
| `co_ensaio_registro` · `visível se "restauracao" in co_ensaio_dados_vistos and "marca" in co_ensaio_dados_vistos` · linha 289 | Já vi o bastante: escolher a reversão da janela. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `co_ensaio_registro` · linha 300 | Restaurar a tabela como estava antes da carga. | `co_ensaio_reversao = "restauracao"` |
| `co_ensaio_registro` · linha 307 | Apagar só as linhas com a marca da carga. | `co_ensaio_reversao = "marca"` |
| `co_ensaio_registro` · linha 314 | Pausar a rotina das 72 h durante a janela e restaurar a tabela. | `co_ensaio_reversao = "pausa"` |
| `co_retrospectiva_fila` · linha 373 | Olhar a fila com [NOME_CO_SUPERVISORA]. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `co_retrospectiva_fila` · linha 375 | Deixar para outro dia. | `return` |
| `co_retrospectiva_fila` · linha 378 | Montar a manhã na TV da central, trocando os quatro de lugar. | `_co_tv = True` |
| `co_retrospectiva_fila` · `visível se "chegada" not in co_retro_fila_regras` · linha 396 | Ordem de chegada: quem chegou primeiro é chamado primeiro. | `_co_regra = "chegada"` |
| `co_retrospectiva_fila` · `visível se "prioridade" not in co_retro_fila_regras` · linha 398 | Prioridade; no empate, quem chegou primeiro. | `_co_regra = "prioridade"` |
| `co_retrospectiva_fila` · `visível se "prazo" not in co_retro_fila_regras` · linha 400 | Prioridade; no empate, quem tem o prazo mais curto. | `_co_regra = "prazo"` |
| `co_retrospectiva_fila` · `visível se co_retro_fila_regras` · linha 402 | Ficar com esta regra. | `jump .fim_fila` |
| `co_retrospectiva_fila` · linha 478 | A: não dá alarme falso, mesmo deixando dois urgentes passarem. | `co_retro_triagem = "a"` |
| `co_retrospectiva_fila` · linha 481 | B: pega os três urgentes, e alguém confere os cinco que ela marcou. | `co_retro_triagem = "b"` |
| `co_retrospectiva_fila` · linha 484 | Nenhuma: abrir os oito à mão. | `co_retro_triagem = "manual"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 80 | `` | `if reversao == "restauracao"` |
| 83 | `` | `elif reversao == "pausa"` |
| 86 | `` | `elif reversao == "marca"` |
| 105 | `` | `for pos, c in enumerate(ordem)` |
| 111 | `` | `if atraso > 0` |
| 119 | `` | `for regra in ("chegada", "prioridade", "prazo")` |
| 120 | `` | `if [c["id"] for c in co_fila_simular(regra)["ordem"]] == list(ids)` |
| 127 | `` | `if acao[0] == "trocar"` |
| 129 | `` | `if 0 <= i < len(ids) and 0 <= j < len(ids)` |
| 131 | `` | `elif acao[0] == "regra"` |
| 137 | `` | `if ids.index("48301") < ids.index("48303")` |
| 143 | `` | `for c in CO_FILA_CHAMADOS` |
| 154 | `` | `if not r["atrasados"]` |
| 165 | `` | `for k, m in marcou.items()` |
| 181 | `` | `if "prioridade" not in regras or "prazo" not in regras` |
| 184 | `` | `if pri["ordem"] == prazo["ordem"] and pri["atrasados"] == prazo["atrasados"]` |
| 186 | `` | `if pri["atrasados"] and not prazo["atrasados"]` |
| 201 | `` | `if escolha == "a"` |
| 203 | `` | `elif escolha == "b"` |
| 211 | `` | `if "universidade_registrar_operacao" not in globals()` |
| 220 | `` | `if co_ok_risco` |
| 222 | `` | `else` |
| 225 | `` | `if pendencia` |
| 228 | `` | `if av["status"] == "consistente"` |
| 230 | `` | `elif av["status"] == "pendente"` |
| 233 | `` | `elif av["status"] == "revisao"` |
| 235 | `` | `else` |
| 243 | `co_ensaio_registro` | `if co_ensaio_reversao` |
| 249 | `co_ensaio_registro` | `if co_ensaio_papel == "descanso" or not co_ensaio_papel` |
| 255 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 260 | `co_ensaio_registro` | `else` |
| 273 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 275 | `co_ensaio_registro` | `else` |
| 292 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 294 | `co_ensaio_registro` | `else` |
| 302 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 304 | `co_ensaio_registro` | `else` |
| 309 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 311 | `co_ensaio_registro` | `else` |
| 316 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 318 | `co_ensaio_registro` | `else` |
| 332 | `co_janela_reversao` | `if co_ensaio_reversao == "marca"` |
| 335 | `co_janela_reversao` | `elif co_ensaio_reversao == "restauracao"` |
| 339 | `co_janela_reversao` | `elif co_ensaio_reversao == "pausa"` |
| 342 | `co_janela_reversao` | `else` |
| 349 | `co_acompanhamento_cena` | `if co_ensaio_reversao == "marca"` |
| 351 | `co_acompanhamento_cena` | `elif co_ensaio_reversao == "restauracao"` |
| 353 | `co_acompanhamento_cena` | `elif co_ensaio_reversao == "pausa"` |
| 356 | `co_acompanhamento_cena` | `if co_ensaio_reversao` |
| 360 | `co_acompanhamento_cena` | `while _co_i < len(_co_itens)` |
| 386 | `co_retrospectiva_fila` | `if getattr(store, "_co_tv", False) and not renpy.is_skipping()` |
| 405 | `co_retrospectiva_fila` | `if not co_retro_fila_primeira` |
| 411 | `co_retrospectiva_fila` | `if _co_regra == "chegada" and co_fila_simular("chegada")["atrasados"]` |
| 413 | `co_retrospectiva_fila` | `if len(co_retro_fila_regras) < 3` |
| 427 | `co_retrospectiva_fila` | `if _co_acao[0] == "voltar"` |
| 432 | `co_retrospectiva_fila` | `if _co_acao[0] == "fim"` |
| 435 | `co_retrospectiva_fila` | `if not co_fila_simular_ordem(_co_ordem)["atrasados"]` |
| 436 | `co_retrospectiva_fila` | `if co_fila_regra_da_ordem(_co_ordem) == "prazo"` |
| 438 | `co_retrospectiva_fila` | `else` |
| 443 | `co_retrospectiva_fila` | `if _co_regra` |
| 444 | `co_retrospectiva_fila` | `if not co_retro_fila_primeira` |
| 447 | `co_retrospectiva_fila` | `if _co_regra not in co_retro_fila_regras` |
| 449 | `co_retrospectiva_fila` | `if not _co_edson and "48303" in co_fila_simular_ordem(_co_ordem)["atrasados"]` |
| 461 | `co_retrospectiva_fila` | `if co_retro_aula_aplicada("fila")` |
| 465 | `co_retrospectiva_fila` | `if _co_obs` |
| 467 | `co_retrospectiva_fila` | `if _co_novo` |
| 488 | `co_retrospectiva_fila` | `if co_retro_aula_aplicada("ia")` |
| 492 | `co_retrospectiva_fila` | `if _co_novo` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 256 | `show co_legado neutral at compasso_posicao(center_zoom)` |
| 261 | `show co_qualidade neutral at compasso_posicao(center_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 425 | `co_retrospectiva_fila` | `call screen co_fila_tela(_co_ordem)` |

</details>

<!-- story-docs:end -->

## Fontes complementares

- [game/data/routes.rpy](../../game/data/routes.rpy) · produto, equipe, registros e conquistas.
- [game/data/intermissoes_corporativo.rpy](../../game/data/intermissoes_corporativo.rpy) · ações semanais e agenda.
- [game/logic/entrega_projeto.rpy](../../game/logic/entrega_projeto.rpy) e [game/logic/avaliacao_projeto.rpy](../../game/logic/avaliacao_projeto.rpy) · publicação e resultado do projeto.
- [game/data/audio_local.json](../../game/data/audio_local.json) e [game/logic/audio_local.rpy](../../game/logic/audio_local.rpy) · direção sonora contextual.
- [game/data/figurinos_integracao.rpy](../../game/data/figurinos_integracao.rpy) e [game/data/figurinos_expressoes.rpy](../../game/data/figurinos_expressoes.rpy) · composição de personagens.
- [Arco comum de Joice](joice.md) · [Favores](favores/README.md) · [Abertura e epílogo](abertura-e-epilogo.md)
