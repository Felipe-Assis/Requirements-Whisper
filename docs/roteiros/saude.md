# Saúde — ByeByeFumo

No Instituto de Saúde Respiratória da Universidade da Guanabara (ISR-UG) e no prédio do projeto, o protagonista acompanha uma equipe universitária que desenvolve o sistema web clínico ByeByeFumo. Entender cadastro, escalas, fluxo de atendimento e restrições das médicas aproxima engenharia e cuidado com pessoas. A integração com Adeus Cigarro exige negociação de escopo, enquanto a oficina permite comprovar o fluxo de cadastro em dados fictícios.

**Entrada:** escolha da vaga em `scene_1_quarto`, com `chosen_job="saude"`. A abertura comum retorna à cadeia de [game/script.rpy](../../game/script.rpy).

## Elenco e relações

Emily (`developer_requirements`), Joseph (`developer_coding`), César (`developer_test`), Robert (`developer_management`), Lucas (`developer_ai`), Daiana (`developer_quality`), Heitor (`developer_project`) e Mateus (`developer_security`). Michelle e Nathalia são stakeholders. Sônia, Seu Ivo e Dona Célia participam de encontros opcionais do ambulatório.

## Oito semanas, cena a cena

| Semana | Cena / label | Acontecimento |
|---|---|---|
| 1 | [Chegada à equipe](#cena-2) · `scene_2_escritorio` | Emily recebe o protagonista no prédio do projeto e apresenta a equipe de oito integrantes, sete além dela, suas funções e contatos. O caminho só ocorre para a vaga de Saúde. |
| 1 | [Reunião inicial](#cena-3) · `scene_3_reuniao_inicial` | O sistema clínico é apresentado e o ciclo de desenvolvimento organiza a jornada; conhecer a equipe abre possibilidades de acompanhamento. |
| 1 | [Primeiro retorno ao quarto](#cena-4) · `scene_4_retorno_casa` | O protagonista consulta materiais e registra o que conheceu antes de encerrar a primeira semana. |
| 2 | [Preparação de entrevista](#cena-5) · `scene_5_preparacao_entrevista` | A equipe prepara perguntas e fontes para ouvir as médicas, priorizando exemplos de uso em vez de soluções prontas. |
| 2 | [Entrevista clínica](#cena-6) · `scene_6_entrevista_stakeholders` | Michelle e Nathalia trazem rotina, necessidades e restrições do atendimento. As escolhas de pergunta mudam o feedback e a aprendizagem registrada. |
| 2 | [Classificação de requisitos](#cena-7) · `scene_7_avaliacao_requisitos` | Necessidades funcionais, usabilidade e desejos são distinguidos com revisão orientada e registros. |
| 2 | [Café com colegas](#cena-8) · `scene_8_cafe_informal` | A conversa informal aproxima pessoas e permite diferentes interesses e respostas, sem substituir a entrevista. |
| 2 | [Reflexão da semana](#cena-9) · `scene_9_retorno_casa_sem2` | O quarto acolhe os materiais da elicitação e as escolhas de retomada de estudo e descanso. |
| 3 | [Casos de uso](#cena-10) · `scene_10_criacao_casos_uso` | O cadastro de paciente transforma necessidades em fluxo, incluindo alternativas e exceções. |
| 3 | [Almoço da equipe](#cena-11) · `scene_11_almoco_equipe` | A escolha de interlocutores explora convivência, interesses e ajuda entre colegas. |
| 3 | [Especificação e inspeção](#cena-12) · `scene_12_especificacao_requisitos` | A equipe procura ausência, ambiguidade e informação estranha antes de fechar requisitos e critérios; escrita livre permanece distinta de correção automática. |
| 3 | [Revisão em casa](#cena-13) · `scene_13_retorno_casa_sem3` | O protagonista retoma a especificação e a experiência da semana no notebook. |
| 4 | [Arquitetura e negociação](#cena-14) · `scene_14_discussao_arquitetura` | Trade-offs técnicos encontram pedido de integração com Adeus Cigarro. O acordo pode priorizar a base ou investigar antes de prometer. |
| 4 | [Aniversário surpresa](#cena-15) · `scene_15_aniversario_surpresa` | Preparativos e conversas sociais fortalecem vínculos por contribuições diferentes à comemoração. |
| 5 | [Gestão do trabalho](#cena-16) · `scene_16_reuniao_gerenciamento` | Capacidade, risco, prazo e prioridades precisam caber num plano de entrega. |
| 5 | [Estudo técnico](#cena-17) · `scene_17_tarde_estudos_tecnicos` | A teoria é retomada em estudo e conversas que preparam implementação e qualidade. |
| 6 | [Implementação e seus custos](#cena-18) · `scene_18_codificacao_implementacao` | Quatro abordagens mudam tempo e bugs narrativos. A oficina de cadastro guarda a configuração e os casos ensaiados. A abordagem inovadora pode levar à noite em claro ou à revisão descansada no dia seguinte. |
| 6 | [Finalização após descanso](#cena-182) · `scene_18_2_codificacao_final` | Ramo de scene_18: escolher duas revisões entre função, validação, documentação e dica de automação. Forma de entrega muda distintivos; função + validação pode reparar bugs narrativos. O painel técnico continua dependente dos casos reais. |
| 7 | [Testes e segurança](#cena-19) · `scene_19_testes_seguranca` | A equipe testa integrações, acesso e recuperação, trazendo os riscos concretos da entrega para a conversa. |
| 8 | [Implantação](#cena-20) · `scene_20_deploy_final` | Preparação, ambiente, pipeline e reversão são considerados antes da apresentação. |
| 8 | [Apresentação e avaliação](#cena-21) · `scene_21_avaliacao_final` | O painel incorpora a revisão demonstrada e informa resultados e pendências. O acordo da arquitetura e a proximidade da equipe retornam em falas próprias. |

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


**Escopo desta entrega:** Cinco casos de cadastro fictício: a ordem de validação e gravação, duplicata, ausência de documento e acordo provisório precisam conservar a evidência da revisão demonstrada. Isso não avalia o sistema clínico inteiro. Proximidade da equipe exige soma de amizade ≥30; a fala social extra da apresentação usa ≥50.

## Percurso opcional da rota

As cenas abaixo ficam em `game/story/intermissoes/saude/`. Elas podem não ser vistas numa campanha: a escolha de atividade, presença, semana e custo determinam acesso. Os oito arquivos semanais incluem atividades diferentes, não oito eventos obrigatórios. As condições de cada opção estão no apêndice.

| Semana / apoio | Fonte | Labels oferecidos |
|---|---|---|
| comum | [game/story/intermissoes/saude/comum.rpy](../../game/story/intermissoes/saude/comum.rpy) | `im_saude_conversar_developer_requirements`, `im_saude_conversar_developer_ai`, `im_saude_conversar_developer_coding`, `im_saude_conversar_developer_management`, `im_saude_conversar_developer_quality`, `im_saude_conversar_developer_project`, `im_saude_conversar_developer_security`, `im_saude_conversar_developer_test`, `im_saude_conversar_doutora_2`, `im_saude_fio_developer_requirements_1`, `im_saude_fio_developer_requirements_2`, `im_saude_fio_developer_requirements_3`, `im_saude_fio_developer_ai_1`, `im_saude_fio_developer_ai_2`, `im_saude_fio_developer_ai_3`, `im_saude_fio_developer_coding_1`, `im_saude_fio_developer_coding_2`, `im_saude_fio_developer_coding_3`, `im_saude_fio_developer_management_1`, `im_saude_fio_developer_management_2`, `im_saude_fio_developer_management_3`, `im_saude_fio_developer_quality_1`, `im_saude_fio_developer_quality_2`, `im_saude_fio_developer_quality_3`, `im_saude_fio_developer_project_1`, `im_saude_fio_developer_project_2`, `im_saude_fio_developer_project_3`, `im_saude_fio_developer_security_1`, `im_saude_fio_developer_security_2`, `im_saude_fio_developer_security_3`, `im_saude_fio_developer_test_1`, `im_saude_fio_developer_test_2`, `im_saude_fio_developer_test_3`, `im_saude_fio_doutora_2_1`, `im_saude_fio_doutora_2_2`, `im_saude_fio_doutora_2_3`, `im_saude_descansar_cafe`, `im_saude_descansar_praca` |
| mentoria_encontros | [game/story/intermissoes/saude/mentoria_encontros.rpy](../../game/story/intermissoes/saude/mentoria_encontros.rpy) | `im_saude_mentoria_1`, `im_saude_mentoria_2`, `im_saude_mentoria_3`, `im_saude_mentoria_4`, `im_saude_mentoria_5` |
| retornos_pessoas | [game/story/intermissoes/saude/retornos_pessoas.rpy](../../game/story/intermissoes/saude/retornos_pessoas.rpy) | `im_saude_retorno_ivo`, `im_saude_retorno_celia` |
| s01 | [game/story/intermissoes/saude/s01.rpy](../../game/story/intermissoes/saude/s01.rpy) | `im_saude_abertura_1`, `im_saude_s1_estudar_sala_reunioes` |
| s02 | [game/story/intermissoes/saude/s02.rpy](../../game/story/intermissoes/saude/s02.rpy) | `im_saude_abertura_2`, `im_saude_s2_ajudar_developer_coding`, `im_saude_s2_estudar_sala_reunioes`, `im_saude_s2_observar_ambulatorio`, `im_saude_s2_conversar_doutora_1` |
| s03 | [game/story/intermissoes/saude/s03.rpy](../../game/story/intermissoes/saude/s03.rpy) | `im_saude_abertura_3`, `im_saude_s3_ajudar_developer_management`, `im_saude_s3_estudar_sala_reunioes`, `im_saude_s3_observar_ambulatorio` |
| s04 | [game/story/intermissoes/saude/s04.rpy](../../game/story/intermissoes/saude/s04.rpy) | `im_saude_abertura_4`, `im_saude_s4_conversar_developer_security`, `im_saude_s4_conversar_doutora_1`, `im_saude_s4_estudar_sala_reunioes`, `im_saude_s4_ajudar_developer_test`, `im_saude_s4_observar_ambulatorio` |
| s05 | [game/story/intermissoes/saude/s05.rpy](../../game/story/intermissoes/saude/s05.rpy) | `im_saude_abertura_5`, `im_saude_ajudar_developer_coding`, `im_saude_s5_estudar_sala_reunioes`, `im_saude_s5_ajudar_developer_security`, `im_saude_s5_observar_ambulatorio` |
| s06 | [game/story/intermissoes/saude/s06.rpy](../../game/story/intermissoes/saude/s06.rpy) | `im_saude_abertura_6`, `im_saude_s6_estudar_sala_reunioes`, `im_saude_s6_observar_ambulatorio`, `im_saude_ajudar_developer_security` |
| s07 | [game/story/intermissoes/saude/s07.rpy](../../game/story/intermissoes/saude/s07.rpy) | `im_saude_abertura_7`, `im_saude_s7_ajudar_developer_test`, `im_saude_s7_ajudar_developer_security`, `im_saude_s7_estudar_sala_reunioes`, `im_saude_s7_observar_ambulatorio`, `im_saude_s7_conversar_doutora_1` |
| s08 | [game/story/intermissoes/saude/s08.rpy](../../game/story/intermissoes/saude/s08.rpy) | `im_saude_abertura_8`, `im_saude_s8_conversar_developer_requirements`, `im_saude_s8_observar_ambulatorio` |

## Índice de escolhas e recursos por cena

<a id="cena-2"></a>

### Semana 1 · Chegada à equipe

Emily recebe o protagonista no prédio do projeto e apresenta a equipe de oito integrantes, sete além dela, suas funções e contatos. O caminho só ocorre para a vaga de Saúde.

Fonte: [game/story/act1_descoberta/scene_2_escritorio.rpy](../../game/story/act1_descoberta/scene_2_escritorio.rpy).

<!-- story-docs:begin game/story/act1_descoberta/scene_2_escritorio.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 3 | `scene_2_escritorio` | `if chosen_job == "saude"` |
| 134 | `scene_2_escritorio` | `if cena_olhar_feito("saude_escritorio", "colar")` |
| 140 | `scene_2_escritorio` | `elif cena_olhar_visto("saude_escritorio", "postit")` |
| 150 | `scene_2_escritorio` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 5 | `call cenario_chegada("predio_projeto", forcar=True) from _cn_sa_chegada` |
| 6 | `play music music_office_motivated fadein 1.5` |
| 11 | `scene bg escritorio_interior_tarde` |
| 19 | `show developer_requirements recepcao at chegada_a(700, 0.66)` |
| 30 | `$ cg_mostrar("s1")` |
| 38 | `show developer_requirements enthusiastic at chegada_a(620, 0.78)` |
| 42 | `show developer_test enthusiastic at chegada_a(1120, 0.52)` |
| 51 | `show developer_coding serious at chegada_a(1010, 0.40)` |
| 60 | `show developer_management thinking at chegada_a(1300, 0.70)` |
| 70 | `show developer_project serious at chegada_a(960, 0.46)` |
| 77 | `show developer_requirements neutral at chegada_a(620, 0.78)` |
| 80 | `show developer_quality positive at chegada_a(1240, 0.62)` |
| 89 | `show developer_ai positive at chegada_a(1340, 0.82)` |
| 100 | `show developer_security serious at chegada_a(1090, 0.44)` |
| 111 | `scene bg escritorio_chegada_perto` |
| 112 | `show developer_quality positive at chegada_a(1560, 0.84)` |
| 113 | `show developer_requirements recepcao at chegada_recepcao` |
| 125 | `scene bg escritorio_interior_tarde` |
| 127 | `show developer_requirements enthusiastic at chegada_a(900, 0.62)` |
| 135 | `show developer_management thinking at chegada_a(760, 0.55)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 4 | `scene_2_escritorio` | `call im_viagem_inicial("predio_projeto", 13, 30) from _im_viagem_inicial_saude` |
| 5 | `scene_2_escritorio` | `call cenario_chegada("predio_projeto", forcar=True) from _cn_sa_chegada` |
| 133 | `scene_2_escritorio` | `call cena_olhar("saude_escritorio") from _cena_olhar_saude_escritorio` |

</details>

<!-- story-docs:end -->
<a id="cena-3"></a>

### Semana 1 · Reunião inicial

O sistema clínico é apresentado e o ciclo de desenvolvimento organiza a jornada; conhecer a equipe abre possibilidades de acompanhamento.

Fonte: [game/story/act1_descoberta/scene_3_reuniao_inicial.rpy](../../game/story/act1_descoberta/scene_3_reuniao_inicial.rpy).

<!-- story-docs:begin game/story/act1_descoberta/scene_3_reuniao_inicial.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_3_reuniao_inicial` · linha 53 | Qual a importância de cada fase para o sucesso do projeto? | `add_friendship_point("developer_requirements", 1)` |
| `scene_3_reuniao_inicial` · linha 60 | E se uma etapa não for bem feita, o que pode acontecer? | `add_friendship_point("developer_quality", 1)` |
| `scene_3_reuniao_inicial` · linha 67 | Vocês usam métodos ágeis ou tradicionais? | `add_friendship_point("developer_management", 1)` |
| `scene_3_reuniao_inicial` · linha 121 | Prefiro aprender fazendo, mas gosto de pedir dicas. | `add_friendship_point("developer_coding", 1)` |
| `scene_3_reuniao_inicial` · linha 127 | Gosto de observar e anotar tudo antes de tentar. | `add_friendship_point("developer_requirements", 1)` |
| `scene_3_reuniao_inicial` · linha 130 | Posso ajudar no que for preciso! | `add_friendship_point("developer_test", 1)` |
| `scene_3_reuniao_inicial` · linha 154 | Para evitar vulnerabilidades desde o começo. | `add_friendship_point("developer_security", 1)` |
| `scene_3_reuniao_inicial` · linha 157 | Porque consertar bug de segurança no fim sai caro. | `add_friendship_point("developer_security", 1)` |
| `scene_3_reuniao_inicial` · linha 160 | Nunca pensei nisso, mas quero aprender. | Resposta: developer_security "Então já começou bem. A gente vai falar bastante disso no projeto, até revisando log e acesso, como pede a LGPD." id scene_3_reuniao_inicial_59ea5532 |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 4 | `scene bg sala_reunioes_tarde` |
| 5 | `show polo_pauta` |
| 8 | `play music music_office_concentrated_1 fadein 2.0` |
| 14 | `scene bg sala_reunioes_tarde_equipe` |
| 20 | `scene bg sala_reunioes_mesa_tarde` |
| 21 | `show developer_requirements enthusiastic at reuniao_de_pe` |
| 22 | `show developer_ai mesa positive at reuniao_perto` |
| 30 | `show developer_quality mesa positive at reuniao_perto` |
| 49 | `show developer_management mesa thinking at reuniao_perto` |
| 56 | `show developer_quality mesa positive at reuniao_meio` |
| 62 | `show developer_quality mesa serious at reuniao_meio` |
| 75 | `show developer_project mesa thinking at reuniao_meio` |
| 83 | `show developer_test mesa enthusiastic at reuniao_meio` |
| 84 | `show developer_coding mesa serious at reuniao_perto` |
| 93 | `show developer_quality mesa thinking at reuniao_perto` |
| 94 | `show developer_security mesa serious at reuniao_meio` |
| 104 | `show developer_ai mesa concentrated at reuniao_longe` |
| 105 | `show developer_coding mesa thinking at reuniao_perto` |
| 114 | `show developer_requirements enthusiastic at reuniao_de_pe` |
| 123 | `show developer_coding mesa serious at reuniao_perto` |
| 132 | `show developer_test mesa confident at reuniao_meio` |
| 139 | `show developer_quality mesa positive at reuniao_perto` |
| 148 | `show developer_security mesa serious at reuniao_meio` |
| 166 | `scene bg sala_reunioes_tarde` |
| 167 | `show polo_pauta` |

</details>

<!-- story-docs:end -->
<a id="cena-4"></a>

### Semana 1 · Primeiro retorno ao quarto

O protagonista consulta materiais e registra o que conheceu antes de encerrar a primeira semana.

Fonte: [game/story/act1_descoberta/scene_4_retorno_casa.rpy](../../game/story/act1_descoberta/scene_4_retorno_casa.rpy).

<!-- story-docs:begin game/story/act1_descoberta/scene_4_retorno_casa.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 6 | `scene_4_retorno_casa` | `if im_retorno_apresentado(1)` |
| 8 | `scene_4_retorno_casa` | `else` |
| 16 | `scene_4_retorno_casa` | `if not im_retorno_apresentado(1)` |
| 24 | `scene_4_retorno_casa` | `if not im_retorno_apresentado(1)` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_streets_focused fadein 1.8` |
| 11 | `scene bg transito_noite` |
| 20 | `play sound "audio/effects/bus.ogg"` |
| 25 | `call cenario_chegada("republica", forcar=True) from _sa_s1_casa_legada` |
| 29 | `play music music_home_reflecting fadein 2.0` |
| 30 | `scene bg quarto_noite` |
| 35 | `scene bg quarto_noite_mesa` |
| 57 | `show developer_requirements portrait at retrato_remoto` |
| 70 | `play music music_home_dreamy fadein 1.5` |
| 71 | `scene bg cozinha_noite` |
| 75 | `scene bg cozinha_noite_mesa` |
| 76 | `show npc_roommate mesa at cozinha_mesa_rafa` |
| 85 | `scene bg quarto_noite` |
| 98 | `scene black` |
| 99 | `show ultima_imagem sa_1` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 3 | `scene_4_retorno_casa` | `call im_intermissao(1) from _im_saude_s1` |
| 25 | `scene_4_retorno_casa` | `call cenario_chegada("republica", forcar=True) from _sa_s1_casa_legada` |
| 47 | `scene_4_retorno_casa` | `call screen av_documento_tela(anotacoes_documento("sa_doc_anotacoes_sem1"))` |
| 56 | `scene_4_retorno_casa` | `call mensagem_recebida_entrada("developer_requirements") from _feedback_scene_4_retorno_casa_52` |
| 66 | `scene_4_retorno_casa` | `call screen contacts_screen` |
| 80 | `scene_4_retorno_casa` | `call convivencia_trocar_contato("npc_roommate")` |

</details>

<!-- story-docs:end -->
<a id="cena-5"></a>

### Semana 2 · Preparação de entrevista

A equipe prepara perguntas e fontes para ouvir as médicas, priorizando exemplos de uso em vez de soluções prontas.

Fonte: [game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy](../../game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy).

<!-- story-docs:begin game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_5_preparacao_entrevista` · linha 52 | Desculpe o atraso, o ônibus demorou demais. | Resposta: developer_requirements "Imagina, ônibus é assim mesmo. Você chegou, é o que importa." id scene_5_preparacao_entrevista_bf9b9fdb |
| `scene_5_preparacao_entrevista` · linha 54 | Fiquei revisando as perguntas no caminho para não fazer feio na entrevista! | `add_friendship_point("developer_requirements", 1)` |
| `scene_5_preparacao_entrevista` · linha 57 | Me atrasei. Prometo que foi só hoje! | Resposta: developer_requirements "Relaxa, eu nem sou sua chefe pra brigar por isso! Só não vai virar rotina, hein?" id scene_5_preparacao_entrevista_cc7754d1 |
| `scene_5_preparacao_entrevista` · linha 64 | Sim, pego dois cafés e ofereço um para ela. | `add_friendship_point("developer_requirements", 1)` |
| `scene_5_preparacao_entrevista` · linha 68 | Só pego para mim, preciso acordar! | Resposta: "{i}Você pega seu café e sente o calor da xícara ajudar a despertar.{/i}" id scene_5_preparacao_entrevista_cdde4bbd |
| `scene_5_preparacao_entrevista` · linha 70 | Prefiro não tomar café agora. | Resposta: "{i}Você decide esperar mais um pouco antes de tomar café.{/i}" id scene_5_preparacao_entrevista_d796b2f2 |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 34 | `scene_5_preparacao_entrevista` | `if persistent.vida_movimento` |
| 37 | `scene_5_preparacao_entrevista` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `play music music_home_dreamy fadein 1.0` |
| 12 | `scene bg quarto_manha` |
| 18 | `play sound "audio/local/sfx/alarm_clock.ogg" volume .55` |
| 24 | `scene bg transito_manha` |
| 29 | `scene bg transito_manha_ponto` |
| 30 | `show onibus_linha at onibus_longe` |
| 33 | `play sound "audio/effects/bus.ogg"` |
| 35 | `show onibus_linha at onibus_para` |
| 38 | `show onibus_linha at onibus_parado` |
| 42 | `play music music_office_relaxed fadein 1.0` |
| 43 | `scene bg escritorio_interior_manha_ocupado` |
| 48 | `show developer_requirements thinking at sa_lugar(left_zoom)` |
| 77 | `scene bg escritorio_manha_bancada` |
| 78 | `show developer_requirements mesa enthusiastic at sa_lugar(left_zoom)` |
| 94 | `play music music_office_concentrated_2 fadein 0.8` |
| 95 | `scene black` |

</details>

<!-- story-docs:end -->
<a id="cena-6"></a>

### Semana 2 · Entrevista clínica

Michelle e Nathalia trazem rotina, necessidades e restrições do atendimento. As escolhas de pergunta mudam o feedback e a aprendizagem registrada.

Fonte: [game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy](../../game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy).

<!-- story-docs:begin game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_6_entrevista_stakeholders` · linha 40 | Pergunto quais funções elas gostariam de ter no sistema novo. | `decisao("saude_d6_abertura", False)` |
| `scene_6_entrevista_stakeholders` · linha 44 | Peço que contem uma situação recente em que o sistema atual atrapalhou o atendimento. | `add_friendship_point("doutora_2", 1)` |
| `scene_6_entrevista_stakeholders` · linha 47 | Pergunto se preferem um sistema com uma tela só ou com várias abas. | `decisao("saude_d6_abertura", False)` |
| `scene_6_entrevista_stakeholders` · `if not decisao_adequada("saude_d6_abertura")` · linha 55 | Doutoras, podem me contar a última vez em que o sistema atrapalhou um atendimento? | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_6_entrevista_stakeholders` · linha 65 | (Esperar.) | `saude_pausa_nathalia = True`; `cam25_foco(0.76, 0.36, 1.18, t=2.0)`; `call pausa_de_conversa from _pausa_nathalia`; `cam25_foco(0.49, 0.38, 1.18)`; `cam25_foco(0.76, 0.36, 1.14)` |
| `scene_6_entrevista_stakeholders` · linha 78 | E o que mais atrapalhou nesse dia? | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_6_entrevista_stakeholders` · linha 87 | (Esperar.) | `cam25_foco(0.49, 0.38, 1.24, t=2.0)`; `call pausa_de_conversa from _pausa_michelle` |
| `scene_6_entrevista_stakeholders` · linha 92 | (Seguir com a entrevista.) | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_6_entrevista_stakeholders` · linha 121 | Priorizar notificações, mas sem esquecer relatórios. | `add_friendship_point("doutora_2", 1)`; `add_friendship_point("doutora_1", 1)` |
| `scene_6_entrevista_stakeholders` · linha 126 | Concordo com a [NOME_DOUTORA_1], relatórios bem feitos são essenciais. | `add_friendship_point("doutora_1", 1)` |
| `scene_6_entrevista_stakeholders` · linha 130 | Concordo com a [NOME_DOUTORA_2], notificações são urgentes para o dia a dia. | `add_friendship_point("doutora_2", 1)` |
| `scene_6_entrevista_stakeholders` · linha 143 | Anoto "o cadastro deve ser prático" e deixo a equipe decidir o que isso quer dizer. | `decisao("saude_d6_ambiguidade", False)` |
| `scene_6_entrevista_stakeholders` · linha 147 | Sugiro um cadastro mais moderno, com menos campos na tela. | `decisao("saude_d6_ambiguidade", False)` |
| `scene_6_entrevista_stakeholders` · linha 151 | Pergunto o que ela precisa conseguir fazer no cadastro que hoje não consegue. | `decisao("saude_d6_ambiguidade", True)` |
| `scene_6_entrevista_stakeholders` · `if not decisao_adequada("saude_d6_ambiguidade")` · linha 157 | Doutora, o que mais toma seu tempo no cadastro hoje? O que precisaria mudar? | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_6_entrevista_stakeholders` · linha 170 | Como lidam com histórico de saúde, comorbidades e psiquiatria? | Resposta: doutora_1 "É difícil manter tudo em dia. O sistema podia sugerir o preenchimento com base nas consultas passadas, e aceitar exame digitalizado. E a parte das comorbidades psiquiátricas, das escalas HAD e AUDIT, ainda é quase toda na mão." |
| `scene_6_entrevista_stakeholders` · linha 173 | Sobre uso de outras substâncias, álcool e tabagismo: algum ponto crítico? | Resposta: doutora_2 "Tem, sim. Eu preciso de um alerta quando o paciente tá em risco por álcool ou outras drogas. E de campo pra anotar a frequência, a quantidade e as tentativas de parar." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 45 | `scene_6_entrevista_stakeholders` | `if decisao("saude_d6_abertura", True)` |
| 52 | `scene_6_entrevista_stakeholders` | `if not decisao_adequada("saude_d6_abertura")` |
| 99 | `scene_6_entrevista_stakeholders` | `if decisao_adequada("saude_d6_abertura")` |
| 101 | `scene_6_entrevista_stakeholders` | `else` |
| 154 | `scene_6_entrevista_stakeholders` | `if not decisao_adequada("saude_d6_ambiguidade")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `play music music_office_relaxed fadein 1.0` |
| 11 | `scene bg escritorio_medica` |
| 12 | `show saude_entrevista` |
| 22 | `scene bg escritorio_medica_mesa` |
| 23 | `show developer_requirements entrevista neutral at cafe_lugar` |
| 24 | `show doutora_1 mesa neutral at cafe_lugar` |
| 25 | `show doutora_2 mesa neutral at cafe_lugar` |
| 42 | `show developer_requirements entrevista thinking` |
| 49 | `show developer_requirements entrevista thinking` |
| 59 | `show doutora_1 mesa serious` |
| 60 | `show doutora_2 mesa serious` |
| 72 | `show doutora_2 mesa neutral` |
| 74 | `show doutora_1 mesa thinking` |
| 76 | `show doutora_2 mesa serious` |
| 81 | `show doutora_1 mesa serious` |
| 90 | `show doutora_1 mesa thinking` |
| 97 | `show doutora_1 mesa thinking` |
| 98 | `show developer_requirements entrevista enthusiastic` |
| 106 | `show doutora_2 mesa neutral` |
| 109 | `show doutora_1 mesa neutral` |
| 116 | `show developer_requirements entrevista thinking` |
| 124 | `show developer_requirements entrevista enthusiastic` |
| 145 | `show developer_requirements entrevista thinking` |
| 149 | `show developer_requirements entrevista thinking` |
| 162 | `show developer_requirements entrevista positive` |
| 185 | `show developer_requirements entrevista enthusiastic` |
| 191 | `show doutora_1 neutral at center_zoom` |
| 192 | `show doutora_2 neutral at right_zoom` |
| 196 | `show doutora_2 positive` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 10 | `scene_6_entrevista_stakeholders` | `call cidade_passagem("interno", "instituto") from _cv_sa_entrevista` |
| 68 | `scene_6_entrevista_stakeholders` | `call pausa_de_conversa from _pausa_nathalia` |
| 89 | `scene_6_entrevista_stakeholders` | `call pausa_de_conversa from _pausa_michelle` |

</details>

<!-- story-docs:end -->
<a id="cena-7"></a>

### Semana 2 · Classificação de requisitos

Necessidades funcionais, usabilidade e desejos são distinguidos com revisão orientada e registros.

Fonte: [game/story/act2_levantamento/scene_7_avaliacao_requisitos.rpy](../../game/story/act2_levantamento/scene_7_avaliacao_requisitos.rpy).

<!-- story-docs:begin game/story/act2_levantamento/scene_7_avaliacao_requisitos.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_7_avaliacao_requisitos` · linha 47 | Claro, quero sempre melhorar! | `add_friendship_point("developer_quality", 1)` |
| `scene_7_avaliacao_requisitos` · linha 50 | Acho que fiz o possível, mas aceito críticas. | Resposta: developer_requirements "Ninguém levanta tudo de primeira, pode ficar em paz. Na próxima conversa a gente confirma o que faltou." |
| `scene_7_avaliacao_requisitos` · linha 52 | Só se for algo rápido, o dia foi longo... | Resposta: developer_quality "Uma só, então. Quando alguém disser que o sistema tem que ser rápido, pergunta quanto tempo dá pra esperar." |
| `scene_7_avaliacao_requisitos` · linha 74 | Requisito não funcional. | `decisao("saude_d7_carga_tabagica", False)` |
| `scene_7_avaliacao_requisitos` · linha 78 | Requisito funcional. | `decisao("saude_d7_carga_tabagica", True)` |
| `scene_7_avaliacao_requisitos` · linha 82 | Desejo da médica. | `decisao("saude_d7_carga_tabagica", False)` |
| `scene_7_avaliacao_requisitos` · `if not decisao_adequada("saude_d7_carga_tabagica")` · linha 90 | É funcional: descreve uma ação do sistema, com entrada e resultado. | Resposta: developer_requirements "Isso mesmo. Próximo!" |
| `scene_7_avaliacao_requisitos` · linha 102 | Desejo da equipe clínica. | `decisao("saude_d7_desempenho", False)` |
| `scene_7_avaliacao_requisitos` · linha 106 | Requisito funcional. | `decisao("saude_d7_desempenho", False)` |
| `scene_7_avaliacao_requisitos` · linha 110 | Requisito não funcional. | `decisao("saude_d7_desempenho", True)` |
| `scene_7_avaliacao_requisitos` · `if not decisao_adequada("saude_d7_desempenho")` · linha 118 | É não funcional: diz como o sistema precisa se comportar, com uma medida. | Resposta: developer_quality "Isso. E esse já nasce pronto pra testar." |
| `scene_7_avaliacao_requisitos` · linha 125 | Requisito não funcional de aparência. | `decisao("saude_d7_tela_verde", False)` |
| `scene_7_avaliacao_requisitos` · linha 129 | Requisito funcional. | `decisao("saude_d7_tela_verde", False)` |
| `scene_7_avaliacao_requisitos` · linha 133 | Desejo, para confirmar depois. | `decisao("saude_d7_tela_verde", True)` |
| `scene_7_avaliacao_requisitos` · `if not decisao_adequada("saude_d7_tela_verde")` · linha 141 | É desejo: anoto e confirmo com as médicas antes de virar requisito. | Resposta: developer_requirements "Combinado. A gente não joga o desejo fora, só não deixa ele passar na frente do que é necessário." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 31 | `scene_7_avaliacao_requisitos` | `if decisao_adequada("saude_d6_abertura") and decisao_adequada("saude_d6_ambiguidade")` |
| 33 | `scene_7_avaliacao_requisitos` | `elif decisao_adequada("saude_d6_abertura")` |
| 35 | `scene_7_avaliacao_requisitos` | `elif decisao_adequada("saude_d6_ambiguidade")` |
| 37 | `scene_7_avaliacao_requisitos` | `elif "saude_d6_abertura" in aprendizagem` |
| 39 | `scene_7_avaliacao_requisitos` | `else` |
| 87 | `scene_7_avaliacao_requisitos` | `if not decisao_adequada("saude_d7_carga_tabagica")` |
| 115 | `scene_7_avaliacao_requisitos` | `if not decisao_adequada("saude_d7_desempenho")` |
| 138 | `scene_7_avaliacao_requisitos` | `if not decisao_adequada("saude_d7_tela_verde")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 2 | `$ rw_audio_direct("social")` |
| 11 | `play music music_office_focused fadein 1.0` |
| 12 | `scene bg escritorio_interior_tarde_ocupado` |
| 19 | `scene bg escritorio_tarde_bancada` |
| 20 | `show developer_requirements mesa thinking at sa_lugar(left_zoom)` |
| 21 | `show developer_quality positive at sa_lugar(right_zoom)` |
| 29 | `show developer_requirements mesa neutral` |
| 57 | `scene bg escritorio_tarde_quadro` |
| 58 | `show developer_requirements enthusiastic at sa_lugar(left_zoom)` |
| 59 | `show developer_quality positive at sa_lugar(right_zoom)` |
| 69 | `$ rw_audio_direct("foco")` |
| 76 | `show developer_requirements thinking at sa_lugar(left_zoom)` |
| 80 | `show developer_requirements positive at sa_lugar(left_zoom)` |
| 84 | `show developer_requirements thinking at sa_lugar(left_zoom)` |
| 94 | `show developer_requirements neutral at sa_lugar(left_zoom, 420)` |
| 97 | `show developer_requirements neutral at sa_lugar(left_zoom)` |
| 104 | `show developer_quality thinking at sa_lugar(right_zoom)` |
| 108 | `show developer_quality thinking at sa_lugar(right_zoom)` |
| 112 | `show developer_quality positive at sa_lugar(right_zoom)` |
| 127 | `show developer_requirements thinking at sa_lugar(left_zoom)` |
| 131 | `show developer_requirements thinking at sa_lugar(left_zoom)` |
| 135 | `show developer_requirements positive at sa_lugar(left_zoom)` |
| 145 | `show developer_requirements enthusiastic at sa_lugar(left_zoom)` |
| 148 | `$ rw_audio_direct("social")` |
| 154 | `scene bg escritorio_tarde_bancada` |
| 155 | `show developer_requirements mesa serious at sa_lugar(left_zoom)` |
| 160 | `show developer_quality thinking at sa_lugar(right_zoom)` |
| 166 | `show developer_requirements mesa enthusiastic` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 95 | `scene_7_avaliacao_requisitos` | `call vn_reacao_saude from _vn_saude_classificacao` |
| 173 | `scene_7_avaliacao_requisitos` | `call joice_cel_sa_s2 from _jc_gancho_sa_s2` |

</details>

<!-- story-docs:end -->
<a id="cena-8"></a>

### Semana 2 · Café com colegas

A conversa informal aproxima pessoas e permite diferentes interesses e respostas, sem substituir a entrevista.

Fonte: [game/story/act2_levantamento/scene_8_cafe_informal.rpy](../../game/story/act2_levantamento/scene_8_cafe_informal.rpy).

<!-- story-docs:begin game/story/act2_levantamento/scene_8_cafe_informal.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_8_cafe_informal` · linha 33 | Pergunto sobre experiências em projetos anteriores. | `add_friendship_point("developer_coding", 1)` |
| `scene_8_cafe_informal` · linha 39 | Falo sobre tecnologia nova ou tendências. | `add_friendship_point("developer_test", 1)` |
| `scene_8_cafe_informal` · linha 45 | Prefiro perguntar sobre hobbies e vida fora do trabalho. | `add_friendship_point("developer_test", 1)`; `add_friendship_point("developer_coding", 1)` |
| `scene_8_cafe_informal` · linha 52 | Peço dicas de como não se perder com tantas tarefas. | `add_friendship_point("developer_coding", 1)` |
| `scene_8_cafe_informal` · linha 58 | Conto um perrengue engraçado que vivi em outro estágio. | `add_friendship_point("developer_test", 1)` |
| `scene_8_cafe_informal` · linha 76 | Gosto de revisar o código dos outros e receber revisão também. | `add_friendship_point("developer_coding", 1)` |
| `scene_8_cafe_informal` · linha 80 | Prefiro revisar meu próprio código, me faz aprender com os próprios erros. | `add_friendship_point("developer_test", 1)` |
| `scene_8_cafe_informal` · linha 84 | O ideal é combinar os dois, né? | `add_friendship_point("developer_test", 1)`; `add_friendship_point("developer_coding", 1)` |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 4 | `play music music_coffee_break_energized fadein 1.0` |
| 5 | `scene bg empresa_cafe_tarde` |
| 14 | `show developer_coding neutral at left_zoom` |
| 15 | `show developer_test enthusiastic at right_zoom` |
| 24 | `scene bg empresa_cafe_tarde_balcao` |
| 25 | `show developer_coding cafe neutral at cafe_lugar` |
| 26 | `show developer_test cafe enthusiastic at cafe_lugar` |
| 35 | `show developer_coding cafe serious at cafe_lugar` |
| 37 | `show developer_test cafe enthusiastic at cafe_lugar` |
| 41 | `show developer_test cafe confident at cafe_lugar` |
| 43 | `show developer_coding cafe thinking at cafe_lugar` |
| 48 | `show developer_coding cafe neutral at cafe_lugar` |
| 50 | `show developer_test cafe confident at cafe_lugar` |
| 54 | `show developer_coding cafe thinking at cafe_lugar` |
| 56 | `show developer_test cafe enthusiastic at cafe_lugar` |
| 61 | `show developer_test cafe enthusiastic at cafe_lugar` |
| 63 | `show developer_coding cafe neutral at cafe_lugar` |
| 71 | `show developer_test cafe thinking at cafe_lugar` |
| 78 | `show developer_coding cafe neutral at cafe_lugar` |
| 82 | `show developer_test cafe confident at cafe_lugar` |
| 87 | `show developer_coding cafe neutral at cafe_lugar` |
| 95 | `show developer_ai cafe positive at cafe_lugar behind developer_coding` |
| 107 | `play music music_office_relaxed fadein 1.5` |
| 108 | `scene bg escritorio_interior_tarde_ocupado` |

</details>

<!-- story-docs:end -->
<a id="cena-9"></a>

### Semana 2 · Reflexão da semana

O quarto acolhe os materiais da elicitação e as escolhas de retomada de estudo e descanso.

Fonte: [game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy](../../game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy).

<!-- story-docs:begin game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 6 | `scene_9_retorno_casa_sem2` | `if im_retorno_apresentado(2)` |
| 8 | `scene_9_retorno_casa_sem2` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_streets_focused fadein 1.0` |
| 11 | `scene bg transito_noite` |
| 16 | `play sound "audio/effects/bus.ogg"` |
| 20 | `scene bg onibus_noite` |
| 25 | `call cenario_chegada("republica", forcar=True) from _sa_s2_casa_legada` |
| 28 | `play music music_home_reflecting fadein 1.5` |
| 29 | `scene bg quarto_noite` |
| 33 | `scene bg quarto_noite_mesa` |
| 51 | `scene bg quarto_noite` |
| 58 | `scene bg quarto_noite` |
| 71 | `play music music_home_dreamy fadein 1.0` |
| 72 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 3 | `scene_9_retorno_casa_sem2` | `call im_intermissao(2) from _im_saude_s2` |
| 25 | `scene_9_retorno_casa_sem2` | `call cenario_chegada("republica", forcar=True) from _sa_s2_casa_legada` |
| 42 | `scene_9_retorno_casa_sem2` | `call screen av_documento_tela(anotacoes_documento("sa_doc_anotacoes_sem2"))` |
| 50 | `scene_9_retorno_casa_sem2` | `call momento_mudei_de_numero from _momento_numero_saude` |
| 60 | `scene_9_retorno_casa_sem2` | `call presenca_elenco_conversa(2) from _presenca_saude_s2` |
| 61 | `scene_9_retorno_casa_sem2` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-10"></a>

### Semana 3 · Casos de uso

O cadastro de paciente transforma necessidades em fluxo, incluindo alternativas e exceções.

Fonte: [game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy](../../game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy).

<!-- story-docs:begin game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_10_criacao_casos_uso` · linha 92 | Pergunto sobre desafios enfrentados em projetos antigos. | Resposta: developer_requirements "Já vi sistema em que ninguém pensou no fluxo alternativo. O paciente esquecia o CPF e o cadastro travava inteiro! Desde então eu reviso com quem usa antes de fechar caso de uso." id scene_10_criacao_casos_uso_25410a8c |
| `scene_10_criacao_casos_uso` · linha 95 | Pergunto como manter o time motivado em tarefas repetitivas. | Resposta: developer_requirements "O que ajuda é jogar limpo com o time e comemorar as entregas pequenas também. E ir trocando de tarefa quando dá, pra ninguém ficar com peso demais." id scene_10_criacao_casos_uso_9827dded |
| `scene_10_criacao_casos_uso` · linha 98 | Falo sobre como a universidade está ajudando no trabalho. | Resposta: developer_requirements "Que legal ouvir isso! Eu uso a teoria todo dia, ainda mais quando tenho que explicar pros stakeholders por que a gente decidiu alguma coisa." id scene_10_criacao_casos_uso_5ac71608 |
| `scene_10_criacao_casos_uso` · `visível se pista_tem("saude_p_cpf")` · linha 101 | Contar o que vi na recepção do ambulatório: um paciente sem CPF, anotado num papel | `pista_usar("saude_p_cpf")`; `add_friendship_point("developer_requirements", 0.5)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 13 | `scene_10_criacao_casos_uso` | `if (agenda_estado(3, criar=False) or {}).get("realizadas", {}).get("terca") == "grupo"` |
| 15 | `scene_10_criacao_casos_uso` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_office_concentrated_1 fadein 1.0` |
| 9 | `scene bg escritorio_interior_manha_ocupado` |
| 20 | `show developer_requirements thinking at sa_lugar(left_zoom)` |
| 27 | `show developer_requirements positive at sa_lugar(left_zoom)` |
| 34 | `scene bg escritorio_manha_bancada` |
| 35 | `show developer_requirements mesa positive at sa_lugar(left_zoom)` |
| 45 | `show developer_requirements mesa neutral` |
| 51 | `show developer_requirements mesa enthusiastic` |
| 60 | `show developer_project portrait at retrato_remoto` |
| 63 | `show developer_requirements mesa neutral` |
| 68 | `show developer_ai positive at sa_lugar(right_zoom)` |
| 72 | `show developer_requirements mesa enthusiastic` |
| 79 | `show developer_test enthusiastic at sa_lugar(right_zoom2)` |
| 83 | `show developer_requirements mesa thinking` |
| 89 | `show developer_requirements mesa neutral` |
| 93 | `show developer_requirements mesa serious` |
| 96 | `show developer_requirements mesa thinking` |
| 99 | `show developer_requirements mesa positive` |
| 103 | `show developer_requirements mesa serious` |
| 112 | `show developer_quality portrait at retrato_remoto` |
| 116 | `show developer_requirements mesa enthusiastic` |
| 123 | `play music music_office_relaxed fadein 1.5` |
| 124 | `scene bg escritorio_interior_tarde_ocupado` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 6 | `scene_10_criacao_casos_uso` | `call cidade_trajeto("republica", "predio_projeto", hora=(9, 10)) from _cv_sa_quinta` |
| 26 | `scene_10_criacao_casos_uso` | `call amb_atividade("saude_amb_historico") from _amb_s10` |
| 59 | `scene_10_criacao_casos_uso` | `call mensagem_recebida_entrada("developer_project") from _feedback_scene_10_criacao_casos_uso_51` |
| 130 | `scene_10_criacao_casos_uso` | `call joice_cel_sa_s3 from _jc_gancho_sa_s3` |

</details>

<!-- story-docs:end -->
<a id="cena-11"></a>

### Semana 3 · Almoço da equipe

A escolha de interlocutores explora convivência, interesses e ajuda entre colegas.

Fonte: [game/story/act3_especificacao/scene_11_almoco_equipe.rpy](../../game/story/act3_especificacao/scene_11_almoco_equipe.rpy).

<!-- story-docs:begin game/story/act3_especificacao/scene_11_almoco_equipe.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_11_almoco_equipe` · linha 34 | Sentar com [NOME_DEVELOPER_CODING] e [NOME_DEVELOPER_PROJECT]. | `cenario_servico_mostrar()`; `cam25_foco(0.4, y=0.45, z=1.08)`; `add_friendship_point("developer_coding", 1)`; `add_friendship_point("developer_project", 1)` |
| `scene_11_almoco_equipe` · linha 59 | Gosto de padrões clássicos, como MVC. | `add_friendship_point("developer_coding", 1)` |
| `scene_11_almoco_equipe` · linha 74 | Tenho curiosidade sobre microsserviços e coisas novas. | `add_friendship_point("developer_project", 1)` |
| `scene_11_almoco_equipe` · linha 85 | Na verdade, ainda estou aprendendo sobre o assunto. | Resposta: developer_coding "Relaxa, você aprende rápido. Eu te passo uns materiais que usei no começo da carreira." id scene_11_almoco_equipe_91e45d9d |
| `scene_11_almoco_equipe` · linha 98 | Sentar com [NOME_DEVELOPER_TEST] e [NOME_DEVELOPER_AI]. | `cenario_servico_mostrar()`; `cam25_foco(0.4, y=0.45, z=1.08)`; `add_friendship_point("developer_test", 1)`; `add_friendship_point("developer_ai", 1)` |
| `scene_11_almoco_equipe` · linha 123 | Quero aprender mais sobre testes automatizados. | `add_friendship_point("developer_test", 1)` |
| `scene_11_almoco_equipe` · linha 135 | Tenho curiosidade sobre IA aplicada à saúde. | `add_friendship_point("developer_ai", 1)` |
| `scene_11_almoco_equipe` · linha 147 | Prefiro só ouvir e aproveitar o clima descontraído. | Resposta: developer_ai "Justo! Come em paz, então." id scene_11_almoco_equipe_ffe6f0ac |
| `scene_11_almoco_equipe` · linha 155 | Sentar com [NOME_DEVELOPER_QUALITY] e [NOME_DEVELOPER_SECURITY]. | `cenario_servico_mostrar()`; `cam25_foco(0.4, y=0.45, z=1.08)`; `add_friendship_point("developer_quality", 1)`; `add_friendship_point("developer_security", 1)` |
| `scene_11_almoco_equipe` · linha 180 | Pergunto como evitar esses bugs no futuro. | `add_friendship_point("developer_quality", 1)` |
| `scene_11_almoco_equipe` · linha 192 | Quero saber sobre ataques de segurança mais comuns. | `add_friendship_point("developer_security", 1)` |
| `scene_11_almoco_equipe` · linha 204 | Comento sobre bugs que já presenciei em outros projetos. | Resposta: developer_quality "Caso que a pessoa viveu é o melhor de todos! Se topar, depois você conta pro time inteiro?" id scene_11_almoco_equipe_5d1cb5d4 |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 25 | `scene_11_almoco_equipe` | `if cena_olhar_feito("saude_refeitorio", "conferir")` |
| 52 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_coding") >= 4` |
| 54 | `scene_11_almoco_equipe` | `else` |
| 64 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_project") >= 4` |
| 67 | `scene_11_almoco_equipe` | `else` |
| 76 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_project") >= 4` |
| 79 | `scene_11_almoco_equipe` | `else` |
| 86 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_coding") >= 4` |
| 89 | `scene_11_almoco_equipe` | `else` |
| 115 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_test") >= 4` |
| 117 | `scene_11_almoco_equipe` | `else` |
| 125 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_test") >= 5` |
| 128 | `scene_11_almoco_equipe` | `else` |
| 137 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_ai") >= 4` |
| 140 | `scene_11_almoco_equipe` | `else` |
| 172 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_quality") >= 4` |
| 174 | `scene_11_almoco_equipe` | `else` |
| 182 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_quality") >= 5` |
| 185 | `scene_11_almoco_equipe` | `else` |
| 194 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_security") >= 4` |
| 197 | `scene_11_almoco_equipe` | `else` |
| 205 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_quality") >= 4` |
| 208 | `scene_11_almoco_equipe` | `else` |
| 223 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_requirements") >= 4` |
| 225 | `scene_11_almoco_equipe` | `else` |
| 236 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_security") >= 4` |
| 238 | `scene_11_almoco_equipe` | `else` |
| 244 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_quality") >= 4` |
| 246 | `scene_11_almoco_equipe` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 3 | `play music music_coffee_break_friendly fadein 1.0` |
| 7 | `scene bg refeitorio_tarde_ocupado` |
| 17 | `show developer_quality positive at right_zoom` |
| 26 | `show developer_management thinking at left_zoom` |
| 41 | `scene bg refeitorio_tarde_perto` |
| 43 | `show developer_coding serious at refeitorio_perto` |
| 44 | `show developer_project thinking at refeitorio_meio` |
| 61 | `show developer_coding thinking at refeitorio_perto` |
| 65 | `show developer_project positive at refeitorio_meio` |
| 68 | `show developer_project serious at refeitorio_meio` |
| 71 | `show developer_quality positive at refeitorio_fundo behind developer_coding, developer_project` |
| 77 | `show developer_project positive at refeitorio_meio` |
| 80 | `show developer_project positive at refeitorio_meio` |
| 82 | `show developer_ai positive at refeitorio_fundo behind developer_coding, developer_project` |
| 87 | `show developer_coding neutral at refeitorio_perto` |
| 90 | `show developer_coding neutral at refeitorio_perto` |
| 92 | `show developer_requirements positive at refeitorio_fundo behind developer_coding, developer_project` |
| 105 | `scene bg refeitorio_tarde_perto` |
| 107 | `show developer_test enthusiastic at refeitorio_perto` |
| 108 | `show developer_ai positive at refeitorio_meio` |
| 126 | `show developer_test confident at refeitorio_perto` |
| 129 | `show developer_test confident at refeitorio_perto` |
| 132 | `show developer_coding neutral at refeitorio_fundo behind developer_test, developer_ai` |
| 138 | `show developer_ai positive at refeitorio_meio` |
| 141 | `show developer_ai positive at refeitorio_meio` |
| 144 | `show developer_project serious at refeitorio_fundo behind developer_test, developer_ai` |
| 148 | `show developer_ai thinking at refeitorio_meio` |
| 150 | `show developer_test positive at refeitorio_perto` |
| 162 | `scene bg refeitorio_tarde_perto` |
| 164 | `show developer_quality positive at refeitorio_perto` |
| 165 | `show developer_security serious at refeitorio_meio` |
| 176 | `show developer_security thinking at refeitorio_meio` |
| 183 | `show developer_quality enthusiastic at refeitorio_perto` |
| 186 | `show developer_quality enthusiastic at refeitorio_perto` |
| 189 | `show developer_test enthusiastic at refeitorio_fundo behind developer_quality, developer_security` |
| 195 | `show developer_security serious at refeitorio_meio` |
| 198 | `show developer_security serious at refeitorio_meio` |
| 201 | `show developer_ai positive at refeitorio_fundo behind developer_quality, developer_security` |
| 206 | `show developer_quality positive at refeitorio_perto` |
| 209 | `show developer_quality thinking at refeitorio_perto` |
| 212 | `show developer_requirements positive at refeitorio_fundo behind developer_quality, developer_security` |
| 222 | `show developer_requirements positive at refeitorio_perto` |
| 227 | `show developer_ai thinking at refeitorio_meio` |
| 234 | `show developer_security serious at refeitorio_perto` |
| 242 | `show developer_quality bandeja positive at refeitorio_bandeja` |
| 256 | `play music music_office_focused fadein 1.5` |
| 257 | `scene bg escritorio_interior_tarde_ocupado` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 24 | `scene_11_almoco_equipe` | `call cena_olhar("saude_refeitorio") from _cena_olhar_saude_refeitorio` |

</details>

<!-- story-docs:end -->
<a id="cena-12"></a>

### Semana 3 · Especificação e inspeção

A equipe procura ausência, ambiguidade e informação estranha antes de fechar requisitos e critérios; escrita livre permanece distinta de correção automática.

Fonte: [game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy](../../game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy).

<!-- story-docs:begin game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_12_especificacao_requisitos` · linha 62 | Está bom assim: o cálculo da HAD é conhecido, cada dev sabe fazer. | `decisao("saude_d12_had", False)` |
| `scene_12_especificacao_requisitos` · linha 66 | Acrescentaria que o resultado deve aparecer de forma bonita e intuitiva. | `decisao("saude_d12_had", False)` |
| `scene_12_especificacao_requisitos` · linha 70 | Faltou dizer o que fazer se o paciente não responder todas as perguntas. | `add_friendship_point("developer_requirements", 1)` |
| `scene_12_especificacao_requisitos` · `if not decisao_adequada("saude_d12_had")` · linha 79 | Registro a dúvida: o que o sistema faz quando o paciente deixa perguntas sem resposta? | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_12_especificacao_requisitos` · linha 95 | Faltam a lista de substâncias e o que fazer com uma que não está na lista. | `add_friendship_point("developer_requirements", 1)` |
| `scene_12_especificacao_requisitos` · linha 100 | Está completo, porque cita o formulário de história clínica. | `decisao("saude_d12_substancias", False)` |
| `scene_12_especificacao_requisitos` · linha 104 | Deveria dizer que o cadastro precisa ser rápido. | `decisao("saude_d12_substancias", False)` |
| `scene_12_especificacao_requisitos` · `if not decisao_adequada("saude_d12_substancias")` · linha 112 | Peço a lista de substâncias e um campo "outra" para os casos fora dela. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_12_especificacao_requisitos` · linha 131 | Trocaria os "==" por palavras, para o texto ficar mais elegante. | `decisao("saude_d12_fagerstrom", False)` |
| `scene_12_especificacao_requisitos` · linha 135 | Tiraria a tabela do requisito. A equipe consulta a escala depois. | `decisao("saude_d12_fagerstrom", False)` |
| `scene_12_especificacao_requisitos` · linha 139 | Falta dizer o que fazer com pontuação fora de 0 a 10 e testar as fronteiras. | `add_friendship_point("developer_requirements", 1)` |
| `scene_12_especificacao_requisitos` · `if not decisao_adequada("saude_d12_fagerstrom")` · linha 148 | Acrescento a regra para valores fora de 0 a 10 e casos de teste nas fronteiras. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_12_especificacao_requisitos` · linha 169 | Melhor trocar por "o sistema deve ser rápido", fica mais simples. | `decisao("saude_d12_desempenho", False)` |
| `scene_12_especificacao_requisitos` · linha 173 | Falta dizer como medir: ferramenta, cenário de carga e quais telas entram. | `add_friendship_point("developer_requirements", 1)` |
| `scene_12_especificacao_requisitos` · linha 178 | Baixaria o limite para 1 segundo, por segurança. | `decisao("saude_d12_desempenho", False)` |
| `scene_12_especificacao_requisitos` · `if not decisao_adequada("saude_d12_desempenho")` · linha 186 | Descrevo como medir: a ferramenta, o cenário de carga e as telas incluídas. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_12_especificacao_requisitos` · linha 216 | Agradece e valoriza o olhar crítico do time. | `add_friendship_point("developer_quality", 1)` |
| `scene_12_especificacao_requisitos` · linha 220 | Fica com receio de nunca acertar tudo. | Resposta: developer_quality "Todo mundo já esqueceu um detalhe, eu também. Por isso a gente revisa em grupo!" id scene_12_especificacao_requisitos_985b42db |
| `scene_12_especificacao_requisitos` · linha 223 | Acha cansativo, mas entende o valor. | Resposta: developer_quality "É chato mesmo, eu sei. Mas um requisito mal escrito dá problema por meses!" id scene_12_especificacao_requisitos_21a4c94c |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 71 | `scene_12_especificacao_requisitos` | `if decisao("saude_d12_had", True)` |
| 76 | `scene_12_especificacao_requisitos` | `if not decisao_adequada("saude_d12_had")` |
| 96 | `scene_12_especificacao_requisitos` | `if decisao("saude_d12_substancias", True)` |
| 109 | `scene_12_especificacao_requisitos` | `if not decisao_adequada("saude_d12_substancias")` |
| 140 | `scene_12_especificacao_requisitos` | `if decisao("saude_d12_fagerstrom", True)` |
| 145 | `scene_12_especificacao_requisitos` | `if not decisao_adequada("saude_d12_fagerstrom")` |
| 174 | `scene_12_especificacao_requisitos` | `if decisao("saude_d12_desempenho", True)` |
| 183 | `scene_12_especificacao_requisitos` | `if not decisao_adequada("saude_d12_desempenho")` |
| 248 | `scene_12_especificacao_requisitos` | `if amb_resultados.get("saude_amb_historico", {}).get("concluido")` |
| 256 | `scene_12_especificacao_requisitos` | `if escritas.get("saude_escrita", {}).get("status") == "confirmado"` |
| 258 | `scene_12_especificacao_requisitos` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 2 | `$ rw_audio_direct("social")` |
| 5 | `play music music_office_focused_2 fadein 1.0` |
| 6 | `scene bg escritorio_interior_tarde_ocupado` |
| 12 | `show developer_requirements thinking at sa_lugar(left_zoom)` |
| 15 | `scene bg escritorio_tarde_quadro` |
| 16 | `show developer_requirements thinking at sa_lugar(left_zoom)` |
| 25 | `$ rw_audio_direct("foco")` |
| 31 | `scene bg escritorio_tarde_bancada` |
| 32 | `show developer_requirements mesa thinking at sa_lugar(left_zoom)` |
| 48 | `show developer_requirements mesa neutral` |
| 64 | `show developer_requirements mesa thinking` |
| 68 | `show developer_requirements mesa thinking` |
| 73 | `show developer_requirements mesa positive` |
| 90 | `show developer_requirements mesa neutral` |
| 98 | `show developer_requirements mesa positive` |
| 102 | `show developer_requirements mesa thinking` |
| 106 | `show developer_requirements mesa thinking` |
| 126 | `show developer_requirements mesa neutral` |
| 133 | `show developer_requirements mesa thinking` |
| 137 | `show developer_requirements mesa thinking` |
| 142 | `show developer_requirements mesa positive` |
| 164 | `show developer_requirements mesa neutral` |
| 171 | `show developer_requirements mesa thinking` |
| 176 | `show developer_requirements mesa positive` |
| 180 | `show developer_requirements mesa thinking` |
| 194 | `$ rw_audio_direct("social")` |
| 196 | `show developer_quality serious at sa_lugar(right_zoom)` |
| 199 | `show developer_requirements mesa enthusiastic` |
| 204 | `show developer_quality thinking at sa_lugar(right_zoom)` |
| 218 | `show developer_quality positive at sa_lugar(right_zoom)` |
| 221 | `show developer_quality enthusiastic at sa_lugar(right_zoom)` |
| 224 | `show developer_quality thinking at sa_lugar(right_zoom)` |
| 227 | `show developer_requirements mesa positive` |
| 236 | `show developer_ai portrait at retrato_remoto` |
| 243 | `show doutora_2 portrait at retrato_remoto` |
| 246 | `show developer_requirements mesa thinking at sa_lugar(left_zoom)` |
| 255 | `show developer_requirements mesa positive at sa_lugar(left_zoom)` |
| 262 | `play music music_office_relaxed fadein 1.5` |
| 263 | `scene bg escritorio_noite_bancada` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 28 | `scene_12_especificacao_requisitos` | `call screen av_documento_tela(sa_checklist_documento())` |
| 43 | `scene_12_especificacao_requisitos` | `call screen av_documento_tela(sa_revisao_documento("sa_doc_revisao_rf01"))` |
| 58 | `scene_12_especificacao_requisitos` | `call pista_lembrar("saude_p_had") from _pl_s12_had` |
| 124 | `scene_12_especificacao_requisitos` | `call screen av_documento_tela(sa_revisao_documento("sa_doc_revisao_rf08a"))` |
| 152 | `scene_12_especificacao_requisitos` | `call screen av_documento_tela(av_ficha_fagerstrom())` |
| 162 | `scene_12_especificacao_requisitos` | `call screen av_documento_tela(sa_revisao_documento("sa_doc_revisao_dr01"))` |
| 235 | `scene_12_especificacao_requisitos` | `call mensagem_recebida_entrada("developer_ai") from _feedback_scene_12_especificacao_requisitos_223` |
| 242 | `scene_12_especificacao_requisitos` | `call mensagem_recebida_entrada("doutora_2") from _feedback_scene_12_especificacao_requisitos_230` |
| 253 | `scene_12_especificacao_requisitos` | `call exercicio_escrita("saude_escrita", _("Pedido da equipe clínica: quando um paciente faltar à consulta de retorno, a profissional que acompanha o caso quer ser avisada no mesmo dia, para tentar remarcar antes que ele abandone o tratamento."))` |

</details>

<!-- story-docs:end -->
<a id="cena-13"></a>

### Semana 3 · Revisão em casa

O protagonista retoma a especificação e a experiência da semana no notebook.

Fonte: [game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy](../../game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy).

<!-- story-docs:begin game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 7 | `scene_13_retorno_casa_sem3` | `if im_retorno_apresentado(3)` |
| 11 | `scene_13_retorno_casa_sem3` | `else` |
| 23 | `scene_13_retorno_casa_sem3` | `if not im_retorno_apresentado(3)` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `scene bg quarto_noite` |
| 12 | `play music music_streets_focused fadein 1.0` |
| 13 | `scene bg transito_noite` |
| 18 | `scene bg onibus_noite` |
| 22 | `play music music_home_reflecting fadein 1.5` |
| 25 | `scene bg quarto_noite` |
| 29 | `scene bg quarto_noite_mesa` |
| 64 | `show developer_requirements portrait at retrato_remoto` |
| 70 | `scene bg quarto_noite` |
| 76 | `play music music_home_dreamy fadein 1.0` |
| 77 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 3 | `scene_13_retorno_casa_sem3` | `call im_intermissao(3) from _im_saude_s3` |
| 50 | `scene_13_retorno_casa_sem3` | `call screen av_documento_tela(anotacoes_documento("sa_doc_dicas_sem3"))` |
| 63 | `scene_13_retorno_casa_sem3` | `call mensagem_recebida_entrada("developer_requirements") from _feedback_scene_13_retorno_casa_sem3_52` |
| 72 | `scene_13_retorno_casa_sem3` | `call presenca_elenco_conversa(3) from _presenca_saude_s3` |
| 73 | `scene_13_retorno_casa_sem3` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-14"></a>

### Semana 4 · Arquitetura e negociação

Trade-offs técnicos encontram pedido de integração com Adeus Cigarro. O acordo pode priorizar a base ou investigar antes de prometer.

Fonte: [game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy](../../game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy).

<!-- story-docs:begin game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_14_discussao_arquitetura` · linha 78 | Defendo o monolito, priorizando simplicidade e entrega rápida. | `flag_arquitetura = "monolito"` |
| `scene_14_discussao_arquitetura` · linha 85 | Sugiro microsserviços, pensando na escalabilidade futura. | `flag_arquitetura = "microsservicos"` |
| `scene_14_discussao_arquitetura` · linha 92 | Proponho uma abordagem híbrida, com base em modularização progressiva. | `flag_arquitetura = "hibrido"` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 175 | Aceitar a integração e manter o prazo, sem falar da capacidade da equipe. | `decisao("saude_negociacao_escopo", False)` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 182 | Recusar, porque a integração não estava na especificação. | `decisao("saude_negociacao_escopo", False)` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 188 | Entregar primeiro o autosave e as escalas. Investigar a integração na próxima rodada. | `decisao("saude_negociacao_escopo", True)`; `s14_acordo_escopo = "base_primeiro"` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 196 | Confirmar o acordo com os dois. | `s14_acordo_escopo = "base_primeiro"` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 198 | Rever o acordo antes de confirmar. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 200 | Investigar a integração agora e renegociar a data da primeira entrega. | `decisao("saude_negociacao_escopo", True)`; `s14_acordo_escopo = "investigar_agora"` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 208 | Confirmar o acordo com os dois. | `s14_acordo_escopo = "investigar_agora"` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 210 | Rever o acordo antes de confirmar. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 35 | `scene_14_discussao_arquitetura` | `if energia_cansaco()` |
| 137 | `scene_14_discussao_arquitetura` | `if flag_arquitetura == "monolito"` |
| 141 | `scene_14_discussao_arquitetura` | `elif flag_arquitetura == "microsservicos"` |
| 145 | `scene_14_discussao_arquitetura` | `elif flag_arquitetura == "hibrido"` |
| 172 | `scene_14_discussao_arquitetura` | `while not s14_acordo_escopo` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_office_concentrated_2 fadein 1.0` |
| 9 | `scene bg escritorio_interior_manha_ocupado` |
| 18 | `scene bg escritorio_manha_quadro` |
| 20 | `show developer_project serious at sa_lugar(left_zoom)` |
| 21 | `show developer_coding serious at sa_lugar(right_zoom)` |
| 29 | `show developer_coding neutral at sa_lugar(right_zoom)` |
| 32 | `show developer_test enthusiastic at sa_lugar(center_zoom)` |
| 34 | `play sound "audio/effects/feedback_positive.ogg"` |
| 47 | `show developer_project thinking at sa_lugar(left_zoom)` |
| 49 | `show developer_coding serious at sa_lugar(right_zoom)` |
| 52 | `show developer_test confident at sa_lugar(center_zoom)` |
| 54 | `show developer_ai concentrated at sa_lugar(right_zoom2)` |
| 59 | `show developer_project thinking at sa_lugar(left_zoom)` |
| 60 | `show developer_coding serious at sa_lugar(right_zoom)` |
| 64 | `show developer_test thinking at sa_lugar(center_zoom)` |
| 68 | `show developer_ai positive at sa_lugar(right_zoom2)` |
| 72 | `show developer_coding serious at sa_lugar(right_zoom)` |
| 80 | `show developer_project serious at sa_lugar(left_zoom)` |
| 82 | `show developer_coding thinking at sa_lugar(right_zoom)` |
| 84 | `play sound "audio/effects/feedback_positive.ogg"` |
| 87 | `show developer_test enthusiastic at sa_lugar(center_zoom)` |
| 89 | `show developer_ai positive at sa_lugar(right_zoom2)` |
| 91 | `play sound "audio/effects/feedback_positive.ogg"` |
| 94 | `show developer_project thinking at sa_lugar(left_zoom)` |
| 96 | `show developer_coding neutral at sa_lugar(right_zoom)` |
| 98 | `show developer_ai thinking at sa_lugar(right_zoom2)` |
| 100 | `play sound "audio/effects/feedback_positive.ogg"` |
| 107 | `show developer_coding serious at sa_lugar(right_zoom)` |
| 110 | `show developer_test confident at sa_lugar(center_zoom)` |
| 113 | `show developer_project thinking at sa_lugar(left_zoom)` |
| 123 | `scene bg escritorio_interior_tarde_ocupado` |
| 131 | `show developer_quality portrait at retrato_remoto` |
| 138 | `show developer_coding positive at sa_lugar(right_zoom)` |
| 142 | `show developer_ai enthusiastic at sa_lugar(right_zoom2)` |
| 146 | `show developer_project confident at sa_lugar(left_zoom)` |
| 153 | `play sound "audio/effects/cell_vibration.ogg"` |
| 154 | `scene bg escritorio_tarde_quadro` |
| 158 | `show doutora_1 telao neutral at telao_lugar` |
| 159 | `show developer_coding serious at sa_lugar(right_zoom, 1700, 0.84)` |
| 177 | `show developer_coding serious` |
| 179 | `show doutora_1 telao serious at telao_lugar` |
| 185 | `show developer_coding thinking` |
| 191 | `show developer_coding positive` |
| 203 | `show developer_coding thinking` |
| 214 | `show developer_coding neutral` |
| 222 | `show developer_test positive at sa_lugar(right_zoom, 1240, 0.62)` |
| 232 | `play music music_office_relaxed fadein 1.5` |
| 233 | `scene bg escritorio_noite_bancada` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 230 | `scene_14_discussao_arquitetura` | `call evolucao_joseph_renan from _s14_joseph_renan` |

</details>

<!-- story-docs:end -->
<a id="cena-15"></a>

### Semana 4 · Aniversário surpresa

Preparativos e conversas sociais fortalecem vínculos por contribuições diferentes à comemoração.

Fonte: [game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy](../../game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy).

<!-- story-docs:begin game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_15_aniversario_surpresa` · linha 23 | Fico responsável por comprar o bolo na padaria. | `add_friendship_point("developer_security", 2)`; `add_friendship_point("developer_requirements", 1)`; `inventario.append("bolo")`; `cidade_mostrar("campus")` |
| `scene_15_aniversario_surpresa` · linha 39 | Faço uma vaquinha rápida pelo chat e compro docinhos e salgadinhos. | `add_friendship_point("developer_security", 1)`; `add_friendship_point("developer_ai", 1)`; `inventario.append("docinhos")`; `inventario.append("salgadinhos")`; `cidade_mostrar("campus")` |
| `scene_15_aniversario_surpresa` · linha 54 | Sugiro fazer cartões de parabéns assinados por toda a equipe. | `add_friendship_point("developer_security", 2)`; `add_friendship_point("developer_project", 1)`; `inventario.append("cartão")` |
| `scene_15_aniversario_surpresa` · linha 65 | Baixar uma playlist divertida para animar a sala. | `add_friendship_point("developer_test", 1)` |
| `scene_15_aniversario_surpresa` · linha 71 | Providenciar balões e enfeites coloridos. | `add_friendship_point("developer_quality", 1)` |
| `scene_15_aniversario_surpresa` · linha 76 | Preparar uma apresentação de slides com fotos engraçadas da equipe. | `add_friendship_point("developer_coding", 1)` |
| `scene_15_aniversario_surpresa` · linha 142 | Desejo sucesso e agradeço pela parceria no projeto. | `add_friendship_point("developer_security", 1)` |
| `scene_15_aniversario_surpresa` · linha 147 | Brinco sobre 'testar o bolo' para garantir qualidade. | `add_friendship_point("developer_quality", 1)` |
| `scene_15_aniversario_surpresa` · linha 152 | Faço um trocadilho sobre bugs e ataques, arrancando risos da equipe. | `add_friendship_point("developer_ai", 1)` |
| `scene_15_shiu` · linha 206 | Esconder a equipe com [NOME_DEVELOPER_QUALITY]. | `call jl_shiu_jogo from _jl_scene_15_shiu_jogo` |
| `scene_15_shiu` · linha 210 | Deixar cada um achar o seu canto. | Resposta: developer_quality "Combinado. Cada um acha um canto e reza pro [NOME_DEVELOPER_AI] não rir." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 102 | `scene_15_aniversario_surpresa` | `if persistent.vida_movimento` |
| 105 | `scene_15_aniversario_surpresa` | `else` |
| 130 | `scene_15_aniversario_surpresa` | `if jl_feitos.get("shiu") == "limpo"` |
| 132 | `scene_15_aniversario_surpresa` | `elif jl_feitos.get("shiu")` |
| 137 | `scene_15_aniversario_surpresa` | `if renpy.has_label("im_saude_s4_conversar_developer_security") and any(acao == "conversar" and alvo == "developer_security" for poi, acao, alvo in im_feitas.get("saude", {}).get(4, {}).get("acoes", []))` |
| 171 | `scene_15_aniversario_surpresa` | `if renpy.showing("bg quarto_noite")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 5 | `play music music_office_relaxed fadein 1.0` |
| 6 | `scene bg escritorio_interior_tarde_ocupado` |
| 15 | `show developer_requirements thinking at sa_lugar(left_zoom)` |
| 17 | `show developer_ai positive at sa_lugar(right_zoom)` |
| 26 | `play sound "audio/effects/cell_vibration.ogg"` |
| 27 | `show developer_quality positive at sa_lugar(center_zoom)` |
| 35 | `scene bg escritorio_interior_tarde_ocupado` |
| 36 | `show developer_requirements thinking at sa_lugar(left_zoom)` |
| 37 | `show developer_ai positive at sa_lugar(right_zoom)` |
| 42 | `show developer_ai enthusiastic at sa_lugar(right_zoom)` |
| 51 | `scene bg escritorio_interior_tarde_ocupado` |
| 52 | `show developer_requirements thinking at sa_lugar(left_zoom)` |
| 57 | `show developer_project confident at sa_lugar(center_zoom)` |
| 66 | `play sound "audio/effects/ambiente_reuniao.ogg"` |
| 67 | `show developer_test enthusiastic at sa_lugar(center_zoom)` |
| 72 | `show developer_quality positive at sa_lugar(center_zoom)` |
| 78 | `show developer_coding positive at sa_lugar(left_zoom)` |
| 83 | `show developer_requirements positive at sa_lugar(left_zoom)` |
| 88 | `play sound "audio/effects/ambiente_reuniao.ogg"` |
| 89 | `scene bg escritorio_interior_festa` |
| 94 | `scene bg escritorio_festa_bolo` |
| 95 | `show developer_security serious at festa_porta` |
| 103 | `show developer_security serious at festa_entra` |
| 106 | `show developer_security serious at sa_lugar(center_zoom)` |
| 108 | `play sound "audio/effects/aplausos.ogg"` |
| 110 | `$ cg_mostrar("s4")` |
| 112 | `show developer_ai positive at sa_lugar(left_zoom_2)` |
| 113 | `show developer_test enthusiastic at sa_lugar(right_zoom)` |
| 114 | `show developer_quality positive at sa_lugar(right_zoom2)` |
| 115 | `show developer_coding positive at sa_lugar(left_zoom)` |
| 126 | `show developer_security base_positive at sa_lugar(center_zoom)` |
| 135 | `play sound "audio/effects/feedback_positive.ogg"` |
| 144 | `show developer_security enthusiastic at sa_lugar(center_zoom)` |
| 149 | `show developer_quality positive at sa_lugar(right_zoom)` |
| 154 | `show developer_ai positive at sa_lugar(left_zoom)` |
| 162 | `play music music_home_dreamy fadein 1.2` |
| 164 | `scene bg escritorio_noite_bancada` |
| 168 | `scene expression interior_exploracao_fundo("quarto") as bg` |
| 172 | `scene bg quarto_noite_mesa` |
| 182 | `scene black` |
| 194 | `show developer_quality serious at sa_lugar(left_zoom)` |
| 198 | `show developer_coding positive at sa_lugar(right_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 3 | `scene_15_aniversario_surpresa` | `call im_intermissao(4) from _im_saude_s4` |
| 92 | `scene_15_aniversario_surpresa` | `call scene_15_shiu from _jl_scene_15_shiu` |
| 209 | `scene_15_shiu` | `call jl_shiu_jogo from _jl_scene_15_shiu_jogo` |

</details>

<!-- story-docs:end -->
<a id="cena-16"></a>

### Semana 5 · Gestão do trabalho

Capacidade, risco, prazo e prioridades precisam caber num plano de entrega.

Fonte: [game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy](../../game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy).

<!-- story-docs:begin game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_16_reuniao_gerenciamento` · linha 38 | Acho que estamos no ritmo certo, entregando com qualidade. | Resposta: developer_requirements "Bom ouvir isso! Mas se aparecer um obstáculo, anota, mesmo que seja pequeno. Isso cresce rápido." id scene_16_reuniao_gerenciamento_29e6d711 |
| `scene_16_reuniao_gerenciamento` · linha 43 | Acredito que estamos ficando um pouco para trás no cronograma. | Resposta: developer_requirements "Que bom que você falou. Vamos olhar o que tá pendente e onde tá travando, antes que o problema cresça." id scene_16_reuniao_gerenciamento_83d9e061 |
| `scene_16_reuniao_gerenciamento` · linha 48 | Sinto que tem muito retrabalho ou dúvida sobre o que priorizar. | Resposta: developer_requirements "Quando você diz que uma tarefa tá pronta, o que já foi conferido? Vamos ver se todo mundo usa o mesmo critério de pronto." |
| `scene_16_reuniao_gerenciamento` · linha 59 | Sim, algumas tarefas estão demorando mais do que o previsto. | Resposta: developer_coding "Tem tarefa que cresceu no meio do caminho. Dá pra dividir algumas, mas em outras acho que a gente vai ter que mudar a data." id scene_16_reuniao_gerenciamento_e03ba09c |
| `scene_16_reuniao_gerenciamento` · linha 64 | Ainda está sob controle, mas precisamos de atenção redobrada. | Resposta: developer_ai "Se quiserem, eu faço um alerta automático de progresso e de pendência." id scene_16_reuniao_gerenciamento_db5de1d2 |
| `scene_16_reuniao_gerenciamento` · linha 69 | Acho que alguns prazos estão folgados demais, dá para desafiar mais o time. | Resposta: developer_test "Gosto assim! Têm mais cenário de teste pra mim? Eu topo." id scene_16_reuniao_gerenciamento_f13fa2e8 |
| `scene_16_reuniao_gerenciamento` · linha 93 | Priorizar tarefas de maior impacto, mesmo que sejam mais complexas. | `flag_prioridade = "impacto"` |
| `scene_16_reuniao_gerenciamento` · linha 99 | Atacar primeiro as tarefas mais rápidas para mostrar progresso. | `flag_prioridade = "entregaveis_rapidos"` |
| `scene_16_reuniao_gerenciamento` · linha 105 | Dividir o time em duplas para que todos avancem juntos, equilibrando desafios. | `flag_prioridade = "colaborativo"` |
| `scene_16_reuniao_gerenciamento` · linha 151 | Planejar reuniões rápidas diárias para monitorar e ajustar o plano. | `flag_risco = "daily"` |
| `scene_16_reuniao_gerenciamento` · linha 157 | Criar um documento de riscos e revisá-lo semanalmente. | `flag_risco = "documento"` |
| `scene_16_reuniao_gerenciamento` · linha 163 | Confiar no time para resolver problemas conforme eles aparecem. | `flag_risco = "ad_hoc"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 20 | `scene_16_reuniao_gerenciamento` | `if energia_cansaco()` |
| 28 | `scene_16_reuniao_gerenciamento` | `if s14_acordo_escopo == "base_primeiro"` |
| 30 | `scene_16_reuniao_gerenciamento` | `elif s14_acordo_escopo == "investigar_agora"` |
| 126 | `scene_16_reuniao_gerenciamento` | `if _return == 2` |
| 130 | `scene_16_reuniao_gerenciamento` | `elif _return == 1` |
| 134 | `scene_16_reuniao_gerenciamento` | `else` |
| 138 | `scene_16_reuniao_gerenciamento` | `if _return != 2` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 4 | `play music music_office_focused fadein 1.0` |
| 5 | `scene bg escritorio_interior_manha_ocupado` |
| 8 | `play sound "audio/effects/ambiente_reuniao.ogg"` |
| 13 | `scene bg escritorio_manha_quadro` |
| 14 | `show developer_management serious at sa_lugar(left_zoom)` |
| 15 | `show developer_requirements thinking at sa_lugar(right_zoom)` |
| 34 | `show developer_management thinking at sa_lugar(left_zoom)` |
| 39 | `show developer_requirements positive at sa_lugar(right_zoom)` |
| 41 | `show developer_management thinking at sa_lugar(left_zoom)` |
| 44 | `show developer_requirements serious at sa_lugar(right_zoom)` |
| 46 | `show developer_management serious at sa_lugar(left_zoom)` |
| 49 | `show developer_requirements thinking at sa_lugar(right_zoom)` |
| 51 | `show developer_management serious at sa_lugar(left_zoom)` |
| 55 | `show developer_management serious at sa_lugar(left_zoom)` |
| 60 | `show developer_coding thinking at sa_lugar(right_zoom2)` |
| 62 | `show developer_management thinking at sa_lugar(left_zoom)` |
| 65 | `show developer_ai positive at sa_lugar(left_zoom_2)` |
| 67 | `show developer_management base_positive at sa_lugar(left_zoom)` |
| 70 | `show developer_test enthusiastic at sa_lugar(right_zoom2)` |
| 72 | `show developer_management serious at sa_lugar(left_zoom)` |
| 80 | `scene bg escritorio_manha_bancada` |
| 81 | `show developer_coding mesa neutral at sa_lugar(left_zoom)` |
| 82 | `show developer_ai positive at sa_lugar(right_zoom)` |
| 95 | `show developer_management thinking at sa_lugar(right_zoom)` |
| 96 | `show developer_requirements mesa enthusiastic at sa_lugar(left_zoom)` |
| 101 | `show developer_management thinking at sa_lugar(right_zoom)` |
| 102 | `show developer_requirements mesa serious at sa_lugar(left_zoom)` |
| 107 | `show developer_management thinking at sa_lugar(right_zoom)` |
| 108 | `show developer_requirements mesa positive at sa_lugar(left_zoom)` |
| 113 | `show developer_management serious at sa_lugar(right_zoom)` |
| 114 | `show developer_requirements mesa thinking at sa_lugar(left_zoom)` |
| 127 | `show developer_requirements mesa positive at sa_lugar(left_zoom)` |
| 131 | `show developer_requirements mesa serious at sa_lugar(left_zoom)` |
| 135 | `show developer_requirements mesa serious at sa_lugar(left_zoom)` |
| 146 | `scene bg escritorio_manha_quadro` |
| 147 | `show developer_management serious at sa_lugar(left_zoom)` |
| 153 | `show developer_management serious at sa_lugar(left_zoom)` |
| 154 | `show developer_requirements positive at sa_lugar(right_zoom)` |
| 159 | `show developer_management thinking at sa_lugar(left_zoom)` |
| 160 | `show developer_requirements thinking at sa_lugar(right_zoom)` |
| 165 | `show developer_management thinking at sa_lugar(left_zoom)` |
| 166 | `show developer_requirements serious at sa_lugar(right_zoom)` |
| 176 | `scene bg escritorio_interior_tarde_ocupado` |
| 178 | `play sound "audio/effects/xicara_cafe.ogg"` |
| 182 | `show developer_requirements positive at sa_lugar(left_zoom)` |
| 183 | `show developer_management thinking at sa_lugar(right_zoom)` |
| 189 | `show developer_quality positive at sa_lugar(center_zoom)` |
| 196 | `play music music_office_relaxed fadein 1.5` |
| 197 | `scene bg escritorio_tarde_bancada` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 121 | `scene_16_reuniao_gerenciamento` | `call pista_lembrar("saude_p_autosave") from _pl_s16_plano` |
| 123 | `scene_16_reuniao_gerenciamento` | `call atividade_planejamento("saude_plano", [_("Autosave do histórico de saúde"), _("Cálculo automático da escala HAD, com aviso de resposta incompleta"), _("Gráficos 3D animados no painel"), _("Integração com o app Adeus Cigarro")], [0, 1], 2)` |
| 174 | `scene_16_reuniao_gerenciamento` | `call almoco_sonia from _s16_almoco_sonia` |
| 194 | `scene_16_reuniao_gerenciamento` | `call joice_cel_sa_s5 from _jc_gancho_sa_s5` |

</details>

<!-- story-docs:end -->
<a id="cena-17"></a>

### Semana 5 · Estudo técnico

A teoria é retomada em estudo e conversas que preparam implementação e qualidade.

Fonte: [game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy](../../game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy).

<!-- story-docs:begin game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_17_tarde_estudos_tecnicos` · linha 42 | Deve ser objetivo, mensurável e validável. | `acertos_quiz += 1` |
| `scene_17_tarde_estudos_tecnicos` · linha 45 | Deve ser bonito e agradar a equipe. | Resposta: "Errado! O importante é ser testável e objetivo." |
| `scene_17_tarde_estudos_tecnicos` · linha 47 | Serve só para a documentação ficar mais completa. | Resposta: "Errado! O objetivo é garantir que o requisito seja atendido." |
| `scene_17_tarde_estudos_tecnicos` · linha 52 | Revisão do código por um colega para identificar melhorias e evitar bugs. | `acertos_quiz += 1` |
| `scene_17_tarde_estudos_tecnicos` · linha 55 | Adicionar comentários bonitos no código. | Resposta: "No code review, outra pessoa lê o que mudou e aponta o que precisa de ajuste. Comentário pode fazer parte disso." |
| `scene_17_tarde_estudos_tecnicos` · linha 57 | Testar a performance do sistema. | Resposta: "Não exatamente! Isso é importante, mas não é code review." |
| `scene_17_tarde_estudos_tecnicos` · linha 64 | Sim, quero responder mais perguntas! | `acertos_extra = 0`; `acertos_extra += 1` |
| `scene_17_tarde_estudos_tecnicos` · linha 68 | Desenvolver testes antes do código de produção. | `acertos_extra += 1` |
| `scene_17_tarde_estudos_tecnicos` · linha 71 | Testar apenas depois de tudo pronto. | Resposta: "Errado! No TDD, primeiro você escreve o teste. Depois, o código pra passar nele." |
| `scene_17_tarde_estudos_tecnicos` · linha 73 | É um relatório de bugs. | Resposta: "Não, TDD é uma prática de programação orientada a testes." |
| `scene_17_tarde_estudos_tecnicos` · linha 78 | Manutenibilidade. | `acertos_extra += 1` |
| `scene_17_tarde_estudos_tecnicos` · linha 81 | Eficiência. | Resposta: "Eficiência é sobre performance, não manutenção." |
| `scene_17_tarde_estudos_tecnicos` · linha 83 | Portabilidade. | Resposta: "Portabilidade está relacionada à capacidade de rodar em outros ambientes." |
| `scene_17_tarde_estudos_tecnicos` · linha 93 | Prefiro avançar para as próximas tarefas. | Resposta: "{i}Você decide que já revisou o suficiente por hoje e fecha o notebook para descansar um pouco.{/i}" id scene_17_tarde_estudos_tecnicos_366dfb95 |
| `scene_17_tarde_estudos_tecnicos` · linha 119 | Sim, quero falar com [NOME_DEVELOPER_QUALITY] sobre qualidade de software. | `add_friendship_point("developer_quality", 1)`; `inventario.append("checklist_qualidade")` |
| `scene_17_tarde_estudos_tecnicos` · linha 126 | Prefiro consultar [NOME_DEVELOPER_AI] para discutir machine learning. | `add_friendship_point("developer_ai", 1)`; `inventario.append("notebook_ml_exemplo")` |
| `scene_17_tarde_estudos_tecnicos` · linha 133 | Vou pesquisar por conta própria por enquanto. | Resposta: "{i}Você decide seguir pelos seus próprios caminhos, mas anota dúvidas para discutir depois com a equipe.{/i}" id scene_17_tarde_estudos_tecnicos_4baa9303 |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 99 | `scene_17_tarde_estudos_tecnicos` | `if acertos_extra is not None` |
| 102 | `scene_17_tarde_estudos_tecnicos` | `else` |
| 108 | `scene_17_tarde_estudos_tecnicos` | `if total_acertos == total_perguntas` |
| 112 | `scene_17_tarde_estudos_tecnicos` | `elif total_acertos >= (total_perguntas // 2)` |
| 114 | `scene_17_tarde_estudos_tecnicos` | `else` |
| 146 | `scene_17_tarde_estudos_tecnicos` | `if rast_lacuna_achada("saude_rast_acesso")` |
| 148 | `scene_17_tarde_estudos_tecnicos` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 18 | `play music music_office_relaxed fadein 1.0` |
| 19 | `scene bg escritorio_interior_tarde_ocupado` |
| 25 | `play sound "audio/effects/notebook_open.ogg"` |
| 26 | `show item notebook_aberto as notebook at notebook_na_mesa` |
| 90 | `scene bg escritorio_interior_tarde_ocupado` |
| 111 | `play sound "audio/effects/recompensa.ogg"` |
| 120 | `show developer_quality positive at sa_lugar(right_zoom)` |
| 127 | `show developer_ai positive at sa_lugar(right_zoom)` |
| 136 | `scene bg escritorio_tarde_bancada` |
| 137 | `show developer_test mesa enthusiastic at sa_lugar(left_zoom)` |
| 157 | `play music music_home_reflecting fadein 1.3` |
| 158 | `scene bg quarto_noite` |
| 162 | `scene bg quarto_noite_mesa` |
| 170 | `show doutora_2 portrait at retrato_remoto` |
| 174 | `show sa_mensagem_resumos as ultima_imagem at Position(xalign=0.5, yanchor=0.5, ypos=330)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 32 | `scene_17_tarde_estudos_tecnicos` | `call screen av_documento_tela(sa_material_estudos("sa_doc_topicos_tecnicos"))` |
| 144 | `scene_17_tarde_estudos_tecnicos` | `call rast_atividade("saude_rast_acesso") from _rast_s17` |
| 145 | `scene_17_tarde_estudos_tecnicos` | `call screen av_documento_tela(notebook_documento("sa_doc_trilha"))` |
| 154 | `scene_17_tarde_estudos_tecnicos` | `call im_intermissao(5) from _im_saude_s5` |
| 169 | `scene_17_tarde_estudos_tecnicos` | `call mensagem_recebida_entrada("doutora_2") from _sa_s5_mensagem_nathalia` |

</details>

<!-- story-docs:end -->
<a id="cena-18"></a>

### Semana 6 · Implementação e seus custos

Quatro abordagens mudam tempo e bugs narrativos. A oficina de cadastro guarda a configuração e os casos ensaiados. A abordagem inovadora pode levar à noite em claro ou à revisão descansada no dia seguinte.

Fonte: [game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy](../../game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy).

<!-- story-docs:begin game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_18_codificacao_implementacao` · linha 47 | Implementar rápido, mas sem muitos comentários e testes. | `tempo_gasto += 2`; `bugs_detectados += 2`; `feedback_coding = "A primeira versão saiu rápido, mas os testes pegaram duas falhas."` |
| `scene_18_codificacao_implementacao` · linha 57 | Seguir à risca as boas práticas: testes, documentação, padrão, mas demora mais. | `tempo_gasto += 3`; `bugs_detectados += 0`; `feedback_coding = "Ficou impecável, mas demorou mais do que a gente tinha previsto. O prazo apertou!"` |
| `scene_18_codificacao_implementacao` · linha 67 | Buscar ajuda do time, fazer pair programming por notebook/telefone. | `tempo_gasto += 2`; `bugs_detectados += 1`; `feedback_coding = "Com o time junto andou bem, mas ainda tem uns detalhes pra revisar."` |
| `scene_18_codificacao_implementacao` · linha 84 | Tentar uma solução super inovadora, mas mais arriscada e difícil de manter. | `tempo_gasto += 4`; `bugs_detectados += 2`; `feedback_coding = "A ideia é criativa! Só que o código ficou difícil de entender e de corrigir."` |
| `scene_18_codificacao_implementacao` · `if not finalizou_no_escritorio` · linha 153 | Continuar em casa e terminar de madrugada. | `call cidade_passagem("fachada", "republica", chuva=True) from _cv_sa_virada`; `energia_diaria = 1`; `energia_gastar(3, _("virou a noite"))`; `im_hora_extra_somar(60)` |
| `scene_18_codificacao_implementacao` · `if not finalizou_no_escritorio` · linha 167 | Deixar para finalizar pela manhã, descansando e evitando erros por cansaço. | `call scene_18_2_codificacao_final from _scene_18_2_codificacao_final`; `return` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 12 | `scene_18_codificacao_implementacao` | `if s14_acordo_escopo == "investigar_agora"` |
| 104 | `scene_18_codificacao_implementacao` | `if tempo_gasto <= 2` |
| 107 | `scene_18_codificacao_implementacao` | `elif tempo_gasto <= 3` |
| 110 | `scene_18_codificacao_implementacao` | `else` |
| 120 | `scene_18_codificacao_implementacao` | `if bugs_detectados > 0` |
| 124 | `scene_18_codificacao_implementacao` | `else` |
| 145 | `scene_18_codificacao_implementacao` | `if not finalizou_no_escritorio` |
| 173 | `scene_18_codificacao_implementacao` | `if finalizou_no_escritorio` |
| 188 | `scene_18_codificacao_implementacao` | `if bugs_detectados == 0` |
| 193 | `scene_18_codificacao_implementacao` | `if finalizou_no_escritorio` |
| 208 | `scene_18_codificacao_implementacao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 3 | `play music music_office_concentrated_1 fadein 1.0` |
| 4 | `scene bg escritorio_interior_manha_ocupado` |
| 9 | `play sound "audio/effects/teclado.ogg"` |
| 13 | `show developer_management serious at sa_lugar(left_zoom)` |
| 18 | `scene bg escritorio_manha_bancada` |
| 19 | `show developer_coding mesa serious at sa_lugar(left_zoom)` |
| 20 | `show developer_test enthusiastic at sa_lugar(right_zoom)` |
| 26 | `show developer_test confident at sa_lugar(right_zoom)` |
| 52 | `show developer_coding mesa serious at sa_lugar(left_zoom)` |
| 55 | `show developer_test thinking at sa_lugar(right_zoom)` |
| 62 | `show developer_coding mesa positive at sa_lugar(left_zoom)` |
| 65 | `show developer_test enthusiastic at sa_lugar(right_zoom)` |
| 71 | `play sound "audio/effects/cell_vibration.ogg"` |
| 72 | `show developer_ai positive at sa_lugar(center_zoom)` |
| 74 | `show developer_quality thinking at sa_lugar(right_zoom2)` |
| 79 | `show developer_coding mesa thinking at sa_lugar(left_zoom)` |
| 82 | `show developer_test confident at sa_lugar(right_zoom)` |
| 89 | `show developer_coding mesa serious at sa_lugar(left_zoom)` |
| 92 | `show developer_test thinking at sa_lugar(right_zoom)` |
| 99 | `scene bg escritorio_tarde_bancada` |
| 100 | `show developer_coding mesa neutral at sa_lugar(left_zoom)` |
| 101 | `show developer_test thinking at sa_lugar(right_zoom)` |
| 116 | `show developer_coding mesa neutral at sa_lugar(left_zoom)` |
| 122 | `show developer_test thinking at sa_lugar(right_zoom)` |
| 126 | `show developer_test enthusiastic at sa_lugar(right_zoom)` |
| 140 | `scene bg escritorio_noite_bancada` |
| 142 | `play music music_office_relaxed fadein 1.0` |
| 146 | `play sound "audio/effects/abrindo_porta.ogg"` |
| 147 | `scene bg transito_noite` |
| 154 | `play music music_home_reflecting fadein 1.3` |
| 157 | `scene bg quarto_noite` |
| 159 | `scene bg quarto_noite_mesa` |
| 174 | `show developer_quality positive at sa_lugar(right_zoom2)` |
| 178 | `show developer_ai positive at sa_lugar(center_zoom)` |
| 192 | `play sound "audio/effects/feedback_positive.ogg"` |
| 194 | `scene bg escritorio_noite_bancada` |
| 201 | `play music music_home_reflecting fadein 1.3` |
| 202 | `scene bg quarto_noite` |
| 210 | `scene bg quarto_manha` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 95 | `scene_18_codificacao_implementacao` | `call sa_oficina_cadastro from _s18_oficina_cadastro` |
| 96 | `scene_18_codificacao_implementacao` | `call sa_evo_comparar_fichas from _s18_evo_comparar` |
| 134 | `scene_18_codificacao_implementacao` | `call joice_cel_sa_s6 from _jc_gancho_sa_s6` |
| 138 | `scene_18_codificacao_implementacao` | `call im_intermissao(6) from _im_saude_s6` |
| 156 | `scene_18_codificacao_implementacao` | `call cidade_passagem("fachada", "republica", chuva=True) from _cv_sa_virada` |
| 169 | `scene_18_codificacao_implementacao` | `call scene_18_2_codificacao_final from _scene_18_2_codificacao_final` |
| 216 | `scene_18_codificacao_implementacao` | `call joice_projeto_saude from _joice_projeto_saude` |

</details>

<!-- story-docs:end -->
<a id="cena-182"></a>

### Semana 6 · Finalização após descanso

Ramo de scene_18: escolher duas revisões entre função, validação, documentação e dica de automação. Forma de entrega muda distintivos; função + validação pode reparar bugs narrativos. O painel técnico continua dependente dos casos reais.

Fonte: [game/story/act5_implementacao/scene_18_2_codificacao_final.rpy](../../game/story/act5_implementacao/scene_18_2_codificacao_final.rpy).

<!-- story-docs:begin game/story/act5_implementacao/scene_18_2_codificacao_final.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_18_2_codificacao_final` · `while revisoes < 2; visível se "função" in revisoes_restantes` · linha 37 | Refatora a função para código limpo. | `revisoes_realizadas.append("função")`; `revisoes_restantes.remove("função")`; `add_friendship_point("developer_coding", 1)` |
| `scene_18_2_codificacao_final` · `while revisoes < 2; visível se "validação" in revisoes_restantes` · linha 43 | Adiciona validação ao campo. | `revisoes_realizadas.append("validação")`; `revisoes_restantes.remove("validação")`; `add_friendship_point("developer_test", 1)` |
| `scene_18_2_codificacao_final` · `while revisoes < 2; visível se "documentação" in revisoes_restantes` · linha 49 | Chama [NOME_DEVELOPER_QUALITY] para revisar documentação. | `revisoes_realizadas.append("documentação")`; `revisoes_restantes.remove("documentação")`; `add_friendship_point("developer_quality", 1)` |
| `scene_18_2_codificacao_final` · `while revisoes < 2; visível se "automacao" not in revisoes_realizadas` · linha 56 | Pede dica para [NOME_DEVELOPER_AI] sobre automação de testes. | `revisoes_realizadas.append("automacao")`; `add_friendship_point("developer_ai", 1)` |
| `scene_18_2_codificacao_final` · linha 92 | Faz uma demo para a equipe antes de dar merge. | `add_friendship_point("developer_coding", 1)`; `add_friendship_point("developer_test", 1)`; `entrega_pr = "demo"` |
| `scene_18_2_codificacao_final` · linha 100 | Comenta no pull request e detalha as decisões tomadas. | `add_friendship_point("developer_coding", 1)`; `entrega_pr = "pr"` |
| `scene_18_2_codificacao_final` · linha 105 | Entrega direto, mas deixa um recado avisando no grupo. | `add_friendship_point("developer_test", 1)`; `entrega_pr = "direto"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 34 | `scene_18_2_codificacao_final` | `while revisoes < 2` |
| 67 | `scene_18_2_codificacao_final` | `if "função" in revisoes_realizadas` |
| 69 | `scene_18_2_codificacao_final` | `else` |
| 71 | `scene_18_2_codificacao_final` | `if "validação" in revisoes_realizadas` |
| 73 | `scene_18_2_codificacao_final` | `else` |
| 75 | `scene_18_2_codificacao_final` | `if "documentação" in revisoes_realizadas` |
| 77 | `scene_18_2_codificacao_final` | `else` |
| 123 | `scene_18_2_codificacao_final` | `if len(revisoes_realizadas) - revisoes_realizadas.count("automacao") == 2` |
| 125 | `scene_18_2_codificacao_final` | `if "função" in revisoes_realizadas and "validação" in revisoes_realizadas` |
| 131 | `scene_18_2_codificacao_final` | `if "selo_codigo_sem_bugs" not in inventario` |
| 134 | `scene_18_2_codificacao_final` | `else` |
| 137 | `scene_18_2_codificacao_final` | `if entrega_pr == "demo"` |
| 140 | `scene_18_2_codificacao_final` | `elif entrega_pr == "pr"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 2 | `play music music_office_concentrated_2 fadein 1.0` |
| 5 | `scene bg escritorio_interior_manha_ocupado` |
| 10 | `play sound "audio/effects/teclado.ogg"` |
| 12 | `scene bg escritorio_manha_bancada` |
| 13 | `show developer_coding mesa serious at sa_lugar(left_zoom)` |
| 14 | `show developer_test enthusiastic at sa_lugar(right_zoom)` |
| 19 | `show developer_test confident at sa_lugar(right_zoom)` |
| 40 | `show developer_coding mesa positive at sa_lugar(left_zoom)` |
| 46 | `show developer_test thinking at sa_lugar(right_zoom)` |
| 52 | `show developer_quality positive at sa_lugar(center_zoom)` |
| 58 | `show developer_ai positive at sa_lugar(center_zoom)` |
| 82 | `show developer_requirements positive at sa_lugar(right_zoom2)` |
| 93 | `show developer_coding mesa positive at sa_lugar(left_zoom)` |
| 95 | `show developer_test positive at sa_lugar(right_zoom)` |
| 101 | `show developer_coding mesa positive at sa_lugar(left_zoom)` |
| 106 | `show developer_test thinking at sa_lugar(right_zoom)` |
| 150 | `show developer_quality positive at sa_lugar(right_zoom)` |
| 154 | `show developer_ai mesa positive at sa_lugar(left_zoom)` |
| 160 | `play sound "audio/effects/feedback_positive.ogg"` |
| 163 | `scene bg escritorio_interior_tarde_ocupado` |
| 169 | `play music music_home_reflecting fadein 1.2` |
| 171 | `scene expression interior_exploracao_fundo("quarto") as bg` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 4 | `scene_18_2_codificacao_final` | `call cidade_passagem("fachada", "predio_projeto") from _cv_sa_manha_seguinte` |
| 23 | `scene_18_2_codificacao_final` | `call sa_oficina_cadastro from _s18_2_oficina_cadastro` |
| 24 | `scene_18_2_codificacao_final` | `call sa_evo_comparar_fichas from _s18_2_evo_comparar` |

</details>

<!-- story-docs:end -->
<a id="cena-19"></a>

### Semana 7 · Testes e segurança

A equipe testa integrações, acesso e recuperação, trazendo os riscos concretos da entrega para a conversa.

Fonte: [game/story/act5_implementacao/scene_19_testes_seguranca.rpy](../../game/story/act5_implementacao/scene_19_testes_seguranca.rpy).

<!-- story-docs:begin game/story/act5_implementacao/scene_19_testes_seguranca.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "unidade" in checklist_opcoes` · linha 63 | Testes de unidade | `testes_realizados.append("unidade")`; `checklist_opcoes.remove("unidade")`; `bugs_encontrados += 1` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "integracao" in checklist_opcoes` · linha 71 | Testes de integração | `testes_realizados.append("integracao")`; `checklist_opcoes.remove("integracao")` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "permissoes" in checklist_opcoes` · linha 78 | Validação de permissões | `testes_realizados.append("permissoes")`; `checklist_opcoes.remove("permissoes")`; `vulnerabilidades += 1` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "injeção" in checklist_opcoes` · linha 89 | Testes de injeção | `testes_realizados.append("injeção")`; `checklist_opcoes.remove("injeção")`; `vulnerabilidades += 1` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "cobertura" in checklist_opcoes` · linha 97 | Cobertura de código | `testes_realizados.append("cobertura")`; `checklist_opcoes.remove("cobertura")` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "autenticacao" in checklist_opcoes` · linha 105 | Testes de autenticação | `testes_realizados.append("autenticacao")`; `checklist_opcoes.remove("autenticacao")` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "logs" in checklist_opcoes or "backup" in checklist_opcoes` · linha 113 | Verificação de logs e backups | `testes_realizados.append("logs")`; `checklist_opcoes.remove("logs")`; `testes_realizados.append("backup")`; `checklist_opcoes.remove("backup")` |
| `scene_19_testes_seguranca` · linha 149 | Anonimiza antes de exportar: tira nome, CPF e contato e confere se ainda dá pra identificar alguém pelos outros dados. | `s19_pontos_maturidade += 2` |
| `scene_19_testes_seguranca` · linha 152 | Coloca senha no arquivo exportado. | `s19_pontos_maturidade += 1` |
| `scene_19_testes_seguranca` · linha 155 | Envia a planilha completa só para a [NOME_DOUTORA_1], que é a responsável pela pesquisa. | Resposta: developer_security "Eu confio nela, mas isso não protege o arquivo. Planilha se perde, vai pro e-mail errado, fica num pendrive." |
| `scene_19_testes_seguranca` · linha 160 | Pelo log de auditoria: usuário, data, campo e valor anterior. | `s19_pontos_maturidade += 2` |
| `scene_19_testes_seguranca` · linha 163 | Restaurando o backup da véspera e comparando. | `s19_pontos_maturidade += 1` |
| `scene_19_testes_seguranca` · linha 166 | Perguntando no grupo da equipe médica. | Resposta: developer_security "Aí depende da memória de cada um. Não dá pra auditar assim." |
| `scene_19_testes_seguranca` · linha 171 | Seguir o plano de resposta: conter, avaliar o impacto e avisar o Instituto, os pacientes afetados e, se o risco for relevante, a ANPD. | `s19_pontos_maturidade += 2` |
| `scene_19_testes_seguranca` · linha 174 | Corrigir a falha logo e avisar só se alguém perguntar. | Resposta: developer_security "E se ninguém perguntar, ninguém fica sabendo? O certo é avisar o Instituto, ver o que saiu e seguir o plano pra decidir quem mais precisa saber." |
| `scene_19_testes_seguranca` · linha 176 | Ainda não temos plano, mas a gente resolve na hora. | `s19_pontos_maturidade += 1` |
| `scene_19_testes_seguranca` · linha 237 | Chama [NOME_DEVELOPER_CODING] para revisar código seguro. | Resposta: developer_coding "Vamos ver isso junto, linha por linha. Nessa parte eu também prefiro mais alguém olhando." id scene_19_testes_seguranca_80efaa9a |
| `scene_19_testes_seguranca` · linha 241 | Solicita apoio de [NOME_DEVELOPER_AI] para automatizar testes de segurança. | Resposta: developer_ai "Eu tenho um script de fuzzing que acha falha bem mais rápido. Vou te mandar!" id scene_19_testes_seguranca_c246f349 |
| `scene_19_testes_seguranca` · linha 245 | Procura documentação e fóruns especializados. | Resposta: "{i}Você encontra boas práticas, mas percebe que colaboração interna acelera ainda mais a solução.{/i}" |
| `scene_19_testes_seguranca` · `visível se pista_tem("saude_p_papeis")` · linha 247 | Lembrar ao [NOME_DEVELOPER_SECURITY] da senha emprestada: a recepção entra com a senha da médica | `pista_usar("saude_p_papeis")`; `add_friendship_point("developer_security", 0.5)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 26 | `scene_19_testes_seguranca` | `if "saude_reg_inspecao" in registros` |
| 29 | `scene_19_testes_seguranca` | `if energia_cansaco()` |
| 32 | `scene_19_testes_seguranca` | `if sa_cadastro_aberta` |
| 35 | `scene_19_testes_seguranca` | `if sa_retorno_caso is None` |
| 38 | `scene_19_testes_seguranca` | `if sa_cadastro_resultados[sa_retorno_caso]["indevida"]` |
| 40 | `scene_19_testes_seguranca` | `elif sa_cadastro_resultados[sa_retorno_caso]["resultado"] == "requisito_pendente"` |
| 42 | `scene_19_testes_seguranca` | `else` |
| 60 | `scene_19_testes_seguranca` | `while revisoes < 4` |
| 83 | `scene_19_testes_seguranca` | `if rast_lacuna_achada("saude_rast_acesso")` |
| 85 | `scene_19_testes_seguranca` | `else` |
| 114 | `scene_19_testes_seguranca` | `if "logs" in checklist_opcoes` |
| 121 | `scene_19_testes_seguranca` | `if "backup" in checklist_opcoes` |
| 127 | `scene_19_testes_seguranca` | `if not pista_tem("saude_p_backup")` |
| 185 | `scene_19_testes_seguranca` | `if maturidade_percentual >= 91` |
| 187 | `scene_19_testes_seguranca` | `elif maturidade_percentual >= 71` |
| 189 | `scene_19_testes_seguranca` | `elif maturidade_percentual >= 41` |
| 191 | `scene_19_testes_seguranca` | `elif maturidade_percentual >= 11` |
| 193 | `scene_19_testes_seguranca` | `else` |
| 199 | `scene_19_testes_seguranca` | `if maturidade_percentual < 91` |
| 218 | `scene_19_testes_seguranca` | `if rast_lacuna_achada("saude_rast_acesso")` |
| 222 | `scene_19_testes_seguranca` | `else` |
| 250 | `scene_19_testes_seguranca` | `if rast_lacuna_achada("saude_rast_acesso")` |
| 252 | `scene_19_testes_seguranca` | `else` |
| 273 | `scene_19_testes_seguranca` | `if bugs_encontrados + vulnerabilidades >= 3` |
| 277 | `scene_19_testes_seguranca` | `if maturidade_percentual >= 91` |
| 292 | `scene_19_testes_seguranca` | `if pista_tem("saude_p_memoria")` |
| 299 | `scene_19_testes_seguranca` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_office_concentrated_1 fadein 1.0` |
| 9 | `scene bg escritorio_interior_manha_ocupado` |
| 16 | `scene bg escritorio_manha_bancada` |
| 17 | `show developer_quality mesa serious at sa_lugar(left_zoom)` |
| 18 | `show developer_security serious at sa_lugar(right_zoom)` |
| 33 | `show developer_test thinking at sa_lugar(right_zoom2)` |
| 66 | `show developer_test enthusiastic at sa_lugar(right_zoom2)` |
| 74 | `show developer_quality mesa positive at sa_lugar(left_zoom)` |
| 81 | `show developer_security thinking at sa_lugar(right_zoom)` |
| 92 | `show developer_security enthusiastic at sa_lugar(right_zoom)` |
| 100 | `show developer_quality mesa serious at sa_lugar(left_zoom)` |
| 108 | `show developer_security serious at sa_lugar(right_zoom)` |
| 117 | `show developer_ai positive at sa_lugar(right_zoom2)` |
| 124 | `show developer_test positive at sa_lugar(right_zoom2)` |
| 137 | `show developer_security serious at sa_lugar(right_zoom)` |
| 196 | `show developer_quality mesa positive at sa_lugar(left_zoom)` |
| 200 | `show developer_quality mesa thinking at sa_lugar(left_zoom)` |
| 205 | `show developer_security thinking at sa_lugar(right_zoom)` |
| 210 | `scene bg escritorio_interior_tarde_ocupado` |
| 213 | `play sound "audio/effects/ambiente_reuniao.ogg"` |
| 219 | `show developer_test confident at sa_lugar(right_zoom2)` |
| 223 | `show developer_security serious at sa_lugar(right_zoom)` |
| 224 | `show developer_test thinking at sa_lugar(right_zoom2)` |
| 238 | `show developer_coding serious at sa_lugar(right_zoom2)` |
| 242 | `show developer_ai thinking at sa_lugar(left_zoom)` |
| 249 | `show developer_security thinking at sa_lugar(right_zoom)` |
| 265 | `play music music_office_relaxed fadein 1.0` |
| 268 | `scene bg escritorio_interior_noite_ocupado` |
| 276 | `play sound "audio/effects/recompensa.ogg"` |
| 280 | `play sound "audio/effects/recompensa.ogg"` |
| 284 | `scene bg quarto_noite` |
| 294 | `show ultima_imagem sa_7` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 27 | `scene_19_testes_seguranca` | `call screen av_documento_tela(notebook_documento("sa_doc_fagerstrom"))` |
| 51 | `scene_19_testes_seguranca` | `call screen av_documento_tela(sa_material_estudos("sa_doc_checklist_testes"))` |
| 263 | `scene_19_testes_seguranca` | `call im_intermissao(7) from _im_saude_s7` |
| 282 | `scene_19_testes_seguranca` | `call encontro_sonia from _s19_encontro_sonia` |

</details>

<!-- story-docs:end -->
<a id="cena-20"></a>

### Semana 8 · Implantação

Preparação, ambiente, pipeline e reversão são considerados antes da apresentação.

Fonte: [game/story/act5_implementacao/scene_20_deploy_final.rpy](../../game/story/act5_implementacao/scene_20_deploy_final.rpy).

<!-- story-docs:begin game/story/act5_implementacao/scene_20_deploy_final.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_20_deploy_final` · linha 38 | Sim, revisamos e está no Wiki da equipe. | Resposta: developer_quality "Ótimo! Isso ajuda até quem chegar na equipe depois. Se der, guarda as versões da documentação também." id scene_20_deploy_final_a4a3222b |
| `scene_20_deploy_final` · linha 42 | Tem coisa solta no drive ainda... | Resposta: developer_quality "Ih, cuidado! Documento espalhado vira confusão. Escolhe um lugar só e deixa tudo lá." id scene_20_deploy_final_bddc4166 |
| `scene_20_deploy_final` · linha 58 | Sim, cobertura acima de 85% e sem falhas. | Resposta: developer_test "Maravilha! Com teste bem feito, eu fico bem mais tranquilo no deploy. E a pipeline do CI/CD, já olhou?" id scene_20_deploy_final_e42716a6 |
| `scene_20_deploy_final` · linha 62 | Ficaram alguns testes quebrando, mas nada grave. | Resposta: developer_test "Se o teste falhou, tem coisa ali. Anota o que aconteceu, corrige a causa e roda a suíte de novo." id scene_20_deploy_final_fcdbba09 |
| `scene_20_deploy_final` · linha 72 | Sim, já salvei o backup em nuvem e local. | Resposta: developer_project "Ótimo. Agora testa se dá pra restaurar os dados. E repete esse teste de tempos em tempos." id scene_20_deploy_final_a9c47287 |
| `scene_20_deploy_final` · linha 76 | Ainda não, mas vou fazer agora. | Resposta: developer_project "Isso não pode ficar pra depois. Backup salva projeto e salva emprego. E anota sempre o hash dele." id scene_20_deploy_final_4c7acfa0 |
| `scene_20_deploy_final` · `visível se pista_tem("saude_p_backup")` · linha 81 | Contar o que você viu na sala de servidores: ninguém nunca restaurou esse backup. Pedir um teste de restauração antes | `pista_usar("saude_p_backup")`; `add_friendship_point("developer_security", 0.5)` |
| `scene_20_deploy_final` · linha 135 | Servidor próprio, controle total sobre tudo. | Resposta: developer_coding "Gosto. Bem configurado, é seguro. Só tem que manter tudo atualizado, com firewall e log ligados." id scene_20_deploy_final_4f598485 |
| `scene_20_deploy_final` · linha 139 | Nuvem, mais flexibilidade para crescer e menos dor de cabeça com hardware. | Resposta: developer_project "Boa escolha pra um sistema que vai crescer. Só fica de olho na conta no fim do mês. E escolhe região no Brasil, porque é dado de saúde." id scene_20_deploy_final_c137a167 |
| `scene_20_deploy_final` · linha 143 | Docker, CI/CD e tudo automatizado, mirando o futuro! | `inventario.append("docker")`; `inventario.append("badge_devops")` |
| `scene_20_deploy_final` · linha 178 | Identifico vazamento de memória e otimizo a função. | `inventario.append("badge_bug_buster")` |
| `scene_20_deploy_final` · linha 184 | Divido a tarefa com [NOME_DEVELOPER_AI] e [NOME_DEVELOPER_PROJECT] para achar o gargalo. | `inventario.append("badge_team_work")` |
| `scene_20_deploy_final` · linha 193 | Suspendo a publicação e aviso a equipe e a clínica. | `inventario.append("badge_resiliencia")` |
| `scene_20_deploy_final` · `visível se pista_tem("saude_p_memoria")` · linha 201 | Contar o que você viu: o servidor de testes reinicia toda madrugada, e nenhum teste rodou mais de um dia | `pista_usar("saude_p_memoria")`; `inventario.append("badge_bug_buster")` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 18 | `scene_20_deploy_final` | `if energia_cansaco()` |
| 147 | `scene_20_deploy_final` | `if "docker" not in inventario` |
| 149 | `scene_20_deploy_final` | `if "badge_devops" not in inventario` |
| 231 | `scene_20_deploy_final` | `if sa_cadastro_aberta and not sa_cadastro_pronto()` |
| 233 | `scene_20_deploy_final` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 5 | `play music music_office_motivated fadein 1.0` |
| 6 | `scene bg escritorio_interior_manha_ocupado` |
| 11 | `play sound "audio/effects/ambiente_reuniao.ogg"` |
| 14 | `show developer_management serious at sa_lugar(left_zoom)` |
| 21 | `show developer_quality positive at sa_lugar(right_zoom)` |
| 39 | `show developer_quality positive at sa_lugar(right_zoom)` |
| 43 | `show developer_quality thinking at sa_lugar(right_zoom)` |
| 48 | `scene bg escritorio_manha_quadro` |
| 49 | `show developer_management serious at sa_lugar(left_zoom)` |
| 52 | `show developer_quality positive at sa_lugar(right_zoom)` |
| 59 | `show developer_test confident at sa_lugar(right_zoom)` |
| 63 | `show developer_test thinking at sa_lugar(right_zoom)` |
| 73 | `show developer_project positive at sa_lugar(right_zoom)` |
| 77 | `show developer_project serious at sa_lugar(right_zoom)` |
| 83 | `show developer_security serious at sa_lugar(right_zoom)` |
| 86 | `show developer_project serious at sa_lugar(center_zoom)` |
| 95 | `play sound "audio/effects/xicara_cafe.ogg"` |
| 96 | `scene bg empresa_cafe_tarde_balcao` |
| 100 | `show developer_ai cafe positive at cafe_lugar` |
| 102 | `show developer_quality cafe positive at cafe_lugar` |
| 104 | `show developer_test cafe enthusiastic at cafe_lugar` |
| 113 | `scene bg escritorio_interior_tarde_ocupado` |
| 119 | `scene bg escritorio_tarde_bancada` |
| 120 | `show developer_coding mesa serious at sa_lugar(left_zoom)` |
| 121 | `show developer_project thinking at sa_lugar(right_zoom)` |
| 127 | `show developer_ai positive at sa_lugar(center_zoom)` |
| 136 | `show developer_coding mesa positive` |
| 140 | `show developer_project positive at sa_lugar(right_zoom)` |
| 144 | `show developer_ai enthusiastic at sa_lugar(center_zoom)` |
| 159 | `show developer_requirements positive at sa_lugar(left_zoom, 640, 0.84)` |
| 167 | `scene bg escritorio_interior_tarde_ocupado` |
| 172 | `show developer_test thinking at sa_lugar(left_zoom)` |
| 179 | `show developer_coding positive at sa_lugar(left_zoom)` |
| 185 | `show developer_ai positive at sa_lugar(center_zoom)` |
| 186 | `show developer_project positive at sa_lugar(right_zoom)` |
| 194 | `show developer_quality positive at sa_lugar(right_zoom)` |
| 203 | `show developer_coding serious at sa_lugar(left_zoom)` |
| 205 | `show developer_test enthusiastic at sa_lugar(right_zoom)` |
| 213 | `$ rw_audio_direct("celebracao")` |
| 217 | `play sound "audio/effects/aplausos.ogg"` |
| 219 | `show developer_coding neutral at sa_lugar(left_zoom, 640, 0.58)` |
| 220 | `show developer_test positive at sa_lugar(center_zoom, 880, 0.52)` |
| 221 | `show developer_ai positive at sa_lugar(center_zoom, 1110, 0.56)` |
| 222 | `show developer_management thinking at sa_lugar(left_zoom, 340, 0.78)` |
| 223 | `show developer_quality positive at sa_lugar(right_zoom, 1450, 0.76)` |
| 243 | `scene bg escritorio_noite_bancada` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 156 | `scene_20_deploy_final` | `call chamada_recebida_entrada("doutora_1") from _feedback_scene_20_deploy_final_140` |
| 250 | `scene_20_deploy_final` | `call evolucao_joseph_risoto from _s20_joseph_risoto` |

</details>

<!-- story-docs:end -->
<a id="cena-21"></a>

### Semana 8 · Apresentação e avaliação

O painel incorpora a revisão demonstrada e informa resultados e pendências. O acordo da arquitetura e a proximidade da equipe retornam em falas próprias.

Fonte: [game/story/act5_implementacao/scene_21_avaliacao_final.rpy](../../game/story/act5_implementacao/scene_21_avaliacao_final.rpy).

<!-- story-docs:begin game/story/act5_implementacao/scene_21_avaliacao_final.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_21_foto` · linha 212 | Escolher a foto da equipe | `call jc_foto_jogo("saude") from _jc_scene_21_foto_jogo` |
| `scene_21_foto` · linha 221 | Deixar que [NOME_DEVELOPER_REQUIREMENTS] escolha | Resposta: "{i}[NOME_DEVELOPER_CODING] aperta o botão e corre. O celular dispara vinte e quatro vezes. Em quase todas, alguém está rindo ou de olho fechado.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 17 | `scene_21_avaliacao_final` | `if energia_cansaco()` |
| 22 | `scene_21_avaliacao_final` | `if sa_cadastro_aberta` |
| 24 | `scene_21_avaliacao_final` | `if sa_cadastro_pronto()` |
| 26 | `scene_21_avaliacao_final` | `elif sa_cadastro_provisorio_confirmado()` |
| 28 | `scene_21_avaliacao_final` | `else` |
| 76 | `scene_21_avaliacao_final` | `if "docker" in inventario or "badge_devops" in inventario` |
| 79 | `scene_21_avaliacao_final` | `elif "badge_team_work" in inventario` |
| 82 | `scene_21_avaliacao_final` | `else` |
| 94 | `scene_21_avaliacao_final` | `if _sa_avaliacao["status"] == "consistente"` |
| 97 | `scene_21_avaliacao_final` | `elif _sa_avaliacao["status"] == "revisao"` |
| 100 | `scene_21_avaliacao_final` | `elif _sa_avaliacao["status"] == "pendente"` |
| 103 | `scene_21_avaliacao_final` | `else` |
| 109 | `scene_21_avaliacao_final` | `if s14_acordo_escopo == "base_primeiro"` |
| 111 | `scene_21_avaliacao_final` | `elif s14_acordo_escopo == "investigar_agora"` |
| 114 | `scene_21_avaliacao_final` | `if resultado_tech == "DevOps"` |
| 116 | `scene_21_avaliacao_final` | `if _sa_avaliacao["status"] == "consistente"` |
| 118 | `scene_21_avaliacao_final` | `else` |
| 120 | `scene_21_avaliacao_final` | `elif resultado_tech == "Teamwork"` |
| 123 | `scene_21_avaliacao_final` | `else` |
| 124 | `scene_21_avaliacao_final` | `if _sa_avaliacao["status"] == "consistente"` |
| 126 | `scene_21_avaliacao_final` | `else` |
| 133 | `scene_21_avaliacao_final` | `if projeto_relacoes("saude")["proxima"]` |
| 135 | `scene_21_avaliacao_final` | `else` |
| 144 | `scene_21_avaliacao_final` | `if _sa_fecho["nivel"] == "propria"` |
| 146 | `scene_21_avaliacao_final` | `elif _sa_fecho["nivel"] == "com_ajuda"` |
| 148 | `scene_21_avaliacao_final` | `else` |
| 164 | `scene_21_avaliacao_final` | `if projeto_relacoes("saude")["proxima"]` |
| 168 | `scene_21_avaliacao_final` | `if amizade_total >= 50` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 6 | `play music music_home_reflecting fadein 1.0` |
| 8 | `scene bg escritorio_interior_manha_ocupado` |
| 15 | `show developer_management serious at sa_lugar(left_zoom)` |
| 23 | `show developer_requirements thinking at sa_lugar(right_zoom2)` |
| 38 | `play sound "audio/effects/bus.ogg"` |
| 39 | `scene bg onibus_tarde` |
| 44 | `call cenario_chegada("instituto", forcar=True) from _cn_avaliacao_instituto` |
| 46 | `play sound "audio/effects/passos.ogg"` |
| 54 | `scene bg escritorio_medica` |
| 57 | `show developer_requirements enthusiastic at sa_lugar(left_zoom)` |
| 58 | `$ cg_mostrar("s6")` |
| 61 | `show doutora_1 positive at sa_lugar(right_zoom)` |
| 62 | `show doutora_2 neutral at sa_lugar(right_zoom2)` |
| 87 | `scene bg escritorio_medica_mesa` |
| 88 | `show developer_requirements entrevista positive at cafe_lugar` |
| 89 | `show doutora_1 mesa neutral at cafe_lugar` |
| 90 | `show doutora_2 mesa neutral at cafe_lugar` |
| 143 | `show developer_requirements entrevista enthusiastic` |
| 154 | `show developer_requirements entrevista positive` |
| 156 | `show developer_coding positive at consulta_atras(700) behind developer_requirements, doutora_1, doutora_2` |
| 160 | `show developer_test positive at consulta_atras(1250) behind doutora_1, doutora_2` |
| 170 | `show developer_management enthusiastic at consulta_atras(1250) behind doutora_1, doutora_2` |
| 175 | `play sound "audio/effects/aplausos.ogg"` |
| 180 | `scene bg onibus_tarde` |
| 184 | `scene expression interior_exploracao_fundo("quarto") as bg` |
| 202 | `show developer_requirements enthusiastic at planos_pessoa(830, 1072, 0.585)` |
| 203 | `show developer_coding neutral at planos_pessoa(1330, 1072, 0.585)` |
| 216 | `show developer_coding corrida at foto_vem(1330, 1072, 0.585)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 34 | `scene_21_avaliacao_final` | `call im_intermissao(8) from _im_saude_s8` |
| 44 | `scene_21_avaliacao_final` | `call cenario_chegada("instituto", forcar=True) from _cn_avaliacao_instituto` |
| 69 | `scene_21_avaliacao_final` | `call screen projeto_painel("saude", em_cena=True, publicar=True)` |
| 178 | `scene_21_avaliacao_final` | `call scene_21_foto from _jc_scene_21_foto` |
| 220 | `scene_21_foto` | `call jc_foto_jogo("saude") from _jc_scene_21_foto_jogo` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · comum

Fonte: [game/story/intermissoes/saude/comum.rpy](../../game/story/intermissoes/saude/comum.rpy).

<!-- story-docs:begin game/story/intermissoes/saude/comum.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_saude_fio_developer_requirements_1` · linha 88 | Perguntar por que a dor importa num requisito | Resposta: developer_requirements "Porque é ela que decide o que vem primeiro. 'Instabilidade' todo mundo joga pro fim da fila. 'Perdi tudo de novo' ninguém tem coragem de jogar." |
| `im_saude_fio_developer_requirements_1` · linha 91 | Perguntar se copiar tudo não toma tempo demais | Resposta: developer_requirements "Uns cinco minutos, na hora. E me economiza uma semana quando alguém pergunta: 'mas foi isso mesmo que pediram?'" |
| `im_saude_fio_developer_requirements_2` · linha 116 | Perguntar como ela tirava o requisito disso | Resposta: developer_requirements "Eu fazia uma pergunta só: 'o que você tava tentando fazer?'. E a resposta quase nunca era sobre a tela vermelha." |
| `im_saude_fio_developer_requirements_2` · linha 119 | Perguntar se ela sente falta do suporte | Resposta: developer_requirements "Da pressa, não. Das pessoas eu sinto um pouco. Lá eu ouvia a reclamação inteira, antes de alguém transformar em documento." |
| `im_saude_fio_developer_requirements_3` · linha 138 | Perguntar se a pessoa não fica chateada mesmo assim | Resposta: developer_requirements "Às vezes fica. Só que fica chateada com a escolha, e quem escolheu foi ela. Comigo ela continua falando." |
| `im_saude_fio_developer_requirements_3` · linha 141 | Perguntar o que ela faz quando a pessoa quer tudo | Resposta: developer_requirements "Eu ponho tudo numa lista, na ordem que ela disser, e marco até onde dá. Ninguém briga com uma lista que montou." |
| `im_saude_fio_developer_ai_1` · linha 162 | Perguntar de onde viriam esses dados | Resposta: developer_ai "Do app, do prontuário... Pô, só que o prontuário a gente ainda vai construir, e o app ainda não manda nada." |
| `im_saude_fio_developer_ai_1` · linha 165 | Perguntar se os pacientes concordariam com isso | Resposta: developer_ai "Putz, o consentimento. Ninguém assinou nada dizendo que o sono dele podia virar alerta." |
| `im_saude_fio_developer_ai_2` · linha 185 | Perguntar o que faltava na frase | Resposta: developer_ai "Pô, rápido pra quem? Fazendo o quê, em quantos segundos? Não tem como testar 'rápido'." |
| `im_saude_fio_developer_ai_2` · linha 188 | Perguntar se ele desistiu da IA por isso | Resposta: developer_ai "Não! Só mudei a pergunta. Quando eu pedi 'aponte as palavras que não dá para medir', ela achou na hora!" |
| `im_saude_fio_developer_ai_3` · linha 208 | Perguntar o que o outro time fez de diferente | Resposta: developer_ai "Eles começaram contando o problema de uma pessoa de verdade, com nome e história. Em três minutos o júri já tinha entendido pra que servia." |
| `im_saude_fio_developer_ai_3` · linha 211 | Dizer que funcionar melhor devia contar mais | Resposta: developer_ai "Eu também achava. Só que, se ninguém entende pra que serve, ninguém nem chega a ver que funciona." |
| `im_saude_fio_developer_coding_1` · linha 231 | Perguntar o que risoto tem a ver com código | Resposta: developer_coding "Tudo. Revisar código é igualzinho. Se alguém me manda duas mil linhas de uma vez, eu não reviso nada, eu passo o olho e aprovo." |
| `im_saude_fio_developer_coding_1` · linha 234 | Dizer que nunca teve paciência para cozinhar | Resposta: developer_coding "Então você vai sofrer com revisão. Brincadeira... Mais ou menos. Revisão também é de concha em concha." |
| `im_saude_fio_developer_coding_2` · linha 259 | Perguntar o que mudou depois disso | Resposta: developer_coding "Deploy agora é de manhã, com todo mundo acordado e um jeito de desfazer que já foi testado. Parece óbvio, né? Eu só achei óbvio depois." |
| `im_saude_fio_developer_coding_2` · linha 262 | Perguntar se ele ficou com medo de deploy | Resposta: developer_coding "Medo, não. Mas antes de subir qualquer coisa eu pergunto como é que volta." |
| `im_saude_fio_developer_coding_3` · linha 277 | Perguntar o que ele faz diferente hoje | Resposta: developer_coding "Hoje todo comentário meu leva o motivo junto: 'troca esse nome, porque ninguém vai saber que x é a idade do paciente'." |
| `im_saude_fio_developer_coding_3` · linha 280 | Dizer que essa conversa deve ter custado | Resposta: developer_coding "Custou, e ainda custa. Mas eu prefiro contar do que fazer de novo." |
| `im_saude_fio_developer_management_1` · linha 305 | Perguntar como ele decide hoje | Resposta: developer_management "Eu pergunto antes, e pra quem entende do assunto, mesmo que seja o mais quieto da sala. Depois eu decido, e a responsabilidade é minha." |
| `im_saude_fio_developer_management_1` · linha 308 | Perguntar se ainda se sente inseguro | Resposta: developer_management "Toda semana. A diferença é que hoje eu falo. Quando eu escondia, acabava decidindo mal." |
| `im_saude_fio_developer_management_2` · linha 324 | Perguntar se isso não deixa a equipe mais lenta | Resposta: developer_management "Parece, mas é assim que as coisas terminam. Quando eu deixava seis pra cada um, chegava sexta com trinta cartões em andamento e nenhum pronto." |
| `im_saude_fio_developer_management_2` · linha 327 | Perguntar o que acontece quando chega algo urgente | Resposta: developer_management "Alguém para um cartão e escreve por quê. Se a urgência entra e nada sai, o trabalho só acumula." |
| `im_saude_fio_developer_management_3` · linha 350 | Perguntar o que ele responde para a diretoria | Resposta: developer_management "Com número: o que já tá pronto, o que falta, quanto a equipe entrega por semana. Quando eles veem o número, a ansiedade diminui." |
| `im_saude_fio_developer_management_3` · linha 353 | Perguntar quem protege o próprio gerente | Resposta: developer_management "Boa pergunta. Eu corro no domingo, e tenho uma colega de outra empresa que escuta as minhas reclamações. Recomendo as duas coisas." |
| `im_saude_fio_developer_quality_1` · linha 371 | Perguntar por que ela trocou a sala de aula pelo software | Resposta: developer_quality "O sistema de notas da escola fechou a média errada da turma inteira, e fui eu que achei o erro. Gostei de achar!" |
| `im_saude_fio_developer_quality_1` · linha 374 | Perguntar se ela ainda pensa como professora | Resposta: developer_quality "O tempo todo. Se alguém me diz 'era óbvio', eu já penso: óbvio pra quem?" |
| `im_saude_fio_developer_quality_2` · linha 401 | Perguntar como ninguém percebeu por dois anos | Resposta: developer_quality "Porque ninguém testou uma data impossível. Todo mundo testou o que esperava que a pessoa digitasse." |
| `im_saude_fio_developer_quality_2` · linha 404 | Perguntar como ela achou o erro | Resposta: developer_quality "Lendo a regra da data. Ela dizia 'dia entre 1 e 31' e mais nada." |
| `im_saude_fio_developer_quality_3` · linha 423 | Perguntar o que ela faz nas reuniões do começo | Resposta: developer_quality "Eu repito a mesma pergunta: 'como é que a gente vai saber que isso tá certo?'. Se ninguém sabe responder, o requisito ainda não tá pronto." |
| `im_saude_fio_developer_quality_3` · linha 426 | Perguntar se a equipe estranhou no começo | Resposta: developer_quality "Estranhou, até o primeiro mês sem bug grave em produção. Depois disso começaram a me chamar!" |
| `im_saude_fio_developer_project_1` · linha 445 | Perguntar o que é o tridente | Resposta: developer_project "Quer dizer 'muitos'. Um paciente, muitos atendimentos." |
| `im_saude_fio_developer_project_1` · linha 448 | Perguntar por que só duas caixas | Resposta: developer_project "Porque essas duas vêm primeiro. O resto a gente pendura nelas." |
| `im_saude_fio_developer_project_2` · linha 465 | Responder que troca pelo valor novo | Resposta: developer_project "É o que quase todo sistema faz. E tá errado." |
| `im_saude_fio_developer_project_2` · linha 468 | Responder que guarda os dois | Resposta: developer_project "Isso. Guarda os dois, com a data e com quem mudou." |
| `im_saude_fio_developer_project_3` · linha 486 | Perguntar se ele joga muito | Resposta: developer_project "Já joguei mais, campeonato e tudo, na adolescência. Hoje é só uma partida por semana, por correspondência." |
| `im_saude_fio_developer_project_3` · linha 488 | Perguntar de quem é a vez | Resposta: developer_project "Minha. Faz três dias." |
| `im_saude_fio_developer_security_1` · linha 517 | Perguntar o que devia ter sido feito | Resposta: developer_security "Primeiro isolar e copiar tudo. Depois investigar, e só no fim limpar. Tem que ser nessa ordem." |
| `im_saude_fio_developer_security_1` · linha 520 | Perguntar se a invasão se repetiu | Resposta: developer_security "Se repetiu. Três semanas depois." |
| `im_saude_fio_developer_security_2` · linha 537 | Perguntar se dá para comparar com o trabalho dele | Resposta: developer_security "Dá, sim. Permissão de acesso cresce igualzinho. Alguém precisa entrar num sistema por uma semana, e depois ninguém lembra de tirar." |
| `im_saude_fio_developer_security_2` · linha 540 | Perguntar se ele não fica com pena de cortar | Resposta: developer_security "No começo eu ficava. Mas o galho que eu não corto tira força do resto. Com acesso esquecido acontece a mesma coisa." |
| `im_saude_fio_developer_security_3` · linha 560 | Perguntar o que ele aprendeu com as ligações | Resposta: developer_security "Uma senhora me perguntou se o patrão dela ia ver. E eu não sabia responder." |
| `im_saude_fio_developer_security_3` · linha 563 | Perguntar o que mudou na empresa depois | Resposta: developer_security "Nunca mais saiu planilha de paciente por e-mail. Devia ter sido sempre assim." |
| `im_saude_fio_developer_test_1` · linha 578 | Perguntar como se acha caso de teste correndo | Resposta: developer_test "Correndo, a cabeça fica solta. Aí eu imagino alguém usando o sistema e fazendo justo o que não devia." |
| `im_saude_fio_developer_test_1` · linha 581 | Perguntar se ele não prefere dormir mais | Resposta: developer_test "Prefiro! Só que a minha cabeça pensa melhor depois do quinto quilômetro. Antes disso é só sofrimento." |
| `im_saude_fio_developer_test_2` · linha 602 | Perguntar como eles recuperaram | Resposta: developer_test "Com o backup da noite anterior. A gente perdeu meio dia de cadastro, e eu liguei pra cada pessoa que tinha cadastrado alguma coisa." |
| `im_saude_fio_developer_test_2` · linha 605 | Perguntar se ele levou bronca | Resposta: developer_test "O chefe só perguntou: 'o que a gente muda pra isso não acontecer de novo?'. Foi pior que bronca." |
| `im_saude_fio_developer_test_3` · linha 625 | Perguntar se alguém de verdade faria isso | Resposta: developer_test "Faria, mas sem querer. A pessoa cola o que já tava copiado, o gato pisa no teclado..." |
| `im_saude_fio_developer_test_3` · linha 628 | Perguntar se ele não está procurando problema | Resposta: developer_test "Tô! É isso mesmo que eu faço. Melhor eu achar agora do que a médica achar com o paciente na frente dela." |
| `im_saude_fio_doutora_2_1` · linha 649 | Perguntar se ele chegou a saber que ela virou médica por isso | Resposta: doutora_2 "Soube! Ele foi na minha formatura, sem cigarro no bolso, e chorou mais do que eu." |
| `im_saude_fio_doutora_2_1` · linha 651 | Perguntar o que aquela enfermeira fazia de especial | Resposta: doutora_2 "Ela não esquecia dele, só isso. Parece pouco, mas pra quem tá tentando parar é quase tudo." |
| `im_saude_fio_doutora_2_2` · linha 671 | Perguntar como ela faz para não esquecer hoje | Resposta: doutora_2 "É post-it no monitor, lembrete no celular e sorte. Essa parte da sorte é que me preocupa." |
| `im_saude_fio_doutora_2_2` · linha 673 | Perguntar se foi por isso que ela pediu notificações | Resposta: doutora_2 "Foi. A [NOME_DOUTORA_1] acha que é pressa minha, mas é cansaço. Cansada eu não lembro de nada." |
| `im_saude_fio_doutora_2_3` · linha 690 | Perguntar como ele se virava | Resposta: doutora_2 "Ele pedia pra recepção ler a lista pra ele. Todo dia! E nunca reclamou, a gente é que demorou pra perceber." |
| `im_saude_fio_doutora_2_3` · linha 692 | Perguntar o que ela gostaria no lugar | Resposta: doutora_2 "Uma palavrinha do lado do nome: 'Atrasado', 'Exame pendente'. A cor pode até continuar, mas sozinha não serve." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 19 | `` | `for sem in store.im_feitas.get("saude", {}).values()` |
| 27 | `` | `if n <= 3 and renpy.has_label(fio)` |
| 30 | `` | `if renpy.has_label(papo)` |
| 344 | `im_saude_fio_developer_management_3` | `if im_semana_atual < 8` |
| 346 | `im_saude_fio_developer_management_3` | `else` |
| 708 | `im_saude_descansar_cafe` | `if im_semana_atual == 4` |
| 711 | `im_saude_descansar_cafe` | `if energia_cansaco()` |
| 717 | `im_saude_descansar_praca` | `if im_semana_atual == 4` |
| 720 | `im_saude_descansar_praca` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 80 | `show developer_requirements neutral at sa_lugar(center_zoom)` |
| 84 | `show developer_requirements thinking` |
| 89 | `show developer_requirements serious` |
| 92 | `show developer_requirements positive` |
| 94 | `show developer_requirements neutral` |
| 105 | `show developer_requirements campo_neutral at sa_lugar(center_zoom)` |
| 111 | `show developer_requirements campo_thinking` |
| 117 | `show developer_requirements campo_neutral` |
| 120 | `show developer_requirements campo_neutral` |
| 122 | `show developer_requirements campo_positive` |
| 129 | `show developer_requirements serious at sa_lugar(center_zoom)` |
| 134 | `show developer_requirements thinking` |
| 139 | `show developer_requirements neutral` |
| 142 | `show developer_requirements neutral` |
| 144 | `show developer_requirements positive` |
| 155 | `show developer_ai positive at sa_lugar(center_zoom)` |
| 163 | `show developer_ai thinking` |
| 166 | `show developer_ai thinking` |
| 168 | `show developer_ai concentrated` |
| 171 | `show developer_ai positive` |
| 178 | `show developer_ai retorno at sa_lugar(center_zoom)` |
| 182 | `show developer_ai retorno_thinking` |
| 186 | `show developer_ai retorno_thinking` |
| 189 | `show developer_ai retorno_positive` |
| 191 | `show developer_ai retorno_positive` |
| 201 | `show developer_ai thinking at sa_lugar(center_zoom)` |
| 209 | `show developer_ai concentrated` |
| 212 | `show developer_ai concentrated` |
| 214 | `show developer_ai positive` |
| 227 | `show developer_coding neutral at sa_lugar(center_zoom)` |
| 232 | `show developer_coding thinking` |
| 235 | `show developer_coding thinking` |
| 237 | `show developer_coding serious` |
| 241 | `show developer_coding neutral` |
| 249 | `show developer_coding retorno at sa_lugar(center_zoom)` |
| 255 | `show developer_coding retorno_thinking` |
| 260 | `show developer_coding retorno_positive` |
| 263 | `show developer_coding retorno_thinking` |
| 265 | `show developer_coding retorno_positive` |
| 272 | `show developer_coding thinking at sa_lugar(center_zoom)` |
| 278 | `show developer_coding serious` |
| 281 | `show developer_coding serious` |
| 285 | `show developer_coding neutral` |
| 297 | `show developer_management thinking at sa_lugar(center_zoom)` |
| 306 | `show developer_management serious` |
| 309 | `show developer_management serious` |
| 312 | `show developer_management thinking` |
| 319 | `show developer_management retorno at sa_lugar(center_zoom)` |
| 325 | `show developer_management retorno_thinking` |
| 328 | `show developer_management retorno_thinking` |
| 332 | `show developer_management retorno_positive` |
| 340 | `show developer_management thinking at sa_lugar(center_zoom)` |
| 351 | `show developer_management serious` |
| 354 | `show developer_management serious` |
| 367 | `show developer_quality positive at sa_lugar(center_zoom)` |
| 372 | `show developer_quality thinking` |
| 375 | `show developer_quality thinking` |
| 377 | `show developer_quality serious` |
| 380 | `show developer_quality positive` |
| 389 | `show developer_quality retorno at sa_lugar(center_zoom)` |
| 397 | `show developer_quality retorno_thinking` |
| 402 | `show developer_quality retorno_thinking` |
| 405 | `show developer_quality retorno_thinking` |
| 408 | `show developer_quality retorno_positive` |
| 415 | `show developer_quality serious at sa_lugar(center_zoom)` |
| 419 | `show developer_quality thinking` |
| 424 | `show developer_quality serious` |
| 427 | `show developer_quality positive` |
| 439 | `show developer_project thinking at sa_lugar(center_zoom)` |
| 446 | `show developer_project confident` |
| 449 | `show developer_project confident` |
| 461 | `show developer_project retorno at sa_lugar(center_zoom)` |
| 466 | `show developer_project retorno_thinking` |
| 469 | `show developer_project retorno_positive` |
| 471 | `show developer_project retorno_positive` |
| 483 | `show developer_project thinking at sa_lugar(center_zoom)` |
| 489 | `show developer_project confident` |
| 493 | `show developer_project serious` |
| 507 | `show developer_security serious at sa_lugar(center_zoom)` |
| 511 | `show developer_security thinking` |
| 518 | `show developer_security serious` |
| 521 | `show developer_security serious` |
| 529 | `show developer_security retorno at sa_lugar(center_zoom)` |
| 538 | `show developer_security retorno_thinking` |
| 541 | `show developer_security retorno_thinking` |
| 544 | `show developer_security retorno_positive` |
| 551 | `show developer_security serious at sa_lugar(center_zoom)` |
| 555 | `show developer_security thinking` |
| 561 | `show developer_security serious` |
| 564 | `show developer_security serious` |
| 575 | `show developer_test enthusiastic at sa_lugar(center_zoom)` |
| 579 | `show developer_test confident` |
| 582 | `show developer_test confident` |
| 584 | `show developer_test thinking` |
| 588 | `show developer_test enthusiastic` |
| 596 | `show developer_test serious at sa_lugar(center_zoom)` |
| 599 | `show developer_test thinking` |
| 603 | `show developer_test serious` |
| 606 | `show developer_test serious` |
| 610 | `show developer_test confident` |
| 618 | `show developer_test retorno at sa_lugar(center_zoom)` |
| 626 | `show developer_test retorno_thinking` |
| 629 | `show developer_test retorno_positive` |
| 631 | `show developer_test retorno_positive` |
| 643 | `show doutora_2 neutral at sa_lugar(center_zoom)` |
| 646 | `show doutora_2 positive at sa_lugar(center_zoom)` |
| 653 | `show doutora_2 serious at sa_lugar(center_zoom)` |
| 663 | `show doutora_2 neutral at sa_lugar(center_zoom)` |
| 675 | `show doutora_2 serious at sa_lugar(center_zoom)` |
| 683 | `show doutora_2 retorno at sa_lugar(center_zoom)` |
| 686 | `show doutora_2 retorno_thinking` |
| 696 | `show doutora_2 retorno_positive` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 39 | `im_saude_conversar_developer_requirements` | `call expression saude_fio("developer_requirements") from _im_saude_fio_req` |
| 43 | `im_saude_conversar_developer_ai` | `call expression saude_fio("developer_ai") from _im_saude_fio_ai` |
| 47 | `im_saude_conversar_developer_coding` | `call expression saude_fio("developer_coding") from _im_saude_fio_coding` |
| 51 | `im_saude_conversar_developer_management` | `call expression saude_fio("developer_management") from _im_saude_fio_management` |
| 55 | `im_saude_conversar_developer_quality` | `call expression saude_fio("developer_quality") from _im_saude_fio_quality` |
| 59 | `im_saude_conversar_developer_project` | `call expression saude_fio("developer_project") from _im_saude_fio_project` |
| 63 | `im_saude_conversar_developer_security` | `call expression saude_fio("developer_security") from _im_saude_fio_security` |
| 67 | `im_saude_conversar_developer_test` | `call expression saude_fio("developer_test") from _im_saude_fio_test` |
| 71 | `im_saude_conversar_doutora_2` | `call expression saude_fio("doutora_2") from _im_saude_fio_doutora_2` |
| 82 | `im_saude_fio_developer_requirements_1` | `call objeto_emprestimo_caneta("developer_requirements") from _objeto_caneta_saude` |
| 99 | `im_saude_fio_developer_requirements_1` | `call objeto_devolver_caneta("developer_requirements") from _objeto_caneta_saude_volta` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · mentoria_encontros

Fonte: [game/story/intermissoes/saude/mentoria_encontros.rpy](../../game/story/intermissoes/saude/mentoria_encontros.rpy).

<!-- story-docs:begin game/story/intermissoes/saude/mentoria_encontros.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 154 | `im_saude_mentoria_4` | `if energia_cansaco()` |
| 191 | `im_saude_mentoria_5` | `if im_semana_atual >= 8` |
| 194 | `im_saude_mentoria_5` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 15 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 31 | `show doutora_2 serious at clinica_enquadramento(right_zoom)` |
| 47 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 52 | `show expression npc_sprite("saude_npc_ivo", "positive") as saude_npc_ivo at sa_lugar(left_zoom)` |
| 57 | `show expression npc_sprite("saude_npc_ivo", "thinking") as saude_npc_ivo` |
| 63 | `show expression npc_sprite("saude_npc_ivo", "neutral") as saude_npc_ivo` |
| 77 | `show doutora_2 serious at clinica_enquadramento(right_zoom)` |
| 91 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 102 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 115 | `show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at clinica_recepcionista()` |
| 117 | `show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao` |
| 119 | `show doutora_2 serious at clinica_enquadramento(right_zoom)` |
| 124 | `show doutora_2 serious at sa_lugar(right_zoom)` |
| 141 | `show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at sa_lugar(left_zoom)` |
| 152 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 167 | `show doutora_2 thinking at clinica_enquadramento(right_zoom)` |
| 179 | `show doutora_2 positive at clinica_enquadramento(right_zoom)` |
| 189 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 206 | `show expression npc_sprite("saude_npc_celia", "thinking") as saude_npc_celia at sa_lugar(left_zoom)` |
| 209 | `show expression npc_sprite("saude_npc_celia", "thinking") as saude_npc_celia` |
| 213 | `show expression npc_sprite("saude_npc_celia", "thinking") as saude_npc_celia` |
| 216 | `show expression npc_sprite("saude_npc_celia", "neutral") as saude_npc_celia` |
| 219 | `show expression npc_sprite("saude_npc_celia", "positive") as saude_npc_celia` |
| 222 | `show expression npc_sprite("saude_npc_celia", "positive") as saude_npc_celia` |
| 227 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 232 | `show doutora_2 positive at clinica_enquadramento(right_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 66 | `im_saude_mentoria_2` | `call convivencia_trocar_contato("saude_npc_ivo")` |
| 143 | `im_saude_mentoria_3` | `call convivencia_trocar_contato("saude_npc_recepcao")` |
| 224 | `im_saude_mentoria_5` | `call convivencia_trocar_contato("saude_npc_celia")` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · retornos_pessoas

Fonte: [game/story/intermissoes/saude/retornos_pessoas.rpy](../../game/story/intermissoes/saude/retornos_pessoas.rpy).

<!-- story-docs:begin game/story/intermissoes/saude/retornos_pessoas.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_saude_retorno_ivo` · linha 13 | Dizer que uma consulta não substitui as anteriores | Resposta: saude_npc_ivo "Isso. O que eu contei naquele dia continua valendo. E como eu tô hoje, ninguém adivinha olhando um número antigo." |
| `im_saude_retorno_ivo` · linha 16 | Perguntar o que ele gostaria de não ter que repetir | Resposta: saude_npc_ivo "O que eu já contei e ficou na outra folha. Agora, o que mudou, isso eu quero contar." |
| `im_saude_retorno_celia` · linha 53 | Perguntar o que alguém usando pela primeira vez precisaria ver | Resposta: saude_npc_celia "Um botão que apareça, ué! Do jeito que tá, só acha quem já sabe o segredo." |
| `im_saude_retorno_celia` · linha 56 | Perguntar se conhecer o caminho resolveu a letra pequena | Resposta: saude_npc_celia "Resolveu nada! A letra continua pequena, e eu continuo afastando e trazendo pra perto." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 3 | `im_saude_retorno_ivo` | `if not npc_retorno_disponivel("saude_npc_ivo")` |
| 23 | `im_saude_retorno_ivo` | `if energia_cansaco()` |
| 38 | `im_saude_retorno_celia` | `if not npc_retorno_disponivel("saude_npc_celia")` |
| 62 | `im_saude_retorno_celia` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 5 | `show saude_npc_ivo retorno_neutral at sa_lugar(left_zoom)` |
| 9 | `show saude_npc_ivo retorno_positive` |
| 14 | `show saude_npc_ivo retorno_neutral` |
| 17 | `show saude_npc_ivo retorno_thinking` |
| 19 | `show saude_npc_ivo retorno_thinking` |
| 25 | `show saude_npc_ivo retorno_positive` |
| 40 | `show saude_npc_celia retorno_neutral at sa_lugar(left_zoom)` |
| 47 | `show saude_npc_celia retorno_thinking` |
| 54 | `show saude_npc_celia retorno_thinking` |
| 57 | `show saude_npc_celia retorno_thinking` |
| 59 | `show saude_npc_celia retorno_neutral` |
| 64 | `show saude_npc_celia retorno_positive` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 33 | `im_saude_retorno_ivo` | `call convivencia_trocar_contato("saude_npc_ivo")` |
| 70 | `im_saude_retorno_celia` | `call convivencia_trocar_contato("saude_npc_celia")` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s01

Fonte: [game/story/intermissoes/saude/s01.rpy](../../game/story/intermissoes/saude/s01.rpy).

<!-- story-docs:begin game/story/intermissoes/saude/s01.rpy -->

<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `show developer_requirements positive at sa_lugar(center_zoom)` |
| 13 | `show developer_requirements thinking` |
| 16 | `show developer_requirements neutral` |
| 19 | `show developer_requirements positive` |
| 28 | `show developer_management thinking at sa_lugar(center_zoom)` |
| 34 | `show developer_management serious` |
| 40 | `show developer_management thinking` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s02

Fonte: [game/story/intermissoes/saude/s02.rpy](../../game/story/intermissoes/saude/s02.rpy).

<!-- story-docs:begin game/story/intermissoes/saude/s02.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_saude_s2_ajudar_developer_coding` · linha 33 | Tentar rodar o projeto do zero, seguindo só o que escreveu | Resposta: "{i}Você abre uma pasta vazia e já trava no primeiro passo: que dependências? Instaladas onde?{/i}" |
| `im_saude_s2_ajudar_developer_coding` · linha 36 | Pedir para [NOME_DEVELOPER_CODING] rodar do zero enquanto você anota cada passo | Resposta: "{i}Ele apaga a pasta, clona tudo de novo e vai devagar. Você anota cada passo, até o que parece bobo.{/i}" |
| `im_saude_s2_observar_ambulatorio` · linha 96 | Perguntar à Sônia o que acontece com esses papéis | Resposta: saude_npc_recepcao "Quando dá, eu cadastro no fim do dia. Quando não dá, eles ficam aí... Uns caem atrás da mesa." |
| `im_saude_s2_observar_ambulatorio` · linha 99 | Só observar e anotar | Resposta: "{i}Você anota sem interromper. Sônia tira o papel mais antigo, olha, suspira e prende de novo no mesmo lugar.{/i}" |
| `im_saude_s2_conversar_doutora_1` · linha 131 | Perguntar se ela descobriu quem mudou o dado | Resposta: doutora_1 "Nunca descobri. E, sinceramente, isso é o que menos me importa." |
| `im_saude_s2_conversar_doutora_1` · linha 133 | Perguntar o que teria ajudado naquele dia | Resposta: doutora_1 "Uma linha. Uma só: 'Este campo mudou de 12 para 21, em tal dia, a partir de tal tela.' Eu teria resolvido em dez minutos." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 13 | `im_saude_abertura_2` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 20 | `show developer_coding neutral at sa_lugar(center_zoom)` |
| 24 | `show developer_coding thinking` |
| 28 | `show developer_coding serious` |
| 42 | `show developer_coding thinking` |
| 45 | `show developer_coding neutral` |
| 50 | `show developer_coding thinking` |
| 60 | `show developer_project thinking at sa_lugar(center_zoom)` |
| 66 | `show developer_project serious` |
| 82 | `show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao at clinica_recepcionista()` |
| 87 | `show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao` |
| 91 | `show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao` |
| 97 | `show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao` |
| 101 | `show doutora_2 neutral at clinica_enquadramento(center_zoom)` |
| 104 | `show doutora_2 serious at clinica_enquadramento(center_zoom)` |
| 113 | `show expression npc_sprite("saude_npc_recepcao", "positive") as saude_npc_recepcao` |
| 122 | `show doutora_1 neutral at clinica_enquadramento(center_zoom)` |
| 127 | `show doutora_1 serious at clinica_enquadramento(center_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 116 | `im_saude_s2_observar_ambulatorio` | `call convivencia_trocar_contato("saude_npc_recepcao")` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s03

Fonte: [game/story/intermissoes/saude/s03.rpy](../../game/story/intermissoes/saude/s03.rpy).

<!-- story-docs:begin game/story/intermissoes/saude/s03.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_saude_s3_ajudar_developer_management` · linha 26 | Arriscar: uma semana | Resposta: developer_management "Pode ser. Ou três. Ninguém sabe, porque ninguém sabe o que tem dentro dele." |
| `im_saude_s3_ajudar_developer_management` · linha 28 | Dizer que não dá para saber do jeito que está | Resposta: developer_management "Exato. Quando ninguém consegue estimar, é porque o cartão tá grande demais." |
| `im_saude_s3_observar_ambulatorio` · linha 95 | Anotar as respostas que mudaram | Resposta: "{i}Você anota: na segunda vez, os cigarros por dia caíram de vinte para quinze. Pressa? Vergonha? O dado que fica no sistema é o da segunda vez.{/i}" |
| `im_saude_s3_observar_ambulatorio` · linha 97 | Anotar quanto tempo levou para refazer | Resposta: "{i}Você cronometra: onze minutos para refazer o que tinha levado quinze. Com a sala de espera cheia.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 12 | `im_saude_abertura_3` | `if energia_cansaco()` |
| 32 | `im_saude_s3_ajudar_developer_management` | `if "saude_p_cpf" in pistas_usadas` |
| 34 | `im_saude_s3_ajudar_developer_management` | `else` |
| 38 | `im_saude_s3_ajudar_developer_management` | `if "saude_p_cpf" in pistas_usadas` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 19 | `show developer_management serious at sa_lugar(center_zoom)` |
| 23 | `show developer_management thinking` |
| 36 | `show developer_management serious` |
| 45 | `show developer_management thinking` |
| 56 | `show developer_requirements thinking at sa_lugar(center_zoom)` |
| 66 | `show developer_requirements neutral at sa_lugar(center_zoom)` |
| 69 | `show developer_requirements enthusiastic` |
| 79 | `show doutora_2 neutral at clinica_enquadramento(center_zoom)` |
| 88 | `show doutora_2 serious at clinica_enquadramento(center_zoom)` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s04

Fonte: [game/story/intermissoes/saude/s04.rpy](../../game/story/intermissoes/saude/s04.rpy).

<!-- story-docs:begin game/story/intermissoes/saude/s04.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_saude_s4_conversar_doutora_1` · linha 71 | Perguntar para que servem os números da pilha | Resposta: doutora_1 "São da pesquisa do Instituto: recaídas por mês, por faixa de idade e por estágio de motivação." |
| `im_saude_s4_conversar_doutora_1` · linha 74 | Comentar que copiar tudo à mão deve tomar muito tempo | Resposta: doutora_1 "São duas horas toda sexta. No mês, dá oito horas em que eu não atendo ninguém." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 17 | `im_saude_abertura_4` | `if energia_cansaco()` |
| 59 | `im_saude_s4_conversar_doutora_1` | `if s14_acordo_escopo == "base_primeiro"` |
| 61 | `im_saude_s4_conversar_doutora_1` | `elif s14_acordo_escopo == "investigar_agora"` |
| 63 | `im_saude_s4_conversar_doutora_1` | `else` |
| 169 | `im_saude_s4_observar_ambulatorio` | `if pista_tem("saude_p_autosave")` |
| 171 | `im_saude_s4_observar_ambulatorio` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 14 | `scene bg escritorio_interior_tarde_ocupado` |
| 25 | `show developer_security serious at sa_lugar(right_zoom)` |
| 30 | `show developer_security thinking` |
| 36 | `show developer_security serious` |
| 54 | `show doutora_1 retorno at clinica_enquadramento(right_zoom)` |
| 65 | `show doutora_1 retorno_thinking at clinica_enquadramento(right_zoom)` |
| 77 | `show doutora_1 retorno_positive` |
| 86 | `show developer_management thinking at sa_lugar(left_zoom)` |
| 87 | `show developer_project serious at sa_lugar(right_zoom)` |
| 97 | `show developer_management serious` |
| 113 | `show developer_test enthusiastic at sa_lugar(right_zoom)` |
| 119 | `show developer_test thinking` |
| 123 | `show developer_test confident` |
| 129 | `show developer_test serious` |
| 132 | `show developer_test enthusiastic` |
| 148 | `show doutora_1 neutral at clinica_enquadramento(right_zoom)` |
| 162 | `show doutora_1 serious at clinica_enquadramento(right_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 175 | `im_saude_s4_observar_ambulatorio` | `call interior_examinar("saude_ficha") from _interior_saude_ficha` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s05

Fonte: [game/story/intermissoes/saude/s05.rpy](../../game/story/intermissoes/saude/s05.rpy).

<!-- story-docs:begin game/story/intermissoes/saude/s05.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_saude_ajudar_developer_coding` · linha 46 | Perguntar se não é melhor desligar a rotina agora | Resposta: developer_coding "Com a entrega chegando, e sem saber o que essa rotina segura em pé? Não vou mexer no escuro." |
| `im_saude_ajudar_developer_coding` · linha 49 | Perguntar o que ele vai fazer com isso | Resposta: developer_coding "Anotar, com o gráfico, a rotina e o horário. Do jeito que a gente achou, porque daqui a um mês eu já vou lembrar errado." |
| `im_saude_s5_ajudar_developer_security` · linha 124 | Perguntar se isso não é caso de advertência | Resposta: developer_security "Se eu brigo com a recepção, amanhã ela arruma outra senha. Se eu conserto o perfil, ela usa a dela." |
| `im_saude_s5_ajudar_developer_security` · linha 126 | Perguntar o que ele vai fazer agora | Resposta: developer_security "Nada com pressa. Log a gente lê duas vezes antes de apontar pra alguém." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 13 | `im_saude_abertura_5` | `if energia_cansaco()` |
| 25 | `im_saude_ajudar_developer_coding` | `if im_semana_atual >= 6 and pista_tem("saude_p_memoria")` |
| 28 | `im_saude_ajudar_developer_coding` | `if im_semana_atual >= 6` |
| 30 | `im_saude_ajudar_developer_coding` | `else` |
| 129 | `im_saude_s5_ajudar_developer_security` | `if pista_tem("saude_p_papeis")` |
| 133 | `im_saude_s5_ajudar_developer_security` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 23 | `show developer_coding serious at sa_lugar(right_zoom)` |
| 35 | `show developer_coding thinking` |
| 42 | `show developer_coding serious` |
| 54 | `show developer_coding neutral` |
| 66 | `show developer_coding thinking` |
| 72 | `show developer_coding neutral` |
| 82 | `show developer_requirements enthusiastic at sa_lugar(left_zoom)` |
| 89 | `show developer_requirements thinking` |
| 94 | `show developer_requirements enthusiastic` |
| 107 | `show developer_security thinking at sa_lugar(right_zoom)` |
| 119 | `show developer_security serious` |
| 152 | `show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at clinica_recepcionista()` |
| 155 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 160 | `show doutora_2 serious at clinica_enquadramento(right_zoom)` |
| 164 | `show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao` |
| 175 | `show expression npc_sprite("saude_npc_recepcao", "positive") as saude_npc_recepcao at clinica_recepcionista()` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s06

Fonte: [game/story/intermissoes/saude/s06.rpy](../../game/story/intermissoes/saude/s06.rpy).

<!-- story-docs:begin game/story/intermissoes/saude/s06.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_saude_s6_observar_ambulatorio` · linha 65 | Perguntar se esse erro aparece sempre | Resposta: doutora_2 "Esse número eu já sei de cor. Aparece pra tudo: rede, senha, impressora." |
| `im_saude_s6_observar_ambulatorio` · linha 68 | Perguntar o que ela fazia nas outras vezes | Resposta: doutora_2 "Na dúvida, eu anoto no papel e digito de novo à noite. O papel é o meu botão de desfazer." |
| `im_saude_ajudar_developer_security` · linha 98 | Sugerir testar uma restauração agora | Resposta: developer_security "Restaurar o banco inteiro leva horas, e a homologação tá ocupada com os testes de hoje." |
| `im_saude_ajudar_developer_security` · linha 101 | Perguntar o que poderia faltar numa cópia | Resposta: developer_security "Tudo que ninguém lembrou de incluir. O backup copia o que mandaram copiar, e pode não ser o que a gente precisa." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 14 | `im_saude_abertura_6` | `if getattr(store, "finalizou_no_escritorio", False)` |
| 16 | `im_saude_abertura_6` | `else` |
| 18 | `im_saude_abertura_6` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 26 | `show developer_project thinking at sa_lugar(right_zoom)` |
| 35 | `show developer_project serious` |
| 50 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 59 | `show doutora_2 serious at clinica_enquadramento(right_zoom)` |
| 84 | `show developer_security serious at sa_lugar(right_zoom)` |
| 91 | `show developer_security thinking` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s07

Fonte: [game/story/intermissoes/saude/s07.rpy](../../game/story/intermissoes/saude/s07.rpy).

<!-- story-docs:begin game/story/intermissoes/saude/s07.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_saude_s7_conversar_doutora_1` · linha 157 | O formulário se salva sozinho. Ninguém mais perde uma consulta pela metade. | Resposta: doutora_1 "Essa a [NOME_DOUTORA_2] vai contar com lágrimas nos olhos! Aqui todo mundo já perdeu um formulário." |
| `im_saude_s7_conversar_doutora_1` · linha 159 | Cada mudança num dado fica registrada: quem mudou, quando e o que era antes. | Resposta: doutora_1 "Essa é a minha! Foram dois dias conferindo ficha de papel por causa de um número. Nunca mais." |
| `im_saude_s7_conversar_doutora_1` · linha 161 | O sistema foi feito ouvindo vocês, então ele segue a rotina do ambulatório. | Resposta: doutora_1 "Bonito. Mas 'ouvimos vocês' não convence médica nenhuma. O que convence é economizar tempo." |
| `im_saude_s7_ensaio` · linha 187 | Ir com ele até a recepção | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `im_saude_s7_ensaio` · linha 189 | Deixar para outro dia | `return` |
| `im_saude_s7_ensaio` · linha 216 | Quem atendeu digita, e outra pessoa confere | Resposta: developer_security "Combinado, agora tá escrito." |
| `im_saude_s7_ensaio` · linha 218 | Quem voltar primeiro | Resposta: developer_security "Pode ser. Mas outra pessoa confere, senão eu não durmo." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 13 | `im_saude_abertura_7` | `if any(d[0] == "hora extra" for d in im_registro_semana()["descontos"])` |
| 15 | `im_saude_abertura_7` | `if energia_cansaco()` |
| 43 | `im_saude_s7_ajudar_developer_test` | `if pista_tem("saude_p_memoria")` |
| 46 | `im_saude_s7_ajudar_developer_test` | `else` |
| 61 | `im_saude_s7_ajudar_developer_security` | `if pista_tem("saude_p_backup")` |
| 66 | `im_saude_s7_ajudar_developer_security` | `else` |
| 77 | `im_saude_s7_ajudar_developer_security` | `if pista_tem("saude_p_backup")` |
| 79 | `im_saude_s7_ajudar_developer_security` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 22 | `show developer_test thinking at sa_lugar(right_zoom)` |
| 31 | `show developer_test serious` |
| 38 | `show developer_test thinking` |
| 47 | `show developer_test confident` |
| 59 | `show developer_security serious at sa_lugar(right_zoom)` |
| 71 | `show developer_security thinking` |
| 81 | `show developer_security serious` |
| 95 | `show developer_management thinking at sa_lugar(left_zoom)` |
| 96 | `show developer_project serious at sa_lugar(right_zoom)` |
| 119 | `show doutora_1 neutral at sa_lugar(right_zoom)` |
| 132 | `show doutora_1 serious at sa_lugar(right_zoom)` |
| 137 | `show doutora_1 positive at sa_lugar(right_zoom)` |
| 149 | `show doutora_1 neutral at sa_lugar(right_zoom)` |
| 154 | `show doutora_1 thinking at sa_lugar(right_zoom)` |
| 182 | `show developer_security serious at sa_lugar(center_zoom)` |
| 199 | `show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at clinica_recepcionista()` |
| 200 | `show developer_security serious at clinica_enquadramento(right_zoom)` |
| 205 | `show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao` |
| 212 | `show developer_security thinking at clinica_enquadramento(right_zoom)` |
| 220 | `show expression npc_sprite("saude_npc_recepcao", "positive") as saude_npc_recepcao` |
| 222 | `show developer_security serious at clinica_enquadramento(right_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 175 | `im_saude_s7_conversar_developer_security` | `call im_saude_conversar_developer_security from _im_saude_s7_fio_security` |
| 176 | `im_saude_s7_conversar_developer_security` | `call im_saude_s7_ensaio from _im_saude_s7_ensaio` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s08

Fonte: [game/story/intermissoes/saude/s08.rpy](../../game/story/intermissoes/saude/s08.rpy).

<!-- story-docs:begin game/story/intermissoes/saude/s08.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_saude_s8_conversar_developer_requirements` · linha 29 | Ouvir casos reais. Quase tudo de importante veio de alguém contando o que aconteceu. | Resposta: developer_requirements "Lembra da entrevista com as doutoras? O roteiro tinha um monte de perguntas, e o que salvou a gente foi uma história de plantão." |
| `im_saude_s8_conversar_developer_requirements` · linha 33 | Escrever o que dá para conferir. 'Rápido' e 'prático' não dizem nada até virarem número. | Resposta: developer_requirements "Essa me deixa orgulhosa! No começo, 'o cadastro deve ser prático' ia direto pro documento." |
| `im_saude_s8_conversar_developer_requirements` · linha 37 | Pedir ajuda antes de travar. Quase sempre alguém do time já tinha passado por aquilo. | Resposta: developer_requirements "E quando alguém do time travou, você tava por perto. Isso também conta." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 12 | `im_saude_abertura_8` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `show developer_management serious at sa_lugar(left_zoom)` |
| 20 | `show developer_requirements neutral at sa_lugar(left_zoom)` |
| 30 | `show developer_requirements enthusiastic` |
| 34 | `show developer_requirements positive` |
| 38 | `show developer_requirements positive` |
| 41 | `show developer_requirements neutral` |
| 47 | `show developer_requirements enthusiastic` |
| 57 | `show doutora_2 positive at clinica_enquadramento(right_zoom)` |

</details>

<!-- story-docs:end -->
### Semana 6 · Conferência do cadastro

Na cópia do cadastro, o jogador prevê o que vai acontecer ao tentar salvar uma ficha sem nome. A devolutiva depende da ordem das operações que ele deixou na bancada.

Fonte: [game/story/act5_implementacao/evolucao_saude.rpy](../../game/story/act5_implementacao/evolucao_saude.rpy).

<!-- story-docs:begin game/story/act5_implementacao/evolucao_saude.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `sa_evo_comparar_fichas` · linha 14 | Só as duas fichas de antes: a recusa não deixa nada. | `_sa_previsao = "intacto"` |
| `sa_evo_comparar_fichas` · linha 16 | As duas de antes mais a ficha em branco, porque ela chegou a ser gravada. | `_sa_previsao = "gravada"` |
| `sa_evo_comparar_fichas` · linha 18 | Depende só do aviso que aparecer na tela. | `_sa_previsao = "mensagem"` |
| `sa_evo_comparar_fichas` · `if not _sa_cmp["intacto"]` · linha 52 | Voltar à bancada e trocar a ordem. | `sa_cadastro_aberta = True`; `call screen sa_oficina_cadastro_tela(em_cena=True)`; `call sa_cadastro_ajuda`; `_sa_cmp = sa_evo_reconferir()` |
| `sa_evo_comparar_fichas` · `if not _sa_cmp["intacto"]` · linha 67 | Deixar anotado como pendência. | Resposta: developer_test "Anotado. Na demonstração, isso aparece como coisa que ainda falta corrigir." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 5 | `sa_evo_comparar_fichas` | `if sa_evo_comparacao` |
| 29 | `sa_evo_comparar_fichas` | `if renpy.is_skipping()` |
| 31 | `sa_evo_comparar_fichas` | `else` |
| 38 | `sa_evo_comparar_fichas` | `if _sa_previsao == "mensagem"` |
| 40 | `sa_evo_comparar_fichas` | `elif sa_evo_comparacao["acertou"] and _sa_cmp["intacto"]` |
| 42 | `sa_evo_comparar_fichas` | `elif sa_evo_comparacao["acertou"]` |
| 44 | `sa_evo_comparar_fichas` | `elif _sa_cmp["intacto"]` |
| 46 | `sa_evo_comparar_fichas` | `else` |
| 49 | `sa_evo_comparar_fichas` | `if not _sa_cmp["intacto"]` |
| 57 | `sa_evo_comparar_fichas` | `while _return == "resolver"` |
| 63 | `sa_evo_comparar_fichas` | `if _sa_cmp["intacto"]` |
| 65 | `sa_evo_comparar_fichas` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `show developer_test thinking at sa_lugar(right_zoom)` |
| 36 | `show developer_test confident at sa_lugar(right_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 34 | `sa_evo_comparar_fichas` | `call screen sa_evo_notebook(_sa_cmp, sa_evo_comparacao["previsao"])` |
| 55 | `sa_evo_comparar_fichas` | `call screen sa_oficina_cadastro_tela(em_cena=True)` |
| 58 | `sa_evo_comparar_fichas` | `call sa_cadastro_ajuda` |
| 60 | `sa_evo_comparar_fichas` | `call screen sa_oficina_cadastro_tela(em_cena=True)` |

</details>

<!-- story-docs:end -->

### Semanas 4 e 8 · Joseph, Renan e o risoto

Na semana 4, um defeito na biblioteca de Renan faz Joseph escolher como avisar sem repetir o "refazer" de antes. Na semana 8, ele cumpre a promessa do risoto.

Fonte: [game/story/act4_arquitetura/evolucao_joseph.rpy](../../game/story/act4_arquitetura/evolucao_joseph.rpy).

<!-- story-docs:begin game/story/act4_arquitetura/evolucao_joseph.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `evolucao_joseph_renan` · linha 28 | Com os passos, o que você esperava e o que apareceu | `joseph_relato = "passos"` |
| `evolucao_joseph_renan` · linha 32 | ‘A conversão de data está errada, favor corrigir’ | `joseph_relato = "curto"` |
| `evolucao_joseph_renan` · linha 37 | Já com a correção pronta, sem explicar o problema | `joseph_relato = "correcao"` |
| `evolucao_joseph_renan` · linha 50 | Sugerir que ele diga o que gostou na biblioteca | `joseph_recado = "gostou"` |
| `evolucao_joseph_renan` · linha 54 | Sugerir que ele assine só com o próprio nome | `joseph_recado = "nome"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 77 | `evolucao_joseph_risoto` | `if encontro_feito("saude")` |
| 86 | `evolucao_joseph_risoto` | `if joseph_relato` |
| 89 | `evolucao_joseph_risoto` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 12 | `scene bg escritorio_tarde_quadro` |
| 13 | `show developer_coding thinking at sa_lugar(center_zoom, 900, 0.80)` |
| 22 | `show developer_coding serious at sa_lugar(center_zoom, 900, 0.80)` |
| 30 | `show developer_coding neutral at sa_lugar(center_zoom, 900, 0.80)` |
| 52 | `show developer_coding thinking at sa_lugar(center_zoom, 900, 0.80)` |
| 56 | `show developer_coding thinking at sa_lugar(center_zoom, 900, 0.80)` |
| 58 | `show developer_coding serious at sa_lugar(center_zoom, 900, 0.80)` |
| 60 | `show developer_coding neutral at sa_lugar(center_zoom, 900, 0.80)` |
| 71 | `show developer_coding panela at sa_lugar(center_zoom)` |
| 75 | `show developer_coding retorno_positive at sa_lugar(center_zoom)` |
| 79 | `show joice portrait at retrato_remoto` |
| 84 | `show developer_coding retorno_thinking at sa_lugar(center_zoom)` |
| 91 | `show developer_coding retorno_positive at sa_lugar(center_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 78 | `evolucao_joseph_risoto` | `call mensagem_recebida_entrada("joice") from _s20_joice_risoto` |

</details>

<!-- story-docs:end -->

### Semana 6 · Catorze resumos

Segunda, 14h10: a Dra. Nathalia colou anotações de pacientes numa IA aberta. A equipe testa com uma ficha inventada, decide o que fazer hoje e escreve o requisito. Minijogo opcional: "Fita e fio".

Fonte: [game/story/act5_implementacao/scene_17b_resumos_ia.rpy](../../game/story/act5_implementacao/scene_17b_resumos_ia.rpy).

<!-- story-docs:begin game/story/act5_implementacao/scene_17b_resumos_ia.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_17b_resumos_ia` · linha 53 | Já. Só fui pensar nisso depois | Resposta: doutora_2 "(chamada) Então não fui só eu. Não conserta nada, mas é um alívio, viu?" |
| `scene_17b_resumos_ia` · linha 55 | Ainda não, mas podia ter sido eu | Resposta: doutora_2 "(chamada) Podia mesmo. Eram onze da noite, eu tava cansada, e a página tava ali, aberta." |
| `scene_17b_hoje` · linha 147 | Continuar usando, mas tirando o nome dos pacientes antes de colar. | `decisao("sa_ia_ok_hoje", False)`; `cam25_foco(0.66, 0.34, 1.14, t=1.8)`; `cam25_sai()` |
| `scene_17b_hoje` · linha 153 | Parar por enquanto, avisar a encarregada de dados e pedir um ambiente aprovado. | `sa_ia_ok_hoje = True`; `decisao("sa_ia_ok_hoje", True)` |
| `scene_17b_hoje` · linha 156 | Instalar um modelo aberto numa máquina do Instituto e trocar hoje mesmo. | `decisao("sa_ia_ok_hoje", False)`; `cam25_foco(0.38, 0.34, 1.14, t=1.8)`; `cam25_sai()` |
| `scene_17b_hoje` · `if not sa_ia_ok_hoje` · linha 169 | Parar, contar à encarregada de dados o que já foi enviado e pedir à direção um ambiente aprovado. | `sa_ia_ok_hoje = True` |
| `scene_17b_requisito` · linha 187 | Mostrar em cima do texto o aviso "gerado por IA, pode conter erros". | `decisao("sa_ia_ok_requisito", False)` |
| `scene_17b_requisito` · linha 190 | Exigir que 95% dos resumos estejam certos. | `decisao("sa_ia_ok_requisito", False)` |
| `scene_17b_requisito` · linha 194 | O resumo é rascunho. Ao lado de cada frase, mostrar o trecho de onde ela saiu ou avisar se faltar. Só entra no prontuário com a assinatura da médica. | `sa_ia_ok_requisito = True`; `decisao("sa_ia_ok_requisito", True)` |
| `scene_17b_requisito` · `if not sa_ia_ok_requisito` · linha 203 | Cada frase mostra de onde saiu. Se o trecho faltar, a tela avisa. E o resumo só entra no prontuário depois que a médica assinar. | `sa_ia_ok_requisito = True` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 65 | `scene_17b_resumos_ia` | `if _return == "equipe"` |
| 164 | `scene_17b_hoje` | `if not sa_ia_ok_hoje` |
| 198 | `scene_17b_requisito` | `if not sa_ia_ok_requisito` |
| 233 | `scene_17b_requisito` | `for titulo, resposta, cor in ((IA_SERVICOS, servico, "#1a403c"), (IA_ABERTOS, aberto, "#4a3a2c"))` |
| 250 | `scene_17b_requisito` | `if n` |
| 256 | `scene_17b_requisito` | `if n + 1 < len(IA_PERGUNTAS)` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 16 | `play music music_office_relaxed fadein 1.0` |
| 18 | `scene bg escritorio_interior_tarde_ocupado` |
| 22 | `scene bg escritorio_tarde_bancada` |
| 23 | `show developer_ai mesa positive at sa_lugar(left_zoom)` |
| 24 | `show developer_coding neutral at sa_lugar(right_zoom)` |
| 28 | `show doutora_2 portrait at retrato_remoto` |
| 31 | `$ rw_audio_direct("revelacao")` |
| 35 | `show developer_ai mesa serious at sa_lugar(left_zoom)` |
| 36 | `show developer_coding serious at sa_lugar(right_zoom)` |
| 63 | `$ rw_audio_direct("investigacao")` |
| 75 | `scene bg escritorio_interior_tarde_ocupado` |
| 76 | `show developer_ai positive at sa_lugar(left_zoom)` |
| 77 | `show developer_coding neutral at sa_lugar(right_zoom)` |
| 83 | `show developer_ai thinking at sa_lugar(left_zoom)` |
| 87 | `show doutora_2 portrait at retrato_remoto` |
| 96 | `scene black` |
| 104 | `scene bg escritorio_tarde_bancada` |
| 105 | `show developer_ai mesa concentrated at sa_lugar(left_zoom)` |
| 106 | `show developer_coding thinking at sa_lugar(right_zoom)` |
| 110 | `show developer_ai mesa serious at sa_lugar(left_zoom)` |
| 113 | `show developer_coding neutral at sa_lugar(right_zoom)` |
| 122 | `scene bg escritorio_tarde_bancada` |
| 123 | `show developer_ai mesa positive at sa_lugar(left_zoom)` |
| 124 | `show developer_coding neutral at sa_lugar(right_zoom)` |
| 139 | `show developer_ai mesa serious at sa_lugar(left_zoom)` |
| 140 | `show doutora_2 portrait at retrato_remoto` |
| 149 | `show developer_coding thinking at sa_lugar(right_zoom)` |
| 158 | `show developer_ai mesa concentrated at sa_lugar(left_zoom)` |
| 165 | `show developer_ai mesa serious at sa_lugar(left_zoom)` |
| 173 | `show developer_ai mesa positive at sa_lugar(left_zoom)` |
| 180 | `show developer_coding serious at sa_lugar(right_zoom)` |
| 192 | `show developer_coding thinking at sa_lugar(right_zoom)` |
| 199 | `show developer_ai mesa concentrated at sa_lugar(left_zoom)` |
| 206 | `show developer_coding neutral at sa_lugar(right_zoom)` |
| 210 | `show developer_ai mesa concentrated at sa_lugar(left_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 64 | `scene_17b_resumos_ia` | `call minijogo("fio") from _sa_17b_fio` |
| 66 | `scene_17b_resumos_ia` | `call scene_17b_teste_contado from _sa_17b_teste_contado` |
| 68 | `scene_17b_resumos_ia` | `call scene_17b_antes_de_escolher from _sa_17b_antes_de_escolher` |
| 69 | `scene_17b_resumos_ia` | `call scene_17b_hoje from _sa_17b_hoje` |
| 70 | `scene_17b_resumos_ia` | `call scene_17b_requisito from _sa_17b_requisito` |
| 86 | `scene_17b_resumos_ia` | `call mensagem_recebida_entrada("doutora_2") from _sa_17b_mensagem` |
| 130 | `scene_17b_antes_de_escolher` | `call screen ia_antes_de_escolher` |

</details>

<!-- story-docs:end -->

## Fontes complementares

- [game/data/routes.rpy](../../game/data/routes.rpy) · produto, equipe, registros e conquistas.
- [game/data/intermissoes_saude.rpy](../../game/data/intermissoes_saude.rpy) · ações semanais e agenda.
- [game/logic/entrega_projeto.rpy](../../game/logic/entrega_projeto.rpy) e [game/logic/avaliacao_projeto.rpy](../../game/logic/avaliacao_projeto.rpy) · publicação e resultado do projeto.
- [game/data/audio_local.json](../../game/data/audio_local.json) e [game/logic/audio_local.rpy](../../game/logic/audio_local.rpy) · direção sonora contextual.
- [game/data/figurinos_integracao.rpy](../../game/data/figurinos_integracao.rpy) e [game/data/figurinos_expressoes.rpy](../../game/data/figurinos_expressoes.rpy) · composição de personagens.
- [Arco comum de Joice](joice.md) · [Favores](favores/README.md) · [Abertura e epílogo](abertura-e-epilogo.md)
