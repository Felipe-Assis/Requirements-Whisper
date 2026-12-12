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
| 107 | `scene_2_escritorio` | `if cena_olhar_feito("saude_escritorio", "colar")` |
| 113 | `scene_2_escritorio` | `elif cena_olhar_visto("saude_escritorio", "postit")` |
| 123 | `scene_2_escritorio` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 5 | `call cenario_chegada("predio_projeto", forcar=True) from _cn_sa_chegada` |
| 6 | `play music music_office_motivated fadein 1.5` |
| 11 | `scene bg escritorio_interior_tarde` |
| 17 | `show developer_requirements enthusiastic at left_zoom` |
| 24 | `$ cg_mostrar("s1")` |
| 33 | `show developer_test enthusiastic at right_zoom` |
| 42 | `show developer_coding serious at center_zoom` |
| 51 | `show developer_management thinking at right_zoom2` |
| 61 | `show developer_project serious at left_zoom` |
| 68 | `show developer_requirements neutral at left_zoom` |
| 71 | `show developer_quality positive at right_zoom` |
| 80 | `show developer_ai positive at center_zoom` |
| 89 | `show developer_security serious at right_zoom` |
| 98 | `show developer_requirements neutral at left_zoom` |
| 108 | `show developer_management thinking at right_zoom` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 4 | `scene_2_escritorio` | `call im_viagem_inicial("predio_projeto", 13, 30) from _im_viagem_inicial_saude` |
| 5 | `scene_2_escritorio` | `call cenario_chegada("predio_projeto", forcar=True) from _cn_sa_chegada` |
| 106 | `scene_2_escritorio` | `call cena_olhar("saude_escritorio") from _cena_olhar_saude_escritorio` |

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
| `scene_3_reuniao_inicial` · linha 42 | Qual a importância de cada fase para o sucesso do projeto? | `add_friendship_point("developer_requirements", 1)` |
| `scene_3_reuniao_inicial` · linha 48 | E se uma etapa não for bem feita, o que pode acontecer? | `add_friendship_point("developer_quality", 1)` |
| `scene_3_reuniao_inicial` · linha 54 | Vocês usam métodos ágeis ou tradicionais? | `add_friendship_point("developer_management", 1)` |
| `scene_3_reuniao_inicial` · linha 101 | Prefiro aprender fazendo, mas gosto de pedir dicas. | `add_friendship_point("developer_coding", 1)` |
| `scene_3_reuniao_inicial` · linha 106 | Gosto de observar e anotar tudo antes de tentar. | `add_friendship_point("developer_requirements", 1)` |
| `scene_3_reuniao_inicial` · linha 109 | Posso ajudar no que for preciso! | `add_friendship_point("developer_test", 1)` |
| `scene_3_reuniao_inicial` · linha 128 | Para evitar vulnerabilidades desde o começo. | `add_friendship_point("developer_security", 1)` |
| `scene_3_reuniao_inicial` · linha 131 | Porque consertar bug de segurança no fim sai caro. | `add_friendship_point("developer_security", 1)` |
| `scene_3_reuniao_inicial` · linha 134 | Nunca pensei nisso, mas quero aprender. | Resposta: developer_security "Ótimo! Já começamos bem, então. Vamos falar bastante sobre segurança durante o projeto, inclusive revisando logs e acessos, como pede a LGPD." |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 4 | `scene bg sala_reunioes_tarde` |
| 5 | `show polo_pauta` |
| 8 | `play music music_office_concentrated_1 fadein 2.0` |
| 16 | `show developer_requirements enthusiastic at left_zoom` |
| 17 | `show developer_ai positive at right_zoom` |
| 24 | `show developer_quality positive at right_zoom` |
| 39 | `show developer_management thinking at right_zoom` |
| 45 | `show developer_quality positive at right_zoom2` |
| 50 | `show developer_quality serious at right_zoom2` |
| 62 | `show developer_project thinking at right_zoom` |
| 69 | `show developer_test enthusiastic at right_zoom` |
| 70 | `show developer_coding serious at center_zoom` |
| 78 | `show developer_quality thinking at right_zoom` |
| 79 | `show developer_security serious at right_zoom2` |
| 88 | `show developer_ai concentrated at left_zoom` |
| 89 | `show developer_coding thinking at center_zoom` |
| 97 | `show developer_requirements enthusiastic at left_zoom` |
| 103 | `show developer_coding serious at right_zoom` |
| 111 | `show developer_test confident at right_zoom` |
| 117 | `show developer_quality positive at right_zoom` |
| 124 | `show developer_security serious at right_zoom` |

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
| 14 | `scene_4_retorno_casa` | `if not im_retorno_apresentado(1)` |
| 21 | `scene_4_retorno_casa` | `if not im_retorno_apresentado(1)` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_streets_focused fadein 1.8` |
| 11 | `scene bg transito_noite` |
| 18 | `play sound "audio/effects/bus.ogg"` |
| 22 | `call cenario_chegada("republica", forcar=True) from _sa_s1_casa_legada` |
| 26 | `play music music_home_reflecting fadein 2.0` |
| 27 | `scene bg quarto_noite` |
| 31 | `show item notebook_aberto as notebook at notebook_na_mesa` |
| 52 | `show developer_requirements portrait at retrato_remoto` |
| 65 | `play music music_home_dreamy fadein 1.5` |
| 66 | `scene bg cozinha_noite` |
| 70 | `show npc_roommate neutral at right_zoom` |
| 76 | `scene bg quarto_noite` |
| 90 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 3 | `scene_4_retorno_casa` | `call im_intermissao(1) from _im_saude_s1` |
| 22 | `scene_4_retorno_casa` | `call cenario_chegada("republica", forcar=True) from _sa_s1_casa_legada` |
| 42 | `scene_4_retorno_casa` | `call screen av_documento_tela(anotacoes_documento("sa_doc_anotacoes_sem1"))` |
| 51 | `scene_4_retorno_casa` | `call mensagem_recebida_entrada("developer_requirements") from _feedback_scene_4_retorno_casa_52` |
| 61 | `scene_4_retorno_casa` | `call screen contacts_screen` |
| 72 | `scene_4_retorno_casa` | `call convivencia_trocar_contato("npc_roommate")` |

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
| `scene_5_preparacao_entrevista` · linha 43 | Desculpe o atraso, o ônibus demorou demais. | Resposta: developer_requirements "Sem problemas! Acontece com todo mundo. O importante é estar aqui agora." |
| `scene_5_preparacao_entrevista` · linha 45 | Fiquei revisando as perguntas no caminho para não fazer feio na entrevista! | `add_friendship_point("developer_requirements", 1)` |
| `scene_5_preparacao_entrevista` · linha 48 | Quase perdi a hora, mas prometo que foi só hoje! | Resposta: developer_requirements "Relaxa, não sou chefe para brigar por isso! Só não vai virar rotina, hein?" |
| `scene_5_preparacao_entrevista` · linha 55 | Sim, pego dois cafés e ofereço um para ela. | `add_friendship_point("developer_requirements", 1)` |
| `scene_5_preparacao_entrevista` · linha 59 | Só pego para mim, preciso acordar! | Resposta: "{i}Você pega seu café e sente o calor da xícara ajudar a despertar.{/i}" id scene_5_preparacao_entrevista_cdde4bbd |
| `scene_5_preparacao_entrevista` · linha 61 | Prefiro não tomar café agora. | Resposta: "{i}Você decide esperar mais um pouco antes de tomar café.{/i}" id scene_5_preparacao_entrevista_d796b2f2 |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `play music music_home_dreamy fadein 1.0` |
| 12 | `scene bg quarto_manha` |
| 19 | `play sound "audio/local/sfx/alarm_clock.ogg" volume .55` |
| 24 | `scene bg transito_manha` |
| 29 | `play sound "audio/effects/bus.ogg"` |
| 33 | `play music music_office_relaxed fadein 1.0` |
| 34 | `scene bg escritorio_interior_manha_ocupado` |
| 39 | `show developer_requirements thinking at left_zoom` |
| 68 | `show developer_requirements enthusiastic at left_zoom` |
| 79 | `play music music_office_concentrated_2 fadein 0.8` |
| 80 | `scene black` |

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
| `scene_6_entrevista_stakeholders` · linha 33 | Pergunto quais funções elas gostariam de ter no sistema novo. | `decisao("saude_d6_abertura", False)` |
| `scene_6_entrevista_stakeholders` · linha 37 | Peço que contem uma situação recente em que o sistema atual atrapalhou o atendimento. | `add_friendship_point("doutora_2", 1)` |
| `scene_6_entrevista_stakeholders` · linha 40 | Pergunto se preferem um sistema com uma tela só ou com várias abas. | `decisao("saude_d6_abertura", False)` |
| `scene_6_entrevista_stakeholders` · `if not decisao_adequada("saude_d6_abertura")` · linha 48 | Doutoras, podem me contar a última vez em que o sistema atrapalhou um atendimento? | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_6_entrevista_stakeholders` · linha 82 | Priorizar notificações, mas sem esquecer relatórios. | `add_friendship_point("doutora_2", 1)`; `add_friendship_point("doutora_1", 1)` |
| `scene_6_entrevista_stakeholders` · linha 87 | Concordo com a [NOME_DOUTORA_1], relatórios bem feitos são essenciais. | `add_friendship_point("doutora_1", 1)` |
| `scene_6_entrevista_stakeholders` · linha 91 | Concordo com a [NOME_DOUTORA_2], notificações são urgentes para o dia a dia. | `add_friendship_point("doutora_2", 1)` |
| `scene_6_entrevista_stakeholders` · linha 104 | Anoto "o cadastro deve ser prático" e deixo a equipe decidir o que isso quer dizer. | `decisao("saude_d6_ambiguidade", False)` |
| `scene_6_entrevista_stakeholders` · linha 108 | Sugiro um cadastro mais moderno, com menos campos na tela. | `decisao("saude_d6_ambiguidade", False)` |
| `scene_6_entrevista_stakeholders` · linha 112 | Pergunto o que ela precisa conseguir fazer no cadastro que hoje não consegue. | `decisao("saude_d6_ambiguidade", True)` |
| `scene_6_entrevista_stakeholders` · `if not decisao_adequada("saude_d6_ambiguidade")` · linha 118 | Doutora, o que mais toma seu tempo no cadastro hoje? O que precisaria mudar? | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_6_entrevista_stakeholders` · linha 131 | Como lidam com histórico de saúde, comorbidades e psiquiatria? | Resposta: doutora_1 "É difícil manter tudo atualizado. O sistema podia sugerir o preenchimento com base nas consultas passadas e aceitar exames digitalizados. A parte de comorbidades psiquiátricas e das escalas HAD e AUDIT ainda é muito manual." |
| `scene_6_entrevista_stakeholders` · linha 134 | Sobre uso de outras substâncias, álcool e tabagismo: algum ponto crítico? | Resposta: doutora_2 "Preciso de alertas para pacientes em risco por uso de álcool ou outras drogas, com campos para frequência, quantidade e tentativas de parar." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 38 | `scene_6_entrevista_stakeholders` | `if decisao("saude_d6_abertura", True)` |
| 45 | `scene_6_entrevista_stakeholders` | `if not decisao_adequada("saude_d6_abertura")` |
| 60 | `scene_6_entrevista_stakeholders` | `if decisao_adequada("saude_d6_abertura")` |
| 62 | `scene_6_entrevista_stakeholders` | `else` |
| 115 | `scene_6_entrevista_stakeholders` | `if not decisao_adequada("saude_d6_ambiguidade")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 6 | `play music music_office_relaxed fadein 1.0` |
| 7 | `scene bg escritorio_medica` |
| 8 | `show saude_entrevista` |
| 16 | `show developer_requirements neutral at left_zoom` |
| 17 | `show doutora_1 neutral at center_zoom` |
| 18 | `show doutora_2 neutral at right_zoom` |
| 35 | `show developer_requirements thinking at left_zoom` |
| 42 | `show developer_requirements thinking at left_zoom` |
| 52 | `show doutora_2 serious at right_zoom` |
| 54 | `show doutora_1 serious at center_zoom` |
| 59 | `show developer_requirements positive at left_zoom` |
| 67 | `show doutora_2 neutral at right_zoom` |
| 70 | `show doutora_1 neutral at center_zoom` |
| 77 | `show developer_requirements thinking at left_zoom` |
| 85 | `show developer_requirements enthusiastic at left_zoom` |
| 106 | `show developer_requirements thinking at left_zoom` |
| 110 | `show developer_requirements thinking at left_zoom` |
| 123 | `show developer_requirements positive at left_zoom` |
| 146 | `show developer_requirements enthusiastic at left_zoom` |
| 152 | `show doutora_2 positive at right_zoom` |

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
| `scene_7_avaliacao_requisitos` · linha 44 | Claro, quero sempre melhorar! | `add_friendship_point("developer_quality", 1)` |
| `scene_7_avaliacao_requisitos` · linha 47 | Acho que fiz o possível, mas aceito críticas. | Resposta: developer_requirements "Humildade é fundamental nesse processo. Ninguém levanta tudo na primeira rodada, pode ficar em paz." |
| `scene_7_avaliacao_requisitos` · linha 49 | Só se for algo rápido, o dia foi longo... | Resposta: developer_quality "Entendo, foi um dia puxado. Depois podemos revisar com calma, sem estresse!" |
| `scene_7_avaliacao_requisitos` · linha 64 | Requisito não funcional. | `decisao("saude_d7_carga_tabagica", False)` |
| `scene_7_avaliacao_requisitos` · linha 68 | Requisito funcional. | `decisao("saude_d7_carga_tabagica", True)` |
| `scene_7_avaliacao_requisitos` · linha 72 | Desejo da médica. | `decisao("saude_d7_carga_tabagica", False)` |
| `scene_7_avaliacao_requisitos` · `if not decisao_adequada("saude_d7_carga_tabagica")` · linha 80 | É funcional: descreve uma ação do sistema, com entrada e resultado. | Resposta: developer_requirements "Exato. Vamos ao próximo." |
| `scene_7_avaliacao_requisitos` · linha 89 | Desejo da equipe clínica. | `decisao("saude_d7_desempenho", False)` |
| `scene_7_avaliacao_requisitos` · linha 93 | Requisito funcional. | `decisao("saude_d7_desempenho", False)` |
| `scene_7_avaliacao_requisitos` · linha 97 | Requisito não funcional. | `decisao("saude_d7_desempenho", True)` |
| `scene_7_avaliacao_requisitos` · `if not decisao_adequada("saude_d7_desempenho")` · linha 105 | É não funcional: diz como o sistema precisa se comportar, com uma medida. | Resposta: developer_quality "Isso. E repare que ele já nasce testável." |
| `scene_7_avaliacao_requisitos` · linha 112 | Requisito não funcional de aparência. | `decisao("saude_d7_tela_verde", False)` |
| `scene_7_avaliacao_requisitos` · linha 116 | Requisito funcional. | `decisao("saude_d7_tela_verde", False)` |
| `scene_7_avaliacao_requisitos` · linha 120 | Desejo, para confirmar depois. | `decisao("saude_d7_tela_verde", True)` |
| `scene_7_avaliacao_requisitos` · `if not decisao_adequada("saude_d7_tela_verde")` · linha 128 | É desejo: anoto e confirmo com as médicas antes de virar requisito. | Resposta: developer_requirements "Combinado. Desejo não se joga fora, só não entra na frente do que é necessário." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 28 | `scene_7_avaliacao_requisitos` | `if decisao_adequada("saude_d6_abertura") and decisao_adequada("saude_d6_ambiguidade")` |
| 30 | `scene_7_avaliacao_requisitos` | `elif decisao_adequada("saude_d6_abertura")` |
| 32 | `scene_7_avaliacao_requisitos` | `elif decisao_adequada("saude_d6_ambiguidade")` |
| 34 | `scene_7_avaliacao_requisitos` | `elif "saude_d6_abertura" in aprendizagem` |
| 36 | `scene_7_avaliacao_requisitos` | `else` |
| 77 | `scene_7_avaliacao_requisitos` | `if not decisao_adequada("saude_d7_carga_tabagica")` |
| 102 | `scene_7_avaliacao_requisitos` | `if not decisao_adequada("saude_d7_desempenho")` |
| 125 | `scene_7_avaliacao_requisitos` | `if not decisao_adequada("saude_d7_tela_verde")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 2 | `$ rw_audio_direct("social")` |
| 11 | `play music music_office_focused fadein 1.0` |
| 12 | `scene bg escritorio_interior_tarde_ocupado` |
| 18 | `show developer_requirements thinking at left_zoom` |
| 19 | `show developer_quality positive at right_zoom` |
| 26 | `show developer_requirements neutral at left_zoom` |
| 53 | `show developer_requirements enthusiastic at left_zoom` |
| 59 | `$ rw_audio_direct("foco")` |
| 66 | `show developer_requirements thinking at left_zoom` |
| 70 | `show developer_requirements positive at left_zoom` |
| 74 | `show developer_requirements thinking at left_zoom` |
| 91 | `show developer_quality thinking at right_zoom` |
| 95 | `show developer_quality thinking at right_zoom` |
| 99 | `show developer_quality positive at right_zoom` |
| 114 | `show developer_requirements thinking at left_zoom` |
| 118 | `show developer_requirements thinking at left_zoom` |
| 122 | `show developer_requirements positive at left_zoom` |
| 132 | `show developer_requirements enthusiastic at left_zoom` |
| 135 | `$ rw_audio_direct("social")` |
| 141 | `show developer_requirements serious at left_zoom` |
| 144 | `show developer_quality thinking at right_zoom` |
| 149 | `show developer_requirements enthusiastic at left_zoom` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 83 | `scene_7_avaliacao_requisitos` | `call vn_reacao_saude from _vn_saude_classificacao` |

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
| `scene_8_cafe_informal` · linha 23 | Pergunto sobre experiências em projetos anteriores. | `add_friendship_point("developer_coding", 1)` |
| `scene_8_cafe_informal` · linha 29 | Falo sobre tecnologia nova ou tendências. | `add_friendship_point("developer_test", 1)` |
| `scene_8_cafe_informal` · linha 35 | Prefiro perguntar sobre hobbies e vida fora do trabalho. | `add_friendship_point("developer_test", 1)`; `add_friendship_point("developer_coding", 1)` |
| `scene_8_cafe_informal` · linha 42 | Peço dicas de como não se perder com tantas tarefas. | `add_friendship_point("developer_coding", 1)` |
| `scene_8_cafe_informal` · linha 48 | Conto um perrengue engraçado que vivi em outro estágio. | `add_friendship_point("developer_test", 1)` |
| `scene_8_cafe_informal` · linha 65 | Gosto de revisar o código dos outros e receber revisão também. | `add_friendship_point("developer_coding", 1)` |
| `scene_8_cafe_informal` · linha 69 | Prefiro revisar meu próprio código, me faz aprender com os próprios erros. | `add_friendship_point("developer_test", 1)` |
| `scene_8_cafe_informal` · linha 73 | O ideal é combinar os dois, né? | `add_friendship_point("developer_test", 1)`; `add_friendship_point("developer_coding", 1)` |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 4 | `play music music_coffee_break_energized fadein 1.0` |
| 5 | `scene bg empresa_cafe_tarde` |
| 13 | `show developer_coding neutral at left_zoom` |
| 14 | `show developer_test enthusiastic at right_zoom` |
| 25 | `show developer_coding serious at left_zoom` |
| 27 | `show developer_test enthusiastic at right_zoom` |
| 31 | `show developer_test confident at right_zoom` |
| 33 | `show developer_coding thinking at left_zoom` |
| 38 | `show developer_coding neutral at left_zoom` |
| 40 | `show developer_test positive at right_zoom` |
| 44 | `show developer_coding thinking at left_zoom` |
| 46 | `show developer_test enthusiastic at right_zoom` |
| 50 | `show developer_test enthusiastic at right_zoom` |
| 52 | `show developer_coding neutral at left_zoom` |
| 60 | `show developer_test thinking at right_zoom` |
| 67 | `show developer_coding positive at left_zoom` |
| 71 | `show developer_test confident at right_zoom` |
| 76 | `show developer_coding neutral at left_zoom` |
| 83 | `show developer_ai positive at center_zoom` |
| 92 | `play music music_office_relaxed fadein 1.5` |
| 93 | `scene bg escritorio_interior_tarde_ocupado` |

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
| 22 | `call cenario_chegada("republica", forcar=True) from _sa_s2_casa_legada` |
| 25 | `play music music_home_reflecting fadein 1.5` |
| 26 | `scene bg quarto_noite` |
| 30 | `show item notebook_aberto as notebook at notebook_na_mesa` |
| 59 | `play music music_home_dreamy fadein 1.0` |
| 60 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 3 | `scene_9_retorno_casa_sem2` | `call im_intermissao(2) from _im_saude_s2` |
| 22 | `scene_9_retorno_casa_sem2` | `call cenario_chegada("republica", forcar=True) from _sa_s2_casa_legada` |
| 36 | `scene_9_retorno_casa_sem2` | `call screen av_documento_tela(anotacoes_documento("sa_doc_anotacoes_sem2"))` |
| 48 | `scene_9_retorno_casa_sem2` | `call presenca_elenco_conversa(2) from _presenca_saude_s2` |
| 49 | `scene_9_retorno_casa_sem2` | `call screen contacts_screen` |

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
| `scene_10_criacao_casos_uso` · linha 81 | Pergunto sobre desafios enfrentados em projetos antigos. | Resposta: developer_requirements "Já vi sistemas em que ignoraram fluxos alternativos — resultado: quando o paciente esquecia o CPF, travava todo cadastro! Aprendi a revisar sempre com usuários reais antes de finalizar os casos de uso." |
| `scene_10_criacao_casos_uso` · linha 84 | Pergunto como manter o time motivado em tarefas repetitivas. | Resposta: developer_requirements "Transparência e celebrar pequenas entregas ajudam muito. E variar tarefas quando possível, pra ninguém ficar sobrecarregado." |
| `scene_10_criacao_casos_uso` · linha 87 | Falo sobre como a universidade está ajudando no trabalho. | Resposta: developer_requirements "Legal ouvir isso! Saber teoria de Engenharia de Software e análise de requisitos faz diferença todo dia, ainda mais quando temos que justificar uma decisão para os stakeholders." |
| `scene_10_criacao_casos_uso` · `visível se pista_tem("saude_p_cpf")` · linha 90 | Contar o que vi na recepção do ambulatório: um paciente sem CPF, anotado num papel | `pista_usar("saude_p_cpf")`; `add_friendship_point("developer_requirements", 0.5)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 11 | `scene_10_criacao_casos_uso` | `if (agenda_estado(3, criar=False) or {}).get("realizadas", {}).get("terca") == "grupo"` |
| 13 | `scene_10_criacao_casos_uso` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 6 | `play music music_office_concentrated_1 fadein 1.0` |
| 7 | `scene bg escritorio_interior_manha_ocupado` |
| 18 | `show developer_requirements thinking at left_zoom` |
| 25 | `show developer_requirements positive at left_zoom` |
| 31 | `show item notebook_aberto as notebook at objeto_detalhe` |
| 39 | `show developer_requirements neutral at left_zoom` |
| 45 | `show developer_requirements enthusiastic at left_zoom` |
| 54 | `show developer_project portrait at retrato_remoto` |
| 56 | `show developer_requirements neutral at left_zoom` |
| 62 | `show developer_ai positive at right_zoom` |
| 64 | `show developer_requirements enthusiastic at left_zoom` |
| 70 | `show developer_test enthusiastic at right_zoom` |
| 72 | `show developer_requirements thinking at left_zoom` |
| 78 | `show developer_requirements neutral at left_zoom` |
| 82 | `show developer_requirements serious at left_zoom` |
| 85 | `show developer_requirements thinking at left_zoom` |
| 88 | `show developer_requirements positive at left_zoom` |
| 92 | `show developer_requirements serious at left_zoom` |
| 100 | `play sound "audio/effects/cell_vibration.ogg"` |
| 101 | `show developer_quality positive at right_zoom` |
| 103 | `show developer_requirements enthusiastic at left_zoom` |
| 109 | `play music music_office_relaxed fadein 1.5` |
| 110 | `scene bg escritorio_interior_tarde_ocupado` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 24 | `scene_10_criacao_casos_uso` | `call amb_atividade("saude_amb_historico") from _amb_s10` |
| 53 | `scene_10_criacao_casos_uso` | `call mensagem_recebida_entrada("developer_project") from _feedback_scene_10_criacao_casos_uso_51` |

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
| `scene_11_almoco_equipe` · linha 34 | Sentar com [NOME_DEVELOPER_CODING] e [NOME_DEVELOPER_PROJECT]. | `add_friendship_point("developer_coding", 1)`; `add_friendship_point("developer_project", 1)` |
| `scene_11_almoco_equipe` · linha 55 | Gosto de padrões clássicos, como MVC. | `add_friendship_point("developer_coding", 1)` |
| `scene_11_almoco_equipe` · linha 70 | Tenho curiosidade sobre microsserviços e coisas novas. | `add_friendship_point("developer_project", 1)` |
| `scene_11_almoco_equipe` · linha 81 | Na verdade, ainda estou aprendendo sobre o assunto. | Resposta: developer_coding "Relaxa, você aprende rápido! Posso te passar uns materiais que usei no início da carreira." |
| `scene_11_almoco_equipe` · linha 94 | Sentar com [NOME_DEVELOPER_TEST] e [NOME_DEVELOPER_AI]. | `add_friendship_point("developer_test", 1)`; `add_friendship_point("developer_ai", 1)` |
| `scene_11_almoco_equipe` · linha 115 | Quero aprender mais sobre testes automatizados. | `add_friendship_point("developer_test", 1)` |
| `scene_11_almoco_equipe` · linha 127 | Tenho curiosidade sobre IA aplicada à saúde. | `add_friendship_point("developer_ai", 1)` |
| `scene_11_almoco_equipe` · linha 139 | Prefiro só ouvir e aproveitar o clima descontraído. | Resposta: developer_ai "Justo! Às vezes é bom só relaxar." |
| `scene_11_almoco_equipe` · linha 147 | Sentar com [NOME_DEVELOPER_QUALITY] e [NOME_DEVELOPER_SECURITY]. | `add_friendship_point("developer_quality", 1)`; `add_friendship_point("developer_security", 1)` |
| `scene_11_almoco_equipe` · linha 168 | Pergunto como evitar esses bugs no futuro. | `add_friendship_point("developer_quality", 1)` |
| `scene_11_almoco_equipe` · linha 180 | Quero saber sobre ataques de segurança mais comuns. | `add_friendship_point("developer_security", 1)` |
| `scene_11_almoco_equipe` · linha 192 | Comento sobre bugs que já presenciei em outros projetos. | Resposta: developer_quality "Esses exemplos de campo são os melhores! Se topar, depois pode mostrar pro time inteiro." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 25 | `scene_11_almoco_equipe` | `if cena_olhar_feito("saude_refeitorio", "conferir")` |
| 48 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_coding") >= 4` |
| 50 | `scene_11_almoco_equipe` | `else` |
| 60 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_project") >= 4` |
| 63 | `scene_11_almoco_equipe` | `else` |
| 72 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_project") >= 4` |
| 75 | `scene_11_almoco_equipe` | `else` |
| 82 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_coding") >= 4` |
| 85 | `scene_11_almoco_equipe` | `else` |
| 107 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_test") >= 4` |
| 109 | `scene_11_almoco_equipe` | `else` |
| 117 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_test") >= 5` |
| 120 | `scene_11_almoco_equipe` | `else` |
| 129 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_ai") >= 4` |
| 132 | `scene_11_almoco_equipe` | `else` |
| 160 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_quality") >= 4` |
| 162 | `scene_11_almoco_equipe` | `else` |
| 170 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_quality") >= 5` |
| 173 | `scene_11_almoco_equipe` | `else` |
| 182 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_security") >= 4` |
| 185 | `scene_11_almoco_equipe` | `else` |
| 193 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_quality") >= 4` |
| 196 | `scene_11_almoco_equipe` | `else` |
| 211 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_requirements") >= 4` |
| 213 | `scene_11_almoco_equipe` | `else` |
| 221 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_security") >= 4` |
| 223 | `scene_11_almoco_equipe` | `else` |
| 228 | `scene_11_almoco_equipe` | `if get_friendship_point("developer_quality") >= 4` |
| 230 | `scene_11_almoco_equipe` | `else` |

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
| 41 | `show developer_coding serious at left_zoom` |
| 42 | `show developer_project thinking at right_zoom` |
| 57 | `show developer_coding thinking at left_zoom` |
| 61 | `show developer_project positive at right_zoom` |
| 64 | `show developer_project serious at right_zoom` |
| 67 | `show developer_quality positive at right_zoom2` |
| 73 | `show developer_project positive at right_zoom` |
| 76 | `show developer_project positive at right_zoom` |
| 78 | `show developer_ai positive at left_zoom` |
| 83 | `show developer_coding neutral at left_zoom` |
| 86 | `show developer_coding neutral at left_zoom` |
| 88 | `show developer_requirements positive at right_zoom2` |
| 101 | `show developer_test enthusiastic at left_zoom` |
| 102 | `show developer_ai positive at right_zoom` |
| 118 | `show developer_test confident at left_zoom` |
| 121 | `show developer_test confident at left_zoom` |
| 124 | `show developer_coding neutral at right_zoom2` |
| 130 | `show developer_ai positive at right_zoom` |
| 133 | `show developer_ai positive at right_zoom` |
| 136 | `show developer_project serious at left_zoom_2` |
| 140 | `show developer_ai thinking at right_zoom` |
| 142 | `show developer_test positive at left_zoom` |
| 154 | `show developer_quality positive at left_zoom` |
| 155 | `show developer_security serious at right_zoom` |
| 164 | `show developer_security thinking at right_zoom` |
| 171 | `show developer_quality enthusiastic at left_zoom` |
| 174 | `show developer_quality enthusiastic at left_zoom` |
| 177 | `show developer_test enthusiastic at right_zoom2` |
| 183 | `show developer_security serious at right_zoom` |
| 186 | `show developer_security serious at right_zoom` |
| 189 | `show developer_ai positive at left_zoom` |
| 194 | `show developer_quality positive at left_zoom` |
| 197 | `show developer_quality thinking at left_zoom` |
| 200 | `show developer_requirements positive at right_zoom2` |
| 210 | `show developer_requirements positive at left_zoom` |
| 215 | `show developer_ai thinking at right_zoom` |
| 220 | `show developer_security serious at left_zoom` |
| 227 | `show developer_quality positive at right_zoom` |
| 240 | `play music music_office_focused fadein 1.5` |
| 241 | `scene bg escritorio_interior_tarde_ocupado` |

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
| `scene_12_especificacao_requisitos` · linha 54 | Está bom assim: o cálculo da HAD é conhecido, cada dev sabe fazer. | `decisao("saude_d12_had", False)` |
| `scene_12_especificacao_requisitos` · linha 58 | Acrescentaria que o resultado deve aparecer de forma bonita e intuitiva. | `decisao("saude_d12_had", False)` |
| `scene_12_especificacao_requisitos` · linha 62 | Faltou dizer o que fazer se o paciente não responder todas as perguntas. | `add_friendship_point("developer_requirements", 1)` |
| `scene_12_especificacao_requisitos` · `if not decisao_adequada("saude_d12_had")` · linha 71 | Registro a dúvida: o que o sistema faz quando o paciente deixa perguntas sem resposta? | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_12_especificacao_requisitos` · linha 87 | Faltam a lista de substâncias e o que fazer com uma que não está na lista. | `add_friendship_point("developer_requirements", 1)` |
| `scene_12_especificacao_requisitos` · linha 92 | Está completo, porque cita o formulário de história clínica. | `decisao("saude_d12_substancias", False)` |
| `scene_12_especificacao_requisitos` · linha 96 | Deveria dizer que o cadastro precisa ser rápido. | `decisao("saude_d12_substancias", False)` |
| `scene_12_especificacao_requisitos` · `if not decisao_adequada("saude_d12_substancias")` · linha 104 | Peço a lista de substâncias e um campo "outra" para os casos fora dela. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_12_especificacao_requisitos` · linha 123 | Trocaria os "==" por palavras, para o texto ficar mais elegante. | `decisao("saude_d12_fagerstrom", False)` |
| `scene_12_especificacao_requisitos` · linha 127 | Tiraria a tabela do requisito; a equipe consulta a escala depois. | `decisao("saude_d12_fagerstrom", False)` |
| `scene_12_especificacao_requisitos` · linha 131 | Falta dizer o que fazer com pontuação fora de 0 a 10 e testar as fronteiras. | `add_friendship_point("developer_requirements", 1)` |
| `scene_12_especificacao_requisitos` · `if not decisao_adequada("saude_d12_fagerstrom")` · linha 140 | Acrescento a regra para valores fora de 0 a 10 e casos de teste nas fronteiras. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_12_especificacao_requisitos` · linha 161 | Melhor trocar por "o sistema deve ser rápido", fica mais simples. | `decisao("saude_d12_desempenho", False)` |
| `scene_12_especificacao_requisitos` · linha 165 | Falta dizer como medir: ferramenta, cenário de carga e quais telas entram. | `add_friendship_point("developer_requirements", 1)` |
| `scene_12_especificacao_requisitos` · linha 170 | Baixaria o limite para 1 segundo, por segurança. | `decisao("saude_d12_desempenho", False)` |
| `scene_12_especificacao_requisitos` · `if not decisao_adequada("saude_d12_desempenho")` · linha 178 | Descrevo como medir: a ferramenta, o cenário de carga e as telas incluídas. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_12_especificacao_requisitos` · linha 205 | Agradece e valoriza o olhar crítico do time. | `add_friendship_point("developer_quality", 1)` |
| `scene_12_especificacao_requisitos` · linha 209 | Fica com receio de nunca acertar tudo. | Resposta: developer_quality "Todo mundo já esqueceu detalhe uma vez. Ninguém revisa sozinho, confie no processo!" |
| `scene_12_especificacao_requisitos` · linha 212 | Acha cansativo, mas entende o valor. | Resposta: developer_quality "Revisar é chato, mas um requisito mal especificado causa problemas por meses!" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 63 | `scene_12_especificacao_requisitos` | `if decisao("saude_d12_had", True)` |
| 68 | `scene_12_especificacao_requisitos` | `if not decisao_adequada("saude_d12_had")` |
| 88 | `scene_12_especificacao_requisitos` | `if decisao("saude_d12_substancias", True)` |
| 101 | `scene_12_especificacao_requisitos` | `if not decisao_adequada("saude_d12_substancias")` |
| 132 | `scene_12_especificacao_requisitos` | `if decisao("saude_d12_fagerstrom", True)` |
| 137 | `scene_12_especificacao_requisitos` | `if not decisao_adequada("saude_d12_fagerstrom")` |
| 166 | `scene_12_especificacao_requisitos` | `if decisao("saude_d12_desempenho", True)` |
| 175 | `scene_12_especificacao_requisitos` | `if not decisao_adequada("saude_d12_desempenho")` |
| 235 | `scene_12_especificacao_requisitos` | `if amb_resultados.get("saude_amb_historico", {}).get("concluido")` |
| 243 | `scene_12_especificacao_requisitos` | `if escritas.get("saude_escrita", {}).get("status") == "confirmado"` |
| 245 | `scene_12_especificacao_requisitos` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 2 | `$ rw_audio_direct("social")` |
| 5 | `play music music_office_focused_2 fadein 1.0` |
| 6 | `scene bg escritorio_interior_tarde_ocupado` |
| 12 | `show developer_requirements thinking at left_zoom` |
| 20 | `$ rw_audio_direct("foco")` |
| 40 | `show developer_requirements neutral at left_zoom` |
| 56 | `show developer_requirements thinking at left_zoom` |
| 60 | `show developer_requirements thinking at left_zoom` |
| 65 | `show developer_requirements positive at left_zoom` |
| 82 | `show developer_requirements neutral at left_zoom` |
| 90 | `show developer_requirements positive at left_zoom` |
| 94 | `show developer_requirements thinking at left_zoom` |
| 98 | `show developer_requirements thinking at left_zoom` |
| 118 | `show developer_requirements neutral at left_zoom` |
| 125 | `show developer_requirements thinking at left_zoom` |
| 129 | `show developer_requirements thinking at left_zoom` |
| 134 | `show developer_requirements positive at left_zoom` |
| 156 | `show developer_requirements neutral at left_zoom` |
| 163 | `show developer_requirements thinking at left_zoom` |
| 168 | `show developer_requirements positive at left_zoom` |
| 172 | `show developer_requirements thinking at left_zoom` |
| 186 | `$ rw_audio_direct("social")` |
| 188 | `show developer_quality serious at right_zoom` |
| 190 | `show developer_requirements enthusiastic at left_zoom` |
| 193 | `show developer_quality thinking at right_zoom` |
| 207 | `show developer_quality positive at right_zoom` |
| 210 | `show developer_quality enthusiastic at right_zoom` |
| 213 | `show developer_quality thinking at right_zoom` |
| 216 | `show developer_requirements positive at left_zoom` |
| 223 | `show developer_ai portrait at retrato_remoto` |
| 230 | `show doutora_2 portrait at retrato_remoto` |
| 233 | `show developer_requirements thinking at left_zoom` |
| 242 | `show developer_requirements positive at left_zoom` |
| 249 | `play music music_office_relaxed fadein 1.5` |
| 250 | `scene bg escritorio_interior_noite` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 23 | `scene_12_especificacao_requisitos` | `call screen av_documento_tela(sa_checklist_documento())` |
| 35 | `scene_12_especificacao_requisitos` | `call screen av_documento_tela(sa_revisao_documento("sa_doc_revisao_rf01"))` |
| 50 | `scene_12_especificacao_requisitos` | `call pista_lembrar("saude_p_had") from _pl_s12_had` |
| 116 | `scene_12_especificacao_requisitos` | `call screen av_documento_tela(sa_revisao_documento("sa_doc_revisao_rf08a"))` |
| 144 | `scene_12_especificacao_requisitos` | `call screen av_documento_tela(av_ficha_fagerstrom())` |
| 154 | `scene_12_especificacao_requisitos` | `call screen av_documento_tela(sa_revisao_documento("sa_doc_revisao_dr01"))` |
| 222 | `scene_12_especificacao_requisitos` | `call mensagem_recebida_entrada("developer_ai") from _feedback_scene_12_especificacao_requisitos_223` |
| 229 | `scene_12_especificacao_requisitos` | `call mensagem_recebida_entrada("doutora_2") from _feedback_scene_12_especificacao_requisitos_230` |
| 240 | `scene_12_especificacao_requisitos` | `call exercicio_escrita("saude_escrita", _("Pedido da equipe clínica: quando um paciente faltar à consulta de retorno, a profissional que acompanha o caso quer ser avisada no mesmo dia, para tentar remarcar antes que ele abandone o tratamento."))` |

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
| 10 | `scene_13_retorno_casa_sem3` | `else` |
| 20 | `scene_13_retorno_casa_sem3` | `if not im_retorno_apresentado(3)` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `scene bg quarto_noite` |
| 11 | `play music music_streets_focused fadein 1.0` |
| 12 | `scene bg transito_noite` |
| 19 | `play music music_home_reflecting fadein 1.5` |
| 22 | `scene bg quarto_noite` |
| 26 | `show item notebook_aberto as notebook at notebook_na_mesa` |
| 57 | `show developer_requirements portrait at retrato_remoto` |
| 68 | `play music music_home_dreamy fadein 1.0` |
| 69 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 3 | `scene_13_retorno_casa_sem3` | `call im_intermissao(3) from _im_saude_s3` |
| 43 | `scene_13_retorno_casa_sem3` | `call screen av_documento_tela(anotacoes_documento("sa_doc_dicas_sem3"))` |
| 56 | `scene_13_retorno_casa_sem3` | `call mensagem_recebida_entrada("developer_requirements") from _feedback_scene_13_retorno_casa_sem3_52` |
| 64 | `scene_13_retorno_casa_sem3` | `call presenca_elenco_conversa(3) from _presenca_saude_s3` |
| 65 | `scene_13_retorno_casa_sem3` | `call screen contacts_screen` |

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
| `scene_14_discussao_arquitetura` · linha 73 | Defendo o monolito, priorizando simplicidade e entrega rápida. | `flag_arquitetura = "monolito"` |
| `scene_14_discussao_arquitetura` · linha 80 | Sugiro microsserviços, pensando na escalabilidade futura. | `flag_arquitetura = "microsservicos"` |
| `scene_14_discussao_arquitetura` · linha 87 | Proponho uma abordagem híbrida, com base em modularização progressiva. | `flag_arquitetura = "hibrido"` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 163 | Aceitar a integração e manter o prazo, sem falar da capacidade da equipe. | `decisao("saude_negociacao_escopo", False)` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 170 | Recusar, porque a integração não estava na especificação. | `decisao("saude_negociacao_escopo", False)` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 176 | Entregar primeiro o autosave e as escalas; investigar a integração na próxima rodada. | `decisao("saude_negociacao_escopo", True)`; `s14_acordo_escopo = "base_primeiro"` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 184 | Confirmar o acordo com os dois. | `s14_acordo_escopo = "base_primeiro"` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 186 | Rever o acordo antes de confirmar. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 188 | Investigar a integração agora e renegociar a data da primeira entrega. | `decisao("saude_negociacao_escopo", True)`; `s14_acordo_escopo = "investigar_agora"` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 196 | Confirmar o acordo com os dois. | `s14_acordo_escopo = "investigar_agora"` |
| `scene_14_discussao_arquitetura` · `while not s14_acordo_escopo` · linha 198 | Rever o acordo antes de confirmar. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 30 | `scene_14_discussao_arquitetura` | `if energia_cansaco()` |
| 131 | `scene_14_discussao_arquitetura` | `if flag_arquitetura == "monolito"` |
| 135 | `scene_14_discussao_arquitetura` | `elif flag_arquitetura == "microsservicos"` |
| 139 | `scene_14_discussao_arquitetura` | `elif flag_arquitetura == "hibrido"` |
| 160 | `scene_14_discussao_arquitetura` | `while not s14_acordo_escopo` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_office_concentrated_2 fadein 1.0` |
| 9 | `scene bg escritorio_interior_manha_ocupado` |
| 16 | `play sound "audio/effects/ambiente_reuniao.ogg"` |
| 18 | `show developer_project serious at left_zoom` |
| 19 | `show developer_coding serious at right_zoom` |
| 24 | `show developer_coding neutral at right_zoom` |
| 27 | `show developer_test enthusiastic at center_zoom` |
| 29 | `play sound "audio/effects/feedback_positive.ogg"` |
| 42 | `show developer_project thinking at left_zoom` |
| 44 | `show developer_coding serious at right_zoom` |
| 47 | `show developer_test confident at center_zoom` |
| 49 | `show developer_ai concentrated at right_zoom2` |
| 54 | `show developer_project thinking at left_zoom` |
| 55 | `show developer_coding serious at right_zoom` |
| 59 | `show developer_test thinking at center_zoom` |
| 63 | `play sound "audio/effects/abrindo_porta.ogg"` |
| 64 | `show developer_ai positive at right_zoom2` |
| 67 | `show developer_coding serious at right_zoom` |
| 75 | `show developer_project serious at left_zoom` |
| 77 | `show developer_coding thinking at right_zoom` |
| 79 | `play sound "audio/effects/feedback_positive.ogg"` |
| 82 | `show developer_test enthusiastic at center_zoom` |
| 84 | `show developer_ai positive at right_zoom2` |
| 86 | `play sound "audio/effects/feedback_positive.ogg"` |
| 89 | `show developer_project thinking at left_zoom` |
| 91 | `show developer_coding neutral at right_zoom` |
| 93 | `show developer_ai thinking at right_zoom2` |
| 95 | `play sound "audio/effects/feedback_positive.ogg"` |
| 102 | `show developer_coding serious at right_zoom` |
| 105 | `show developer_test confident at center_zoom` |
| 108 | `show developer_project thinking at left_zoom` |
| 118 | `scene bg escritorio_interior_tarde_ocupado` |
| 125 | `play sound "audio/effects/cell_vibration.ogg"` |
| 126 | `show developer_quality positive at right_zoom2` |
| 132 | `show developer_coding positive at right_zoom` |
| 136 | `show developer_ai enthusiastic at right_zoom2` |
| 140 | `show developer_project confident at left_zoom` |
| 147 | `play sound "audio/effects/cell_vibration.ogg"` |
| 149 | `show doutora_1 neutral at right_zoom` |
| 150 | `show developer_coding serious at left_zoom` |
| 165 | `show developer_coding serious at left_zoom` |
| 167 | `show doutora_1 serious at right_zoom` |
| 173 | `show developer_coding thinking at left_zoom` |
| 179 | `show developer_coding positive at left_zoom` |
| 191 | `show developer_coding thinking at left_zoom` |
| 202 | `show developer_coding neutral at left_zoom` |
| 209 | `show developer_test positive at center_zoom` |
| 218 | `play music music_office_relaxed fadein 1.5` |
| 219 | `scene bg escritorio_interior_noite` |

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
| `scene_15_aniversario_surpresa` · linha 22 | Fico responsável por comprar o bolo na padaria. | `add_friendship_point("developer_security", 2)`; `add_friendship_point("developer_requirements", 1)`; `inventario.append("bolo")` |
| `scene_15_aniversario_surpresa` · linha 30 | Faço uma vaquinha rápida pelo chat e compro docinhos e salgadinhos. | `add_friendship_point("developer_security", 1)`; `add_friendship_point("developer_ai", 1)`; `inventario.append("docinhos")`; `inventario.append("salgadinhos")` |
| `scene_15_aniversario_surpresa` · linha 38 | Sugiro fazer cartões de parabéns assinados por toda a equipe. | `add_friendship_point("developer_security", 2)`; `add_friendship_point("developer_project", 1)`; `inventario.append("cartão")` |
| `scene_15_aniversario_surpresa` · linha 49 | Baixar uma playlist divertida para animar a sala. | `add_friendship_point("developer_test", 1)` |
| `scene_15_aniversario_surpresa` · linha 55 | Providenciar balões e enfeites coloridos. | `add_friendship_point("developer_quality", 1)` |
| `scene_15_aniversario_surpresa` · linha 60 | Preparar uma apresentação de slides com fotos engraçadas da equipe. | `add_friendship_point("developer_coding", 1)` |
| `scene_15_aniversario_surpresa` · linha 109 | Desejo sucesso e agradeço pela parceria no projeto. | `add_friendship_point("developer_security", 1)` |
| `scene_15_aniversario_surpresa` · linha 114 | Brinco sobre 'testar o bolo' para garantir qualidade. | `add_friendship_point("developer_quality", 1)` |
| `scene_15_aniversario_surpresa` · linha 119 | Faço um trocadilho sobre bugs e ataques, arrancando risos da equipe. | `add_friendship_point("developer_ai", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 104 | `scene_15_aniversario_surpresa` | `if renpy.has_label("im_saude_s4_conversar_developer_security") and any(acao == "conversar" and alvo == "developer_security" for poi, acao, alvo in im_feitas.get("saude", {}).get(4, {}).get("acoes", []))` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 5 | `play music music_office_relaxed fadein 1.0` |
| 6 | `scene bg escritorio_interior_tarde_ocupado` |
| 14 | `show developer_requirements thinking at left_zoom` |
| 16 | `show developer_ai positive at right_zoom` |
| 25 | `play sound "audio/effects/cell_vibration.ogg"` |
| 26 | `show developer_quality positive at right_zoom2` |
| 33 | `show developer_ai enthusiastic at right_zoom` |
| 41 | `show developer_project confident at right_zoom` |
| 50 | `play sound "audio/effects/ambiente_reuniao.ogg"` |
| 51 | `show developer_test enthusiastic at left_zoom` |
| 56 | `show developer_quality positive at right_zoom2` |
| 62 | `show developer_coding positive at left_zoom` |
| 67 | `show developer_requirements positive at left_zoom` |
| 72 | `play sound "audio/effects/ambiente_reuniao.ogg"` |
| 73 | `scene bg escritorio_interior_festa` |
| 79 | `show developer_security serious at center_zoom` |
| 81 | `play sound "audio/effects/aplausos.ogg"` |
| 83 | `$ cg_mostrar("s4")` |
| 85 | `show developer_ai positive at left_zoom_2` |
| 86 | `show developer_test enthusiastic at right_zoom` |
| 87 | `show developer_quality positive at right_zoom2` |
| 88 | `show developer_coding positive at left_zoom` |
| 99 | `show developer_security base_positive at center_zoom` |
| 102 | `play sound "audio/effects/feedback_positive.ogg"` |
| 111 | `show developer_security enthusiastic at center_zoom` |
| 116 | `show developer_quality positive at right_zoom` |
| 121 | `show developer_ai positive at left_zoom` |
| 129 | `play music music_home_dreamy fadein 1.2` |
| 131 | `scene bg escritorio_interior_noite` |
| 135 | `scene expression interior_exploracao_fundo("quarto") as bg` |
| 148 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 3 | `scene_15_aniversario_surpresa` | `call im_intermissao(4) from _im_saude_s4` |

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
| `scene_16_reuniao_gerenciamento` · linha 33 | Acho que estamos no ritmo certo, entregando com qualidade. | Resposta: developer_requirements "Bom ouvir isso! Mas lembrem de sempre registrar obstáculos — mesmo pequenos, podem virar bola de neve." |
| `scene_16_reuniao_gerenciamento` · linha 38 | Acredito que estamos ficando um pouco para trás no cronograma. | Resposta: developer_requirements "Ótima percepção! Melhor revisar tarefas pendentes e entender os gargalos antes que virem problema maior." |
| `scene_16_reuniao_gerenciamento` · linha 43 | Sinto que tem muito retrabalho ou dúvida sobre o que priorizar. | Resposta: developer_requirements "Talvez falte clareza nos critérios de pronto. Podemos revisar juntos as definições de done?" |
| `scene_16_reuniao_gerenciamento` · linha 54 | Sim, algumas tarefas estão demorando mais do que o previsto. | Resposta: developer_coding "A complexidade aumentou, vale dividir tarefas ou renegociar datas." |
| `scene_16_reuniao_gerenciamento` · linha 59 | Ainda está sob controle, mas precisamos de atenção redobrada. | Resposta: developer_ai "Se quiserem, posso ajudar automatizando alertas de progresso ou pendências." |
| `scene_16_reuniao_gerenciamento` · linha 64 | Acho que alguns prazos estão folgados demais, dá para desafiar mais o time. | Resposta: developer_test "Gosto desse espírito! Se quiserem me passar mais cenários de teste, eu topo." |
| `scene_16_reuniao_gerenciamento` · linha 84 | Priorizar tarefas de maior impacto, mesmo que sejam mais complexas. | `flag_prioridade = "impacto"` |
| `scene_16_reuniao_gerenciamento` · linha 90 | Atacar primeiro as tarefas mais rápidas para mostrar progresso. | `flag_prioridade = "entregaveis_rapidos"` |
| `scene_16_reuniao_gerenciamento` · linha 96 | Dividir o time em duplas para que todos avancem juntos, equilibrando desafios. | `flag_prioridade = "colaborativo"` |
| `scene_16_reuniao_gerenciamento` · linha 135 | Planejar reuniões rápidas diárias para monitorar e ajustar o plano. | `flag_risco = "daily"` |
| `scene_16_reuniao_gerenciamento` · linha 141 | Criar um documento de riscos e revisá-lo semanalmente. | `flag_risco = "documento"` |
| `scene_16_reuniao_gerenciamento` · linha 147 | Confiar no time para resolver problemas conforme eles aparecem. | `flag_risco = "ad_hoc"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 17 | `scene_16_reuniao_gerenciamento` | `if energia_cansaco()` |
| 23 | `scene_16_reuniao_gerenciamento` | `if s14_acordo_escopo == "base_primeiro"` |
| 25 | `scene_16_reuniao_gerenciamento` | `elif s14_acordo_escopo == "investigar_agora"` |
| 115 | `scene_16_reuniao_gerenciamento` | `if _return == 2` |
| 119 | `scene_16_reuniao_gerenciamento` | `elif _return == 1` |
| 123 | `scene_16_reuniao_gerenciamento` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 4 | `play music music_office_focused fadein 1.0` |
| 5 | `scene bg escritorio_interior_manha_ocupado` |
| 8 | `play sound "audio/effects/ambiente_reuniao.ogg"` |
| 13 | `show developer_management serious at left_zoom` |
| 14 | `show developer_requirements thinking at right_zoom` |
| 29 | `show developer_management thinking at left_zoom` |
| 34 | `show developer_requirements positive at right_zoom` |
| 36 | `show developer_management thinking at left_zoom` |
| 39 | `show developer_requirements serious at right_zoom` |
| 41 | `show developer_management serious at left_zoom` |
| 44 | `show developer_requirements thinking at right_zoom` |
| 46 | `show developer_management serious at left_zoom` |
| 50 | `show developer_management serious at left_zoom` |
| 55 | `show developer_coding thinking at right_zoom2` |
| 57 | `show developer_management thinking at left_zoom` |
| 60 | `show developer_ai positive at left_zoom_2` |
| 62 | `show developer_management base_positive at left_zoom` |
| 65 | `show developer_test enthusiastic at right_zoom2` |
| 67 | `show developer_management serious at left_zoom` |
| 75 | `show developer_coding neutral at left_zoom` |
| 76 | `show developer_ai positive at right_zoom` |
| 86 | `show developer_management thinking at right_zoom` |
| 87 | `show developer_requirements enthusiastic at left_zoom` |
| 92 | `show developer_management thinking at right_zoom` |
| 93 | `show developer_requirements serious at left_zoom` |
| 98 | `show developer_management thinking at right_zoom` |
| 99 | `show developer_requirements positive at left_zoom` |
| 104 | `show developer_management serious at right_zoom` |
| 105 | `show developer_requirements thinking at left_zoom` |
| 116 | `show developer_requirements positive at left_zoom` |
| 120 | `show developer_requirements serious at left_zoom` |
| 124 | `show developer_requirements serious at left_zoom` |
| 137 | `show developer_management serious at left_zoom` |
| 138 | `show developer_requirements positive at right_zoom` |
| 143 | `show developer_management thinking at left_zoom` |
| 144 | `show developer_requirements thinking at right_zoom` |
| 149 | `show developer_management thinking at left_zoom` |
| 150 | `show developer_requirements serious at right_zoom` |
| 157 | `scene bg escritorio_interior_tarde_ocupado` |
| 159 | `play sound "audio/effects/xicara_cafe.ogg"` |
| 163 | `show developer_requirements positive at left_zoom` |
| 164 | `show developer_management thinking at right_zoom` |
| 171 | `show developer_quality positive at center_zoom` |
| 177 | `play music music_office_relaxed fadein 1.5` |
| 178 | `scene bg escritorio_interior_noite` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 110 | `scene_16_reuniao_gerenciamento` | `call pista_lembrar("saude_p_autosave") from _pl_s16_plano` |
| 112 | `scene_16_reuniao_gerenciamento` | `call atividade_planejamento("saude_plano", [_("Autosave do histórico de saúde"), _("Cálculo automático da escala HAD, com aviso de resposta incompleta"), _("Gráficos 3D animados no painel"), _("Integração com o app Adeus Cigarro")], [0, 1], 2)` |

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
| `scene_17_tarde_estudos_tecnicos` · linha 31 | Deve ser objetivo, mensurável e validável. | `acertos_quiz += 1` |
| `scene_17_tarde_estudos_tecnicos` · linha 34 | Deve ser bonito e agradar a equipe. | Resposta: "Errado! O importante é ser testável e objetivo." |
| `scene_17_tarde_estudos_tecnicos` · linha 36 | Serve só para a documentação ficar mais completa. | Resposta: "Errado! O objetivo é garantir que o requisito seja atendido." |
| `scene_17_tarde_estudos_tecnicos` · linha 41 | Revisão do código por um colega para identificar melhorias e evitar bugs. | `acertos_quiz += 1` |
| `scene_17_tarde_estudos_tecnicos` · linha 44 | Adicionar comentários bonitos no código. | Resposta: "Nem sempre... O foco é melhorar o entendimento e a segurança." |
| `scene_17_tarde_estudos_tecnicos` · linha 46 | Testar a performance do sistema. | Resposta: "Não exatamente! Isso é importante, mas não é code review." |
| `scene_17_tarde_estudos_tecnicos` · linha 53 | Sim, quero responder mais perguntas! | `acertos_extra = 0`; `acertos_extra += 1` |
| `scene_17_tarde_estudos_tecnicos` · linha 57 | Desenvolver testes antes do código de produção. | `acertos_extra += 1` |
| `scene_17_tarde_estudos_tecnicos` · linha 60 | Testar apenas depois de tudo pronto. | Resposta: "Errado! O ideal é testar o tempo todo." |
| `scene_17_tarde_estudos_tecnicos` · linha 62 | É um relatório de bugs. | Resposta: "Não, TDD é uma prática de programação orientada a testes." |
| `scene_17_tarde_estudos_tecnicos` · linha 67 | Manutenibilidade. | `acertos_extra += 1` |
| `scene_17_tarde_estudos_tecnicos` · linha 70 | Eficiência. | Resposta: "Eficiência é sobre performance, não manutenção." |
| `scene_17_tarde_estudos_tecnicos` · linha 72 | Portabilidade. | Resposta: "Portabilidade está relacionada à capacidade de rodar em outros ambientes." |
| `scene_17_tarde_estudos_tecnicos` · linha 82 | Prefiro avançar para as próximas tarefas. | Resposta: "{i}Você decide que já revisou o suficiente por hoje e fecha o notebook para descansar um pouco.{/i}" id scene_17_tarde_estudos_tecnicos_366dfb95 |
| `scene_17_tarde_estudos_tecnicos` · linha 107 | Sim, quero falar com [NOME_DEVELOPER_QUALITY] sobre qualidade de software. | `add_friendship_point("developer_quality", 1)`; `inventario.append("checklist_qualidade")` |
| `scene_17_tarde_estudos_tecnicos` · linha 114 | Prefiro consultar [NOME_DEVELOPER_AI] para discutir machine learning. | `add_friendship_point("developer_ai", 1)`; `inventario.append("notebook_ml_exemplo")` |
| `scene_17_tarde_estudos_tecnicos` · linha 121 | Vou pesquisar por conta própria por enquanto. | Resposta: "{i}Você decide seguir pelos seus próprios caminhos, mas anota dúvidas para discutir depois com a equipe.{/i}" id scene_17_tarde_estudos_tecnicos_4baa9303 |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 87 | `scene_17_tarde_estudos_tecnicos` | `if acertos_extra is not None` |
| 90 | `scene_17_tarde_estudos_tecnicos` | `else` |
| 96 | `scene_17_tarde_estudos_tecnicos` | `if total_acertos == total_perguntas` |
| 100 | `scene_17_tarde_estudos_tecnicos` | `elif total_acertos >= (total_perguntas // 2)` |
| 102 | `scene_17_tarde_estudos_tecnicos` | `else` |
| 129 | `scene_17_tarde_estudos_tecnicos` | `if rast_lacuna_achada("saude_rast_acesso")` |
| 131 | `scene_17_tarde_estudos_tecnicos` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 7 | `play music music_office_relaxed fadein 1.0` |
| 8 | `scene bg escritorio_interior_tarde_ocupado` |
| 14 | `play sound "audio/effects/notebook_open.ogg"` |
| 15 | `show item notebook_aberto as notebook at notebook_na_mesa` |
| 79 | `scene bg escritorio_interior_noite` |
| 99 | `play sound "audio/effects/recompensa.ogg"` |
| 108 | `show developer_quality positive at right_zoom` |
| 115 | `show developer_ai positive at right_zoom` |
| 124 | `show developer_test enthusiastic at left_zoom` |
| 140 | `play music music_home_reflecting fadein 1.3` |
| 141 | `scene bg quarto_noite` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 21 | `scene_17_tarde_estudos_tecnicos` | `call screen av_documento_tela(sa_material_estudos("sa_doc_topicos_tecnicos"))` |
| 127 | `scene_17_tarde_estudos_tecnicos` | `call rast_atividade("saude_rast_acesso") from _rast_s17` |
| 128 | `scene_17_tarde_estudos_tecnicos` | `call screen av_documento_tela(notebook_documento("sa_doc_trilha"))` |
| 137 | `scene_17_tarde_estudos_tecnicos` | `call im_intermissao(5) from _im_saude_s5` |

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
| `scene_18_codificacao_implementacao` · linha 37 | Implementar rápido, mas sem muitos comentários e testes. | `tempo_gasto += 2`; `bugs_detectados += 2`; `feedback_coding = "Desempenho foi bom, mas a qualidade deixou a desejar. Prepare-se para corrigir bugs depois!"` |
| `scene_18_codificacao_implementacao` · linha 47 | Seguir à risca as boas práticas: testes, documentação, padrão, mas demora mais. | `tempo_gasto += 3`; `bugs_detectados += 0`; `feedback_coding = "Trabalho impecável, mas demorou além do previsto. O prazo ficou apertado!"` |
| `scene_18_codificacao_implementacao` · linha 57 | Buscar ajuda do time, fazer pair programming por notebook/telefone. | `tempo_gasto += 2`; `bugs_detectados += 1`; `feedback_coding = "Colaboração rendeu bons resultados, mas ainda restam detalhes para revisar."` |
| `scene_18_codificacao_implementacao` · linha 74 | Tentar uma solução super inovadora, mas mais arriscada e difícil de manter. | `tempo_gasto += 4`; `bugs_detectados += 2`; `feedback_coding = "Ideia criativa! Mas o código ficou difícil de entender e corrigir."` |
| `scene_18_codificacao_implementacao` · `if not finalizou_no_escritorio` · linha 135 | Virar a noite e entregar tudo ainda hoje. | `energia_diaria = 1`; `energia_gastar(3, _("virou a noite"))`; `im_hora_extra_somar(60)` |
| `scene_18_codificacao_implementacao` · `if not finalizou_no_escritorio` · linha 145 | Deixar para finalizar pela manhã, descansando e evitando erros por cansaço. | `call scene_18_2_codificacao_final from _scene_18_2_codificacao_final`; `return` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 89 | `scene_18_codificacao_implementacao` | `if tempo_gasto <= 2` |
| 92 | `scene_18_codificacao_implementacao` | `elif tempo_gasto <= 3` |
| 95 | `scene_18_codificacao_implementacao` | `else` |
| 103 | `scene_18_codificacao_implementacao` | `if bugs_detectados > 0` |
| 107 | `scene_18_codificacao_implementacao` | `else` |
| 127 | `scene_18_codificacao_implementacao` | `if not finalizou_no_escritorio` |
| 151 | `scene_18_codificacao_implementacao` | `if finalizou_no_escritorio` |
| 165 | `scene_18_codificacao_implementacao` | `if bugs_detectados == 0` |
| 170 | `scene_18_codificacao_implementacao` | `if finalizou_no_escritorio` |
| 184 | `scene_18_codificacao_implementacao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 3 | `play music music_office_concentrated_1 fadein 1.0` |
| 4 | `scene bg escritorio_interior_manha_ocupado` |
| 9 | `play sound "audio/effects/teclado.ogg"` |
| 13 | `show developer_coding serious at left_zoom` |
| 14 | `show developer_test enthusiastic at right_zoom` |
| 18 | `show developer_test confident at right_zoom` |
| 42 | `show developer_coding serious at left_zoom` |
| 45 | `show developer_test thinking at right_zoom` |
| 52 | `show developer_coding positive at left_zoom` |
| 55 | `show developer_test enthusiastic at right_zoom` |
| 61 | `play sound "audio/effects/cell_vibration.ogg"` |
| 62 | `show developer_ai positive at center_zoom` |
| 64 | `show developer_quality thinking at right_zoom2` |
| 69 | `show developer_coding thinking at left_zoom` |
| 72 | `show developer_test confident at right_zoom` |
| 79 | `show developer_coding serious at left_zoom` |
| 82 | `show developer_test thinking at right_zoom` |
| 101 | `show developer_coding neutral at left_zoom` |
| 105 | `show developer_test thinking at right_zoom` |
| 109 | `show developer_test enthusiastic at right_zoom` |
| 122 | `scene bg escritorio_interior_noite` |
| 124 | `play music music_office_relaxed fadein 1.0` |
| 128 | `play sound "audio/effects/abrindo_porta.ogg"` |
| 129 | `scene bg transito_noite` |
| 136 | `play music music_home_reflecting fadein 1.3` |
| 137 | `scene bg quarto_noite` |
| 152 | `show developer_quality positive at right_zoom2` |
| 155 | `show developer_ai positive at center_zoom` |
| 169 | `play sound "audio/effects/feedback_positive.ogg"` |
| 171 | `scene bg escritorio_interior_noite` |
| 178 | `play music music_home_reflecting fadein 1.3` |
| 179 | `scene bg quarto_noite` |
| 186 | `scene bg quarto_manha` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 85 | `scene_18_codificacao_implementacao` | `call sa_oficina_cadastro from _s18_oficina_cadastro` |
| 86 | `scene_18_codificacao_implementacao` | `call sa_evo_comparar_fichas from _s18_evo_comparar` |
| 120 | `scene_18_codificacao_implementacao` | `call im_intermissao(6) from _im_saude_s6` |
| 147 | `scene_18_codificacao_implementacao` | `call scene_18_2_codificacao_final from _scene_18_2_codificacao_final` |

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
| `scene_18_2_codificacao_final` · `while revisoes < 2; visível se "função" in revisoes_restantes` · linha 32 | Refatora a função para código limpo. | `revisoes_realizadas.append("função")`; `revisoes_restantes.remove("função")`; `add_friendship_point("developer_coding", 1)` |
| `scene_18_2_codificacao_final` · `while revisoes < 2; visível se "validação" in revisoes_restantes` · linha 38 | Adiciona validação ao campo. | `revisoes_realizadas.append("validação")`; `revisoes_restantes.remove("validação")`; `add_friendship_point("developer_test", 1)` |
| `scene_18_2_codificacao_final` · `while revisoes < 2; visível se "documentação" in revisoes_restantes` · linha 44 | Chama [NOME_DEVELOPER_QUALITY] para revisar documentação. | `revisoes_realizadas.append("documentação")`; `revisoes_restantes.remove("documentação")`; `add_friendship_point("developer_quality", 1)` |
| `scene_18_2_codificacao_final` · `while revisoes < 2; visível se "automacao" not in revisoes_realizadas` · linha 51 | Pede dica para [NOME_DEVELOPER_AI] sobre automação de testes. | `revisoes_realizadas.append("automacao")`; `add_friendship_point("developer_ai", 1)` |
| `scene_18_2_codificacao_final` · linha 84 | Faz uma demo para a equipe antes de dar merge. | `add_friendship_point("developer_coding", 1)`; `add_friendship_point("developer_test", 1)`; `entrega_pr = "demo"` |
| `scene_18_2_codificacao_final` · linha 92 | Comenta no pull request e detalha as decisões tomadas. | `add_friendship_point("developer_coding", 1)`; `entrega_pr = "pr"` |
| `scene_18_2_codificacao_final` · linha 97 | Entrega direto, mas deixa um recado avisando no grupo. | `add_friendship_point("developer_test", 1)`; `entrega_pr = "direto"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 29 | `scene_18_2_codificacao_final` | `while revisoes < 2` |
| 62 | `scene_18_2_codificacao_final` | `if "função" in revisoes_realizadas` |
| 64 | `scene_18_2_codificacao_final` | `else` |
| 66 | `scene_18_2_codificacao_final` | `if "validação" in revisoes_realizadas` |
| 68 | `scene_18_2_codificacao_final` | `else` |
| 70 | `scene_18_2_codificacao_final` | `if "documentação" in revisoes_realizadas` |
| 72 | `scene_18_2_codificacao_final` | `else` |
| 115 | `scene_18_2_codificacao_final` | `if len(revisoes_realizadas) - revisoes_realizadas.count("automacao") == 2` |
| 117 | `scene_18_2_codificacao_final` | `if "função" in revisoes_realizadas and "validação" in revisoes_realizadas` |
| 123 | `scene_18_2_codificacao_final` | `if "selo_codigo_sem_bugs" not in inventario` |
| 126 | `scene_18_2_codificacao_final` | `else` |
| 129 | `scene_18_2_codificacao_final` | `if entrega_pr == "demo"` |
| 132 | `scene_18_2_codificacao_final` | `elif entrega_pr == "pr"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 2 | `play music music_office_concentrated_2 fadein 1.0` |
| 3 | `scene bg escritorio_interior_manha_ocupado` |
| 8 | `play sound "audio/effects/teclado.ogg"` |
| 10 | `show developer_coding serious at left_zoom` |
| 11 | `show developer_test enthusiastic at right_zoom` |
| 15 | `show developer_test confident at right_zoom` |
| 35 | `show developer_coding positive at left_zoom` |
| 41 | `show developer_test thinking at right_zoom` |
| 47 | `show developer_quality positive at center_zoom` |
| 53 | `show developer_ai positive at center_zoom` |
| 77 | `show developer_requirements positive at right_zoom2` |
| 85 | `show developer_coding positive at left_zoom` |
| 87 | `show developer_test positive at right_zoom` |
| 93 | `show developer_coding positive at left_zoom` |
| 98 | `show developer_test thinking at right_zoom` |
| 142 | `show developer_quality positive at right_zoom` |
| 145 | `show developer_ai positive at left_zoom` |
| 149 | `play sound "audio/effects/feedback_positive.ogg"` |
| 152 | `scene bg escritorio_interior_tarde_ocupado` |
| 159 | `play music music_home_reflecting fadein 1.2` |
| 161 | `scene expression interior_exploracao_fundo("quarto") as bg` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 18 | `scene_18_2_codificacao_final` | `call sa_oficina_cadastro from _s18_2_oficina_cadastro` |
| 19 | `scene_18_2_codificacao_final` | `call sa_evo_comparar_fichas from _s18_2_evo_comparar` |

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
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "unidade" in checklist_opcoes` · linha 58 | Testes de unidade | `testes_realizados.append("unidade")`; `checklist_opcoes.remove("unidade")`; `bugs_encontrados += 1` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "integracao" in checklist_opcoes` · linha 65 | Testes de integração | `testes_realizados.append("integracao")`; `checklist_opcoes.remove("integracao")` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "permissoes" in checklist_opcoes` · linha 71 | Validação de permissões | `testes_realizados.append("permissoes")`; `checklist_opcoes.remove("permissoes")`; `vulnerabilidades += 1` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "injeção" in checklist_opcoes` · linha 81 | Testes de injeção | `testes_realizados.append("injeção")`; `checklist_opcoes.remove("injeção")`; `vulnerabilidades += 1` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "cobertura" in checklist_opcoes` · linha 88 | Cobertura de código | `testes_realizados.append("cobertura")`; `checklist_opcoes.remove("cobertura")` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "autenticacao" in checklist_opcoes` · linha 94 | Testes de autenticação | `testes_realizados.append("autenticacao")`; `checklist_opcoes.remove("autenticacao")` |
| `scene_19_testes_seguranca` · `while revisoes < 4; visível se "logs" in checklist_opcoes or "backup" in checklist_opcoes` · linha 100 | Verificação de logs e backups | `testes_realizados.append("logs")`; `checklist_opcoes.remove("logs")`; `testes_realizados.append("backup")`; `checklist_opcoes.remove("backup")` |
| `scene_19_testes_seguranca` · linha 130 | Anonimiza os dados antes da exportação: sem nome, CPF ou contato. | `s19_pontos_maturidade += 2` |
| `scene_19_testes_seguranca` · linha 133 | Coloca senha no arquivo exportado. | `s19_pontos_maturidade += 1` |
| `scene_19_testes_seguranca` · linha 136 | Exporta tudo; quem recebe é médica e sabe o que faz. | Resposta: developer_security "Confiar na pessoa não protege o arquivo. Planilha se perde, vai para e-mail errado, fica em pendrive." |
| `scene_19_testes_seguranca` · linha 141 | Pelo log de auditoria: usuário, data, campo e valor anterior. | `s19_pontos_maturidade += 2` |
| `scene_19_testes_seguranca` · linha 144 | Restaurando o backup da véspera e comparando. | `s19_pontos_maturidade += 1` |
| `scene_19_testes_seguranca` · linha 147 | Perguntando no grupo da equipe médica. | Resposta: developer_security "Aí depende da memória de cada um. Não dá para auditar assim." |
| `scene_19_testes_seguranca` · linha 152 | Seguir o plano de resposta: conter, avaliar o impacto e avisar o Instituto e os pacientes afetados. | `s19_pontos_maturidade += 2` |
| `scene_19_testes_seguranca` · linha 155 | Corrigir a falha logo e avisar só se alguém perguntar. | Resposta: developer_security "Esconder piora tudo. A LGPD exige comunicar, e o Instituto perde a confiança no sistema." |
| `scene_19_testes_seguranca` · linha 157 | Ainda não temos plano, mas a gente resolve na hora. | `s19_pontos_maturidade += 1` |
| `scene_19_testes_seguranca` · linha 213 | Chama [NOME_DEVELOPER_CODING] para revisar código seguro. | Resposta: developer_coding "Vamos revisar juntos linha a linha. Segurança se constrói em equipe!" |
| `scene_19_testes_seguranca` · linha 217 | Solicita apoio de [NOME_DEVELOPER_AI] para automatizar testes de segurança. | Resposta: developer_ai "Tenho um script de fuzzing que pode acelerar a detecção de falhas. Vou compartilhar contigo." |
| `scene_19_testes_seguranca` · linha 221 | Procura documentação e fóruns especializados. | Resposta: "{i}Você encontra boas práticas, mas percebe que colaboração interna acelera ainda mais a solução.{/i}" |
| `scene_19_testes_seguranca` · `visível se pista_tem("saude_p_papeis")` · linha 223 | Lembrar ao [NOME_DEVELOPER_SECURITY] da senha emprestada: a recepção entra com a senha da médica | `pista_usar("saude_p_papeis")`; `add_friendship_point("developer_security", 0.5)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 21 | `scene_19_testes_seguranca` | `if "saude_reg_inspecao" in registros` |
| 24 | `scene_19_testes_seguranca` | `if energia_cansaco()` |
| 27 | `scene_19_testes_seguranca` | `if sa_cadastro_aberta` |
| 30 | `scene_19_testes_seguranca` | `if sa_retorno_caso is None` |
| 33 | `scene_19_testes_seguranca` | `if sa_cadastro_resultados[sa_retorno_caso]["indevida"]` |
| 35 | `scene_19_testes_seguranca` | `elif sa_cadastro_resultados[sa_retorno_caso]["resultado"] == "requisito_pendente"` |
| 37 | `scene_19_testes_seguranca` | `else` |
| 55 | `scene_19_testes_seguranca` | `while revisoes < 4` |
| 75 | `scene_19_testes_seguranca` | `if rast_lacuna_achada("saude_rast_acesso")` |
| 77 | `scene_19_testes_seguranca` | `else` |
| 101 | `scene_19_testes_seguranca` | `if "logs" in checklist_opcoes` |
| 107 | `scene_19_testes_seguranca` | `if "backup" in checklist_opcoes` |
| 166 | `scene_19_testes_seguranca` | `if maturidade_percentual >= 91` |
| 168 | `scene_19_testes_seguranca` | `elif maturidade_percentual >= 71` |
| 170 | `scene_19_testes_seguranca` | `elif maturidade_percentual >= 41` |
| 172 | `scene_19_testes_seguranca` | `elif maturidade_percentual >= 11` |
| 174 | `scene_19_testes_seguranca` | `else` |
| 180 | `scene_19_testes_seguranca` | `if maturidade_percentual < 91` |
| 197 | `scene_19_testes_seguranca` | `if rast_lacuna_achada("saude_rast_acesso")` |
| 201 | `scene_19_testes_seguranca` | `else` |
| 226 | `scene_19_testes_seguranca` | `if rast_lacuna_achada("saude_rast_acesso")` |
| 228 | `scene_19_testes_seguranca` | `else` |
| 248 | `scene_19_testes_seguranca` | `if bugs_encontrados + vulnerabilidades >= 3` |
| 252 | `scene_19_testes_seguranca` | `if maturidade_percentual >= 91` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_office_concentrated_1 fadein 1.0` |
| 9 | `scene bg escritorio_interior_manha_ocupado` |
| 16 | `show developer_quality serious at left_zoom` |
| 17 | `show developer_security serious at right_zoom` |
| 28 | `show developer_test thinking at right_zoom2` |
| 61 | `show developer_test enthusiastic at right_zoom2` |
| 68 | `show developer_quality positive at left_zoom` |
| 74 | `show developer_security thinking at right_zoom` |
| 84 | `show developer_security enthusiastic at right_zoom` |
| 91 | `show developer_quality serious at left_zoom` |
| 97 | `show developer_security serious at right_zoom` |
| 104 | `show developer_ai positive at left_zoom` |
| 110 | `show developer_test positive at right_zoom2` |
| 120 | `show developer_security serious at right_zoom` |
| 177 | `show developer_quality positive at left_zoom` |
| 181 | `show developer_quality thinking at left_zoom` |
| 185 | `show developer_security thinking at right_zoom` |
| 190 | `scene bg escritorio_interior_tarde_ocupado` |
| 192 | `play sound "audio/effects/ambiente_reuniao.ogg"` |
| 198 | `show developer_test confident at right_zoom2` |
| 202 | `show developer_security serious at right_zoom` |
| 203 | `show developer_test thinking at right_zoom2` |
| 214 | `show developer_coding serious at right_zoom2` |
| 218 | `show developer_ai thinking at left_zoom` |
| 225 | `show developer_security thinking at right_zoom` |
| 240 | `play music music_office_relaxed fadein 1.0` |
| 243 | `scene bg escritorio_interior_noite_ocupado` |
| 251 | `play sound "audio/effects/recompensa.ogg"` |
| 255 | `play sound "audio/effects/recompensa.ogg"` |
| 257 | `scene bg quarto_noite` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 22 | `scene_19_testes_seguranca` | `call screen av_documento_tela(notebook_documento("sa_doc_fagerstrom"))` |
| 46 | `scene_19_testes_seguranca` | `call screen av_documento_tela(sa_material_estudos("sa_doc_checklist_testes"))` |
| 238 | `scene_19_testes_seguranca` | `call im_intermissao(7) from _im_saude_s7` |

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
| `scene_20_deploy_final` · linha 36 | Sim, revisamos e está no Wiki da equipe. | Resposta: developer_quality "Ótimo! Isso ajuda até quem chegar na equipe depois. Pense em versionamento de documentação, se puder." |
| `scene_20_deploy_final` · linha 40 | Tem coisa solta no drive ainda... | Resposta: developer_quality "Cuidado! Documentação espalhada é receita para confusão no futuro — padronize e use um único repositório sempre." |
| `scene_20_deploy_final` · linha 49 | Sim, cobertura acima de 85% e sem falhas. | Resposta: developer_test "Maravilha! Deploy seguro começa em teste bem feito. Não esqueça de olhar a pipeline do CI/CD." |
| `scene_20_deploy_final` · linha 53 | Ficaram alguns testes quebrando, mas nada grave. | Resposta: developer_test "Um teste que falha é um alerta. Anote o que aconteceu, corrija a causa e rode a suíte de novo." id scene_20_deploy_final_fcdbba09 |
| `scene_20_deploy_final` · linha 62 | Sim, já salvei o backup em nuvem e local. | Resposta: developer_project "Responsabilidade é tudo! Melhor prevenir do que perder dados. Tenha rotina de restore testado." |
| `scene_20_deploy_final` · linha 66 | Ainda não, mas vou fazer agora. | Resposta: developer_project "Nunca deixe para depois! Backup salva projetos e empregos. Documente sempre o hash do backup." |
| `scene_20_deploy_final` · `visível se pista_tem("saude_p_backup")` · linha 70 | Contar o que você viu na sala de servidores: ninguém nunca restaurou esse backup. Pedir um teste de restauração antes | `pista_usar("saude_p_backup")`; `add_friendship_point("developer_security", 0.5)` |
| `scene_20_deploy_final` · linha 117 | Servidor próprio, controle total sobre tudo. | Resposta: developer_coding "Gosto! Se bem configurado, é seguro. Só lembre de atualizar tudo sempre, manter firewall e logs ativos." |
| `scene_20_deploy_final` · linha 121 | Nuvem, mais flexibilidade para crescer e menos dor de cabeça com hardware. | Resposta: developer_project "Ótima escolha para um sistema escalável. Só fique de olho no billing! E prefira regiões brasileiras para dados de saúde." |
| `scene_20_deploy_final` · linha 125 | Docker, CI/CD e tudo automatizado, mirando o futuro! | `inventario.append("docker")`; `inventario.append("badge_devops")` |
| `scene_20_deploy_final` · linha 161 | Identifico vazamento de memória e otimizo a função. | `inventario.append("badge_bug_buster")` |
| `scene_20_deploy_final` · linha 167 | Divido a tarefa com [NOME_DEVELOPER_AI] e [NOME_DEVELOPER_PROJECT] para achar o gargalo. | `inventario.append("badge_team_work")` |
| `scene_20_deploy_final` · linha 176 | Suspendo a publicação e aviso a equipe e a clínica. | `inventario.append("badge_resiliencia")` |
| `scene_20_deploy_final` · `visível se pista_tem("saude_p_memoria")` · linha 184 | Contar o que você viu: o servidor de testes reinicia toda madrugada, e nenhum teste rodou mais de um dia | `pista_usar("saude_p_memoria")`; `inventario.append("badge_bug_buster")` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 16 | `scene_20_deploy_final` | `if energia_cansaco()` |
| 129 | `scene_20_deploy_final` | `if "docker" not in inventario` |
| 131 | `scene_20_deploy_final` | `if "badge_devops" not in inventario` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 5 | `play music music_office_motivated fadein 1.0` |
| 6 | `scene bg escritorio_interior_manha_ocupado` |
| 11 | `play sound "audio/effects/ambiente_reuniao.ogg"` |
| 14 | `show developer_management serious at left_zoom` |
| 19 | `show developer_quality positive at right_zoom` |
| 37 | `show developer_quality positive at right_zoom` |
| 41 | `show developer_quality thinking at right_zoom` |
| 50 | `show developer_test confident at right_zoom` |
| 54 | `show developer_test thinking at right_zoom` |
| 63 | `show developer_project positive at right_zoom` |
| 67 | `show developer_project serious at right_zoom` |
| 72 | `show developer_security serious at right_zoom` |
| 75 | `show developer_project serious at left_zoom` |
| 84 | `play sound "audio/effects/xicara_cafe.ogg"` |
| 85 | `scene bg empresa_cafe_tarde` |
| 88 | `show developer_ai positive at left_zoom` |
| 90 | `show developer_quality positive at right_zoom2` |
| 92 | `show developer_test enthusiastic at center_zoom` |
| 101 | `scene bg escritorio_interior_tarde_ocupado` |
| 107 | `show developer_coding serious at left_zoom` |
| 108 | `show developer_project thinking at right_zoom` |
| 111 | `show developer_ai positive at center_zoom` |
| 118 | `show developer_coding positive at left_zoom` |
| 122 | `show developer_project positive at right_zoom` |
| 126 | `show developer_ai enthusiastic at center_zoom` |
| 137 | `show item celular as celular_deploy at objeto_detalhe` |
| 142 | `show developer_requirements positive at left_zoom` |
| 150 | `scene bg escritorio_interior_tarde_ocupado` |
| 155 | `show developer_test thinking at left_zoom` |
| 162 | `show developer_coding positive at left_zoom` |
| 168 | `show developer_ai positive at center_zoom` |
| 169 | `show developer_project positive at right_zoom` |
| 177 | `show developer_quality positive at right_zoom` |
| 186 | `show developer_coding serious at left_zoom` |
| 188 | `show developer_test enthusiastic at right_zoom` |
| 196 | `$ rw_audio_direct("celebracao")` |
| 200 | `play sound "audio/effects/aplausos.ogg"` |
| 201 | `show developer_coding neutral at left_zoom_2` |
| 202 | `show developer_management thinking at left_zoom` |
| 203 | `show developer_quality positive at right_zoom` |
| 204 | `show developer_test positive at center_zoom` |
| 205 | `show developer_ai positive at right_zoom2` |
| 216 | `scene bg escritorio_interior_noite` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 138 | `scene_20_deploy_final` | `call chamada_recebida_entrada("doutora_1") from _feedback_scene_20_deploy_final_140` |

</details>

<!-- story-docs:end -->
<a id="cena-21"></a>

### Semana 8 · Apresentação e avaliação

O painel incorpora a revisão demonstrada e informa resultados e pendências. O acordo da arquitetura e a proximidade da equipe retornam em falas próprias.

Fonte: [game/story/act5_implementacao/scene_21_avaliacao_final.rpy](../../game/story/act5_implementacao/scene_21_avaliacao_final.rpy).

<!-- story-docs:begin game/story/act5_implementacao/scene_21_avaliacao_final.rpy -->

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
| 72 | `scene_21_avaliacao_final` | `if "docker" in inventario or "badge_devops" in inventario` |
| 75 | `scene_21_avaliacao_final` | `elif "badge_team_work" in inventario` |
| 78 | `scene_21_avaliacao_final` | `else` |
| 82 | `scene_21_avaliacao_final` | `if _sa_avaliacao["status"] == "consistente"` |
| 85 | `scene_21_avaliacao_final` | `elif _sa_avaliacao["status"] == "revisao"` |
| 88 | `scene_21_avaliacao_final` | `elif _sa_avaliacao["status"] == "pendente"` |
| 91 | `scene_21_avaliacao_final` | `else` |
| 96 | `scene_21_avaliacao_final` | `if s14_acordo_escopo == "base_primeiro"` |
| 98 | `scene_21_avaliacao_final` | `elif s14_acordo_escopo == "investigar_agora"` |
| 101 | `scene_21_avaliacao_final` | `if resultado_tech == "DevOps"` |
| 103 | `scene_21_avaliacao_final` | `if _sa_avaliacao["status"] == "consistente"` |
| 105 | `scene_21_avaliacao_final` | `else` |
| 107 | `scene_21_avaliacao_final` | `elif resultado_tech == "Teamwork"` |
| 110 | `scene_21_avaliacao_final` | `else` |
| 111 | `scene_21_avaliacao_final` | `if _sa_avaliacao["status"] == "consistente"` |
| 113 | `scene_21_avaliacao_final` | `else` |
| 119 | `scene_21_avaliacao_final` | `if projeto_relacoes("saude")["proxima"]` |
| 121 | `scene_21_avaliacao_final` | `else` |
| 129 | `scene_21_avaliacao_final` | `if _sa_fecho["nivel"] == "propria"` |
| 131 | `scene_21_avaliacao_final` | `elif _sa_fecho["nivel"] == "com_ajuda"` |
| 133 | `scene_21_avaliacao_final` | `else` |
| 141 | `scene_21_avaliacao_final` | `if projeto_relacoes("saude")["proxima"]` |
| 145 | `scene_21_avaliacao_final` | `if amizade_total >= 50` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 6 | `play music music_home_reflecting fadein 1.0` |
| 8 | `scene bg escritorio_interior_manha_ocupado` |
| 15 | `show developer_management serious at left_zoom` |
| 23 | `show developer_requirements thinking at right_zoom2` |
| 37 | `scene bg transito_tarde` |
| 40 | `play sound "audio/effects/bus.ogg"` |
| 44 | `call cenario_chegada("instituto", forcar=True) from _cn_avaliacao_instituto` |
| 46 | `play sound "audio/effects/passos.ogg"` |
| 50 | `scene bg escritorio_medica` |
| 53 | `show developer_requirements enthusiastic at left_zoom` |
| 54 | `$ cg_mostrar("s6")` |
| 57 | `show doutora_1 positive at right_zoom` |
| 58 | `show doutora_2 neutral at right_zoom2` |
| 128 | `show developer_requirements positive at left_zoom` |
| 137 | `show developer_coding positive at left_zoom_2` |
| 139 | `show developer_test positive at center_zoom` |
| 147 | `show developer_management enthusiastic at center_zoom` |
| 152 | `play sound "audio/effects/aplausos.ogg"` |
| 156 | `scene bg transito_tarde` |
| 160 | `scene expression interior_exploracao_fundo("quarto") as bg` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 34 | `scene_21_avaliacao_final` | `call im_intermissao(8) from _im_saude_s8` |
| 44 | `scene_21_avaliacao_final` | `call cenario_chegada("instituto", forcar=True) from _cn_avaliacao_instituto` |
| 65 | `scene_21_avaliacao_final` | `call screen projeto_painel("saude", em_cena=True, publicar=True)` |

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
| `im_saude_fio_developer_requirements_1` · linha 88 | Perguntar por que a dor importa num requisito | Resposta: developer_requirements "Porque é a dor que decide a prioridade. 'Instabilidade' vai para o fim da fila. 'Perdi tudo de novo' não espera." |
| `im_saude_fio_developer_requirements_1` · linha 91 | Perguntar se copiar tudo não toma tempo demais | Resposta: developer_requirements "Cinco minutos na hora. Economiza uma semana quando alguém pergunta: 'mas foi isso mesmo que pediram?'" |
| `im_saude_fio_developer_requirements_2` · linha 111 | Perguntar como ela tirava o requisito disso | Resposta: developer_requirements "Com uma pergunta só: 'o que você estava tentando fazer?'. A resposta quase nunca é sobre a tela vermelha." |
| `im_saude_fio_developer_requirements_2` · linha 114 | Perguntar se ela sente falta do suporte | Resposta: developer_requirements "Da pressa, não. Das pessoas, um pouco. Lá eu ouvia a reclamação antes de ela virar documento." |
| `im_saude_fio_developer_requirements_3` · linha 131 | Perguntar se a pessoa não fica chateada mesmo assim | Resposta: developer_requirements "Às vezes fica. Mas fica chateada com a escolha, não comigo. E a escolha é dela, como deve ser." |
| `im_saude_fio_developer_requirements_3` · linha 134 | Perguntar o que ela faz quando a pessoa quer tudo | Resposta: developer_requirements "Coloco tudo numa lista, na ordem que ela disser. A linha de corte aparece sozinha. Ninguém discute com uma lista que ela mesma montou." |
| `im_saude_fio_developer_ai_1` · linha 153 | Perguntar de onde viriam esses dados | Resposta: developer_ai "Do app, do prontuário... Bom, do prontuário que a gente ainda vai construir. Do app que ainda não manda nada." |
| `im_saude_fio_developer_ai_1` · linha 156 | Perguntar se os pacientes concordariam com isso | Resposta: developer_ai "Consentimento. Pois é. Ninguém assinou nada dizendo que o sono dele pode virar alerta." |
| `im_saude_fio_developer_ai_2` · linha 176 | Perguntar o que estava errado na frase | Resposta: developer_ai "Rápido para quem? Fazendo o quê? Em quantos segundos? Ninguém consegue testar 'rápido'." |
| `im_saude_fio_developer_ai_2` · linha 179 | Perguntar se ele desistiu da IA por isso | Resposta: developer_ai "Não! Só mudei a pergunta. Quando eu pedi 'aponte as palavras que não dá para medir', ela achou na hora." |
| `im_saude_fio_developer_ai_3` · linha 194 | Perguntar o que o outro time fez de diferente | Resposta: developer_ai "Eles começaram pela dor de uma pessoa de verdade, com nome e história. Em três minutos, o júri entendeu para que servia." |
| `im_saude_fio_developer_ai_3` · linha 197 | Dizer que funcionar melhor devia contar mais | Resposta: developer_ai "Eu também achava. Mas, se ninguém entende para que serve, ninguém chega a ver que funciona." |
| `im_saude_fio_developer_coding_1` · linha 217 | Perguntar o que risoto tem a ver com código | Resposta: developer_coding "Tudo. Revisão de código é igual. Se alguém me manda duas mil linhas de uma vez, eu não reviso. Eu passo o olho e aprovo." |
| `im_saude_fio_developer_coding_1` · linha 220 | Dizer que nunca teve paciência para cozinhar | Resposta: developer_coding "Então você vai sofrer com revisão. Brincadeira. Mais ou menos. Revisão também é de concha em concha." |
| `im_saude_fio_developer_coding_2` · linha 241 | Perguntar o que mudou depois disso | Resposta: developer_coding "Deploy de manhã, com gente acordada, e um jeito testado de desfazer. Parece óbvio. Só ficou óbvio depois." |
| `im_saude_fio_developer_coding_2` · linha 244 | Perguntar se ele ficou com medo de deploy | Resposta: developer_coding "Medo, não. Respeito. Deploy é a hora em que o código encontra gente de verdade." |
| `im_saude_fio_developer_coding_3` · linha 259 | Perguntar o que ele faz diferente hoje | Resposta: developer_coding "Todo comentário meu tem um motivo. 'Troca esse nome, porque ninguém vai saber que x é a idade do paciente.'" |
| `im_saude_fio_developer_coding_3` · linha 262 | Dizer que essa conversa deve ter custado | Resposta: developer_coding "Custou. Ainda custa. Mas eu prefiro contar a repetir." |
| `im_saude_fio_developer_management_1` · linha 282 | Perguntar como ele decide hoje | Resposta: developer_management "Pergunto antes. Para quem entende do assunto, não para quem fala mais alto. Depois eu decido e assumo." |
| `im_saude_fio_developer_management_1` · linha 285 | Perguntar se ainda se sente inseguro | Resposta: developer_management "Toda semana. A diferença é que hoje eu não escondo. Insegurança escondida vira decisão ruim." |
| `im_saude_fio_developer_management_2` · linha 301 | Perguntar se isso não deixa a equipe mais lenta | Resposta: developer_management "Parece. Mas faz as coisas terminarem. Quando eu deixava cada um com seis, tinha trinta cartões em andamento e nenhum pronto na sexta." |
| `im_saude_fio_developer_management_2` · linha 304 | Perguntar o que acontece quando chega algo urgente | Resposta: developer_management "Alguém para um cartão e escreve por quê. Urgência que não tira nada do lugar não é urgência, é acúmulo." |
| `im_saude_fio_developer_management_3` · linha 320 | Perguntar o que ele responde para a diretoria | Resposta: developer_management "Números. O que está pronto, o que falta, quanto a equipe entrega por semana. Contra número, a ansiedade diminui." |
| `im_saude_fio_developer_management_3` · linha 323 | Perguntar quem protege o próprio gerente | Resposta: developer_management "Boa pergunta. Corrida no domingo, e uma colega de outra empresa que escuta minhas reclamações. Recomendo as duas." |
| `im_saude_fio_developer_quality_1` · linha 341 | Perguntar por que ela trocou a sala de aula pelo software | Resposta: developer_quality "Um sistema de notas da escola fechou a média errada da turma inteira. Fui eu que achei o erro. Gostei de achar." |
| `im_saude_fio_developer_quality_1` · linha 344 | Perguntar se ela ainda pensa como professora | Resposta: developer_quality "O tempo todo. Toda vez que alguém diz 'era óbvio', eu penso: óbvio para quem?" |
| `im_saude_fio_developer_quality_2` · linha 366 | Perguntar como ninguém percebeu por dois anos | Resposta: developer_quality "Porque ninguém testou uma data impossível. Todo mundo testou o que esperava que o usuário digitasse." |
| `im_saude_fio_developer_quality_2` · linha 369 | Perguntar como ela achou o erro | Resposta: developer_quality "Lendo a regra de data. Ela dizia 'dia entre 1 e 31'. Só isso. Mais nada." |
| `im_saude_fio_developer_quality_3` · linha 386 | Perguntar o que ela faz nas reuniões do começo | Resposta: developer_quality "Uma pergunta só, repetida: 'como a gente vai saber que isso está certo?'. Se ninguém sabe responder, o requisito ainda não está pronto." |
| `im_saude_fio_developer_quality_3` · linha 389 | Perguntar se a equipe estranhou no começo | Resposta: developer_quality "Estranhou. Até o primeiro mês sem bug grave em produção. Depois, começaram a me chamar." |
| `im_saude_fio_developer_project_1` · linha 406 | Perguntar o que é o tridente | Resposta: developer_project "'Muitos'. Um paciente, muitos atendimentos." |
| `im_saude_fio_developer_project_1` · linha 409 | Perguntar por que só duas caixas | Resposta: developer_project "Porque é o que importa primeiro. O resto vem pendurado nelas." |
| `im_saude_fio_developer_project_2` · linha 426 | Responder que troca pelo valor novo | Resposta: developer_project "É o que quase todo sistema faz. E é o erro." |
| `im_saude_fio_developer_project_2` · linha 429 | Responder que guarda os dois | Resposta: developer_project "Isso. Guarda os dois, com data e com quem mudou." |
| `im_saude_fio_developer_project_3` · linha 445 | Perguntar se ele joga muito | Resposta: developer_project "Jogava. Campeonato, na adolescência. Hoje é só uma partida por semana, por correspondência." |
| `im_saude_fio_developer_project_3` · linha 447 | Perguntar de quem é a vez | Resposta: developer_project "Minha. Há três dias." |
| `im_saude_fio_developer_security_1` · linha 472 | Perguntar o que devia ter sido feito | Resposta: developer_security "Primeiro isolar e copiar tudo. Depois investigar. Só no fim, limpar. A ordem importa." |
| `im_saude_fio_developer_security_1` · linha 475 | Perguntar se a invasão se repetiu | Resposta: developer_security "Três semanas depois. Pelo mesmo lugar." |
| `im_saude_fio_developer_security_2` · linha 490 | Perguntar se dá para comparar com o trabalho dele | Resposta: developer_security "Dá. Permissão de acesso cresce igual. Alguém precisa de acesso por uma semana, e ninguém tira depois." |
| `im_saude_fio_developer_security_2` · linha 493 | Perguntar se ele não fica com pena de cortar | Resposta: developer_security "No começo, sim. Mas o galho que eu não corto rouba força do resto. Com acesso esquecido é a mesma coisa." |
| `im_saude_fio_developer_security_3` · linha 511 | Perguntar o que ele aprendeu com as ligações | Resposta: developer_security "Que dado tem voz. Uma senhora me perguntou se o patrão dela ia ver. Eu não sabia responder." |
| `im_saude_fio_developer_security_3` · linha 514 | Perguntar o que mudou na empresa depois | Resposta: developer_security "Planilha de paciente parou de sair por e-mail. Devia ter sido sempre assim." |
| `im_saude_fio_developer_test_1` · linha 530 | Perguntar como se acha caso de teste correndo | Resposta: developer_test "Correndo a cabeça fica solta. Aí eu imagino alguém usando o sistema e penso no contrário do que essa pessoa devia fazer." |
| `im_saude_fio_developer_test_1` · linha 533 | Perguntar se ele não prefere dormir mais | Resposta: developer_test "Prefiro! Mas o meu cérebro pensa melhor depois do quinto quilômetro. Antes disso é só sofrimento." |
| `im_saude_fio_developer_test_2` · linha 552 | Perguntar como eles recuperaram | Resposta: developer_test "Backup da noite anterior. Perdemos meio dia de cadastros. Eu liguei para cada pessoa que tinha cadastrado alguma coisa." |
| `im_saude_fio_developer_test_2` · linha 555 | Perguntar se ele levou bronca | Resposta: developer_test "O chefe só perguntou: 'o que a gente muda para isso não acontecer de novo?'. Foi pior que bronca." |
| `im_saude_fio_developer_test_3` · linha 571 | Perguntar se alguém de verdade faria isso | Resposta: developer_test "Faria! Não de propósito. A pessoa cola o que estava na área de transferência. O gato pisa no teclado." |
| `im_saude_fio_developer_test_3` · linha 574 | Perguntar se ele não está procurando problema | Resposta: developer_test "Estou! É exatamente isso. Melhor eu achar agora do que a médica achar com o paciente na frente dela." |
| `im_saude_fio_doutora_2_1` · linha 595 | Perguntar se ele chegou a saber que ela virou médica por isso | Resposta: doutora_2 "Soube. Foi na minha formatura, sem cigarro no bolso. Chorou mais que eu." |
| `im_saude_fio_doutora_2_1` · linha 597 | Perguntar o que aquela enfermeira fazia de especial | Resposta: doutora_2 "Não esquecia dele. Só isso. Parece pouco. Para quem está tentando parar, é quase tudo." |
| `im_saude_fio_doutora_2_2` · linha 612 | Perguntar como ela faz para não esquecer hoje | Resposta: doutora_2 "Post-it no monitor. Lembrete no celular. E sorte. A sorte é a parte que me preocupa." |
| `im_saude_fio_doutora_2_2` · linha 614 | Perguntar se foi por isso que ela pediu notificações | Resposta: doutora_2 "Foi. A [NOME_DOUTORA_1] acha que é pressa minha. É cansaço. Cansaço não lembra de nada." |
| `im_saude_fio_doutora_2_3` · linha 631 | Perguntar como ele se virava | Resposta: doutora_2 "Pedia para a recepção ler a lista para ele. Todo dia. Ele nunca reclamou. A gente é que demorou a perceber." |
| `im_saude_fio_doutora_2_3` · linha 633 | Perguntar o que ela gostaria no lugar | Resposta: doutora_2 "Uma palavra do lado do nome. 'Atrasado'. 'Exame pendente'. A cor pode continuar, mas não pode ser a única coisa." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 19 | `` | `for sem in store.im_feitas.get("saude", {}).values()` |
| 27 | `` | `if n <= 3 and renpy.has_label(fio)` |
| 30 | `` | `if renpy.has_label(papo)` |
| 647 | `im_saude_descansar_cafe` | `if im_semana_atual == 4` |
| 650 | `im_saude_descansar_cafe` | `if energia_cansaco()` |
| 657 | `im_saude_descansar_praca` | `if im_semana_atual == 4` |
| 660 | `im_saude_descansar_praca` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 80 | `show developer_requirements neutral at center_zoom` |
| 84 | `show developer_requirements thinking` |
| 89 | `show developer_requirements serious` |
| 92 | `show developer_requirements positive` |
| 94 | `show developer_requirements neutral` |
| 103 | `show developer_requirements campo_neutral at center_zoom` |
| 107 | `show developer_requirements campo_thinking` |
| 112 | `show developer_requirements campo_neutral` |
| 115 | `show developer_requirements campo_neutral` |
| 117 | `show developer_requirements campo_positive` |
| 124 | `show developer_requirements serious at center_zoom` |
| 128 | `show developer_requirements thinking` |
| 132 | `show developer_requirements neutral` |
| 135 | `show developer_requirements neutral` |
| 137 | `show developer_requirements positive` |
| 148 | `show developer_ai positive at center_zoom` |
| 154 | `show developer_ai thinking` |
| 157 | `show developer_ai thinking` |
| 159 | `show developer_ai concentrated` |
| 162 | `show developer_ai positive` |
| 169 | `show developer_ai retorno at center_zoom` |
| 173 | `show developer_ai retorno_thinking` |
| 177 | `show developer_ai retorno_thinking` |
| 180 | `show developer_ai retorno_positive` |
| 182 | `show developer_ai retorno_positive` |
| 190 | `show developer_ai thinking at center_zoom` |
| 195 | `show developer_ai concentrated` |
| 198 | `show developer_ai concentrated` |
| 200 | `show developer_ai positive` |
| 213 | `show developer_coding neutral at center_zoom` |
| 218 | `show developer_coding thinking` |
| 221 | `show developer_coding thinking` |
| 223 | `show developer_coding serious` |
| 226 | `show developer_coding neutral` |
| 233 | `show developer_coding retorno at center_zoom` |
| 237 | `show developer_coding retorno_thinking` |
| 242 | `show developer_coding retorno_positive` |
| 245 | `show developer_coding retorno_thinking` |
| 247 | `show developer_coding retorno_positive` |
| 254 | `show developer_coding thinking at center_zoom` |
| 260 | `show developer_coding serious` |
| 263 | `show developer_coding serious` |
| 266 | `show developer_coding neutral` |
| 277 | `show developer_management thinking at center_zoom` |
| 283 | `show developer_management serious` |
| 286 | `show developer_management serious` |
| 289 | `show developer_management thinking` |
| 296 | `show developer_management retorno at center_zoom` |
| 302 | `show developer_management retorno_thinking` |
| 305 | `show developer_management retorno_thinking` |
| 308 | `show developer_management retorno_positive` |
| 315 | `show developer_management thinking at center_zoom` |
| 321 | `show developer_management serious` |
| 324 | `show developer_management serious` |
| 337 | `show developer_quality positive at center_zoom` |
| 342 | `show developer_quality thinking` |
| 345 | `show developer_quality thinking` |
| 347 | `show developer_quality serious` |
| 349 | `show developer_quality positive` |
| 357 | `show developer_quality retorno at center_zoom` |
| 363 | `show developer_quality retorno_thinking` |
| 367 | `show developer_quality retorno_thinking` |
| 370 | `show developer_quality retorno_thinking` |
| 373 | `show developer_quality retorno_positive` |
| 380 | `show developer_quality serious at center_zoom` |
| 383 | `show developer_quality thinking` |
| 387 | `show developer_quality serious` |
| 390 | `show developer_quality positive` |
| 402 | `show developer_project thinking at center_zoom` |
| 407 | `show developer_project confident` |
| 410 | `show developer_project confident` |
| 422 | `show developer_project retorno at center_zoom` |
| 427 | `show developer_project retorno_thinking` |
| 430 | `show developer_project retorno_positive` |
| 432 | `show developer_project retorno_positive` |
| 442 | `show developer_project thinking at center_zoom` |
| 448 | `show developer_project confident` |
| 451 | `show developer_project serious` |
| 464 | `show developer_security serious at center_zoom` |
| 468 | `show developer_security thinking` |
| 473 | `show developer_security serious` |
| 476 | `show developer_security serious` |
| 484 | `show developer_security retorno at center_zoom` |
| 491 | `show developer_security retorno_thinking` |
| 494 | `show developer_security retorno_thinking` |
| 497 | `show developer_security retorno_positive` |
| 504 | `show developer_security serious at center_zoom` |
| 507 | `show developer_security thinking` |
| 512 | `show developer_security serious` |
| 515 | `show developer_security serious` |
| 527 | `show developer_test enthusiastic at center_zoom` |
| 531 | `show developer_test confident` |
| 534 | `show developer_test confident` |
| 536 | `show developer_test thinking` |
| 539 | `show developer_test enthusiastic` |
| 546 | `show developer_test serious at center_zoom` |
| 549 | `show developer_test thinking` |
| 553 | `show developer_test serious` |
| 556 | `show developer_test serious` |
| 559 | `show developer_test confident` |
| 566 | `show developer_test retorno at center_zoom` |
| 572 | `show developer_test retorno_thinking` |
| 575 | `show developer_test retorno_positive` |
| 577 | `show developer_test retorno_positive` |
| 589 | `show doutora_2 neutral at center_zoom` |
| 592 | `show doutora_2 positive at center_zoom` |
| 599 | `show doutora_2 serious at center_zoom` |
| 607 | `show doutora_2 neutral at center_zoom` |
| 616 | `show doutora_2 serious at center_zoom` |
| 624 | `show doutora_2 retorno at center_zoom` |
| 627 | `show doutora_2 retorno_thinking` |
| 636 | `show doutora_2 retorno_positive` |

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
| 97 | `im_saude_fio_developer_requirements_1` | `call objeto_devolver_caneta("developer_requirements") from _objeto_caneta_saude_volta` |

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
| 148 | `im_saude_mentoria_4` | `if energia_cansaco()` |
| 183 | `im_saude_mentoria_5` | `if im_semana_atual >= 8` |
| 186 | `im_saude_mentoria_5` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 15 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 31 | `show doutora_2 serious at clinica_enquadramento(right_zoom)` |
| 45 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 50 | `show expression npc_sprite("saude_npc_ivo", "positive") as saude_npc_ivo at left_zoom` |
| 55 | `show expression npc_sprite("saude_npc_ivo", "thinking") as saude_npc_ivo` |
| 61 | `show expression npc_sprite("saude_npc_ivo", "neutral") as saude_npc_ivo` |
| 75 | `show doutora_2 serious at clinica_enquadramento(right_zoom)` |
| 87 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 98 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 111 | `show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at clinica_recepcionista()` |
| 113 | `show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao` |
| 115 | `show doutora_2 serious at clinica_enquadramento(right_zoom)` |
| 120 | `show doutora_2 serious at right_zoom` |
| 135 | `show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at left_zoom` |
| 146 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 161 | `show doutora_2 thinking at clinica_enquadramento(right_zoom)` |
| 172 | `show doutora_2 positive at clinica_enquadramento(right_zoom)` |
| 181 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 196 | `show expression npc_sprite("saude_npc_celia", "thinking") as saude_npc_celia at left_zoom` |
| 199 | `show expression npc_sprite("saude_npc_celia", "thinking") as saude_npc_celia` |
| 203 | `show expression npc_sprite("saude_npc_celia", "thinking") as saude_npc_celia` |
| 206 | `show expression npc_sprite("saude_npc_celia", "neutral") as saude_npc_celia` |
| 209 | `show expression npc_sprite("saude_npc_celia", "positive") as saude_npc_celia` |
| 212 | `show expression npc_sprite("saude_npc_celia", "positive") as saude_npc_celia` |
| 217 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 222 | `show doutora_2 positive at clinica_enquadramento(right_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 64 | `im_saude_mentoria_2` | `call convivencia_trocar_contato("saude_npc_ivo")` |
| 137 | `im_saude_mentoria_3` | `call convivencia_trocar_contato("saude_npc_recepcao")` |
| 214 | `im_saude_mentoria_5` | `call convivencia_trocar_contato("saude_npc_celia")` |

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
| `im_saude_retorno_ivo` · linha 13 | Dizer que uma consulta não substitui as anteriores | Resposta: saude_npc_ivo "Isso. O que eu contei naquele dia não apaga o resto. Nem dá para adivinhar como estou hoje só olhando um número antigo." |
| `im_saude_retorno_ivo` · linha 16 | Perguntar o que ele gostaria de não ter que repetir | Resposta: saude_npc_ivo "O que já contei e ficou na outra folha. Agora, o que mudou, eu quero contar. São coisas diferentes." |
| `im_saude_retorno_celia` · linha 48 | Perguntar o que alguém usando pela primeira vez precisaria ver | Resposta: saude_npc_celia "Um botão que apareça. Não um que só aparece para quem sabe o segredo." |
| `im_saude_retorno_celia` · linha 51 | Perguntar se conhecer o caminho resolveu a letra pequena | Resposta: saude_npc_celia "Não. Lembrar onde fica não aumenta a letra. Continuo afastando e trazendo para perto." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 3 | `im_saude_retorno_ivo` | `if not npc_retorno_disponivel("saude_npc_ivo")` |
| 23 | `im_saude_retorno_ivo` | `if energia_cansaco()` |
| 36 | `im_saude_retorno_celia` | `if not npc_retorno_disponivel("saude_npc_celia")` |
| 57 | `im_saude_retorno_celia` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 5 | `show saude_npc_ivo retorno_neutral at left_zoom` |
| 9 | `show saude_npc_ivo retorno_positive` |
| 14 | `show saude_npc_ivo retorno_neutral` |
| 17 | `show saude_npc_ivo retorno_thinking` |
| 19 | `show saude_npc_ivo retorno_thinking` |
| 25 | `show saude_npc_ivo retorno_positive` |
| 38 | `show saude_npc_celia retorno_neutral at left_zoom` |
| 43 | `show saude_npc_celia retorno_thinking` |
| 49 | `show saude_npc_celia retorno_thinking` |
| 52 | `show saude_npc_celia retorno_thinking` |
| 54 | `show saude_npc_celia retorno_neutral` |
| 59 | `show saude_npc_celia retorno_positive` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 31 | `im_saude_retorno_ivo` | `call convivencia_trocar_contato("saude_npc_ivo")` |
| 65 | `im_saude_retorno_celia` | `call convivencia_trocar_contato("saude_npc_celia")` |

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
| 10 | `show developer_requirements positive at center_zoom` |
| 13 | `show developer_requirements thinking` |
| 16 | `show developer_requirements neutral` |
| 18 | `show developer_requirements positive` |
| 26 | `show developer_management thinking at center_zoom` |
| 30 | `show developer_management serious` |
| 36 | `show developer_management thinking` |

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
| `im_saude_s2_ajudar_developer_coding` · linha 33 | Tentar rodar o projeto do zero, seguindo só o que escreveu | Resposta: "{i}Você abre uma pasta vazia e segue o próprio texto. Trava na segunda linha: que dependências? Instaladas onde?{/i}" |
| `im_saude_s2_ajudar_developer_coding` · linha 36 | Pedir para [NOME_DEVELOPER_CODING] rodar do zero enquanto você anota cada passo | Resposta: "{i}Ele apaga a pasta, clona tudo de novo e vai devagar. Você anota cada passo, até o que parece bobo.{/i}" |
| `im_saude_s2_observar_ambulatorio` · linha 92 | Perguntar à Sônia o que acontece com esses papéis | Resposta: saude_npc_recepcao "Quando dá, eu cadastro no fim do dia. Quando não dá... eles ficam aí. Uns caem atrás da mesa." |
| `im_saude_s2_observar_ambulatorio` · linha 95 | Só observar e anotar | Resposta: "{i}Você anota sem interromper. Sônia tira o papel mais antigo, olha, suspira e prende de novo no mesmo lugar.{/i}" |
| `im_saude_s2_conversar_doutora_1` · linha 123 | Perguntar se ela descobriu quem mudou o dado | Resposta: doutora_1 "Nunca. E, sinceramente, isso é o que menos importa." |
| `im_saude_s2_conversar_doutora_1` · linha 125 | Perguntar o que teria ajudado naquele dia | Resposta: doutora_1 "Uma linha. Uma só. 'Este campo mudou de 12 para 21, em tal dia, a partir de tal tela.' Eu teria resolvido em dez minutos." |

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
| 20 | `show developer_coding neutral at center_zoom` |
| 24 | `show developer_coding thinking` |
| 28 | `show developer_coding serious` |
| 41 | `show developer_coding thinking` |
| 44 | `show developer_coding neutral` |
| 49 | `show developer_coding thinking` |
| 58 | `show developer_project thinking at center_zoom` |
| 63 | `show developer_project serious` |
| 78 | `show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao at clinica_recepcionista()` |
| 83 | `show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao` |
| 87 | `show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao` |
| 93 | `show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao` |
| 97 | `show doutora_2 neutral at clinica_enquadramento(center_zoom)` |
| 100 | `show doutora_2 serious at clinica_enquadramento(center_zoom)` |
| 107 | `show expression npc_sprite("saude_npc_recepcao", "positive") as saude_npc_recepcao` |
| 116 | `show doutora_1 neutral at clinica_enquadramento(center_zoom)` |
| 119 | `show doutora_1 serious at clinica_enquadramento(center_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 110 | `im_saude_s2_observar_ambulatorio` | `call convivencia_trocar_contato("saude_npc_recepcao")` |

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
| `im_saude_s3_ajudar_developer_management` · linha 26 | Arriscar: uma semana | Resposta: developer_management "Talvez. Ou três. Ninguém sabe, porque ninguém sabe o que tem dentro dele." |
| `im_saude_s3_ajudar_developer_management` · linha 28 | Dizer que não dá para saber do jeito que está | Resposta: developer_management "Exato. Quando ninguém consegue estimar, o cartão está grande demais." |
| `im_saude_s3_observar_ambulatorio` · linha 90 | Anotar as respostas que mudaram | Resposta: "{i}Você anota: na segunda vez, os cigarros por dia caíram de vinte para quinze. Pressa? Vergonha? O dado que fica no sistema é o da segunda vez.{/i}" |
| `im_saude_s3_observar_ambulatorio` · linha 92 | Anotar quanto tempo levou para refazer | Resposta: "{i}Você cronometra: onze minutos para refazer o que tinha levado quinze. Com a sala de espera cheia.{/i}" |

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
| 19 | `show developer_management serious at center_zoom` |
| 23 | `show developer_management thinking` |
| 36 | `show developer_management serious` |
| 44 | `show developer_management thinking` |
| 54 | `show developer_requirements thinking at center_zoom` |
| 61 | `show developer_requirements neutral at center_zoom` |
| 64 | `show developer_requirements enthusiastic` |
| 74 | `show doutora_2 neutral at clinica_enquadramento(center_zoom)` |
| 83 | `show doutora_2 serious at clinica_enquadramento(center_zoom)` |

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
| `im_saude_s4_conversar_doutora_1` · linha 66 | Perguntar para que servem os números da pilha | Resposta: doutora_1 "Pesquisa do Instituto. Recaídas por mês, por faixa de idade, por estágio de motivação." |
| `im_saude_s4_conversar_doutora_1` · linha 69 | Comentar que copiar tudo à mão deve tomar muito tempo | Resposta: doutora_1 "Duas horas toda sexta. Oito horas por mês em que eu não atendo ninguém." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 17 | `im_saude_abertura_4` | `if energia_cansaco()` |
| 56 | `im_saude_s4_conversar_doutora_1` | `if s14_acordo_escopo == "base_primeiro"` |
| 58 | `im_saude_s4_conversar_doutora_1` | `elif s14_acordo_escopo == "investigar_agora"` |
| 60 | `im_saude_s4_conversar_doutora_1` | `else` |
| 157 | `im_saude_s4_observar_ambulatorio` | `if pista_tem("saude_p_autosave")` |
| 159 | `im_saude_s4_observar_ambulatorio` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 14 | `scene bg escritorio_interior_tarde_ocupado` |
| 25 | `show developer_security serious at right_zoom` |
| 30 | `show developer_security thinking` |
| 32 | `play sound "audio/effects/cell_vibration.ogg"` |
| 35 | `show developer_security serious` |
| 51 | `show doutora_1 retorno at clinica_enquadramento(right_zoom)` |
| 62 | `show doutora_1 retorno_thinking at clinica_enquadramento(right_zoom)` |
| 72 | `show doutora_1 retorno_positive` |
| 81 | `show developer_management thinking at left_zoom` |
| 82 | `show developer_project serious at right_zoom` |
| 90 | `show developer_management serious` |
| 105 | `show developer_test enthusiastic at right_zoom` |
| 111 | `show developer_test thinking` |
| 115 | `show developer_test confident` |
| 121 | `show developer_test serious` |
| 124 | `show developer_test enthusiastic` |
| 138 | `show doutora_1 neutral at clinica_enquadramento(right_zoom)` |
| 152 | `show doutora_1 serious at clinica_enquadramento(right_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 163 | `im_saude_s4_observar_ambulatorio` | `call interior_examinar("saude_ficha") from _interior_saude_ficha` |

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
| `im_saude_ajudar_developer_coding` · linha 46 | Perguntar se não é melhor desligar a rotina agora | Resposta: developer_coding "Com a entrega chegando, sem saber o que ela segura em pé? Nada de mexer no escuro." |
| `im_saude_ajudar_developer_coding` · linha 49 | Perguntar o que ele vai fazer com isso | Resposta: developer_coding "Anotar. Com o gráfico, a rotina e o horário. Do jeito que a gente achou, não do jeito que eu vou lembrar daqui a um mês." |
| `im_saude_s5_ajudar_developer_security` · linha 118 | Perguntar se isso não é caso de advertência | Resposta: developer_security "Se eu brigo com a recepção, amanhã ela pega outra senha. Se eu conserto o perfil, ela não precisa mais de senha nenhuma." |
| `im_saude_s5_ajudar_developer_security` · linha 120 | Perguntar o que ele vai fazer agora | Resposta: developer_security "Nada com pressa. Log a gente lê duas vezes antes de apontar para alguém." |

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
| 123 | `im_saude_s5_ajudar_developer_security` | `if pista_tem("saude_p_papeis")` |
| 127 | `im_saude_s5_ajudar_developer_security` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 23 | `show developer_coding serious at right_zoom` |
| 35 | `show developer_coding thinking` |
| 42 | `show developer_coding serious` |
| 53 | `show developer_coding neutral` |
| 64 | `show developer_coding thinking` |
| 69 | `show developer_coding neutral` |
| 78 | `show developer_requirements enthusiastic at left_zoom` |
| 85 | `show developer_requirements thinking` |
| 90 | `show developer_requirements enthusiastic` |
| 101 | `show developer_security thinking at right_zoom` |
| 113 | `show developer_security serious` |
| 144 | `show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at clinica_recepcionista()` |
| 147 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 151 | `show doutora_2 serious at clinica_enquadramento(right_zoom)` |
| 155 | `show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao` |
| 165 | `show expression npc_sprite("saude_npc_recepcao", "positive") as saude_npc_recepcao at clinica_recepcionista()` |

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
| `im_saude_s6_observar_ambulatorio` · linha 63 | Perguntar se esse erro aparece sempre | Resposta: doutora_2 "Esse número eu já decorei. Aparece para tudo: rede, senha, impressora." |
| `im_saude_s6_observar_ambulatorio` · linha 66 | Perguntar o que ela fazia nas outras vezes | Resposta: doutora_2 "Na dúvida, eu anoto no papel e digito de novo à noite. O papel é o meu botão de desfazer." |
| `im_saude_ajudar_developer_security` · linha 94 | Sugerir testar uma restauração agora | Resposta: developer_security "Restaurar o banco inteiro leva horas, e a homologação está ocupada com os testes de hoje." |
| `im_saude_ajudar_developer_security` · linha 97 | Perguntar o que poderia faltar numa cópia | Resposta: developer_security "Tudo o que ninguém lembrou de incluir. O backup copia o que mandaram copiar, não o que a gente precisa." |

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
| 26 | `show developer_project thinking at right_zoom` |
| 34 | `show developer_project serious` |
| 48 | `show doutora_2 neutral at clinica_enquadramento(right_zoom)` |
| 57 | `show doutora_2 serious at clinica_enquadramento(right_zoom)` |
| 80 | `show developer_security serious at right_zoom` |
| 87 | `show developer_security thinking` |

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
| `im_saude_s7_conversar_doutora_1` · linha 146 | O formulário se salva sozinho. Ninguém mais perde uma consulta pela metade. | Resposta: doutora_1 "Essa a [NOME_DOUTORA_2] vai contar com lágrimas nos olhos. Todo mundo aqui já perdeu um formulário." |
| `im_saude_s7_conversar_doutora_1` · linha 148 | Cada mudança num dado fica registrada: quem mudou, quando e o que era antes. | Resposta: doutora_1 "Essa é a minha. Dois dias conferindo ficha de papel por causa de um número. Nunca mais." |
| `im_saude_s7_conversar_doutora_1` · linha 150 | O sistema foi feito ouvindo vocês, então ele segue a rotina do ambulatório. | Resposta: doutora_1 "Bonito. Mas médica não se convence com 'ouvimos vocês'. Médica se convence com o que economiza tempo." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 13 | `im_saude_abertura_7` | `if any(d[0] == "hora extra" for d in im_registro_semana()["descontos"])` |
| 15 | `im_saude_abertura_7` | `if energia_cansaco()` |
| 41 | `im_saude_s7_ajudar_developer_test` | `if pista_tem("saude_p_memoria")` |
| 44 | `im_saude_s7_ajudar_developer_test` | `else` |
| 59 | `im_saude_s7_ajudar_developer_security` | `if pista_tem("saude_p_backup")` |
| 64 | `im_saude_s7_ajudar_developer_security` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 22 | `show developer_test thinking at right_zoom` |
| 30 | `show developer_test serious` |
| 37 | `show developer_test thinking` |
| 45 | `show developer_test confident` |
| 57 | `show developer_security serious at right_zoom` |
| 69 | `show developer_security thinking` |
| 75 | `show developer_security serious` |
| 88 | `show developer_management thinking at left_zoom` |
| 89 | `show developer_project serious at right_zoom` |
| 110 | `show doutora_1 neutral at right_zoom` |
| 123 | `show doutora_1 serious at right_zoom` |
| 128 | `show doutora_1 positive at right_zoom` |
| 138 | `show doutora_1 neutral at right_zoom` |
| 143 | `show doutora_1 thinking at right_zoom` |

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
| `im_saude_s8_conversar_developer_requirements` · linha 26 | Ouvir casos reais. Quase tudo de importante veio de alguém contando o que aconteceu. | Resposta: developer_requirements "A entrevista com as doutoras, lembra? O roteiro tinha um monte de perguntas, e o que salvou a gente foi uma história de plantão." |
| `im_saude_s8_conversar_developer_requirements` · linha 30 | Escrever o que dá para conferir. 'Rápido' e 'prático' não dizem nada até virarem número. | Resposta: developer_requirements "Essa me deixa orgulhosa. No começo, 'o cadastro deve ser prático' ia direto para o documento." |
| `im_saude_s8_conversar_developer_requirements` · linha 34 | Não fazer nada sozinho. Toda vez que travei, alguém do time já tinha passado por aquilo. | Resposta: developer_requirements "E toda vez que alguém do time travou, você estava por perto. Isso também conta." |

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
| 10 | `show developer_management serious at left_zoom` |
| 20 | `show developer_requirements neutral at left_zoom` |
| 27 | `show developer_requirements enthusiastic` |
| 31 | `show developer_requirements positive` |
| 35 | `show developer_requirements positive` |
| 38 | `show developer_requirements neutral` |
| 44 | `show developer_requirements enthusiastic` |
| 54 | `show doutora_2 positive at clinica_enquadramento(right_zoom)` |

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
| `sa_evo_comparar_fichas` · `if not _sa_cmp["intacto"]` · linha 67 | Deixar anotado como pendência. | Resposta: developer_test "Anotado. Na demonstração, isso aparece como o que ainda precisa ser corrigido." |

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
| 8 | `show developer_test thinking at right_zoom` |
| 36 | `show developer_test confident at right_zoom` |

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

## Fontes complementares

- [game/data/routes.rpy](../../game/data/routes.rpy) · produto, equipe, registros e conquistas.
- [game/data/intermissoes_saude.rpy](../../game/data/intermissoes_saude.rpy) · ações semanais e agenda.
- [game/logic/entrega_projeto.rpy](../../game/logic/entrega_projeto.rpy) e [game/logic/avaliacao_projeto.rpy](../../game/logic/avaliacao_projeto.rpy) · publicação e resultado do projeto.
- [game/data/audio_local.json](../../game/data/audio_local.json) e [game/logic/audio_local.rpy](../../game/logic/audio_local.rpy) · direção sonora contextual.
- [game/data/figurinos_integracao.rpy](../../game/data/figurinos_integracao.rpy) e [game/data/figurinos_expressoes.rpy](../../game/data/figurinos_expressoes.rpy) · composição de personagens.
- [Arco comum de Joice](joice.md) · [Favores](favores/README.md) · [Abertura e epílogo](abertura-e-epilogo.md)
