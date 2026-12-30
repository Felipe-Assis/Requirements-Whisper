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
| `co_01_chegada` · linha 154 | "[NOME_CO_LEGADO], como era o SGC quando nasceu?" | `add_friendship_point("co_legado", 1)` |
| `co_01_chegada` · linha 164 | "[NOME_CO_DEV], o que já existe do Compasso?" | `add_friendship_point("co_dev", 1)` |
| `co_01_chegada` · linha 174 | "[NOME_CO_QUALIDADE], o que é esse calendário na parede?" | `add_friendship_point("co_qualidade", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 86 | `co_01_chegada` | `if not cg_mostrar("c1")` |
| 129 | `co_01_chegada` | `if cena_olhar_feito("corporativo_andar", "endireitar")` |
| 135 | `co_01_chegada` | `if cena_olhar_visto("corporativo_andar", "manual")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `play music music_office_motivated fadein 1.5` |
| 10 | `call cenario_chegada("torre_vertice", forcar=True) from _cn_co_chegada` |
| 16 | `scene bg cafe_torre_terreo_dia` |
| 22 | `scene expression cenario_cobrir(cenario_transicao("elevador", 530, 540))` |
| 24 | `show co_mentora neutral at compasso_posicao(center_zoom)` |
| 36 | `scene bg compasso_escritorio_aberto` |
| 48 | `show co_mentora chegada at planos_posicao(left_zoom)` |
| 49 | `show co_legado chegada at planos_posicao(right_zoom)` |
| 60 | `show co_dev neutral at planos_posicao(right_zoom)` |
| 68 | `show co_qualidade neutral at planos_posicao(right_zoom)` |
| 79 | `scene bg compasso_escritorio_chegada` |
| 87 | `show expression "images/artifacts/co_sgc_legado.png" as tela_sgc at artefato_tela` |
| 100 | `show co_mentora neutral at planos_posicao(left_zoom)` |
| 106 | `show co_legado thinking at planos_posicao(center_zoom)` |
| 110 | `show co_dev serious at planos_posicao(right_zoom)` |
| 116 | `show co_qualidade thinking at planos_posicao(right_zoom)` |
| 130 | `show co_mentora neutral at planos_posicao(left_zoom)` |
| 136 | `show co_legado thinking at planos_posicao(right_zoom)` |
| 145 | `scene bg compasso_escritorio_aberto` |
| 156 | `show co_legado thinking at planos_posicao(center_zoom)` |
| 166 | `show co_dev neutral at planos_posicao(center_zoom)` |
| 176 | `show co_qualidade neutral at planos_posicao(center_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 7 | `co_01_chegada` | `call im_viagem_inicial("torre_vertice", 8, 50) from _im_viagem_inicial_corporativo` |
| 10 | `co_01_chegada` | `call cenario_chegada("torre_vertice", forcar=True) from _cn_co_chegada` |
| 128 | `co_01_chegada` | `call cena_olhar("corporativo_andar") from _cena_olhar_corporativo_andar` |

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
| `co_02_ciclo_legado` · linha 74 | Reescrever o SGC do zero numa tecnologia nova, para não herdar problemas. | `co_erro("co_ok_manutencao")` |
| `co_02_ciclo_legado` · linha 79 | Entender o que o sistema faz hoje e combinar testes de regressão para o que o Compasso vai tocar. | `co_acerto("co_ok_manutencao")` |
| `co_02_ciclo_legado` · linha 84 | Alterar direto a tela de fechamento. É uma mudança pequena. | `co_erro("co_ok_manutencao")` |
| `co_02_ciclo_legado` · `if not co_ok_manutencao` · linha 94 | Primeiro descobrir o que o sistema faz hoje e como vamos perceber se algo parar de funcionar. | Resposta: co_mentora "Exato. A gente conhece como o sistema funciona hoje e deixa os testes prontos para avisar se alguma coisa quebrar. Só depois disso a gente muda." |
| `co_02_ciclo_legado` · linha 106 | Ao [NOME_CO_LEGADO]: "Como vocês descobrem o que o SGC faz sem documentação?" | `add_friendship_point("co_legado", 1)`; `corp_foco("co_legado", 1.16, t=2.2)`; `cam25_sai()` |
| `co_02_ciclo_legado` · linha 114 | À [NOME_CO_QUALIDADE]: "Qual mudança já deu mais errado aqui?" | `add_friendship_point("co_qualidade", 1)`; `corp_foco("co_qualidade", 1.16, t=2.2)`; `cam25_sai()` |
| `co_02_ciclo_legado` · linha 123 | À [NOME_CO_MENTORA]: "Posso acompanhar você nas conversas com a central?" | `add_friendship_point("co_mentora", 1)`; `corp_foco("co_mentora", 1.14)`; `cam25_sai()` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 89 | `co_02_ciclo_legado` | `if not co_ok_manutencao` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_1 fadein 1.5` |
| 11 | `scene bg torre_reuniao_dia` |
| 16 | `show co_mentora neutral at corp_pos(650, 0.60)` |
| 38 | `scene bg torre_reuniao_ilha` |
| 39 | `show co_mentora neutral at corp_ponta(760)` |
| 40 | `show co_qualidade ilha_neutral at corp_tela` |
| 41 | `show co_legado ilha_neutral at corp_tela` |
| 53 | `show co_dev neutral at corp_ponta(1030)` |
| 58 | `show co_legado ilha_serious at corp_tela` |
| 67 | `show co_qualidade ilha_thinking at corp_tela` |
| 108 | `show co_legado ilha_thinking at corp_tela` |
| 116 | `show co_qualidade ilha_serious at corp_tela` |
| 131 | `show co_legado ilha_neutral at corp_tela` |
| 141 | `scene bg sala_servidores` |
| 146 | `scene bg sala_servidores_neide` |
| 152 | `show co_legado apoiado at corp_pos(985, 0.62)` |
| 159 | `show co_dev serious at corp_chega(610, 0.52)` |
| 165 | `show co_mentora neutral at corp_pos(560, 0.74)` |
| 171 | `show co_qualidade neutral at corp_chega(300, 0.56)` |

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
| `co_03_casa_sem1` · linha 82 | "Valeu! Vou dar uma olhada e anotar as dúvidas." | `add_friendship_point("co_mentora", 1)` |
| `co_03_casa_sem1` · linha 86 | "Preciso ler tudo no fim de semana?" | Resposta: co_mentora "(mensagem) Não, segunda a gente lê junto. Aproveita o fim de semana para descansar." |
| `co_03_casa_sem1` · linha 89 | Só curtir a mensagem. | Resposta: "{i}Você curte a mensagem e deixa o celular de lado por um instante.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 7 | `co_03_casa_sem1` | `if im_retorno_apresentado(1)` |
| 12 | `co_03_casa_sem1` | `else` |
| 24 | `co_03_casa_sem1` | `if not im_retorno_apresentado(1)` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `scene bg quarto_noite` |
| 15 | `play music music_streets_focused fadein 1.5` |
| 16 | `scene bg transito_noite` |
| 19 | `play sound "audio/effects/bus.ogg"` |
| 26 | `call cenario_chegada("republica", forcar=True) from _co_s1_casa_legada` |
| 29 | `play music music_home_reflecting fadein 2.0` |
| 30 | `scene bg cozinha_noite` |
| 34 | `scene bg cozinha_noite_mesa` |
| 35 | `show npc_roommate mesa at cozinha_mesa_rafa` |
| 41 | `scene bg cozinha_noite` |
| 42 | `show npc_roommate base_thinking at compasso_posicao(right_zoom)` |
| 46 | `show npc_roommate base_positive` |
| 52 | `scene bg quarto_noite` |
| 56 | `scene bg quarto_noite_mesa` |
| 67 | `scene bg quarto_noite` |
| 73 | `show co_mentora portrait at retrato_remoto` |
| 102 | `scene black` |
| 103 | `show ultima_imagem co_1` |
| 111 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 26 | `co_03_casa_sem1` | `call cenario_chegada("republica", forcar=True) from _co_s1_casa_legada` |
| 38 | `co_03_casa_sem1` | `call convivencia_trocar_contato("npc_roommate")` |
| 64 | `co_03_casa_sem1` | `call screen av_documento_tela(anotacoes_documento("co_doc_anotacoes_sem1"))` |
| 72 | `co_03_casa_sem1` | `call mensagem_recebida_entrada("co_mentora") from _feedback_co_03_casa_sem1_62` |
| 95 | `co_03_casa_sem1` | `call screen contacts_screen` |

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
| `co_04_preparacao` · linha 52 | No manual de 2011. É a documentação oficial. | `co_erro("co_ok_fontes")` |
| `co_04_preparacao` · linha 58 | Cruzar fontes: chamados reais, o código e as rotinas do banco, e quem usa no dia a dia. | `co_acerto("co_ok_fontes")` |
| `co_04_preparacao` · linha 65 | Perguntar só ao [NOME_CO_LEGADO]. Ele fez o sistema. | `co_erro("co_ok_fontes")` |
| `co_04_preparacao` · `if not co_ok_fontes` · linha 76 | Comparar o que os dados mostram com o código e com o relato de quem usa. | Resposta: co_mentora "Agora sim! A gente compara os dados, o código e o que as pessoas contam. O que não bater vira dúvida para anotar." |
| `co_04_preparacao` · linha 148 | Me conta como essa regra das 72 h nasceu. | `add_friendship_point("co_legado", 1)` |
| `co_04_preparacao` · linha 155 | Vamos registrar isso no wiki agora, com a data e o motivo. | `add_friendship_point("co_mentora", 1)` |
| `co_04_preparacao` · linha 161 | Anoto e sigo. | Resposta: "{i}Você anota a rotina, o ano e o motivo no notebook e volta para os chamados.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 71 | `co_04_preparacao` | `if not co_ok_fontes` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_2 fadein 1.0` |
| 11 | `scene bg compasso_escritorio_manha_ocupado` |
| 16 | `scene bg compasso_escritorio_chegada` |
| 17 | `show co_mentora chegada at planos_posicao(left_zoom)` |
| 25 | `show expression "images/artifacts/co_sgc_legado.png" as tela_sgc at artefato_tela` |
| 32 | `show co_mentora thinking at planos_posicao(left_zoom)` |
| 38 | `show co_legado neutral at corp_chega(1290, 0.70) behind co_mentora` |
| 44 | `show co_mentora neutral at planos_posicao(left_zoom)` |
| 54 | `show co_legado serious at corp_pos(1290, 0.70)` |
| 60 | `show co_mentora neutral at planos_posicao(left_zoom)` |
| 62 | `show co_legado neutral at corp_pos(1290, 0.70)` |
| 67 | `show co_legado thinking at corp_pos(1290, 0.70)` |
| 72 | `show co_mentora thinking at planos_posicao(left_zoom)` |
| 77 | `show co_mentora neutral at planos_posicao(left_zoom)` |
| 87 | `scene bg central_atendimento_manha` |
| 93 | `scene bg central_atendimento_baia` |
| 94 | `show co_neusa baia at corp_tela` |
| 101 | `show co_mentora serious at corp_pos(985, 0.56)` |
| 110 | `scene bg sala_arquivo_tarde` |
| 115 | `show co_legado thinking at corp_pos(560, 0.62)` |
| 116 | `show co_mentora neutral at corp_pos(960, 0.44)` |
| 119 | `scene bg sala_arquivo_mesa` |
| 120 | `show co_legado thinking at corp_pos(800, 0.62)` |
| 132 | `show co_mentora thinking at corp_pos(1190, 0.56)` |
| 136 | `show co_legado serious at corp_pos(800, 0.62)` |
| 150 | `show co_legado thinking at corp_pos(800, 0.62)` |
| 157 | `show co_mentora neutral at corp_pos(1190, 0.56)` |
| 169 | `show co_mentora neutral at corp_pos(1190, 0.56)` |
| 171 | `show co_mentora thinking at corp_pos(1190, 0.56)` |
| 174 | `show co_legado neutral at corp_pos(800, 0.62)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 164 | `co_04_preparacao` | `call joice_cel_co_s2 from _jc_gancho_co_s2` |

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
| `co_05_entrevista` · linha 51 | Pergunto se preferem um aplicativo ou uma página web. | `co_erro("co_ok_episodio")` |
| `co_05_entrevista` · linha 57 | Peço que contem a última vez em que acompanhar um chamado deu errado. | `co_acerto("co_ok_episodio")` |
| `co_05_entrevista` · linha 63 | Pergunto se um aviso automático de chamado resolvido já ajudaria. | `co_erro("co_ok_episodio")` |
| `co_05_entrevista` · `if not co_ok_episodio` · linha 73 | [NOME_CO_SOLICITANTE], quando foi a última vez que você precisou saber de um chamado e não conseguiu? | Resposta: co_mentora "Isso. Agora deixa ele falar." |
| `co_05_entrevista` · linha 94 | Registro "o acompanhamento deve ser fácil". | `co_erro("co_ok_ambiguidade")` |
| `co_05_entrevista` · linha 99 | Troco por "intuitivo e moderno". | `co_erro("co_ok_ambiguidade")` |
| `co_05_entrevista` · linha 104 | Pergunto o que ele precisa conseguir fazer nessa situação. | `co_acerto("co_ok_ambiguidade")` |
| `co_05_entrevista` · `if not co_ok_ambiguidade` · linha 114 | O que precisava acontecer para você não ter ligado três vezes? | Resposta: co_solicitante "Eu conseguir abrir o chamado pelo número e ver o estado, quem pegou e o que foi feito. Só isso!" |
| `co_05_entrevista` · linha 138 | Pergunto o que cada um quer evitar e busco um dado que os dois aceitem. | `co_acerto("co_ok_conflito")` |
| `co_05_entrevista` · linha 143 | A [NOME_CO_SUPERVISORA] é a gestora do processo. Ela decide. | `co_erro("co_ok_conflito")` |
| `co_05_entrevista` · linha 150 | Anoto os dois pedidos como estão e deixo a equipe decidir depois. | `co_erro("co_ok_conflito")` |
| `co_05_entrevista` · `if not co_ok_conflito` · linha 160 | O que cada um de vocês quer evitar? | Resposta: co_supervisora "Fila, claro. E retrabalho, atendente respondendo a mesma coisa três vezes." |
| `co_05_entrevista` · linha 197 | Agradeço à [NOME_CO_SUPERVISORA] pelo dado e peço para observar a central de novo. | `add_friendship_point("co_supervisora", 1)` |
| `co_05_entrevista` · linha 202 | Peço ao [NOME_CO_SOLICITANTE] que teste o protótipo com a equipe de campo. | `add_friendship_point("co_solicitante", 1)` |
| `co_05_entrevista` · linha 207 | Agradeço aos dois juntos e encerro. | Resposta: co_supervisora "Obrigada por ouvirem a gente." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 69 | `co_05_entrevista` | `if not co_ok_episodio` |
| 110 | `co_05_entrevista` | `if not co_ok_ambiguidade` |
| 155 | `co_05_entrevista` | `if not co_ok_conflito` |
| 168 | `co_05_entrevista` | `if "co_p_ligacoes" in pistas_usadas` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 12 | `play music music_office_relaxed fadein 1.0` |
| 13 | `scene bg torre_reuniao_dia` |
| 18 | `show co_mentora neutral at torre_aberto_perto` |
| 22 | `show co_supervisora neutral at torre_aberto_porta` |
| 29 | `show co_supervisora neutral at torre_aberto_meio` |
| 30 | `show co_solicitante neutral at torre_aberto_porta` |
| 41 | `scene bg torre_reuniao_mesa` |
| 42 | `show co_mentora neutral at torre_mesa_de_pe` |
| 43 | `show co_supervisora mesa_neutral at torre_mesa_centro` |
| 44 | `show co_solicitante mesa_neutral at torre_mesa_direita` |
| 53 | `show co_mentora thinking at torre_mesa_de_pe` |
| 59 | `show co_mentora neutral at torre_mesa_de_pe` |
| 65 | `show co_mentora thinking at torre_mesa_de_pe` |
| 74 | `show co_mentora neutral at torre_mesa_de_pe` |
| 77 | `show co_solicitante mesa_thinking at torre_mesa_direita` |
| 83 | `show co_supervisora mesa_thinking at torre_mesa_centro` |
| 88 | `show co_solicitante mesa_neutral at torre_mesa_direita` |
| 96 | `show co_mentora thinking at torre_mesa_de_pe` |
| 101 | `show co_mentora thinking at torre_mesa_de_pe` |
| 106 | `show co_solicitante mesa_thinking at torre_mesa_direita` |
| 115 | `show co_solicitante mesa_thinking at torre_mesa_direita` |
| 118 | `show co_mentora neutral at torre_mesa_de_pe` |
| 122 | `show co_supervisora mesa_thinking at torre_mesa_centro` |
| 127 | `show co_solicitante mesa_neutral at torre_mesa_direita` |
| 145 | `show co_solicitante mesa_thinking at torre_mesa_direita` |
| 147 | `show co_mentora serious at torre_mesa_de_pe` |
| 152 | `show co_mentora serious at torre_mesa_de_pe` |
| 156 | `show co_mentora neutral at torre_mesa_de_pe` |
| 161 | `show co_solicitante mesa_neutral at torre_mesa_direita` |
| 165 | `show co_supervisora mesa_thinking at torre_mesa_centro` |
| 171 | `show co_solicitante mesa_neutral at torre_mesa_direita` |
| 173 | `show co_supervisora mesa_neutral at torre_mesa_centro` |
| 176 | `show co_mentora neutral at torre_mesa_de_pe` |
| 185 | `show co_solicitante mesa_thinking at torre_mesa_direita` |
| 191 | `show co_solicitante mesa_neutral at torre_mesa_direita` |
| 199 | `show co_supervisora mesa_neutral at torre_mesa_centro` |
| 204 | `show co_solicitante mesa_neutral at torre_mesa_direita` |
| 216 | `scene bg torre_reuniao_dia` |
| 217 | `show co_mentora neutral at torre_aberto_perto` |
| 218 | `show co_supervisora neutral at torre_aberto_meio` |
| 219 | `show co_solicitante neutral at torre_aberto_porta` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 9 | `co_05_entrevista` | `call cidade_trajeto("republica", "torre_vertice", hora=(10, 0)) from _cv_co_quarta` |
| 133 | `co_05_entrevista` | `call pista_lembrar("co_p_ligacoes") from _pl_co05_conflito` |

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
| `co_06_avaliacao` · linha 66 | Funcional: fala da consulta do chamado. | `co_erro("co_ok_class_nf")` |
| `co_06_avaliacao` · linha 72 | Desejo: seria bom, mas não é necessário. | `co_erro("co_ok_class_nf")` |
| `co_06_avaliacao` · linha 77 | Não funcional: define desempenho, com número, carga e momento. | `co_acerto("co_ok_class_nf")` |
| `co_06_avaliacao` · `if not co_ok_class_nf` · linha 86 | Como ele deve se comportar: é não funcional. | Resposta: co_qualidade "Pronto, vai para a coluna dois, já com teste de carga marcado." |
| `co_06_avaliacao` · linha 102 | Restrição: limita a solução e vem do ambiente e da gestão de mudanças. | `co_acerto("co_ok_class_restricao")` |
| `co_06_avaliacao` · linha 107 | Requisito funcional do Compasso. | `co_erro("co_ok_class_restricao")` |
| `co_06_avaliacao` · linha 112 | Desejo da equipe de qualidade. | `co_erro("co_ok_class_restricao")` |
| `co_06_avaliacao` · `if not co_ok_class_restricao` · linha 121 | O ambiente e o CAB. Isso limita a solução, então é restrição. | Resposta: co_qualidade "É restrição, então. Coluna três." |
| `co_06_avaliacao` · linha 149 | Quero entender onde acertei e onde errei. | `add_friendship_point("co_qualidade", 1)` |
| `co_06_avaliacao` · linha 154 | [NOME_CO_MENTORA], você lembra do seu primeiro requisito ruim? | `add_friendship_point("co_mentora", 1)`; `corp_foco("co_mentora", 1.16, desfoque=4.0)`; `cam25_sai()` |
| `co_06_avaliacao` · linha 162 | Classificação parece burocracia. | Resposta: co_qualidade "Parece mesmo. Mas lembra dos 3 s no pico? Se esse item vai para a coluna errada, o teste de carga nem entra no plano." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 24 | `co_06_avaliacao` | `if co_ok_episodio` |
| 26 | `co_06_avaliacao` | `else` |
| 29 | `co_06_avaliacao` | `if co_ok_ambiguidade` |
| 31 | `co_06_avaliacao` | `else` |
| 34 | `co_06_avaliacao` | `if co_ok_conflito` |
| 36 | `co_06_avaliacao` | `else` |
| 82 | `co_06_avaliacao` | `if not co_ok_class_nf` |
| 117 | `co_06_avaliacao` | `if not co_ok_class_restricao` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 7 | `$ rw_audio_direct("social")` |
| 11 | `play music music_office_focused fadein 1.0` |
| 12 | `scene bg compasso_escritorio_tarde_ocupado` |
| 17 | `scene bg compasso_escritorio_telas_tarde` |
| 18 | `show co_mentora mesa_thinking at corp_mesa(740, 200, 0.46)` |
| 39 | `show co_qualidade mesa_neutral at corp_mesa(1200, 232, 0.44)` |
| 44 | `scene bg compasso_escritorio_quadro_tarde` |
| 45 | `show quadro_corp colunas_0 at corp_tela` |
| 46 | `show co_mentora neutral at corp_pos(1480, 0.50)` |
| 47 | `show co_qualidade quadro at corp_pos(1010, 0.62)` |
| 54 | `show quadro_corp colunas_1 at corp_tela` |
| 56 | `show co_qualidade thinking at corp_pos(1010, 0.62)` |
| 57 | `$ rw_audio_direct("foco")` |
| 68 | `show co_qualidade serious at corp_pos(1010, 0.62)` |
| 74 | `show co_qualidade serious at corp_pos(1010, 0.62)` |
| 79 | `show co_qualidade neutral at corp_pos(1010, 0.62)` |
| 87 | `show co_qualidade neutral at corp_pos(1010, 0.62)` |
| 90 | `show quadro_corp colunas_2 at corp_tela` |
| 93 | `show co_qualidade thinking at corp_pos(1010, 0.62)` |
| 104 | `show co_qualidade neutral at corp_pos(1010, 0.62)` |
| 109 | `show co_qualidade serious at corp_pos(1010, 0.62)` |
| 114 | `show co_qualidade serious at corp_pos(1010, 0.62)` |
| 122 | `show co_qualidade neutral at corp_pos(1010, 0.62)` |
| 125 | `show quadro_corp colunas_3 at corp_tela` |
| 128 | `show co_qualidade thinking at corp_pos(1010, 0.62)` |
| 131 | `show co_mentora neutral at corp_pos(1480, 0.50)` |
| 137 | `show quadro_corp colunas_4 at corp_tela` |
| 143 | `$ rw_audio_direct("social")` |
| 151 | `show co_qualidade neutral at corp_pos(1010, 0.62)` |
| 156 | `show co_mentora thinking at corp_pos(1480, 0.50)` |
| 163 | `show co_qualidade thinking at corp_pos(1010, 0.62)` |
| 170 | `scene bg compasso_escritorio_noite` |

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
| `co_07_cafe` · linha 42 | [NOME_CO_LEGADO], como era programar em 2008? | `add_friendship_point("co_legado", 1)`; `corp_foco("co_legado", 1.12)`; `cam25_sai()` |
| `co_07_cafe` · linha 50 | [NOME_CO_DEV], por que você escolheu trabalhar com legado? | `add_friendship_point("co_dev", 1)`; `corp_foco("co_dev", 1.18, t=2.0, desfoque=4.0)`; `cam25_sai()` |
| `co_07_cafe` · linha 59 | Qual o código mais estranho que vocês já viram aqui? | `add_friendship_point("co_legado", 1)`; `corp_foco("co_legado", 1.12)`; `cam25_sai()` |
| `co_07_cafe` · linha 90 | [NOME_CO_DEV], o que você trocaria primeiro, se pudesse? | `add_friendship_point("co_dev", 1)` |
| `co_07_cafe` · linha 96 | [NOME_CO_LEGADO], o que você nunca deixaria mudar sem teste? | `add_friendship_point("co_legado", 1)` |
| `co_07_cafe` · linha 102 | Prefiro ouvir mais antes de opinar. | Resposta: co_legado "Muito prudente." |
| `co_07_tapa` · linha 145 | Descobrir os tapas da máquina e deixar um bilhete | `call jc_tapa_jogo from _jc_co_07_tapa_jogo`; `corp_foco("co_dev", 1.14)`; `corp_foco("co_legado", 1.14)`; `cam25_sai()` |
| `co_07_tapa` · linha 159 | Deixar os tapas com [NOME_CO_LEGADO] | Resposta: co_legado "Deixa que eu converso com ela." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 116 | `co_07_cafe` | `if jc_feitos.get("tapa")` |
| 118 | `co_07_cafe` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_coffee_break_energized fadein 1.0` |
| 11 | `scene bg copa_torre_tarde` |
| 17 | `show co_dev neutral at corp_pos(600, 0.50)` |
| 18 | `show co_legado neutral at corp_pos(1090, 0.62)` |
| 24 | `scene bg copa_torre_maquina` |
| 25 | `show co_legado neutral at corp_pos(1160, 0.60)` |
| 26 | `show co_dev celular at corp_pos(560, 0.76)` |
| 31 | `show co_legado thinking at corp_pos(1160, 0.60)` |
| 44 | `show co_legado neutral at corp_pos(1160, 0.60)` |
| 52 | `show co_dev thinking at corp_pos(560, 0.76)` |
| 55 | `show co_dev neutral at corp_pos(560, 0.76)` |
| 61 | `show co_legado thinking at corp_pos(1160, 0.60)` |
| 72 | `show co_dev neutral at corp_pos(560, 0.76)` |
| 75 | `show co_legado neutral at corp_pos(1160, 0.60)` |
| 82 | `show co_dev thinking at corp_pos(560, 0.76)` |
| 92 | `show co_dev neutral at corp_pos(560, 0.76)` |
| 98 | `show co_legado serious at corp_pos(1160, 0.60)` |
| 103 | `show co_legado neutral at corp_pos(1160, 0.60)` |
| 110 | `scene bg copa_torre_tarde` |
| 111 | `show co_legado neutral at corp_pos(1000, 0.58)` |
| 112 | `show co_dev neutral at corp_pos(620, 0.42)` |
| 134 | `show co_legado thinking at corp_pos(1160, 0.60)` |
| 135 | `show co_dev anota at corp_pos(560, 0.76)` |
| 150 | `scene bg copa_torre_maquina` |
| 151 | `show co_legado neutral at corp_pos(1160, 0.60)` |
| 152 | `show co_dev anota at corp_pos(560, 0.76)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 107 | `co_07_cafe` | `call co_07_tapa from _jc_co_07_tapa` |
| 149 | `co_07_tapa` | `call jc_tapa_jogo from _jc_co_07_tapa_jogo` |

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
| `co_08_casa_sem2` · linha 60 | Tombado pelo patrimônio. Ninguém mexe. | `add_friendship_point("co_dev", 1)` |
| `co_08_casa_sem2` · linha 64 | Encaminho ao [NOME_CO_LEGADO] pedindo a história completa. | `add_friendship_point("co_legado", 1)`; `call mensagem_recebida_entrada("co_legado") from _feedback_co_08_casa_sem2_60` |
| `co_08_casa_sem2` · linha 76 | Não respondo hoje. | Resposta: "{i}A foto arranca uma risada. Você deixa o celular na mesa e decide responder na segunda.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 8 | `co_08_casa_sem2` | `if im_retorno_apresentado(2)` |
| 14 | `co_08_casa_sem2` | `else` |
| 25 | `co_08_casa_sem2` | `if not im_retorno_apresentado(2)` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_home_dreamy fadein 1.5` |
| 11 | `scene bg quarto_noite` |
| 17 | `play music music_streets_focused fadein 1.0` |
| 18 | `scene bg transito_noite` |
| 21 | `play sound "audio/effects/bus.ogg"` |
| 27 | `call cenario_chegada("republica", forcar=True) from _co_s2_casa_legada` |
| 29 | `play music music_home_dreamy fadein 1.5` |
| 30 | `scene bg quarto_noite` |
| 34 | `scene bg quarto_noite_mesa` |
| 46 | `scene bg quarto_noite` |
| 51 | `show co_dev portrait at retrato_remoto` |
| 68 | `show co_legado portrait at retrato_remoto` |
| 97 | `scene black` |
| 98 | `show ultima_imagem co_2` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 27 | `co_08_casa_sem2` | `call cenario_chegada("republica", forcar=True) from _co_s2_casa_legada` |
| 43 | `co_08_casa_sem2` | `call screen av_documento_tela(anotacoes_documento("co_doc_anotacoes_sem2"))` |
| 50 | `co_08_casa_sem2` | `call mensagem_recebida_entrada("co_dev") from _feedback_co_08_casa_sem2_44` |
| 67 | `co_08_casa_sem2` | `call mensagem_recebida_entrada("co_legado") from _feedback_co_08_casa_sem2_60` |
| 84 | `co_08_casa_sem2` | `call momento_mudei_de_numero from _momento_numero_corporativo` |
| 87 | `co_08_casa_sem2` | `call screen contacts_screen` |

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
| `co_09_historias` · linha 86 | A pessoa solicitante deve receber atendimento de qualidade. | `co_erro("co_ok_criterio")` |
| `co_09_historias` · linha 89 | O atendente deve conseguir clicar no botão Resolver. | `co_erro("co_ok_criterio")` |
| `co_09_historias` · linha 92 | Dado um chamado Em atendimento, quando o suporte registra a solução e muda para Resolvido, a consulta do solicitante mostra Resolvido e o texto registrado. | `co_acerto("co_ok_criterio")` |
| `co_09_historias` · `if not co_ok_criterio` · linha 101 | Registrar a situação inicial, a ação e o resultado que o solicitante confere. | Resposta: co_mentora "Então fica assim: dado um chamado Em atendimento, quando o suporte registra a solução e muda para Resolvido, a consulta mostra Resolvido e o texto registrado." |
| `co_09_historias` · linha 117 | Preencho automaticamente com 'Resolvido', para não atrasar o atendimento. | `co_erro("co_ok_caso_limite")` |
| `co_09_historias` · linha 120 | Proponho manter Em atendimento e orientar o preenchimento, e confirmo com a [NOME_CO_SUPERVISORA]. | `co_acerto("co_ok_caso_limite")` |
| `co_09_historias` · linha 124 | Mudo o estado e o atendente explica depois por telefone. | `co_erro("co_ok_caso_limite")` |
| `co_09_historias` · `if not co_ok_caso_limite` · linha 132 | Descrição vazia mantém Em atendimento e mostra uma orientação. Confirmar com a dona da regra. | Resposta: co_mentora "Agora sim. O caso fica escrito, todo mundo sabe o que a tela vai fazer, e a [NOME_CO_SUPERVISORA] confirma, porque é a equipe dela que vai preencher." |
| `co_09_historias` · linha 181 | Ainda não. Me ajuda a revisar os critérios? Assim você coda uma vez só. | `add_friendship_point("co_dev", 1)` |
| `co_09_historias` · linha 186 | Vamos perguntar à [NOME_CO_MENTORA] o que falta. | `add_friendship_point("co_mentora", 1)` |
| `co_09_historias` · linha 191 | Manda ver. | Resposta: co_dev "Bora!" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 97 | `co_09_historias` | `if not co_ok_criterio` |
| 128 | `co_09_historias` | `if not co_ok_caso_limite` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_1 fadein 1.0` |
| 11 | `scene bg compasso_escritorio_manha_ocupado` |
| 15 | `scene bg compasso_escritorio_janela_manha` |
| 16 | `show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)` |
| 26 | `show expression "images/artifacts/co_sgc_legado.png" as tela_sgc at corp_artefato zorder 45` |
| 39 | `show co_dev neutral at corp_chega(1215, 0.56)` |
| 51 | `show co_dev mesa_thinking at corp_mesa(1215, 225, 0.32)` |
| 66 | `show co_mentora mesa_thinking at corp_mesa(740, 235, 0.34)` |
| 68 | `show co_dev mesa_neutral at corp_mesa(1215, 225, 0.32)` |
| 72 | `show co_dev mesa_thinking at corp_mesa(1215, 225, 0.32)` |
| 75 | `show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)` |
| 81 | `show co_mentora mesa_thinking at corp_mesa(740, 235, 0.34)` |
| 94 | `show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)` |
| 102 | `show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)` |
| 106 | `show co_dev mesa_thinking at corp_mesa(1215, 225, 0.32)` |
| 122 | `show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)` |
| 133 | `show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)` |
| 136 | `show co_mentora mesa_serious at corp_mesa(740, 235, 0.34)` |
| 140 | `show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)` |
| 150 | `scene bg compasso_escritorio_telas_tarde` |
| 156 | `show co_dev mesa_neutral at corp_mesa(1000, 375, 0.44)` |
| 169 | `show co_mentora neutral at corp_pos(660, 0.56)` |
| 174 | `show co_dev mesa_thinking at corp_mesa(1000, 375, 0.44)` |
| 183 | `show co_dev mesa_neutral at corp_mesa(1000, 375, 0.44)` |
| 192 | `show co_dev mesa_neutral at corp_mesa(1000, 375, 0.44)` |
| 194 | `show co_mentora serious at corp_pos(660, 0.56)` |
| 203 | `scene bg compasso_escritorio_quadro_tarde` |
| 204 | `show quadro_corp historias at corp_tela` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 48 | `co_09_historias` | `call screen av_documento_tela(anotacoes_documento("co_doc_casos_uso"))` |
| 71 | `co_09_historias` | `call amb_atividade("co_amb_termo") from _amb_co09` |
| 113 | `co_09_historias` | `call pista_lembrar("co_p_vazio") from _pl_co09_caso_limite` |
| 198 | `co_09_historias` | `call joice_cel_co_s3 from _jc_gancho_co_s3` |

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
| `co_10_almoco` · linha 31 | Com [NOME_CO_LEGADO] e [NOME_CO_QUALIDADE], perto da janela. | `add_friendship_point("co_legado", 1)`; `add_friendship_point("co_qualidade", 1)`; `co_almoco_mesa = "jorge_ingrid"` |
| `co_10_almoco` · linha 35 | Com [NOME_CO_MENTORA] e [NOME_CO_DEV], na mesa do meio. | `add_friendship_point("co_mentora", 1)`; `add_friendship_point("co_dev", 1)`; `co_almoco_mesa = "valeria_kaua"` |
| `co_10_almoco` · `if co_almoco_mesa == "jorge_ingrid"` · linha 58 | [NOME_CO_QUALIDADE], qual foi o pior incidente que você já viu? | `add_friendship_point("co_qualidade", 1)` |
| `co_10_almoco` · `if co_almoco_mesa == "jorge_ingrid"` · linha 64 | [NOME_CO_LEGADO], você vai sentir falta daqui? | `add_friendship_point("co_legado", 1)`; `corp_foco("co_legado", 1.20, t=2.6, desfoque=4.0)`; `cam25_sai()` |
| `co_10_almoco` · `if co_almoco_mesa == "jorge_ingrid"` · linha 72 | O que é um post-mortem sem culpados? | Resposta: co_qualidade "É a reunião que a gente faz depois de um incidente. Conta o que aconteceu, hora a hora, e procura o que falhou no processo, em vez de procurar um culpado." |
| `co_10_almoco` · `else` · linha 89 | [NOME_CO_MENTORA], como você saiu da central para a TI? | `add_friendship_point("co_mentora", 1)`; `corp_foco("co_mentora", 1.16, t=2.2)`; `cam25_sai()` |
| `co_10_almoco` · `else` · linha 96 | [NOME_CO_DEV], o que você estuda fora do trabalho? | `add_friendship_point("co_dev", 1)`; `corp_foco("co_dev", 1.14)`; `corp_foco("co_mentora", 1.14)`; `cam25_sai()` |
| `co_10_almoco` · `else` · linha 105 | Como vocês decidem o que entra numa versão? | Resposta: co_mentora "Primeiro a gente olha o que resolve o problema de quem sofre com ele. Depois, o que cabe no tempo que a equipe tem de verdade." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 40 | `co_10_almoco` | `if co_almoco_mesa == "jorge_ingrid"` |
| 76 | `co_10_almoco` | `else` |
| 123 | `co_10_almoco` | `if get_friendship_point("co_legado") >= 4` |
| 126 | `co_10_almoco` | `else` |
| 132 | `co_10_almoco` | `if get_friendship_point("co_qualidade") >= 4` |
| 134 | `co_10_almoco` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_coffee_break_friendly fadein 1.0` |
| 14 | `scene bg refeitorio_torre_tarde_ocupado` |
| 20 | `show co_legado neutral at corp_pos(1330, 0.33)` |
| 21 | `show co_qualidade neutral at corp_pos(1215, 0.36)` |
| 22 | `show co_mentora neutral at corp_pos(560, 0.52)` |
| 23 | `show co_dev neutral at corp_pos(790, 0.47)` |
| 42 | `scene bg refeitorio_torre_mesa` |
| 43 | `show co_legado mesa_neutral at corp_mesa(1390, 185, 0.36)` |
| 44 | `show co_qualidade mesa_neutral at corp_mesa(700, 215, 0.36)` |
| 60 | `show co_qualidade mesa_serious at corp_mesa(700, 215, 0.36)` |
| 66 | `show co_legado mesa_thinking at corp_mesa(1390, 185, 0.36)` |
| 78 | `scene bg refeitorio_torre_mesa_meio` |
| 79 | `show co_mentora mesa_neutral at corp_mesa(560, 195, 0.34)` |
| 80 | `show co_dev mesa_neutral at corp_mesa(1180, 200, 0.37)` |
| 98 | `show co_dev mesa_thinking at corp_mesa(1180, 200, 0.37)` |
| 117 | `scene bg compasso_escritorio_tarde_ocupado` |
| 121 | `show co_legado neutral at corp_chega(820, 0.58)` |
| 129 | `show co_qualidade neutral at corp_pos(1120, 0.44)` |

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
| `co_11_inspecao` · linha 43 | Faltam as condições: quem pode reabrir, até quando, se o motivo é obrigatório e o que acontece com a solução anterior. | `co_acerto("co_ok_insp_ausente")` |
| `co_11_inspecao` · linha 47 | Está completo. O desenvolvedor decide os detalhes. | `co_erro("co_ok_insp_ausente")` |
| `co_11_inspecao` · linha 50 | O problema é o verbo: troque 'pode' por 'deve'. | `co_erro("co_ok_insp_ausente")` |
| `co_11_inspecao` · `if not co_ok_insp_ausente` · linha 58 | Quem pode reabrir, até quando, se precisa informar o motivo e o que acontece com a solução anterior. | Resposta: co_qualidade "São essas. O que a gente deixar em branco, quem pegar o código vai ter que decidir na pressa. Anota aí." |
| `co_11_inspecao` · linha 70 | Trocar por 'deve ser muito rápida e eficiente'. | `co_erro("co_ok_insp_ambiguo")` |
| `co_11_inspecao` · linha 73 | Tirar o requisito. Desempenho é problema da infraestrutura. | `co_erro("co_ok_insp_ambiguo")` |
| `co_11_inspecao` · linha 76 | Definir tempo, percentual, carga e horário do pico, como fizemos na classificação. | `co_acerto("co_ok_insp_ambiguo")` |
| `co_11_inspecao` · `if not co_ok_insp_ambiguo` · linha 85 | 'Rápida' e 'pico': até 3 s para 95% das consultas, com 1.500 usuários simultâneos no pico das 9h. | Resposta: co_qualidade "Pronto. Ambiguidade a gente resolve assim, com um número que a [NOME_CO_SUPERVISORA] e o [NOME_CO_DEV] leem igual." |
| `co_11_inspecao` · linha 103 | Suspender a RN-07 até que todo chamado tenha uma descrição escrita por uma pessoa. | `co_erro("co_ok_insp_inconsistente")` |
| `co_11_inspecao` · linha 106 | Apontar o conflito e levar a decisão à [NOME_CO_SUPERVISORA], dona da regra, com uma proposta. | `co_acerto("co_ok_insp_inconsistente")` |
| `co_11_inspecao` · linha 110 | Manter as duas e deixar cada rotina conferir só a sua regra. | `co_erro("co_ok_insp_inconsistente")` |
| `co_11_inspecao` · `if not co_ok_insp_inconsistente` · linha 118 | Quem é dona do processo: a [NOME_CO_SUPERVISORA]. | Resposta: co_qualidade "Ela mesma. A gente mostra o conflito e leva uma proposta, mas quem decide é quem responde pela central." |
| `co_11_inspecao` · linha 200 | Agradeço o olhar crítico. Achei coisa que eu não veria por conta própria. | `add_friendship_point("co_qualidade", 1)` |
| `co_11_inspecao` · linha 203 | Sinto insegurança com tanto detalhe. Será que um dia acerto tudo? | `add_friendship_point("co_mentora", 1)`; `corp_foco("co_mentora", 1.16, t=2.0, desfoque=4.0)` |
| `co_11_inspecao` · linha 208 | Acho cansativo, mas entendo o motivo. | Resposta: co_qualidade "É cansativo mesmo. Mas um defeito achado no papel custa uma conversa. No código, custa uma RFC." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 54 | `co_11_inspecao` | `if not co_ok_insp_ausente` |
| 81 | `co_11_inspecao` | `if not co_ok_insp_ambiguo` |
| 90 | `co_11_inspecao` | `if amb_resultados.get("co_amb_termo", {}).get("concluido")` |
| 114 | `co_11_inspecao` | `if not co_ok_insp_inconsistente` |
| 179 | `co_11_inspecao` | `if co_escrita_status == "rascunho"` |
| 181 | `co_11_inspecao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 7 | `$ rw_audio_direct("social")` |
| 11 | `play music music_office_focused_2 fadein 1.0` |
| 12 | `scene bg compasso_escritorio_tarde_ocupado` |
| 19 | `scene bg compasso_escritorio_janela_tarde` |
| 20 | `show co_qualidade neutral at corp_pos(1240, 0.62)` |
| 23 | `show co_mentora mesa_neutral at corp_mesa(720, 225, 0.34)` |
| 29 | `show co_qualidade thinking at corp_pos(1240, 0.62)` |
| 30 | `$ rw_audio_direct("foco")` |
| 45 | `show co_qualidade neutral at corp_pos(1240, 0.62)` |
| 59 | `show co_qualidade neutral at corp_pos(1240, 0.62)` |
| 78 | `show co_qualidade neutral at corp_pos(1240, 0.62)` |
| 86 | `show co_qualidade neutral at corp_pos(1240, 0.62)` |
| 94 | `show co_qualidade serious at corp_pos(1240, 0.62)` |
| 108 | `show co_qualidade neutral at corp_pos(1240, 0.62)` |
| 119 | `show co_qualidade neutral at corp_pos(1240, 0.62)` |
| 130 | `show co_supervisora portrait at retrato_remoto` |
| 138 | `show co_mentora mesa_neutral at corp_mesa(585, 225, 0.34)` |
| 139 | `show co_qualidade neutral at corp_pos(1480, 0.62)` |
| 147 | `show co_qualidade thinking at corp_pos(1480, 0.62)` |
| 148 | `$ rw_audio_direct("social")` |
| 160 | `show co_mentora mesa_neutral at corp_mesa(585, 225, 0.34)` |
| 173 | `scene bg compasso_escritorio_janela_poente` |
| 174 | `show co_mentora mesa_neutral at corp_mesa(720, 225, 0.34)` |
| 175 | `show co_qualidade neutral at corp_pos(1240, 0.62)` |
| 187 | `scene bg compasso_escritorio_janela_noite` |
| 190 | `show co_mentora neutral at corp_pos(700, 0.60)` |
| 191 | `show co_qualidade mesa_neutral at corp_mesa(1200, 225, 0.33)` |
| 205 | `show co_mentora serious at corp_pos(700, 0.60)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 35 | `co_11_inspecao` | `call screen av_documento_tela(checklist_outra_rota("corporativo"))` |
| 129 | `co_11_inspecao` | `call mensagem_recebida_entrada("co_supervisora") from _feedback_co_11_inspecao_118` |
| 144 | `co_11_inspecao` | `call vn_reacao_corporativo from _vn_corporativo_regra` |
| 169 | `co_11_inspecao` | `call exercicio_escrita("co_reabrir", _("A pessoa solicitante precisa reabrir um chamado resolvido quando a solução falhar. Ela deve informar o motivo; o chamado volta a Em atendimento e preserva a solução anterior no histórico."))` |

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
| `co_12_casa_sem3` · linha 65 | Quem são os outros da foto? | `add_friendship_point("co_legado", 1)` |
| `co_12_casa_sem3` · linha 69 | Dá para colocar essa foto no wiki do SGC? | `add_friendship_point("co_qualidade", 1)`; `call mensagem_recebida_entrada("co_qualidade") from _feedback_co_12_casa_sem3_53` |
| `co_12_casa_sem3` · linha 76 | Curtir a foto. | Resposta: "{i}Você deixa um coração na foto. [NOME_CO_LEGADO] responde com um polegar e mais nada, como bom veterano.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 8 | `co_12_casa_sem3` | `if im_retorno_apresentado(3)` |
| 14 | `co_12_casa_sem3` | `if co_escrita_status == "rascunho"` |
| 16 | `co_12_casa_sem3` | `else` |
| 18 | `co_12_casa_sem3` | `else` |
| 26 | `co_12_casa_sem3` | `if co_escrita_status == "rascunho"` |
| 29 | `co_12_casa_sem3` | `if co_escrita_status == "rascunho"` |
| 33 | `co_12_casa_sem3` | `else` |
| 36 | `co_12_casa_sem3` | `if im_retorno_apresentado(3)` |
| 39 | `co_12_casa_sem3` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `play music music_home_reflecting fadein 1.5` |
| 12 | `scene bg quarto_noite` |
| 21 | `play music music_streets_focused fadein 1.0` |
| 22 | `scene bg transito_noite` |
| 42 | `play music music_home_reflecting fadein 1.5` |
| 43 | `scene bg quarto_noite` |
| 48 | `scene bg quarto_noite_mesa` |
| 58 | `show co_legado portrait at retrato_remoto` |
| 73 | `show co_qualidade portrait at retrato_remoto` |
| 89 | `scene black` |
| 90 | `show ultima_imagem co_3` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 57 | `co_12_casa_sem3` | `call mensagem_recebida_entrada("co_legado") from _feedback_co_12_casa_sem3_39` |
| 72 | `co_12_casa_sem3` | `call mensagem_recebida_entrada("co_qualidade") from _feedback_co_12_casa_sem3_53` |
| 85 | `co_12_casa_sem3` | `call presenca_elenco_conversa(3) from _presenca_corporativo_s3` |
| 86 | `co_12_casa_sem3` | `call screen contacts_screen` |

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
| `co_13_arquitetura` · linha 46 | Construir o Compasso dentro do SGC, acrescentando telas no JSF antigo. | `co_erro("co_ok_arquitetura")` |
| `co_13_arquitetura` · linha 52 | Construir o Compasso ao lado do SGC, atrás de uma camada que traduz os dados, e assumir uma função por vez. | `co_acerto("co_ok_arquitetura")` |
| `co_13_arquitetura` · linha 57 | Reescrever tudo em microsserviços e desligar o SGC num grande dia de virada. | `co_erro("co_ok_arquitetura")` |
| `co_13_arquitetura` · `if not co_ok_arquitetura` · linha 67 | Uma parte por vez, ao lado do sistema velho, com um tradutor no meio. | Resposta: co_legado "Isso. Lembra da figueira mata-pau? Agora tem nome técnico: estrangulamento." |
| `co_13_arquitetura` · linha 107 | Gravar num arquivo de log no servidor. | `co_erro("co_ok_auditoria")` |
| `co_13_arquitetura` · linha 113 | Uma coluna "última alteração" na tabela de chamados. | `co_erro("co_ok_auditoria")` |
| `co_13_arquitetura` · linha 117 | Uma tabela de histórico só de inclusão: quem, perfil, quando, ação, valor anterior e novo. Ninguém altera nem apaga. | `co_acerto("co_ok_auditoria")` |
| `co_13_arquitetura` · `if not co_ok_auditoria` · linha 126 | Cada mudança, com autor e horário, sem possibilidade de edição. | Resposta: co_qualidade "Então é uma tabela de histórico só de inclusão, com quem fez, o perfil, quando, a ação, o valor anterior e o novo." |
| `co_13_arquitetura` · linha 148 | "Sua ideia de serviços pode ser o destino. O estrangulamento é o caminho até lá." | `add_friendship_point("co_dev", 1)` |
| `co_13_arquitetura` · linha 153 | "[NOME_CO_LEGADO], valeu por mostrar as dependências antes de a gente começar." | `add_friendship_point("co_legado", 1)`; `corp_foco("co_legado", 1.18)`; `corp_foco("co_legado", 1.14)` |
| `co_13_arquitetura` · linha 159 | Deixar o assunto morrer e voltar para a mesa. | Resposta: co_dev "Tá. Bora almoçar, que eu tô com fome de microsserviço." |
| `co_13_arquitetura` · linha 198 | Incluir o WhatsApp e manter o prazo sem falar de capacidade. | `co_negociacao_sem_atalho = False`; `corp_foco("co_solicitante", 1.14)`; `cam25_sai()`; `jump .negociar` |
| `co_13_arquitetura` · linha 206 | Entregar consulta e bloqueio primeiro. Investigar o WhatsApp na próxima rodada, sem data. | `co_negociacao_opcao = "base_primeiro"`; `co_negociacao_acordo = __("Entregar primeiro a consulta e o bloqueio sem descrição para todos. {solicitante} e {dev} investigam o aviso por WhatsApp na próxima rodada, antes de estimar uma data.").format(solicitante=NOME_CO_SOLICITANTE, dev=NOME_CO_DEV)` |
| `co_13_arquitetura` · linha 211 | Recusar porque o escopo já foi escrito. | `co_negociacao_sem_atalho = False`; `jump .negociar` |
| `co_13_arquitetura` · linha 217 | Investigar o WhatsApp agora e renegociar a data de liberação. | `co_negociacao_opcao = "investigar_agora"`; `co_negociacao_acordo = __("{dev} investiga agora o aviso por WhatsApp. Na janela da semana 8, o Compasso entra para a central e para o piloto da equipe de {solicitante}; a liberação para todos fica para a janela seguinte, preservando a consulta e o bloqueio.").format(solicitante=NOME_CO_SOLICITANTE, dev=NOME_CO_DEV)` |
| `co_13_arquitetura` · linha 228 | Rever o acordo | `jump .negociar` |
| `co_13_arquitetura` · linha 230 | Confirmar com os dois | `co_negociacao_completa = True`; `corp_foco("co_solicitante", 1.12)`; `corp_foco("co_dev", 1.12)`; `co_conceder("co_conq_acordo")`; `cam25_sai(0)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 63 | `co_13_arquitetura` | `if not co_ok_arquitetura` |
| 122 | `co_13_arquitetura` | `if not co_ok_auditoria` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `play music music_office_concentrated_2 fadein 1.0` |
| 12 | `scene bg torre_reuniao_dia` |
| 18 | `show co_dev neutral at corp_pos(730, 0.62)` |
| 25 | `scene bg torre_reuniao_ilha` |
| 26 | `show co_dev neutral at corp_ponta(730)` |
| 27 | `show co_qualidade ilha_neutral at corp_tela` |
| 28 | `show co_legado ilha_thinking at corp_tela` |
| 37 | `show co_mentora neutral at corp_ponta(1030)` |
| 48 | `show co_qualidade ilha_serious at corp_tela` |
| 51 | `show co_qualidade ilha_neutral at corp_tela` |
| 54 | `show co_legado ilha_neutral at corp_tela` |
| 59 | `show co_legado ilha_serious at corp_tela` |
| 68 | `show co_legado ilha_neutral at corp_tela` |
| 72 | `show co_dev thinking at corp_ponta(730)` |
| 88 | `scene bg torre_reuniao_dia` |
| 90 | `show expression "images/artifacts/co_farol_arquitetura.png" as co_diagrama at artefato_tela` |
| 97 | `show co_qualidade thinking at corp_pos(800, 0.62)` |
| 109 | `show co_legado serious at corp_pos(430, 0.52)` |
| 139 | `show co_dev serious at corp_pos(820, 0.64)` |
| 140 | `show co_legado neutral at corp_pos(430, 0.52)` |
| 150 | `show co_dev neutral at corp_pos(820, 0.64)` |
| 170 | `scene bg compasso_escritorio_tarde_ocupado` |
| 172 | `scene bg compasso_escritorio_telas_tarde` |
| 173 | `show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)` |
| 177 | `show co_solicitante neutral at corp_chega(640, 0.57)` |
| 183 | `show co_dev mesa_thinking at corp_mesa(1000, 230, 0.44)` |
| 188 | `show co_solicitante thinking at corp_pos(640, 0.57)` |
| 232 | `show co_solicitante neutral at corp_pos(640, 0.57)` |
| 235 | `show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)` |
| 242 | `scene bg compasso_escritorio_telas_poente` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 250 | `co_13_arquitetura` | `call screen av_documento_tela(notebook_documento("co_doc_arquitetura_visual"))` |
| 252 | `co_13_arquitetura` | `call joice_cel_co_s4 from _jc_gancho_co_s4` |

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
| `co_14_comemoracao` · linha 32 | Ajudar o [NOME_CO_DEV] com o bolo: a tela do SGC em papel de arroz. | `add_friendship_point("co_dev", 1)`; `co_contribuicao_festa = "bolo"` |
| `co_14_comemoracao` · linha 37 | Ajudar a [NOME_CO_MENTORA] com a vaquinha para uma caneca nova. | `add_friendship_point("co_mentora", 1)`; `co_contribuicao_festa = "vaquinha"` |
| `co_14_comemoracao` · linha 42 | Ajudar a [NOME_CO_QUALIDADE] a circular um cartão coletivo pela central. | `add_friendship_point("co_qualidade", 1)`; `co_contribuicao_festa = "cartao"` |
| `co_14_comemoracao` · linha 104 | "Um wiki 'Causos do SGC': o [NOME_CO_LEGADO] conta, a gente grava e registra." | `add_friendship_point("co_legado", 1)`; `co_homenagem_jorge = "wiki"`; `corp_foco("co_legado", 1.18, t=2.4, desfoque=4.0)`; `corp_foco("co_qualidade", 1.12)`; `co_conceder("co_conq_memoria")`; `cam25_sai()` |
| `co_14_comemoracao` · linha 119 | "Um brinde ao [NOME_CO_LEGADO] e um agradecimento de toda a equipe." | `add_friendship_point("co_legado", 1)`; `co_homenagem_jorge = "brinde"`; `corp_foco("co_legado", 1.16, t=2.4)`; `cam25_sai()` |
| `co_14_comemoracao` · linha 127 | "E agora a Tia Neide se aposenta junto?" | `co_homenagem_jorge = "piada"`; `corp_foco("co_legado", 1.14)`; `cam25_sai()` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 92 | `co_14_comemoracao` | `if jc_feitos.get("tapa")` |
| 99 | `co_14_comemoracao` | `if mentoria_passos.get("corporativo", 0) >= 2` |
| 107 | `co_14_comemoracao` | `if get_friendship_point("co_legado") >= 5` |
| 116 | `co_14_comemoracao` | `else` |
| 135 | `co_14_comemoracao` | `if co_contribuicao_festa == "vaquinha"` |
| 137 | `co_14_comemoracao` | `elif co_contribuicao_festa == "cartao"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_relaxed fadein 1.0` |
| 11 | `scene bg compasso_escritorio_tarde_ocupado` |
| 16 | `show co_mentora thinking at corp_pos(620, 0.70)` |
| 20 | `show co_dev neutral at corp_pos(1190, 0.56)` |
| 24 | `show co_qualidade neutral at corp_chega(930, 0.50) behind co_mentora, co_dev` |
| 54 | `scene bg compasso_escritorio_festa` |
| 56 | `$ cg_mostrar("c2")` |
| 59 | `show co_legado thinking at corp_chega(760, 0.44)` |
| 63 | `scene bg compasso_escritorio_festa_bolo` |
| 64 | `show co_legado neutral at corp_pos(700, 0.66)` |
| 73 | `show co_legado serious at corp_pos(700, 0.66)` |
| 78 | `$ rw_audio_direct("silencio")` |
| 82 | `show co_qualidade thinking at corp_pos(1010, 0.54)` |
| 86 | `show co_mentora serious at corp_pos(300, 0.80)` |
| 108 | `show co_legado neutral at corp_pos(700, 0.66)` |
| 139 | `show co_dev neutral at corp_chega(1560, 0.58) behind co_mentora, co_legado, co_qualidade` |
| 140 | `$ rw_audio_direct("celebracao")` |
| 155 | `play music music_home_dreamy fadein 1.0` |
| 156 | `scene bg quarto_noite` |
| 168 | `scene black` |
| 169 | `show ultima_imagem co_4` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 80 | `co_14_comemoracao` | `call pausa_de_conversa from _co_14_pausa` |
| 166 | `co_14_comemoracao` | `call screen contacts_screen` |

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
| `co_15_gestao` · linha 76 | Registrar uma RFC normal: o que muda, impacto, janela de sábado, testes de regressão, plano de rollback e responsáveis. | `co_acerto("co_ok_cab")` |
| `co_15_gestao` · linha 80 | Pedir como mudança emergencial, para não esperar a reunião de quinta. | `co_erro("co_ok_cab")` |
| `co_15_gestao` · linha 85 | Publicar numa terça às 15h, com a equipe toda aqui, e avisar a central por e-mail, já que o módulo é separado. | `co_erro("co_ok_cab")` |
| `co_15_gestao` · `if not co_ok_cab` · linha 95 | O que muda, o impacto, quando, como testamos e como voltamos. | Resposta: co_qualidade "Então é uma RFC normal, com a janela de sábado, os testes de regressão, o plano de rollback e quem responde por cada passo." |
| `co_15_gestao` · linha 121 | Deixar o [NOME_CO_LEGADO] de sobreaviso. Ele resolve se der problema. | `co_erro("co_ok_risco")` |
| `co_15_gestao` · linha 125 | Ensaiar a carga numa cópia de produção, definir um critério de parada e testar o script de reversão. | `co_acerto("co_ok_risco")` |
| `co_15_gestao` · linha 130 | Rodar a carga direto na janela. O script funcionou com 50 chamados de teste. | `co_erro("co_ok_risco")` |
| `co_15_gestao` · `if not co_ok_risco` · linha 139 | Ensaiar com dados reais e combinar quando parar e como voltar. | Resposta: co_legado "Isso. A gente ensaia numa cópia de produção, combina o critério de parada e testa o script de reversão." |
| `co_15_gestao` · linha 154 | "Eu fico com você no ensaio." | `co_ensaio_papel = "ensaio"`; `add_friendship_point("co_qualidade", 1)`; `energia_gastar(2, _("ensaio de quarta até tarde"))`; `im_hora_extra_somar(30)` |
| `co_15_gestao` · linha 160 | "Reviso o roteiro de rollback com o [NOME_CO_LEGADO]." | `co_ensaio_papel = "rollback"`; `add_friendship_point("co_legado", 1)`; `energia_gastar(1, _("revisão do rollback depois do expediente"))` |
| `co_15_gestao` · linha 165 | "Vou descansar. Tenho prova na quinta." | `co_ensaio_papel = "descanso"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 33 | `co_15_gestao` | `if co_negociacao_opcao == "investigar_agora"` |
| 38 | `co_15_gestao` | `else` |
| 55 | `co_15_gestao` | `if co_plano_cobertura == 2` |
| 59 | `co_15_gestao` | `else` |
| 60 | `co_15_gestao` | `if co_plano_cobertura == 1 and 0 in co_plano_selecionados` |
| 62 | `co_15_gestao` | `elif co_plano_cobertura == 1` |
| 64 | `co_15_gestao` | `else` |
| 91 | `co_15_gestao` | `if not co_ok_cab` |
| 135 | `co_15_gestao` | `if not co_ok_risco` |
| 146 | `co_15_gestao` | `if energia_cansaco()` |
| 204 | `co_15_gestao` | `if co_ok_risco` |
| 206 | `co_15_gestao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `play music music_office_focused fadein 1.0` |
| 12 | `scene bg torre_reuniao_dia` |
| 17 | `show co_mentora neutral at corp_pos(700, 0.62)` |
| 21 | `scene bg torre_reuniao_mesa` |
| 22 | `show co_mentora neutral at torre_mesa_de_pe` |
| 23 | `show co_qualidade mesa_serious at corp_mesa(1500, 190, 0.48)` |
| 29 | `show co_dev mesa_thinking at corp_mesa(930, 270, 0.33)` |
| 40 | `show co_dev mesa_neutral at corp_mesa(930, 270, 0.33)` |
| 69 | `show co_qualidade mesa_thinking at corp_mesa(1500, 190, 0.48)` |
| 82 | `show co_qualidade mesa_serious at corp_mesa(1500, 190, 0.48)` |
| 87 | `show co_qualidade mesa_serious at corp_mesa(1500, 190, 0.48)` |
| 96 | `show co_qualidade mesa_neutral at corp_mesa(1500, 190, 0.48)` |
| 104 | `scene bg torre_reuniao_ilha` |
| 105 | `show co_mentora thinking at corp_ponta(900)` |
| 106 | `show co_qualidade ilha_neutral at corp_tela` |
| 107 | `show co_legado ilha_serious at corp_tela` |
| 127 | `show co_legado ilha_neutral at corp_tela` |
| 140 | `show co_legado ilha_neutral at corp_tela` |
| 175 | `scene bg compasso_escritorio_tarde_ocupado` |
| 181 | `show expression "images/artifacts/co_farol_arquitetura.png" as co_diagrama at artefato_tela` |
| 186 | `scene bg compasso_escritorio_janela_tarde` |
| 187 | `show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)` |
| 200 | `scene bg compasso_escritorio_noite` |
| 212 | `scene bg compasso_escritorio_tarde_ocupado` |
| 222 | `scene black` |
| 223 | `show ultima_imagem co_5` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 50 | `co_15_gestao` | `call atividade_planejamento("co_plano", CO_PLANO_ITENS, [0, 1], capacidade=2)` |
| 117 | `co_15_gestao` | `call pista_lembrar("co_p_acentos") from _pl_co15_risco` |
| 196 | `co_15_gestao` | `call evolucao_kaua_salao from _co15_kaua_salao` |
| 210 | `co_15_gestao` | `call co_ensaio_registro from _co15_ensaio_registro` |
| 217 | `co_15_gestao` | `call joice_cel_co_s5 from _jc_gancho_co_s5` |
| 220 | `co_15_gestao` | `call im_intermissao(5) from _im_corporativo_s5` |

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
| `co_16_codificacao` · linha 49 | Aproveitar e refatorar a tela de fechamento do SGC, que é confusa. | `co_erro("co_ok_abordagem")` |
| `co_16_codificacao` · linha 55 | Escrever primeiro testes de caracterização do que o SGC faz hoje, inclusive a rotina das 72 h, e depois fazer a mudança pequena na camada. | `co_acerto("co_ok_abordagem")` |
| `co_16_codificacao` · linha 61 | Copiar a consulta SQL do relatório antigo para ganhar tempo. | `co_erro("co_ok_abordagem")` |
| `co_16_codificacao` · `if not co_ok_abordagem` · linha 73 | Testes que mostram o comportamento atual, inclusive a rotina das 72 h. Depois, a mudança pequena na camada. | Resposta: co_legado "Agora sim. Teste de caracterização registra o que o código faz hoje, mesmo que esteja errado." |
| `co_16_codificacao` · `if pista_tem("co_p_norte")` · linha 100 | Contar o causo do [NOME_CO_LEGADO]: a supervisora de Manaus reclamou disso em 2015 | `pista_usar("co_p_norte")`; `add_friendship_point("co_legado", 0.5)` |
| `co_16_codificacao` · `if pista_tem("co_p_norte")` · linha 109 | Seguir com o [NOME_CO_DEV] | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `co_16_codificacao` · linha 159 | Aprovo: os testes passaram e o [NOME_CO_DEV] tem mais experiência. | `co_erro("co_ok_review")`; `call mensagem_recebida_entrada("co_mentora") from _feedback_co_16_codificacao_147` |
| `co_16_codificacao` · linha 168 | Comento nomes de variáveis e formatação. | `co_erro("co_ok_review")` |
| `co_16_codificacao` · linha 173 | A regra está só na tela. A API também precisa recusar descrição vazia, com um teste para isso. | `co_acerto("co_ok_review")`; `corp_foco("co_dev", 1.16)`; `cam25_sai()` |
| `co_16_codificacao` · `if not co_ok_review` · linha 187 | Pela API da integração. A validação precisa estar no servidor, com um teste que chame a API com descrição vazia. | Resposta: co_dev "Isso! Eu escrevi a regra só onde eu via o botão. Erro meu, sem drama." |
| `co_16_codificacao` · linha 216 | Agradecer e corrigir os dois pontos agora. | `add_friendship_point("co_legado", 1)`; `corp_foco("co_legado", 1.12)` |
| `co_16_codificacao` · linha 222 | Pedir pair ao [NOME_CO_DEV] para o caso dos espaços. | `add_friendship_point("co_dev", 1)`; `corp_foco("co_dev", 1.18, t=1.6)` |
| `co_16_codificacao` · linha 228 | "Mas funciona." | `corp_foco("co_legado", 1.18, t=2.0, desfoque=4.0)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 26 | `co_16_codificacao` | `if energia_cansaco()` |
| 67 | `co_16_codificacao` | `if not co_ok_abordagem` |
| 98 | `co_16_codificacao` | `if pista_tem("co_p_norte")` |
| 132 | `co_16_codificacao` | `if rast_lacuna_achada("co_rast_farol")` |
| 135 | `co_16_codificacao` | `else` |
| 181 | `co_16_codificacao` | `if not co_ok_review` |
| 209 | `co_16_codificacao` | `if "co_p_vazio" in pistas` |
| 256 | `co_16_codificacao` | `if co_negociacao_opcao == "investigar_agora"` |
| 274 | `co_16_codificacao` | `if "corporativo" not in joice_projetos` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_1 fadein 1.0` |
| 11 | `scene bg compasso_escritorio_quadro_manha` |
| 12 | `show quadro_corp equipe_0 at corp_tela` |
| 19 | `show co_legado neutral at corp_pos(1050, 0.66)` |
| 20 | `show co_dev neutral at corp_pos(1460, 0.52)` |
| 33 | `scene bg compasso_escritorio_telas_manha` |
| 34 | `show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)` |
| 40 | `show co_legado thinking at corp_pos(620, 0.58)` |
| 51 | `show co_legado serious at corp_pos(620, 0.58)` |
| 57 | `show co_legado neutral at corp_pos(620, 0.58)` |
| 63 | `show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)` |
| 68 | `show co_legado thinking at corp_pos(620, 0.58)` |
| 74 | `show co_legado neutral at corp_pos(620, 0.58)` |
| 81 | `show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)` |
| 90 | `play sound "audio/effects/teclado.ogg"` |
| 102 | `show co_legado neutral at corp_pos(620, 0.58)` |
| 127 | `show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)` |
| 139 | `scene bg compasso_escritorio_telas_tarde` |
| 142 | `show co_dev mesa_neutral at corp_mesa(1010, 375, 0.44)` |
| 162 | `show co_mentora portrait at retrato_remoto` |
| 175 | `show co_dev mesa_thinking at corp_mesa(1010, 375, 0.44)` |
| 182 | `show co_dev mesa_thinking at corp_mesa(1010, 375, 0.44)` |
| 197 | `scene bg compasso_escritorio_tarde_ocupado` |
| 198 | `show co_dev neutral at corp_pos(1130, 0.42)` |
| 199 | `show co_legado neutral at corp_pos(690, 0.72)` |
| 205 | `show co_legado thinking at corp_pos(690, 0.72)` |
| 218 | `show co_legado neutral at corp_pos(690, 0.72)` |
| 224 | `show co_dev neutral at corp_vai(1080, 0.52)` |
| 229 | `show co_legado serious at corp_pos(690, 0.72)` |
| 234 | `play music music_office_relaxed fadein 1.5` |
| 236 | `scene bg compasso_escritorio_quadro_tarde` |
| 237 | `show quadro_corp equipe_1 at corp_tela` |
| 251 | `show co_legado neutral at corp_pos(1430, 0.54)` |
| 252 | `show co_dev neutral at corp_pos(1040, 0.66)` |
| 277 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 120 | `co_16_codificacao` | `call co_oficina_resolucao from _co16_oficina_resolucao` |
| 121 | `co_16_codificacao` | `call screen artefatos_vivos_tela(rota="corporativo", em_cena=True)` |
| 130 | `co_16_codificacao` | `call rast_atividade("co_rast_farol") from _rast_co16` |
| 131 | `co_16_codificacao` | `call screen av_documento_tela(notebook_documento("co_doc_arquitetura_visual"))` |
| 161 | `co_16_codificacao` | `call mensagem_recebida_entrada("co_mentora") from _feedback_co_16_codificacao_147` |
| 268 | `co_16_codificacao` | `call co_16b_incidente from _co_16b_incidente` |
| 271 | `co_16_codificacao` | `call im_intermissao(6) from _im_corporativo_s6` |
| 272 | `co_16_codificacao` | `call joice_projeto_corporativo from _joice_projeto_corporativo` |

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
| `co_17_testes_seguranca` · linha 62 | Testes negativos por perfil: o atendente tenta abrir a trilha, o solicitante tenta ver chamado de outra pessoa. Os dois recebem acesso negado e a tentativa fica registrada. | `co_acerto("co_ok_rbac")` |
| `co_17_testes_seguranca` · linha 68 | Testar com o usuário administrador, que acessa tudo. | `co_erro("co_ok_rbac")` |
| `co_17_testes_seguranca` · linha 74 | Esconder os botões de quem não tem permissão. | `co_erro("co_ok_rbac")` |
| `co_17_testes_seguranca` · `if not co_ok_rbac` · linha 86 | Entrar com cada perfil e tentar o que ele não pode. O esperado é acesso negado, registrado na trilha. | Resposta: co_qualidade "Isso. No teste de permissão a gente entra e tenta. Já anotei no plano." |
| `co_17_testes_seguranca` · linha 118 | Só os testes do Compasso. O SGC não foi alterado. | `co_erro("co_ok_regressao")` |
| `co_17_testes_seguranca` · linha 123 | Os fluxos do SGC que o Compasso toca: abrir, resolver, a rotina das 72 h e o relatório mensal da diretoria, além dos testes novos. | `co_acerto("co_ok_regressao")` |
| `co_17_testes_seguranca` · linha 129 | Testar manualmente em produção depois da janela. | `co_erro("co_ok_regressao")` |
| `co_17_testes_seguranca` · `if not co_ok_regressao` · linha 140 | Tudo que usa as mesmas tabelas ou a rotina das 72 h: abrir, resolver, a rotina e o relatório mensal, mais os testes novos. | Resposta: co_qualidade "Fechado. Vou registrar essa lista na RFC." |
| `co_17_testes_seguranca` · linha 170 | Registro como vulnerabilidade e levo para [NOME_CO_QUALIDADE] e [NOME_CO_LEGADO], sem procurar culpados. | `co_senha_relato = "registro"`; `add_friendship_point("co_qualidade", 1)` |
| `co_17_testes_seguranca` · linha 176 | Pergunto ao [NOME_CO_LEGADO] como a senha foi parar ali antes de registrar. | `co_senha_relato = "historia"`; `add_friendship_point("co_legado", 1)`; `call mensagem_recebida_entrada("co_legado") from _feedback_co_17_testes_seguranca_161` |
| `co_17_testes_seguranca` · linha 187 | Posto no grupo geral da TI para todo mundo ver. | `co_senha_relato = "grupo"` |
| `co_17_testes_seguranca` · `visível se pista_tem("co_p_senha")` · linha 193 | Mostrar o registro de sexta: o script de build também lê esse arquivo | `pista_usar("co_p_senha")`; `co_senha_relato = "registro"`; `add_friendship_point("co_qualidade", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 80 | `co_17_testes_seguranca` | `if not co_ok_rbac` |
| 101 | `co_17_testes_seguranca` | `if rast_lacuna_achada("co_rast_farol")` |
| 104 | `co_17_testes_seguranca` | `else` |
| 134 | `co_17_testes_seguranca` | `if not co_ok_regressao` |
| 151 | `co_17_testes_seguranca` | `if pista_tem("co_p_senha")` |
| 155 | `co_17_testes_seguranca` | `else` |
| 205 | `co_17_testes_seguranca` | `if "co_p_senha" in pistas_usadas` |
| 300 | `co_17_testes_seguranca` | `if co_ok_cab` |
| 303 | `co_17_testes_seguranca` | `else` |
| 311 | `co_17_testes_seguranca` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `play music music_office_focused_2 fadein 1.0` |
| 12 | `scene bg compasso_escritorio_quadro_manha` |
| 13 | `show quadro_corp testes_0 at corp_tela` |
| 18 | `show co_qualidade quadro at corp_pos(1010, 0.64)` |
| 19 | `show co_dev neutral at corp_pos(1480, 0.50)` |
| 25 | `show quadro_corp testes_1 at corp_tela` |
| 31 | `show co_qualidade neutral at corp_pos(1010, 0.64)` |
| 38 | `scene bg compasso_escritorio_telas_manha` |
| 45 | `scene bg compasso_escritorio_quadro_manha` |
| 46 | `show quadro_corp testes_1 at corp_tela` |
| 47 | `show co_qualidade thinking at corp_pos(1010, 0.64)` |
| 48 | `show co_dev neutral at corp_pos(1480, 0.50)` |
| 64 | `show co_qualidade neutral at corp_pos(1010, 0.64)` |
| 70 | `show co_qualidade serious at corp_pos(1010, 0.64)` |
| 76 | `show co_qualidade serious at corp_pos(1010, 0.64)` |
| 81 | `show co_qualidade thinking at corp_pos(1010, 0.64)` |
| 87 | `show co_qualidade neutral at corp_pos(1010, 0.64)` |
| 120 | `show co_dev serious at corp_pos(1480, 0.50)` |
| 125 | `show co_qualidade neutral at corp_pos(1010, 0.64)` |
| 131 | `show co_qualidade serious at corp_pos(1010, 0.64)` |
| 135 | `show co_qualidade thinking at corp_pos(1010, 0.64)` |
| 141 | `show co_qualidade neutral at corp_pos(1010, 0.64)` |
| 146 | `scene bg compasso_escritorio_telas_manha` |
| 147 | `show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)` |
| 148 | `show co_qualidade neutral at corp_pos(620, 0.58)` |
| 162 | `show co_qualidade serious at corp_pos(620, 0.58)` |
| 173 | `show co_qualidade neutral at corp_pos(620, 0.58)` |
| 180 | `show co_legado portrait at retrato_remoto` |
| 197 | `show co_qualidade neutral at corp_pos(620, 0.58)` |
| 224 | `scene bg central_atendimento_tarde` |
| 232 | `show co_supervisora neutral at corp_pos(870, 0.58)` |
| 233 | `show co_qualidade neutral at corp_pos(1090, 0.50)` |
| 242 | `scene bg central_atendimento_baia` |
| 243 | `show co_supervisora neutral at corp_pos(960, 0.60)` |
| 244 | `show co_qualidade neutral at corp_pos(1190, 0.52)` |
| 245 | `show co_paulo baia at corp_tela` |
| 252 | `show co_neusa baia at corp_tela` |
| 258 | `show co_supervisora thinking at corp_pos(960, 0.60)` |
| 270 | `show co_qualidade neutral at corp_pos(1190, 0.52)` |
| 271 | `show co_supervisora thinking at corp_pos(960, 0.60)` |
| 272 | `show co_neusa baia at corp_tela` |
| 278 | `show co_supervisora neutral at corp_pos(960, 0.60)` |
| 291 | `scene bg compasso_escritorio_manha_ocupado` |
| 296 | `show co_qualidade neutral at corp_chega(700, 0.66)` |
| 297 | `show co_dev neutral at corp_pos(1190, 0.52)` |
| 326 | `scene black` |
| 327 | `show ultima_imagem co_7` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 56 | `co_17_testes_seguranca` | `call pista_lembrar("co_p_botao") from _pl_co17_rbac` |
| 57 | `co_17_testes_seguranca` | `call rast_lembrar("co_rast_farol") from _rl_co17_rbac` |
| 97 | `co_17_testes_seguranca` | `call co_oficina_perfis from _co17_oficina_perfis` |
| 179 | `co_17_testes_seguranca` | `call mensagem_recebida_entrada("co_legado") from _feedback_co_17_testes_seguranca_161` |
| 323 | `co_17_testes_seguranca` | `call im_intermissao(7) from _im_corporativo_s7` |
| 324 | `co_17_testes_seguranca` | `call encontro_kaua from _co17_encontro_kaua` |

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
| `co_18_implantacao_avaliacao` · linha 110 | Corrigir os registros na mão direto no banco de produção. | `co_erro("co_ok_janela")` |
| `co_18_implantacao_avaliacao` · linha 115 | Seguir o plano: reverter só a carga do histórico, que é um passo independente, ligar o Compasso com o que passou nos testes, registrar um problema e reagendar a carga. | `co_acerto("co_ok_janela")`; `corp_foco("co_mentora", 1.16)` |
| `co_18_implantacao_avaliacao` · linha 122 | Seguir assim. Quase ninguém consulta chamado antigo. | `co_erro("co_ok_janela")` |
| `co_18_implantacao_avaliacao` · `if not co_ok_janela` · linha 136 | Passou do critério de parada: volta o passo 4, segue o resto e registra o problema. | Resposta: co_mentora "Isso. A carga é um passo independente, então ela volta sozinha e o resto segue." |
| `co_18_implantacao_avaliacao` · linha 173 | "Seguimos o roteiro. Foi para isso que ensaiamos." | `add_friendship_point("co_dev", 1)`; `corp_foco("co_dev", 1.16)`; `cam25_sai()` |
| `co_18_implantacao_avaliacao` · linha 181 | Ajudar a [NOME_CO_MENTORA] a escrever as atualizações para [NOME_CO_SUPERVISORA] e [NOME_CO_SOLICITANTE]. | `add_friendship_point("co_mentora", 1)`; `corp_foco("co_mentora", 1.14)`; `cam25_sai()` |
| `co_18_implantacao_avaliacao` · linha 193 | "Vou dar uma volta para esfriar a cabeça." | Resposta: "{i}Você vai até a copa, toma um copo d'água e volta. [NOME_CO_LEGADO] está do lado de [NOME_CO_DEV], contando a história da Tia Neide pela terceira vez. Parece funcionar.{/i}" |
| `co_18_foto` · linha 398 | Escolher a foto da equipe | `call jc_foto_jogo("corporativo") from _jc_co_18_foto_jogo` |
| `co_18_foto` · linha 407 | Deixar que [NOME_CO_MENTORA] escolha | Resposta: "{i}O celular dispara vinte e quatro vezes. Em quase todas, alguém está rindo ou de olho fechado.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 27 | `co_18_implantacao_avaliacao` | `if co_ensaio_reversao == "pausa"` |
| 29 | `co_18_implantacao_avaliacao` | `else` |
| 37 | `co_18_implantacao_avaliacao` | `if co_ensaio_reversao == "pausa"` |
| 42 | `co_18_implantacao_avaliacao` | `if energia_cansaco()` |
| 80 | `co_18_implantacao_avaliacao` | `if co_ok_risco` |
| 85 | `co_18_implantacao_avaliacao` | `if "carga" in co_ensaio_dados_vistos` |
| 87 | `co_18_implantacao_avaliacao` | `else` |
| 89 | `co_18_implantacao_avaliacao` | `else` |
| 99 | `co_18_implantacao_avaliacao` | `if co_ensaio_reversao` |
| 128 | `co_18_implantacao_avaliacao` | `if not co_ok_janela` |
| 202 | `co_18_implantacao_avaliacao` | `if co_negociacao_opcao == "investigar_agora"` |
| 204 | `co_18_implantacao_avaliacao` | `else` |
| 211 | `co_18_implantacao_avaliacao` | `if co_ensaio_reversao == "pausa"` |
| 233 | `co_18_implantacao_avaliacao` | `if energia_cansaco()` |
| 238 | `co_18_implantacao_avaliacao` | `if co_negociacao_opcao == "investigar_agora"` |
| 240 | `co_18_implantacao_avaliacao` | `else` |
| 275 | `co_18_implantacao_avaliacao` | `if _co_status == "consistente"` |
| 278 | `co_18_implantacao_avaliacao` | `elif _co_status == "revisao"` |
| 280 | `co_18_implantacao_avaliacao` | `elif _co_status == "pendente"` |
| 282 | `co_18_implantacao_avaliacao` | `else` |
| 291 | `co_18_implantacao_avaliacao` | `if co_negociacao_opcao == "investigar_agora"` |
| 296 | `co_18_implantacao_avaliacao` | `else` |
| 305 | `co_18_implantacao_avaliacao` | `if co_ensaio_reversao` |
| 328 | `co_18_implantacao_avaliacao` | `if co_conq_memoria` |
| 337 | `co_18_implantacao_avaliacao` | `if mentoria_conq_corporativo` |
| 343 | `co_18_implantacao_avaliacao` | `if mentoria_conq_corporativo and not co_conq_memoria` |
| 352 | `co_18_implantacao_avaliacao` | `if co_amizade_total >= 28` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 13 | `play music music_office_concentrated_2 fadein 1.0` |
| 17 | `scene bg compasso_escritorio_noite_ocupado` |
| 19 | `$ cg_mostrar("c3")` |
| 24 | `show co_mentora neutral at corp_pos(640, 0.70)` |
| 25 | `show co_qualidade neutral at corp_pos(1160, 0.56)` |
| 47 | `scene bg sala_servidores_neide` |
| 52 | `show co_legado thinking at corp_chega(985, 0.62)` |
| 56 | `show co_legado apoiado at corp_pos(985, 0.62)` |
| 62 | `scene bg compasso_escritorio_noite_ocupado` |
| 73 | `scene bg compasso_escritorio_telas_noite` |
| 74 | `show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)` |
| 76 | `$ rw_audio_direct("problema")` |
| 82 | `show co_legado thinking at corp_pos(500, 0.62)` |
| 91 | `show co_legado serious at corp_pos(500, 0.62)` |
| 95 | `show co_qualidade serious at corp_pos(1290, 0.54)` |
| 117 | `show co_mentora neutral at corp_pos(745, 0.50)` |
| 124 | `play sound "audio/effects/phone_rining.ogg"` |
| 129 | `show co_mentora thinking at corp_pos(745, 0.50)` |
| 137 | `show co_mentora neutral at corp_pos(745, 0.50)` |
| 153 | `$ rw_audio_direct("recuperacao")` |
| 159 | `scene bg compasso_escritorio_noite_ocupado` |
| 160 | `show co_dev serious at corp_pos(1130, 0.56)` |
| 165 | `show co_dev serious at corp_vai(760, 0.64)` |
| 175 | `show co_dev neutral at corp_pos(760, 0.64)` |
| 183 | `show co_mentora neutral at corp_pos(1120, 0.54)` |
| 208 | `show co_qualidade neutral at corp_pos(640, 0.68)` |
| 209 | `show co_legado neutral at corp_pos(1080, 0.56)` |
| 219 | `play music music_office_motivated fadein 1.5` |
| 222 | `scene bg central_atendimento_tarde` |
| 226 | `show co_supervisora neutral at corp_pos(640, 0.62)` |
| 227 | `show co_mentora neutral at corp_pos(930, 0.56)` |
| 228 | `show co_solicitante neutral at corp_pos(1220, 0.58)` |
| 249 | `scene bg central_atendimento_baia` |
| 255 | `scene bg central_atendimento_tarde` |
| 257 | `show co_supervisora neutral at corp_pos(640, 0.62)` |
| 258 | `show co_mentora neutral at corp_pos(930, 0.56)` |
| 259 | `show co_solicitante neutral at corp_pos(1220, 0.58)` |
| 289 | `show co_dev neutral at corp_chega(930, 0.55) behind co_supervisora, co_solicitante` |
| 307 | `show co_qualidade neutral at corp_pos(330, 0.56)` |
| 308 | `show co_legado neutral at corp_pos(1560, 0.56)` |
| 329 | `show co_legado neutral at corp_pos(900, 0.62)` |
| 344 | `show co_legado neutral at corp_pos(900, 0.62)` |
| 353 | `show co_mentora neutral at corp_pos(560, 0.66)` |
| 354 | `show co_dev neutral at corp_pos(960, 0.50)` |
| 355 | `show co_qualidade neutral at corp_pos(1310, 0.58)` |
| 373 | `scene black` |
| 388 | `show co_mentora neutral at corp_pos(620, 0.62)` |
| 389 | `show co_dev neutral at corp_pos(1250, 0.60)` |
| 402 | `show co_dev corrida at foto_vem(1330, 1072, 0.60)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 33 | `co_18_implantacao_avaliacao` | `call objeto_devolver_caneta("co_mentora") from _objeto_caneta_corporativo_implantacao` |
| 105 | `co_18_implantacao_avaliacao` | `call pista_lembrar("co_p_parada") from _pl_co18_janela` |
| 149 | `co_18_implantacao_avaliacao` | `call co_janela_registro_monitor from _co18_janela_registro_monitor` |
| 151 | `co_18_implantacao_avaliacao` | `call co_janela_reversao from _co18_janela_reversao` |
| 265 | `co_18_implantacao_avaliacao` | `call co_oficina_reabertura from _co18_oficina_reabertura` |
| 266 | `co_18_implantacao_avaliacao` | `call screen artefatos_vivos_tela(rota="corporativo", em_cena=True)` |
| 270 | `co_18_implantacao_avaliacao` | `call screen projeto_painel("corporativo", em_cena=True, publicar=True)` |
| 310 | `co_18_implantacao_avaliacao` | `call co_acompanhamento_cena from _co18_acompanhamento` |
| 314 | `co_18_implantacao_avaliacao` | `call co_retrospectiva_fila from _co18_retrospectiva_fila` |
| 350 | `co_18_implantacao_avaliacao` | `call evolucao_kaua_saida from _co18_kaua_saida` |
| 369 | `co_18_implantacao_avaliacao` | `call co_18_foto from _jc_co_18_foto` |
| 406 | `co_18_foto` | `call jc_foto_jogo("corporativo") from _jc_co_18_foto_jogo` |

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
| 46 | `im_corporativo_mentoria_1` | `if co_homenagem_jorge == ""` |
| 48 | `im_corporativo_mentoria_1` | `else` |
| 57 | `im_corporativo_mentoria_2` | `if im_semana_atual == 4` |
| 59 | `im_corporativo_mentoria_2` | `else` |
| 85 | `im_corporativo_mentoria_2` | `if im_semana_atual >= 5` |
| 88 | `im_corporativo_mentoria_2` | `else` |
| 100 | `im_corporativo_mentoria_3` | `if im_semana_atual == 4` |
| 102 | `im_corporativo_mentoria_3` | `else` |
| 104 | `im_corporativo_mentoria_3` | `if im_semana_atual != 4` |
| 130 | `im_corporativo_mentoria_3` | `if im_semana_atual == 4` |
| 136 | `im_corporativo_mentoria_3` | `elif im_semana_atual >= 6` |
| 140 | `im_corporativo_mentoria_3` | `else` |
| 149 | `im_corporativo_mentoria_4` | `if im_semana_atual == 4` |
| 151 | `im_corporativo_mentoria_4` | `else` |
| 153 | `im_corporativo_mentoria_4` | `if im_semana_atual != 4` |
| 160 | `im_corporativo_mentoria_4` | `if co_conq_memoria` |
| 164 | `im_corporativo_mentoria_4` | `else` |
| 198 | `im_corporativo_mentoria_5` | `if im_semana_atual == 4` |
| 200 | `im_corporativo_mentoria_5` | `else` |
| 202 | `im_corporativo_mentoria_5` | `if im_semana_atual != 4` |
| 237 | `im_corporativo_mentoria_5` | `if im_semana_atual == 8` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 17 | `show co_legado neutral at corp_pos(560, 0.62)` |
| 28 | `show co_legado thinking at corp_pos(560, 0.62)` |
| 38 | `show co_legado neutral at corp_pos(560, 0.62)` |
| 61 | `show co_legado neutral at corp_pos(900, 0.52)` |
| 75 | `show co_legado thinking at corp_pos(900, 0.52)` |
| 81 | `show co_legado neutral at corp_pos(900, 0.52)` |
| 105 | `scene bg sala_arquivo_mesa` |
| 107 | `show co_legado neutral at corp_pos(800, 0.62)` |
| 116 | `show co_legado thinking at corp_pos(800, 0.62)` |
| 123 | `show co_legado neutral at corp_pos(800, 0.62)` |
| 131 | `show co_legado thinking at corp_pos(800, 0.62)` |
| 154 | `scene bg sala_arquivo_mesa` |
| 156 | `show co_legado neutral at corp_pos(800, 0.62)` |
| 167 | `show co_legado thinking at corp_pos(800, 0.62)` |
| 183 | `show co_legado neutral at corp_pos(800, 0.62)` |
| 203 | `scene bg sala_arquivo_mesa` |
| 205 | `show co_legado neutral at corp_pos(800, 0.62)` |
| 218 | `show co_legado thinking at corp_pos(800, 0.62)` |
| 224 | `show co_legado neutral at corp_pos(800, 0.62)` |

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
| 148 | `im_corporativo_s1_observar_central` | `if energia_cansaco()` |
| 150 | `im_corporativo_s1_observar_central` | `else` |
| 191 | `im_corporativo_s1_descansar_cafe` | `if energia_cansaco()` |
| 193 | `im_corporativo_s1_descansar_cafe` | `else` |
| 204 | `im_corporativo_s1_descansar_refeitorio` | `if energia_cansaco()` |
| 206 | `im_corporativo_s1_descansar_refeitorio` | `else` |
| 239 | `im_corporativo_s1_estudar_arquivo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 13 | `show co_mentora neutral at corp_pos(660, 0.68)` |
| 17 | `show co_mentora thinking at corp_pos(660, 0.68)` |
| 20 | `show co_mentora neutral at corp_pos(660, 0.68)` |
| 35 | `show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)` |
| 43 | `show co_dev mesa_thinking at corp_mesa(1215, 225, 0.33)` |
| 47 | `show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)` |
| 60 | `show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)` |
| 68 | `show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)` |
| 77 | `show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)` |
| 80 | `show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)` |
| 96 | `show co_supervisora neutral at corp_pos(790, 0.62)` |
| 103 | `show co_supervisora thinking at corp_pos(790, 0.62)` |
| 106 | `show co_supervisora neutral at corp_pos(790, 0.62)` |
| 116 | `show co_supervisora neutral at corp_pos(870, 0.58)` |
| 124 | `show co_paulo baia at corp_tela zorder 41` |
| 143 | `show co_supervisora thinking at corp_chega(1070, 0.60) behind co_paulo` |
| 162 | `show co_mentora neutral at corp_pos(1010, 0.58)` |
| 168 | `show co_mentora thinking at corp_pos(1010, 0.58)` |
| 173 | `show co_mentora neutral at corp_pos(1010, 0.58)` |
| 215 | `show co_legado thinking at corp_pos(560, 0.62)` |
| 222 | `show co_legado neutral at corp_pos(560, 0.62)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 154 | `im_corporativo_s1_observar_central` | `call interior_examinar("farol_atendimento") from _interior_farol_atendimento` |
| 177 | `im_corporativo_s1_conversar_co_mentora` | `call objeto_emprestimo_caneta("co_mentora") from _objeto_caneta_corporativo` |
| 182 | `im_corporativo_s1_conversar_co_mentora` | `call objeto_devolver_caneta("co_mentora") from _objeto_caneta_corporativo_volta` |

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
| 126 | `im_corporativo_s2_observar_central` | `if energia_cansaco()` |
| 128 | `im_corporativo_s2_observar_central` | `else` |
| 164 | `im_corporativo_s2_descansar_cafe` | `if energia_cansaco()` |
| 166 | `im_corporativo_s2_descansar_cafe` | `else` |
| 197 | `im_corporativo_s2_descansar_refeitorio` | `if energia_cansaco()` |
| 199 | `im_corporativo_s2_descansar_refeitorio` | `else` |
| 210 | `im_corporativo_s2_descansar_aterro` | `if energia_cansaco()` |
| 212 | `im_corporativo_s2_descansar_aterro` | `else` |
| 247 | `im_corporativo_s2_estudar_arquivo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 13 | `show co_mentora serious at corp_pos(660, 0.68)` |
| 19 | `show co_mentora neutral at corp_pos(660, 0.68)` |
| 33 | `show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)` |
| 41 | `show co_dev mesa_thinking at corp_mesa(1000, 230, 0.44)` |
| 44 | `show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)` |
| 55 | `show co_qualidade mesa_neutral at corp_mesa(1200, 225, 0.33)` |
| 61 | `show co_qualidade mesa_thinking at corp_mesa(1200, 225, 0.33)` |
| 65 | `show co_qualidade mesa_neutral at corp_mesa(1200, 225, 0.33)` |
| 80 | `show co_supervisora thinking at corp_pos(1110, 0.56)` |
| 87 | `show co_supervisora serious at corp_pos(1110, 0.56)` |
| 91 | `show co_supervisora neutral at corp_pos(1110, 0.56)` |
| 100 | `show co_supervisora neutral at corp_pos(790, 0.62)` |
| 113 | `show co_supervisora thinking at corp_pos(790, 0.62)` |
| 119 | `show co_supervisora serious at corp_pos(790, 0.62)` |
| 123 | `show co_supervisora neutral at corp_pos(790, 0.62)` |
| 140 | `show co_solicitante neutral at corp_pos(1120, 0.54)` |
| 145 | `show co_solicitante thinking at corp_pos(1120, 0.54)` |
| 148 | `show co_solicitante neutral at corp_pos(1120, 0.54)` |
| 152 | `show co_solicitante base_positive at corp_pos(1120, 0.54)` |
| 175 | `show co_mentora neutral at corp_pos(760, 0.58)` |
| 182 | `show co_mentora thinking at corp_pos(760, 0.58)` |
| 187 | `show co_mentora neutral at corp_pos(760, 0.58)` |
| 221 | `show co_legado neutral at corp_pos(900, 0.50)` |
| 226 | `show co_legado thinking at corp_pos(900, 0.50)` |
| 231 | `show co_legado neutral at corp_pos(900, 0.50)` |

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
| 39 | `im_corporativo_s3_conversar_co_mentora` | `if co_escrita_status == "rascunho"` |
| 44 | `im_corporativo_s3_conversar_co_mentora` | `else` |
| 139 | `im_corporativo_s3_observar_central` | `if energia_cansaco()` |
| 141 | `im_corporativo_s3_observar_central` | `else` |
| 176 | `im_corporativo_s3_descansar_cafe` | `if energia_cansaco()` |
| 178 | `im_corporativo_s3_descansar_cafe` | `else` |
| 211 | `im_corporativo_s3_descansar_refeitorio` | `if energia_cansaco()` |
| 213 | `im_corporativo_s3_descansar_refeitorio` | `else` |
| 224 | `im_corporativo_s3_descansar_aterro` | `if energia_cansaco()` |
| 226 | `im_corporativo_s3_descansar_aterro` | `else` |
| 235 | `im_corporativo_s3_conversar_co_legado` | `if get_friendship_point("co_legado") >= 4` |
| 251 | `im_corporativo_s3_conversar_co_legado` | `else` |
| 271 | `im_corporativo_s3_estudar_arquivo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 12 | `show co_mentora serious at corp_pos(660, 0.68)` |
| 18 | `show co_mentora neutral at corp_pos(660, 0.68)` |
| 34 | `show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)` |
| 41 | `show co_mentora mesa_thinking at corp_mesa(740, 235, 0.34)` |
| 45 | `show co_mentora mesa_thinking at corp_mesa(740, 235, 0.34)` |
| 48 | `show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)` |
| 64 | `show co_supervisora neutral at corp_pos(840, 0.60)` |
| 70 | `show co_supervisora thinking at corp_pos(840, 0.60)` |
| 75 | `show co_supervisora neutral at corp_pos(840, 0.60)` |
| 86 | `show co_solicitante retorno at corp_pos(1060, 0.58)` |
| 92 | `show co_solicitante retorno_thinking at corp_pos(1060, 0.58)` |
| 97 | `show co_solicitante retorno_positive at corp_pos(1060, 0.58)` |
| 110 | `show co_supervisora neutral at corp_pos(900, 0.58)` |
| 111 | `show co_solicitante neutral at corp_pos(1180, 0.54)` |
| 122 | `show co_supervisora thinking at corp_pos(900, 0.58)` |
| 125 | `show co_solicitante thinking at corp_pos(1180, 0.54)` |
| 133 | `show co_solicitante neutral at corp_pos(1180, 0.54)` |
| 135 | `show co_supervisora neutral at corp_pos(900, 0.58)` |
| 153 | `show co_dev neutral at corp_pos(690, 0.60)` |
| 159 | `show co_dev thinking at corp_pos(690, 0.60)` |
| 165 | `show co_dev neutral at corp_pos(690, 0.60)` |
| 187 | `scene bg refeitorio_torre_mesa` |
| 189 | `show co_qualidade mesa_neutral at corp_mesa(700, 215, 0.36)` |
| 196 | `show co_qualidade mesa_thinking at corp_mesa(700, 215, 0.36)` |
| 201 | `show co_qualidade mesa_neutral at corp_mesa(700, 215, 0.36)` |
| 236 | `scene bg sala_arquivo_mesa` |
| 238 | `show co_legado neutral at corp_pos(800, 0.62)` |
| 244 | `show co_legado thinking at corp_pos(800, 0.62)` |
| 249 | `show co_legado neutral at corp_pos(800, 0.62)` |
| 252 | `show co_legado neutral at corp_pos(800, 0.62)` |
| 258 | `show co_legado thinking at corp_pos(800, 0.62)` |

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
| 117 | `im_corporativo_s4_conversar_co_mentora` | `if co_negociacao_opcao == "investigar_agora"` |
| 120 | `im_corporativo_s4_conversar_co_mentora` | `else` |
| 169 | `im_corporativo_s4_conversar_co_dev` | `if co_negociacao_opcao == "investigar_agora"` |
| 204 | `im_corporativo_s4_descansar_cafe` | `if energia_cansaco()` |
| 206 | `im_corporativo_s4_descansar_cafe` | `else` |
| 213 | `im_corporativo_s4_descansar_refeitorio` | `if energia_cansaco()` |
| 215 | `im_corporativo_s4_descansar_refeitorio` | `else` |
| 221 | `im_corporativo_s4_descansar_aterro` | `if energia_cansaco()` |
| 223 | `im_corporativo_s4_descansar_aterro` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 16 | `show co_mentora serious at corp_pos(660, 0.68)` |
| 22 | `show co_mentora neutral at corp_pos(660, 0.68)` |
| 33 | `show co_legado neutral at corp_pos(690, 0.72)` |
| 41 | `show co_legado thinking at corp_pos(690, 0.72)` |
| 45 | `show co_legado neutral at corp_pos(690, 0.72)` |
| 58 | `show co_supervisora retorno at corp_pos(870, 0.60)` |
| 68 | `show co_supervisora retorno_thinking at corp_pos(870, 0.60)` |
| 71 | `show co_supervisora retorno_positive at corp_pos(870, 0.60)` |
| 83 | `show co_neusa baia at corp_tela` |
| 85 | `show co_supervisora thinking at corp_pos(1070, 0.60) behind co_neusa` |
| 97 | `show co_supervisora neutral at corp_pos(1070, 0.60) behind co_neusa` |
| 114 | `show co_mentora neutral at corp_pos(1060, 0.56)` |
| 126 | `show co_mentora thinking at corp_pos(1060, 0.56)` |
| 129 | `show co_mentora neutral at corp_pos(1060, 0.56)` |
| 139 | `show co_qualidade neutral at corp_pos(620, 0.60)` |
| 145 | `show co_qualidade thinking at corp_pos(620, 0.60)` |
| 149 | `show co_qualidade neutral at corp_pos(620, 0.60)` |
| 163 | `scene bg refeitorio_torre_mesa_meio` |
| 165 | `show co_dev neutral at corp_pos(1180, 0.58)` |
| 172 | `show co_dev thinking at corp_pos(1180, 0.58)` |
| 176 | `show co_dev neutral at corp_pos(1180, 0.58)` |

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
| 39 | `im_corporativo_s5_conversar_co_dev` | `if energia_cansaco()` |
| 92 | `im_corporativo_s5_conversar_co_solicitante` | `if co_negociacao_opcao == "investigar_agora"` |
| 96 | `im_corporativo_s5_conversar_co_solicitante` | `else` |
| 146 | `im_corporativo_s5_conversar_co_mentora` | `if co_plano_cobertura == 2` |
| 149 | `im_corporativo_s5_conversar_co_mentora` | `else` |
| 172 | `im_corporativo_s5_conversar_co_legado` | `if co_homenagem_jorge == "wiki" and co_conq_memoria` |
| 177 | `im_corporativo_s5_conversar_co_legado` | `else` |
| 250 | `im_corporativo_s5_ajudar_co_qualidade` | `if energia_cansaco()` |
| 252 | `im_corporativo_s5_ajudar_co_qualidade` | `else` |
| 266 | `im_corporativo_s5_descansar_cafe` | `if energia_cansaco()` |
| 268 | `im_corporativo_s5_descansar_cafe` | `else` |
| 275 | `im_corporativo_s5_descansar_refeitorio` | `if energia_cansaco()` |
| 277 | `im_corporativo_s5_descansar_refeitorio` | `else` |
| 283 | `im_corporativo_s5_descansar_aterro` | `if energia_cansaco()` |
| 285 | `im_corporativo_s5_descansar_aterro` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 17 | `show co_mentora serious at corp_pos(660, 0.68)` |
| 23 | `show co_mentora neutral at corp_pos(660, 0.68)` |
| 36 | `show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)` |
| 46 | `show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)` |
| 62 | `show co_neusa baia at corp_tela` |
| 64 | `show co_supervisora neutral at corp_pos(1070, 0.60) behind co_neusa` |
| 70 | `show co_supervisora thinking at corp_pos(1070, 0.60) behind co_neusa` |
| 75 | `show co_supervisora base_positive at corp_pos(1070, 0.60) behind co_neusa` |
| 86 | `show co_solicitante neutral at corp_pos(1110, 0.56)` |
| 91 | `show co_solicitante thinking at corp_pos(1110, 0.56)` |
| 100 | `show co_solicitante neutral at corp_pos(1110, 0.56)` |
| 111 | `show co_neusa baia at corp_tela` |
| 113 | `show co_supervisora thinking at corp_pos(1070, 0.58) behind co_neusa` |
| 124 | `show co_supervisora neutral at corp_pos(1070, 0.58) behind co_neusa` |
| 140 | `show co_mentora neutral at corp_pos(700, 0.60)` |
| 150 | `show co_mentora thinking at corp_pos(700, 0.60)` |
| 154 | `show co_mentora neutral at corp_pos(700, 0.60)` |
| 168 | `show co_legado arquivo_neutral at corp_pos(560, 0.62)` |
| 174 | `show co_legado arquivo_thinking at corp_pos(560, 0.62)` |
| 178 | `show co_legado arquivo_thinking at corp_pos(560, 0.62)` |
| 183 | `show co_legado arquivo_positive at corp_pos(560, 0.62)` |
| 206 | `show co_qualidade neutral at corp_pos(700, 0.60)` |
| 212 | `show co_qualidade thinking at corp_pos(700, 0.60)` |
| 217 | `show co_qualidade serious at corp_pos(700, 0.60)` |
| 228 | `show co_qualidade thinking at corp_pos(640, 0.66)` |
| 241 | `show co_qualidade serious at corp_pos(640, 0.66)` |
| 246 | `show co_qualidade neutral at corp_pos(640, 0.66)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 78 | `im_corporativo_s5_conversar_co_supervisora` | `call im_corporativo_s5_robo_da_fila from _im_corporativo_s5_robo_da_fila` |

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
| `im_corporativo_s6_conversar_co_legado` · linha 217 | "Troquei. Agora o nome diz o comportamento: resolver sem descrição mantém Em atendimento." | Resposta: co_legado "Agora sim! Daqui a cinco anos alguém vê isso falhar e já sabe o que quebrou, sem precisar me ligar." |
| `im_corporativo_s6_conversar_co_legado` · linha 220 | "Segunda eu confiro. Se ainda estiver com aquele número, eu troco." | Resposta: co_legado "Faz isso. Daqui a um ano ninguém mais vai saber o que era esse dois." |
| `im_corporativo_s6_ajudar_co_qualidade` · linha 277 | "Quanto tempo leva para voltar, se der errado às 3h?" | Resposta: co_qualidade "Boa. A volta da carga o ensaio já mediu. A do sistema inteiro, ninguém cronometrou. Vou fazer isso antes da janela e mostrar o número na tela." |
| `im_corporativo_s6_ajudar_co_qualidade` · linha 279 | "Quem decide parar a carga, e até que horas dá para tentar?" | Resposta: co_qualidade "Boa. O critério está escrito, mas quem decide estava só na minha cabeça. Vou pôr o nome no slide." |
| `im_corporativo_s6_ajudar_co_qualidade` · linha 281 | "O que acontece com a central se o Compasso travar no pico das nove?" | Resposta: co_qualidade "Boa. Se o Compasso travar, a central continua atendendo pelo SGC. Vou abrir a apresentação com isso." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `im_corporativo_abertura_6` | `if energia_exaustao()` |
| 21 | `im_corporativo_abertura_6` | `elif energia_cansaco()` |
| 43 | `im_corporativo_s6_conversar_co_dev` | `if co_ok_review` |
| 46 | `im_corporativo_s6_conversar_co_dev` | `else` |
| 85 | `im_corporativo_s6_ajudar_co_dev` | `if energia_cansaco()` |
| 87 | `im_corporativo_s6_ajudar_co_dev` | `else` |
| 184 | `im_corporativo_s6_conversar_co_solicitante` | `if co_negociacao_opcao == "investigar_agora"` |
| 188 | `im_corporativo_s6_conversar_co_solicitante` | `else` |
| 223 | `im_corporativo_s6_conversar_co_legado` | `if "co_p_norte" in pistas_usadas` |
| 225 | `im_corporativo_s6_conversar_co_legado` | `else` |
| 286 | `im_corporativo_s6_ajudar_co_qualidade` | `if not pista_tem("co_p_botao")` |
| 296 | `im_corporativo_s6_ajudar_co_qualidade` | `else` |
| 305 | `im_corporativo_s6_ajudar_co_qualidade` | `if energia_cansaco()` |
| 307 | `im_corporativo_s6_ajudar_co_qualidade` | `else` |
| 320 | `im_corporativo_s6_descansar_cafe` | `if energia_cansaco()` |
| 322 | `im_corporativo_s6_descansar_cafe` | `else` |
| 328 | `im_corporativo_s6_descansar_refeitorio` | `if energia_cansaco()` |
| 330 | `im_corporativo_s6_descansar_refeitorio` | `else` |
| 336 | `im_corporativo_s6_descansar_aterro` | `if energia_cansaco()` |
| 338 | `im_corporativo_s6_descansar_aterro` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 16 | `show co_mentora serious at corp_pos(660, 0.68)` |
| 22 | `show co_mentora neutral at corp_pos(660, 0.68)` |
| 36 | `show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)` |
| 42 | `show co_dev mesa_thinking at corp_mesa(1215, 225, 0.33)` |
| 49 | `show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)` |
| 63 | `show co_dev mesa_thinking at corp_mesa(1000, 230, 0.44)` |
| 79 | `show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)` |
| 99 | `show co_mentora neutral at corp_pos(1010, 0.62)` |
| 105 | `show co_mentora thinking at corp_pos(1010, 0.62)` |
| 110 | `show co_mentora neutral at corp_pos(1010, 0.62)` |
| 122 | `show co_supervisora neutral at corp_pos(1110, 0.56)` |
| 126 | `show co_supervisora thinking at corp_pos(1110, 0.56)` |
| 131 | `show co_supervisora neutral at corp_pos(1110, 0.56)` |
| 143 | `show co_paulo baia at corp_tela` |
| 145 | `show co_supervisora serious at corp_pos(1070, 0.60) behind co_paulo` |
| 158 | `show co_supervisora thinking at corp_pos(1070, 0.60) behind co_paulo` |
| 162 | `show co_supervisora neutral at corp_pos(1070, 0.60) behind co_paulo` |
| 178 | `show co_solicitante neutral at corp_pos(1100, 0.56)` |
| 183 | `show co_solicitante thinking at corp_pos(1100, 0.56)` |
| 192 | `show co_solicitante neutral at corp_pos(1100, 0.56)` |
| 206 | `scene bg sala_arquivo_mesa` |
| 208 | `show co_legado neutral at corp_pos(800, 0.62)` |
| 213 | `show co_legado thinking at corp_pos(800, 0.62)` |
| 218 | `show co_legado neutral at corp_pos(800, 0.62)` |
| 247 | `show co_qualidade neutral at corp_pos(760, 0.56)` |
| 254 | `show co_qualidade thinking at corp_pos(760, 0.56)` |
| 258 | `show co_qualidade neutral at corp_pos(760, 0.56)` |
| 268 | `show co_qualidade neutral at corp_pos(640, 0.66)` |
| 283 | `show co_qualidade thinking at corp_pos(640, 0.66)` |
| 291 | `show co_qualidade serious at corp_pos(640, 0.66)` |
| 301 | `show co_qualidade neutral at corp_pos(640, 0.66)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 53 | `im_corporativo_s6_conversar_co_dev` | `call im_corporativo_s6_explica_a_linha from _im_corporativo_s6_explica_a_linha` |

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
| 48 | `im_corporativo_s7_conversar_co_dev` | `if co_senha_relato == "historia"` |
| 50 | `im_corporativo_s7_conversar_co_dev` | `elif co_senha_relato == "grupo"` |
| 52 | `im_corporativo_s7_conversar_co_dev` | `else` |
| 54 | `im_corporativo_s7_conversar_co_dev` | `if energia_cansaco()` |
| 56 | `im_corporativo_s7_conversar_co_dev` | `else` |
| 80 | `im_corporativo_s7_conversar_co_supervisora` | `if energia_cansaco()` |
| 137 | `im_corporativo_s7_conversar_co_mentora` | `if energia_cansaco()` |
| 139 | `im_corporativo_s7_conversar_co_mentora` | `else` |
| 149 | `im_corporativo_s7_descansar_cafe` | `if energia_cansaco()` |
| 151 | `im_corporativo_s7_descansar_cafe` | `else` |
| 161 | `im_corporativo_s7_conversar_co_solicitante` | `if co_negociacao_opcao == "investigar_agora"` |
| 165 | `im_corporativo_s7_conversar_co_solicitante` | `else` |
| 187 | `im_corporativo_s7_descansar_refeitorio` | `if energia_cansaco()` |
| 189 | `im_corporativo_s7_descansar_refeitorio` | `else` |
| 202 | `im_corporativo_s7_conversar_co_legado` | `if co_senha_relato == "historia"` |
| 207 | `im_corporativo_s7_conversar_co_legado` | `else` |
| 248 | `im_corporativo_s7_conversar_co_qualidade` | `if energia_cansaco()` |
| 290 | `im_corporativo_s7_ajudar_co_qualidade` | `if energia_cansaco()` |
| 292 | `im_corporativo_s7_ajudar_co_qualidade` | `else` |
| 303 | `im_corporativo_s7_descansar_aterro` | `if energia_cansaco()` |
| 305 | `im_corporativo_s7_descansar_aterro` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 17 | `show co_mentora serious at corp_pos(660, 0.68)` |
| 23 | `show co_mentora neutral at corp_pos(660, 0.68)` |
| 35 | `show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)` |
| 43 | `show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)` |
| 47 | `show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)` |
| 66 | `show co_supervisora neutral at corp_pos(840, 0.60)` |
| 74 | `show co_supervisora thinking at corp_pos(840, 0.60)` |
| 92 | `show co_neusa baia at corp_tela` |
| 105 | `show co_supervisora neutral at corp_chega(1070, 0.58) behind co_neusa` |
| 122 | `show co_mentora neutral at corp_pos(1120, 0.55)` |
| 131 | `show co_mentora thinking at corp_pos(1120, 0.55)` |
| 136 | `show co_mentora neutral at corp_pos(1120, 0.55)` |
| 158 | `show co_solicitante neutral at corp_pos(760, 0.58)` |
| 171 | `show co_solicitante thinking at corp_pos(760, 0.58)` |
| 176 | `show co_solicitante neutral at corp_pos(760, 0.58)` |
| 196 | `scene bg sala_arquivo_mesa` |
| 198 | `show co_legado neutral at corp_pos(800, 0.62)` |
| 213 | `show co_legado thinking at corp_pos(800, 0.62)` |
| 235 | `show co_qualidade neutral at corp_pos(700, 0.50)` |
| 244 | `show co_qualidade thinking at corp_pos(700, 0.50)` |
| 249 | `show co_qualidade neutral at corp_pos(700, 0.50)` |
| 257 | `scene bg sala_servidores_neide` |
| 259 | `show co_qualidade neutral at corp_pos(700, 0.62)` |
| 275 | `show co_qualidade thinking at corp_pos(700, 0.62)` |
| 283 | `show co_qualidade neutral at corp_pos(700, 0.62)` |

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
| 17 | `im_corporativo_abertura_8` | `if energia_exaustao()` |
| 23 | `im_corporativo_abertura_8` | `elif energia_cansaco()` |
| 50 | `im_corporativo_s8_conversar_co_dev` | `if energia_cansaco()` |
| 52 | `im_corporativo_s8_conversar_co_dev` | `else` |
| 75 | `im_corporativo_s8_conversar_co_qualidade` | `if energia_cansaco()` |
| 122 | `im_corporativo_s8_conversar_co_mentora` | `if energia_cansaco()` |
| 124 | `im_corporativo_s8_conversar_co_mentora` | `else` |
| 134 | `im_corporativo_s8_descansar_cafe` | `if energia_cansaco()` |
| 136 | `im_corporativo_s8_descansar_cafe` | `else` |
| 148 | `im_corporativo_s8_conversar_co_legado` | `if mentoria_conq_corporativo` |
| 152 | `im_corporativo_s8_conversar_co_legado` | `elif mentoria_feitos() > 0` |
| 155 | `im_corporativo_s8_conversar_co_legado` | `else` |
| 171 | `im_corporativo_s8_descansar_aterro` | `if time_period() == "noite"` |
| 173 | `im_corporativo_s8_descansar_aterro` | `else` |
| 175 | `im_corporativo_s8_descansar_aterro` | `if energia_cansaco()` |
| 177 | `im_corporativo_s8_descansar_aterro` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 18 | `show co_mentora serious at corp_pos(660, 0.68)` |
| 24 | `show co_mentora neutral at corp_pos(660, 0.68)` |
| 36 | `show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)` |
| 44 | `show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)` |
| 49 | `show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)` |
| 60 | `show co_qualidade neutral at corp_pos(700, 0.66)` |
| 72 | `show co_qualidade thinking at corp_pos(700, 0.66)` |
| 76 | `show co_qualidade neutral at corp_pos(700, 0.66)` |
| 107 | `show co_mentora neutral at corp_pos(1010, 0.58)` |
| 115 | `show co_mentora thinking at corp_pos(1010, 0.58)` |
| 121 | `show co_mentora neutral at corp_pos(1010, 0.58)` |
| 143 | `show co_legado neutral at corp_pos(560, 0.62)` |
| 158 | `show co_legado thinking at corp_pos(560, 0.62)` |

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
| `co_ensaio_registro` · `visível se "carga" not in co_ensaio_dados_vistos` · linha 277 | A carga: o que foi rejeitado e por quê. | `co_ensaio_dados_vistos.append("carga")`; `jump .abrir` |
| `co_ensaio_registro` · `visível se "restauracao" not in co_ensaio_dados_vistos` · linha 287 | A reversão A: restaurar a tabela de antes da carga. | `co_ensaio_dados_vistos.append("restauracao")`; `jump .abrir` |
| `co_ensaio_registro` · `visível se "marca" not in co_ensaio_dados_vistos` · linha 292 | A reversão B: apagar só as linhas com a marca da carga. | `co_ensaio_dados_vistos.append("marca")`; `jump .abrir` |
| `co_ensaio_registro` · `visível se "restauracao" in co_ensaio_dados_vistos and "marca" in co_ensaio_dados_vistos` · linha 297 | Já vi o bastante: escolher a reversão da janela. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `co_ensaio_registro` · linha 308 | Restaurar a tabela como estava antes da carga. | `co_ensaio_reversao = "restauracao"` |
| `co_ensaio_registro` · linha 315 | Apagar só as linhas com a marca da carga. | `co_ensaio_reversao = "marca"` |
| `co_ensaio_registro` · linha 322 | Pausar a rotina das 72 h durante a janela e restaurar a tabela. | `co_ensaio_reversao = "pausa"` |
| `co_retrospectiva_fila` · linha 381 | Olhar a fila com [NOME_CO_SUPERVISORA]. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `co_retrospectiva_fila` · linha 383 | Deixar para outro dia. | `return` |
| `co_retrospectiva_fila` · linha 386 | Montar a manhã na TV da central, trocando os quatro de lugar. | `_co_tv = True` |
| `co_retrospectiva_fila` · `visível se "chegada" not in co_retro_fila_regras` · linha 404 | Ordem de chegada: quem chegou primeiro é chamado primeiro. | `_co_regra = "chegada"` |
| `co_retrospectiva_fila` · `visível se "prioridade" not in co_retro_fila_regras` · linha 406 | Prioridade, e no empate quem chegou primeiro. | `_co_regra = "prioridade"` |
| `co_retrospectiva_fila` · `visível se "prazo" not in co_retro_fila_regras` · linha 408 | Prioridade, e no empate quem tem o prazo mais curto. | `_co_regra = "prazo"` |
| `co_retrospectiva_fila` · `visível se co_retro_fila_regras` · linha 410 | Ficar com esta regra. | `jump .fim_fila` |
| `co_retrospectiva_fila` · linha 486 | A: não dá alarme falso, mesmo deixando dois urgentes passarem. | `co_retro_triagem = "a"` |
| `co_retrospectiva_fila` · linha 489 | B: pega os três urgentes, e alguém confere os cinco que ela marcou. | `co_retro_triagem = "b"` |
| `co_retrospectiva_fila` · linha 492 | Nenhuma: abrir os oito à mão. | `co_retro_triagem = "manual"` |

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
| 257 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 264 | `co_ensaio_registro` | `else` |
| 281 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 283 | `co_ensaio_registro` | `else` |
| 300 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 302 | `co_ensaio_registro` | `else` |
| 310 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 312 | `co_ensaio_registro` | `else` |
| 317 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 319 | `co_ensaio_registro` | `else` |
| 324 | `co_ensaio_registro` | `if co_ensaio_papel == "rollback"` |
| 326 | `co_ensaio_registro` | `else` |
| 340 | `co_janela_reversao` | `if co_ensaio_reversao == "marca"` |
| 343 | `co_janela_reversao` | `elif co_ensaio_reversao == "restauracao"` |
| 347 | `co_janela_reversao` | `elif co_ensaio_reversao == "pausa"` |
| 350 | `co_janela_reversao` | `else` |
| 357 | `co_acompanhamento_cena` | `if co_ensaio_reversao == "marca"` |
| 359 | `co_acompanhamento_cena` | `elif co_ensaio_reversao == "restauracao"` |
| 361 | `co_acompanhamento_cena` | `elif co_ensaio_reversao == "pausa"` |
| 364 | `co_acompanhamento_cena` | `if co_ensaio_reversao` |
| 368 | `co_acompanhamento_cena` | `while _co_i < len(_co_itens)` |
| 394 | `co_retrospectiva_fila` | `if getattr(store, "_co_tv", False) and not renpy.is_skipping()` |
| 413 | `co_retrospectiva_fila` | `if not co_retro_fila_primeira` |
| 419 | `co_retrospectiva_fila` | `if _co_regra == "chegada" and co_fila_simular("chegada")["atrasados"]` |
| 421 | `co_retrospectiva_fila` | `if len(co_retro_fila_regras) < 3` |
| 435 | `co_retrospectiva_fila` | `if _co_acao[0] == "voltar"` |
| 440 | `co_retrospectiva_fila` | `if _co_acao[0] == "fim"` |
| 443 | `co_retrospectiva_fila` | `if not co_fila_simular_ordem(_co_ordem)["atrasados"]` |
| 444 | `co_retrospectiva_fila` | `if co_fila_regra_da_ordem(_co_ordem) == "prazo"` |
| 446 | `co_retrospectiva_fila` | `else` |
| 451 | `co_retrospectiva_fila` | `if _co_regra` |
| 452 | `co_retrospectiva_fila` | `if not co_retro_fila_primeira` |
| 455 | `co_retrospectiva_fila` | `if _co_regra not in co_retro_fila_regras` |
| 457 | `co_retrospectiva_fila` | `if not _co_edson and "48303" in co_fila_simular_ordem(_co_ordem)["atrasados"]` |
| 469 | `co_retrospectiva_fila` | `if co_retro_aula_aplicada("fila")` |
| 473 | `co_retrospectiva_fila` | `if _co_obs` |
| 475 | `co_retrospectiva_fila` | `if _co_novo` |
| 496 | `co_retrospectiva_fila` | `if co_retro_aula_aplicada("ia")` |
| 500 | `co_retrospectiva_fila` | `if _co_novo` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 250 | `scene bg quarto_noite` |
| 258 | `scene bg compasso_escritorio_telas_noite` |
| 259 | `show co_legado mesa_neutral at corp_mesa(980, 205, 0.46)` |
| 265 | `scene bg compasso_escritorio_telas_noite` |
| 266 | `show co_qualidade neutral at corp_pos(900, 0.62)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 433 | `co_retrospectiva_fila` | `call screen co_fila_tela(_co_ordem)` |

</details>

<!-- story-docs:end -->

### Semana 6 · Foi o Edson que ligou?

Uma conta roubada baixa a agenda da empresa. A equipe contém o acesso sem perder o registro e combina como confirmar um pedido de senha. Minijogo opcional: "Porta fechada, luz acesa".

Fonte: [game/story/rota_corporativo/co_16b_incidente.rpy](../../game/story/rota_corporativo/co_16b_incidente.rpy).

<!-- story-docs:begin game/story/rota_corporativo/co_16b_incidente.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `co_16b_aviso` · linha 210 | Esperar a investigação terminar, para não assustar ninguém com informação pela metade. | `decisao("co_inc_ok_avisar", False)`; `corp_foco("co_dev", 1.18)` |
| `co_16b_aviso` · linha 222 | Avisar agora quem decide, com o que já se sabe e o que ainda falta saber. | `co_inc_ok_avisar = True`; `decisao("co_inc_ok_avisar", True)` |
| `co_16b_aviso` · linha 225 | Escrever no grupo geral: "A conta do Edson foi invadida, troquem a senha." | `decisao("co_inc_ok_avisar", False)`; `corp_foco("co_dev", 1.18)` |
| `co_16b_aviso` · `if not co_inc_ok_avisar` · linha 239 | Primeiro para quem decide: o que já se sabe, o que falta saber, o que fazer e quando vem a próxima notícia. | `co_inc_ok_avisar = True` |
| `co_16b_regra` · linha 283 | Perguntar o CPF e a data de nascimento antes de trocar. | `decisao("co_inc_ok_regra", False)`; `call mensagem_recebida_entrada("co_qualidade") from _co_16b_mensagem_ingrid` |
| `co_16b_regra` · linha 291 | Fazer um treinamento e pedir mais atenção à equipe. | `decisao("co_inc_ok_regra", False)` |
| `co_16b_regra` · linha 295 | Ligar de volta para o número do cadastro ou confirmar com o gestor. Sem confirmação, não troca: vai para o plantão. | `co_inc_ok_regra = True`; `decisao("co_inc_ok_regra", True)`; `corp_foco("co_supervisora", 1.14)`; `cam25_sai()` |
| `co_16b_regra` · `if not co_inc_ok_regra` · linha 309 | Quem liga de volta é a central, para o número do cadastro. Ou o gestor confirma. Sem isso, a senha não muda e o plantão assume. | `co_inc_ok_regra = True` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 71 | `co_16b_incidente` | `if co_porta_feita` |
| 73 | `co_16b_incidente` | `else` |
| 101 | `co_16b_incidente` | `if co_porta_caiu` |
| 103 | `co_16b_incidente` | `else` |
| 105 | `co_16b_incidente` | `if co_porta_perdeu` |
| 107 | `co_16b_incidente` | `else` |
| 111 | `co_16b_incidente` | `if co_porta_caiu` |
| 115 | `co_16b_incidente` | `else` |
| 168 | `co_16b_chamado` | `if "co_p_vazio" in pistas` |
| 233 | `co_16b_aviso` | `if not co_inc_ok_avisar` |
| 250 | `co_16b_aviso` | `if game_hour >= 9` |
| 252 | `co_16b_aviso` | `else` |
| 272 | `co_16b_regra` | `if co_porta_caiu` |
| 274 | `co_16b_regra` | `else` |
| 303 | `co_16b_regra` | `if not co_inc_ok_regra` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 39 | `scene bg compasso_escritorio_manha` |
| 41 | `$ rw_audio_direct("problema")` |
| 44 | `show co_dev serious at corp_pos(1080, 0.62)` |
| 54 | `$ cg_mostrar("c4")` |
| 64 | `$ rw_audio_direct("contido")` |
| 68 | `scene bg compasso_escritorio_telas_manha` |
| 69 | `show co_dev mesa_neutral at corp_mesa(1240, 230, 0.44)` |
| 75 | `show co_solicitante campo zorder 45 at co_quadro_ligacao_chega()` |
| 79 | `show co_dev mesa_serious at corp_mesa(1240, 230, 0.44)` |
| 81 | `show co_solicitante campo_serio zorder 45 at co_quadro_ligacao` |
| 94 | `scene bg compasso_escritorio_janela_tarde` |
| 95 | `show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)` |
| 96 | `show co_legado neutral at corp_pos(690, 0.60)` |
| 109 | `show co_dev mesa_thinking at corp_mesa(1215, 225, 0.33)` |
| 121 | `show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)` |
| 134 | `scene bg compasso_escritorio_telas_manha` |
| 135 | `show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)` |
| 141 | `show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)` |
| 145 | `show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)` |
| 155 | `$ rw_audio_direct("recuperacao")` |
| 157 | `scene bg torre_reuniao_ilha` |
| 158 | `show co_supervisora thinking at corp_ponta(760)` |
| 159 | `show co_dev serious at corp_ponta(1030)` |
| 160 | `show co_qualidade ilha_serious at corp_tela` |
| 161 | `show co_legado ilha_serious at corp_tela` |
| 179 | `show co_supervisora neutral at corp_ponta(760)` |
| 183 | `show co_dev thinking at corp_ponta(1030)` |
| 185 | `show co_qualidade ilha_neutral at corp_tela` |
| 197 | `scene bg torre_reuniao_mesa` |
| 198 | `show co_mentora neutral at torre_mesa_de_pe` |
| 199 | `show co_dev mesa_serious at corp_mesa(930, 270, 0.33)` |
| 200 | `show co_qualidade mesa_neutral at corp_mesa(1500, 190, 0.48)` |
| 213 | `scene bg torre_reuniao_mesa` |
| 215 | `show co_mentora neutral at torre_mesa_de_pe` |
| 216 | `show co_dev mesa_thinking at corp_mesa(930, 270, 0.33)` |
| 217 | `show co_qualidade mesa_neutral at corp_mesa(1500, 190, 0.48)` |
| 228 | `show co_dev mesa_thinking at corp_mesa(930, 270, 0.33)` |
| 245 | `show co_qualidade mesa_serious at corp_mesa(1500, 190, 0.48)` |
| 248 | `show co_dev mesa_neutral at corp_mesa(930, 270, 0.33)` |
| 263 | `scene bg central_atendimento_baia` |
| 264 | `show co_supervisora neutral at corp_pos(930, 0.60)` |
| 265 | `show co_dev serious at corp_pos(1250, 0.54)` |
| 276 | `show co_supervisora thinking at corp_pos(930, 0.60)` |
| 286 | `show co_qualidade portrait at retrato_remoto` |
| 298 | `show co_supervisora neutral at corp_pos(930, 0.60)` |
| 318 | `show co_supervisora neutral at corp_pos(930, 0.60)` |
| 319 | `show co_dev serious at corp_pos(1250, 0.54)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 62 | `co_16b_incidente` | `call co_minijogo_porta_luz from _co_16b_porta_luz` |
| 87 | `co_16b_incidente` | `call co_16b_chamado from _co_16b_chamado` |
| 88 | `co_16b_incidente` | `call co_16b_aviso from _co_16b_aviso` |
| 89 | `co_16b_incidente` | `call co_16b_regra from _co_16b_regra` |
| 177 | `co_16b_chamado` | `call pausa_de_conversa("nada") from _co_16b_pausa` |
| 285 | `co_16b_regra` | `call mensagem_recebida_entrada("co_qualidade") from _co_16b_mensagem_ingrid` |

</details>

<!-- story-docs:end -->

### Semanas 5 e 8 · Kauã e a agenda do salão

A agenda do salão da madrinha é o sistema antigo que o próprio Kauã escreveu. A escolha de como mexer nela volta na despedida.

Fonte: [game/story/rota_corporativo/evolucao_kaua.rpy](../../game/story/rota_corporativo/evolucao_kaua.rpy).

<!-- story-docs:begin game/story/rota_corporativo/evolucao_kaua.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `evolucao_kaua_salao` · linha 30 | Guarda uma cópia, testa como ela funciona hoje e muda só o que quebrou | `co_kaua_agenda = "cuidado"` |
| `evolucao_kaua_salao` · linha 33 | Reescreve tudo no fim de semana, agora que sabe programar melhor | `co_kaua_agenda = "reescrever"` |
| `evolucao_kaua_salao` · linha 38 | Tira a linha que ele mandou deixar e vê o que acontece | `co_kaua_agenda = "apagar"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 66 | `evolucao_kaua_saida` | `if co_kaua_agenda` |
| 75 | `evolucao_kaua_saida` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `show co_dev serious at corp_pos(700, 0.72)` |
| 14 | `show co_dev thinking at corp_pos(700, 0.72)` |
| 18 | `show co_dev celular at corp_pos(700, 0.72)` |
| 26 | `show co_dev thinking at corp_pos(700, 0.72)` |
| 40 | `show co_dev celular at corp_pos(700, 0.72)` |
| 45 | `show co_dev celular at corp_pos(700, 0.72)` |
| 49 | `show co_dev serious at corp_pos(700, 0.72)` |
| 53 | `show co_dev neutral at corp_pos(700, 0.72)` |
| 63 | `show co_dev neutral at corp_pos(900, 0.62)` |
| 69 | `show co_legado neutral at corp_pos(1320, 0.50)` |

</details>

<!-- story-docs:end -->

## Fontes complementares

- [game/data/routes.rpy](../../game/data/routes.rpy) · produto, equipe, registros e conquistas.
- [game/data/intermissoes_corporativo.rpy](../../game/data/intermissoes_corporativo.rpy) · ações semanais e agenda.
- [game/logic/entrega_projeto.rpy](../../game/logic/entrega_projeto.rpy) e [game/logic/avaliacao_projeto.rpy](../../game/logic/avaliacao_projeto.rpy) · publicação e resultado do projeto.
- [game/data/audio_local.json](../../game/data/audio_local.json) e [game/logic/audio_local.rpy](../../game/logic/audio_local.rpy) · direção sonora contextual.
- [game/data/figurinos_integracao.rpy](../../game/data/figurinos_integracao.rpy) e [game/data/figurinos_expressoes.rpy](../../game/data/figurinos_expressoes.rpy) · composição de personagens.
- [Arco comum de Joice](joice.md) · [Favores](favores/README.md) · [Abertura e epílogo](abertura-e-epilogo.md)
