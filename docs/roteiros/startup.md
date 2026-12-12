# Startup — GranaGo

O aplicativo GranaGo ajuda universitários a acompanhar gastos. Um almoço duplicado e a impossibilidade de excluir com segurança revelam um problema de confiança no total. Ao longo de oito semanas, a equipe investiga, especifica, corrige, testa e lança uma versão antes do começo do semestre, chegando ao demo day da Aceleradora Maré.

**Entrada:** escolha da vaga em `scene_1_quarto`, com `chosen_job="startup"`. A abertura comum retorna à cadeia de [game/story/rota_startup/rota_startup.rpy](../../game/story/rota_startup/rota_startup.rpy).

## Elenco e relações

Tainá (`st_mentora`), Otávio (`st_techlead`), Davi (`st_mobile`) e Lorena (`st_qualidade`) compõem a equipe. Vinícius (`st_ceo`) e Bia (`st_estudante`) são stakeholders. Joana, Rayane e Ítalo participam do Clube das Testers em intermissões.

## Oito semanas, cena a cena

| Semana | Cena / label | Acontecimento |
|---|---|---|
| 1 | [Chegada](#cena-1) · `st_01_chegada` | Chegada ao casarão, apresentação da equipe e da cultura de trabalho da GranaGo. |
| 1 | [Reunião e ciclo](#cena-2) · `st_02_reuniao_ciclo` | Queixas de gasto duplicado e total sem confiança delimitam o MVP; comparação entre necessidade e funcionalidade vistosa. |
| 1 | [Retorno ? casa ? semana 1](#cena-3) · `st_03_casa_sem1` | Em casa, o protagonista encontra o gasto duplicado e registra o problema no próprio uso. |
| 2 | [Preparação](#cena-4) · `st_04_preparacao` | Roteiro de entrevista com perguntas abertas e exemplos para investigar o problema. |
| 2 | [Entrevista](#cena-5) · `st_05_entrevista` | Bia e Vinícius trazem experiência de uso, metas e conflitos; escuta e perguntas mudam o feedback. |
| 2 | [Classificação](#cena-6) · `st_06_classificacao` | Classificação de função, qualidade e ideia, com distratores e revisão orientada. |
| 2 | [Social](#cena-7) · `st_07_social` | Conversa social e café abrem interesses pessoais e vínculo com colegas. |
| 2 | [Retorno ? casa ? semana 2](#cena-8) · `st_08_casa_sem2` | Reflexão e registros da semana de elicitação. |
| 3 | [Histórias e critérios](#cena-9) · `st_09_historias` | Histórias, critérios e limites concretos de exclusão e cancelamento. |
| 3 | [Almoço](#cena-10) · `st_10_almoco` | Almoço com escolhas de companhia e conversa, separadas da avaliação técnica. |
| 3 | [Inspeção](#cena-11) · `st_11_inspecao` | Inspeção de ambiguidades, ausências e inconsistências; escrita livre de requisito e critério. |
| 3 | [Retorno ? casa ? semana 3](#cena-12) · `st_12_casa_sem3` | Retomada do texto e reflexão do processo de especificação. |
| 4 | [Arquitetura](#cena-13) · `st_13_arquitetura`, `st_13_negociacao` | Duplicação por sincronização, idempotência, dinheiro e negociação do Open Finance sem prometer antes de investigar. |
| 4 | [Comemoração](#cena-14) · `st_14_comemoracao` | Festa dos mil estudantes; contribuição e convivência não resolvem defeitos do produto. |
| 5 | [Gestão](#cena-15) · `st_15_gestao` | Plano com capacidade limitada, riscos de lojas e métricas que retratem uso real. |
| 6 | [Codificação](#cena-16) · `st_16_codificacao` | Escolha de abordagem, teste, PR pequeno e revisão. A oficina preserva configuração e evidência do app. |
| 7 | [Testes e segurança](#cena-17) · `st_17_testes_seguranca` | Carga do início do semestre, token, segurança e exclusão de conta: consequências retornam no lançamento. |
| 8 | [Lançamento](#cena-18) · `st_18_lancamento` | Liberação gradual, aprovação das lojas, pico do semestre e demo day. O histórico da oficina define resultado técnico; decisões anteriores mudam dificuldades narradas. |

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


**Escopo desta entrega:** A oficina demonstra cancelar, confirmar e desfazer exclusão na amostra de lançamentos, com total e conservação dos dados esperados. Não comprova sincronização, segurança financeira integral ou funcionamento das lojas. Proximidade da equipe exige soma de amizade ≥15; Joice e stakeholders não entram nessa soma.

## Percurso opcional da rota

As cenas abaixo ficam em `game/story/intermissoes/startup/`. Elas podem não ser vistas numa campanha: a escolha de atividade, presença, semana e custo determinam acesso. Os oito arquivos semanais incluem atividades diferentes, não oito eventos obrigatórios. As condições de cada opção estão no apêndice.

| Semana / apoio | Fonte | Labels oferecidos |
|---|---|---|
| mentoria | [game/story/intermissoes/startup/mentoria.rpy](../../game/story/intermissoes/startup/mentoria.rpy) | `im_startup_mentoria_1`, `im_startup_mentoria_2`, `im_startup_mentoria_3`, `im_startup_mentoria_4`, `im_startup_mentoria_5` |
| retornos_pessoas | [game/story/intermissoes/startup/retornos_pessoas.rpy](../../game/story/intermissoes/startup/retornos_pessoas.rpy) | `im_startup_retorno_italo` |
| s01 | [game/story/intermissoes/startup/s01.rpy](../../game/story/intermissoes/startup/s01.rpy) | `im_startup_abertura_1`, `im_startup_descansar_cafe`, `im_startup_descansar_terraco`, `im_startup_descansar_ponto`, `im_startup_s1_conversar_st_mobile`, `im_startup_s1_ajudar_st_mobile`, `im_startup_s1_conversar_st_techlead`, `im_startup_s1_conversar_st_mentora`, `im_startup_s1_estudar_sala_vidro`, `im_startup_s1_conversar_st_qualidade`, `im_startup_s1_conversar_st_ceo` |
| s02 | [game/story/intermissoes/startup/s02.rpy](../../game/story/intermissoes/startup/s02.rpy) | `im_startup_abertura_2`, `im_startup_s2_ajudar_st_techlead`, `im_startup_s2_conversar_st_techlead`, `im_startup_s2_conversar_st_mobile`, `im_startup_s2_conversar_st_ceo`, `im_startup_s2_estudar_sala_vidro`, `im_startup_s2_conversar_st_mentora`, `im_startup_s2_conversar_st_estudante`, `im_startup_s2_observar_bandejao`, `im_startup_s2_conversar_st_qualidade` |
| s03 | [game/story/intermissoes/startup/s03.rpy](../../game/story/intermissoes/startup/s03.rpy) | `im_startup_abertura_3`, `im_startup_s3_conversar_st_mobile`, `im_startup_s3_conversar_st_mentora`, `im_startup_s3_conversar_st_techlead`, `im_startup_s3_estudar_sala_vidro`, `im_startup_s3_conversar_st_ceo`, `im_startup_s3_conversar_st_estudante`, `im_startup_s3_observar_bandejao`, `im_startup_s3_conversar_st_qualidade` |
| s04 | [game/story/intermissoes/startup/s04.rpy](../../game/story/intermissoes/startup/s04.rpy) | `im_startup_abertura_4`, `im_startup_s4_conversar_st_mobile`, `im_startup_s4_conversar_st_ceo`, `im_startup_s4_conversar_st_mentora`, `im_startup_s4_estudar_sala_vidro`, `im_startup_s4_conversar_st_techlead`, `im_startup_s4_conversar_st_estudante`, `im_startup_s4_observar_bandejao`, `im_startup_s4_conversar_st_qualidade` |
| s05 | [game/story/intermissoes/startup/s05.rpy](../../game/story/intermissoes/startup/s05.rpy) | `im_startup_abertura_5`, `im_startup_s5_ajudar_st_techlead`, `im_startup_s5_conversar_st_techlead`, `im_startup_s5_ajudar_st_mobile`, `im_startup_s5_conversar_st_mobile`, `im_startup_s5_conversar_st_mentora`, `im_startup_s5_estudar_sala_vidro`, `im_startup_s5_conversar_st_ceo`, `im_startup_s5_conversar_st_estudante`, `im_startup_s5_observar_bandejao`, `im_startup_s5_conversar_st_qualidade` |
| s06 | [game/story/intermissoes/startup/s06.rpy](../../game/story/intermissoes/startup/s06.rpy) | `im_startup_abertura_6`, `im_startup_s6_ajudar_st_mobile`, `im_startup_s6_conversar_st_mobile`, `im_startup_s6_ajudar_st_techlead`, `im_startup_s6_conversar_st_techlead`, `im_startup_s6_estudar_sala_vidro`, `im_startup_s6_conversar_st_estudante`, `im_startup_s6_observar_cafe`, `im_startup_s6_conversar_st_mentora`, `im_startup_s6_conversar_st_qualidade`, `im_startup_s6_ajudar_st_ceo`, `im_startup_s6_conversar_st_ceo` |
| s07 | [game/story/intermissoes/startup/s07.rpy](../../game/story/intermissoes/startup/s07.rpy) | `im_startup_abertura_7`, `im_startup_s7_conversar_st_techlead`, `im_startup_s7_ajudar_st_mobile`, `im_startup_s7_conversar_st_mobile`, `im_startup_s7_estudar_sala_vidro`, `im_startup_s7_conversar_st_mentora`, `im_startup_s7_conversar_st_estudante`, `im_startup_s7_observar_bandejao`, `im_startup_s7_conversar_st_qualidade`, `im_startup_s7_ajudar_st_ceo`, `im_startup_s7_conversar_st_ceo` |
| s08 | [game/story/intermissoes/startup/s08.rpy](../../game/story/intermissoes/startup/s08.rpy) | `im_startup_abertura_8`, `im_startup_s8_conversar_st_mobile`, `im_startup_s8_conversar_st_techlead`, `im_startup_s8_conversar_st_mentora`, `im_startup_s8_conversar_st_estudante`, `im_startup_s8_observar_bandejao`, `im_startup_s8_conversar_st_qualidade`, `im_startup_s8_ajudar_st_ceo`, `im_startup_s8_conversar_st_ceo` |

## Índice de escolhas e recursos por cena

<a id="cena-1"></a>

### Semana 1 · Chegada

Chegada ao casarão, apresentação da equipe e da cultura de trabalho da GranaGo.

Fonte: [game/story/rota_startup/st_01_chegada.rpy](../../game/story/rota_startup/st_01_chegada.rpy).

<!-- story-docs:begin game/story/rota_startup/st_01_chegada.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_01_chegada` · linha 130 | As avaliações dos estudantes. Quero entender o que está dando errado. | `add_friendship_point("st_mentora", 1)` |
| `st_01_chegada` · linha 134 | O app em si. Quero ver como ele é construído. | `add_friendship_point("st_mobile", 1)` |
| `st_01_chegada` · linha 140 | Como vocês aguentam o ritmo com tão pouca gente? | `add_friendship_point("st_techlead", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 169 | `st_01_chegada` | `if cena_olhar_feito("startup_coworking", "tocar")` |
| 175 | `st_01_chegada` | `if cena_olhar_visto("startup_coworking", "parede")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 5 | `play music music_office_motivated fadein 1.5` |
| 6 | `call cenario_chegada("casarao", forcar=True) from _cn_st_chegada` |
| 8 | `$ localidades_conteudo_limpar()` |
| 9 | `scene expression cenario_cobrir(cenario_transicao("escada", 540, 545))` |
| 10 | `play sound "audio/effects/steps.ogg"` |
| 13 | `$ localidades_conteudo_limpar()` |
| 14 | `scene bg startup_coworking_manha` |
| 16 | `$ cg_mostrar("u1")` |
| 22 | `show st_mentora neutral at center_zoom` |
| 33 | `show st_mentora neutral at left_zoom` |
| 34 | `show st_techlead neutral at right_zoom` |
| 48 | `show st_mobile neutral at right_zoom` |
| 61 | `show st_qualidade thinking at right_zoom` |
| 73 | `show st_mobile thinking at right_zoom` |
| 78 | `show expression "images/artifacts/st_app_gastos.png" as st_tela_app at artefato_tela` |
| 88 | `show st_mobile neutral at right_zoom` |
| 89 | `show st_qualidade serious at center_zoom` |
| 102 | `show st_mentora thinking at left_zoom` |
| 104 | `show expression "images/artifacts/st_painel_metricas.png" as st_painel at artefato_tela` |
| 112 | `$ localidades_conteudo_mostrar("coworking", "metricas")` |
| 117 | `show st_mentora serious at left_zoom` |
| 120 | `show st_mobile neutral at right_zoom` |
| 124 | `show st_mentora neutral at left_zoom` |
| 136 | `show st_mobile thinking at right_zoom` |
| 142 | `show st_techlead neutral at center_zoom` |
| 152 | `show st_mobile neutral at right_zoom` |
| 168 | `$ localidades_conteudo_mostrar("coworking", "metricas")` |
| 170 | `show st_mobile thinking at right_zoom` |
| 176 | `show st_mentora thinking at left_zoom` |
| 183 | `$ localidades_conteudo_limpar()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 4 | `st_01_chegada` | `call im_viagem_inicial("casarao", 9, 0) from _im_viagem_inicial_startup` |
| 6 | `st_01_chegada` | `call cenario_chegada("casarao", forcar=True) from _cn_st_chegada` |
| 167 | `st_01_chegada` | `call cena_olhar("startup_coworking") from _cena_olhar_startup_coworking` |

</details>

<!-- story-docs:end -->
<a id="cena-2"></a>

### Semana 1 · Reunião e ciclo

Queixas de gasto duplicado e total sem confiança delimitam o MVP; comparação entre necessidade e funcionalidade vistosa.

Fonte: [game/story/rota_startup/st_02_reuniao_ciclo.rpy](../../game/story/rota_startup/st_02_reuniao_ciclo.rpy).

<!-- story-docs:begin game/story/rota_startup/st_02_reuniao_ciclo.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_02_reuniao_ciclo` · linha 84 | A menor versão que resolve um problema real e nos deixa aprender com estudantes de verdade. | `st_decidir("st_d02_mvp", True)` |
| `st_02_reuniao_ciclo` · linha 88 | O app completo, só que sem acabamento, para lançar logo. | `st_decidir("st_d02_mvp", False)` |
| `st_02_reuniao_ciclo` · linha 98 | Um protótipo bonito para impressionar os investidores. | `st_decidir("st_d02_mvp", False)` |
| `st_02_reuniao_ciclo` · `if not st_d02_mvp` · linha 109 | Então o MVP precisa resolver um problema e gerar aprendizado com gente real? | Resposta: st_mentora "Exato. Pensa no total do mês." |
| `st_02_reuniao_ciclo` · linha 123 | Fazendo junto, em par. | `add_friendship_point("st_mobile", 1)` |
| `st_02_reuniao_ciclo` · linha 126 | Observando e anotando primeiro. | `add_friendship_point("st_mentora", 1)` |
| `st_02_reuniao_ciclo` · linha 129 | Vendo os usuários usarem o app. | `add_friendship_point("st_qualidade", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 105 | `st_02_reuniao_ciclo` | `if not st_d02_mvp` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 6 | `play music music_office_concentrated_1 fadein 1.0` |
| 7 | `scene bg casarao_reuniao_dia` |
| 13 | `show st_ceo neutral at center_zoom` |
| 18 | `play sound "audio/effects/phone_rining.ogg"` |
| 26 | `show st_mobile neutral at right_zoom` |
| 29 | `show st_mentora neutral at left_zoom` |
| 34 | `show st_mentora thinking at left_zoom` |
| 42 | `show expression "images/artifacts/st_quadro_kanban.png" as st_kanban at artefato_tela` |
| 56 | `show st_techlead thinking at right_zoom` |
| 64 | `show st_mobile thinking at right_zoom` |
| 72 | `show st_qualidade neutral at right_zoom` |
| 79 | `show st_mentora neutral at left_zoom` |
| 90 | `show st_qualidade neutral at center_zoom` |
| 91 | `show st_techlead serious at right_zoom` |
| 96 | `show st_qualidade neutral at right_zoom` |
| 100 | `show st_qualidade serious at right_zoom` |
| 103 | `show st_qualidade neutral at right_zoom` |
| 119 | `show st_mobile neutral at center_zoom` |

</details>

<!-- story-docs:end -->
<a id="cena-3"></a>

### Semana 1 · Retorno ? casa ? semana 1

Em casa, o protagonista encontra o gasto duplicado e registra o problema no próprio uso.

Fonte: [game/story/rota_startup/st_03_casa_sem1.rpy](../../game/story/rota_startup/st_03_casa_sem1.rpy).

<!-- story-docs:begin game/story/rota_startup/st_03_casa_sem1.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 5 | `st_03_casa_sem1` | `if im_retorno_apresentado(1)` |
| 21 | `st_03_casa_sem1` | `if not im_retorno_apresentado(1)` |
| 34 | `st_03_casa_sem1` | `if not im_retorno_apresentado(1)` |
| 117 | `st_03_casa_sem1` | `if not st_viu_duplicado` |
| 143 | `st_incidente_onibus` | `if renpy.is_skipping()` |
| 145 | `st_incidente_onibus` | `else` |
| 185 | `st_incidente_onibus` | `if toques != 1` |
| 192 | `st_incidente_onibus` | `if toques < 2` |
| 208 | `st_incidente_onibus` | `if toques == 1` |
| 214 | `st_incidente_onibus` | `else` |
| 216 | `st_incidente_onibus` | `for _n in range(2)` |
| 227 | `st_incidente_onibus` | `if apontou` |
| 242 | `st_incidente_onibus` | `if toques == 0` |
| 244 | `st_incidente_onibus` | `elif toques == 1` |
| 246 | `st_incidente_onibus` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 6 | `scene bg quarto_noite` |
| 15 | `play music music_streets_focused fadein 1.5` |
| 16 | `scene bg transito_noite` |
| 24 | `play sound "audio/effects/bus.ogg"` |
| 38 | `play music music_home_reflecting fadein 2.0` |
| 39 | `scene bg quarto_noite` |
| 43 | `show item notebook_aberto as notebook at notebook_na_mesa` |
| 58 | `show st_mentora portrait at retrato_remoto` |
| 72 | `scene bg cozinha_noite` |
| 76 | `show npc_roommate retorno at right_zoom` |
| 81 | `show npc_roommate retorno_thinking` |
| 83 | `show npc_roommate retorno_positive` |
| 93 | `scene black` |
| 106 | `scene bg transito_noite` |
| 110 | `call cenario_chegada("republica", forcar=True) from _st_s1_casa_legada` |
| 111 | `scene bg quarto_noite` |
| 120 | `scene bg quarto_manha` |
| 125 | `scene expression cenario_cobrir(cenario_fachada("casarao")) as bg` |
| 135 | `scene expression im_transicao_fundo(st_sabado_desl) as bg` |
| 137 | `call cenario_chegada("republica", forcar=True) from _st_sabado_chegada` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 49 | `st_03_casa_sem1` | `call screen av_documento_tela(anotacoes_documento("st_doc_anotacoes_sem1"))` |
| 57 | `st_03_casa_sem1` | `call mensagem_recebida_entrada("st_mentora") from _st_s1_mensagem_mentora` |
| 70 | `st_03_casa_sem1` | `call screen contacts_screen` |
| 80 | `st_03_casa_sem1` | `call convivencia_trocar_contato("npc_roommate")` |
| 110 | `st_03_casa_sem1` | `call cenario_chegada("republica", forcar=True) from _st_s1_casa_legada` |
| 122 | `st_03_casa_sem1` | `call im_indicador_dia("sabado", 1) from _st_s1_dia_sabado` |
| 133 | `st_03_casa_sem1` | `call im_trajeto_telas(st_sabado_desl) from _st_sabado_trajeto` |
| 136 | `st_03_casa_sem1` | `call st_incidente_onibus from _st_sabado_incidente` |
| 137 | `st_03_casa_sem1` | `call cenario_chegada("republica", forcar=True) from _st_sabado_chegada` |
| 147 | `st_incidente_onibus` | `call screen st_onibus_salvar` |

</details>

<!-- story-docs:end -->
<a id="cena-4"></a>

### Semana 2 · Preparação

Roteiro de entrevista com perguntas abertas e exemplos para investigar o problema.

Fonte: [game/story/rota_startup/st_04_preparacao.rpy](../../game/story/rota_startup/st_04_preparacao.rpy).

<!-- story-docs:begin game/story/rota_startup/st_04_preparacao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_04_preparacao` · linha 49 | Perguntas abertas sobre situações recentes, com os dados das avaliações para confirmar o que ouvirmos. | `st_decidir("st_d04_roteiro", True)` |
| `st_04_preparacao` · linha 55 | Levar o desenho da tela nova para eles aprovarem. | `st_decidir("st_d04_roteiro", False)` |
| `st_04_preparacao` · linha 62 | Troco por perguntas sobre a última vez que o problema aconteceu e levo os números como apoio. | Resposta: st_mentora "Agora sim. Desenho vem depois, quando a gente souber o que ele precisa resolver." |
| `st_04_preparacao` · linha 66 | Um questionário de sim ou não com a lista de funcionalidades. | `st_decidir("st_d04_roteiro", False)` |
| `st_04_preparacao` · linha 73 | Troco por perguntas sobre a última vez que o problema aconteceu e levo os números como apoio. | Resposta: st_mentora "Perfeito. Com uma história de verdade, os números ganham sentido." |
| `st_04_preparacao` · linha 86 | Ofereço um café para a [NOME_ST_MENTORA] antes da entrevista. | `add_friendship_point("st_mentora", 1)` |
| `st_04_preparacao` · linha 91 | Pergunto à [NOME_ST_QUALIDADE] qual avaliação mais a marcou. | `add_friendship_point("st_qualidade", 1)` |
| `st_04_preparacao` · linha 97 | Fico revisando o roteiro em silêncio. | Resposta: st_mentora "Concentração também vale. Só não esquece de beber água antes da tarde." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 33 | `st_04_preparacao` | `if st_incidente_sabado` |
| 35 | `st_04_preparacao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_office_relaxed fadein 1.0` |
| 9 | `scene bg startup_coworking_manha` |
| 15 | `show st_qualidade thinking at right_zoom` |
| 22 | `show st_mentora neutral at left_zoom` |
| 26 | `show st_mentora serious at left_zoom` |
| 29 | `show st_mentora thinking at left_zoom` |
| 38 | `show st_qualidade neutral at right_zoom` |
| 51 | `show st_mentora neutral at left_zoom` |
| 57 | `show st_qualidade serious at right_zoom` |
| 63 | `show st_mentora neutral at left_zoom` |
| 68 | `show st_mentora serious at left_zoom` |
| 74 | `show st_mentora neutral at left_zoom` |
| 80 | `play sound "audio/effects/xicara_cafe.ogg"` |
| 88 | `show st_mentora neutral at left_zoom` |
| 93 | `show st_qualidade thinking at right_zoom` |
| 98 | `show st_mentora neutral at left_zoom` |

</details>

<!-- story-docs:end -->
<a id="cena-5"></a>

### Semana 2 · Entrevista

Bia e Vinícius trazem experiência de uso, metas e conflitos; escuta e perguntas mudam o feedback.

Fonte: [game/story/rota_startup/st_05_entrevista.rpy](../../game/story/rota_startup/st_05_entrevista.rpy).

<!-- story-docs:begin game/story/rota_startup/st_05_entrevista.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_05_entrevista` · linha 40 | [NOME_ST_ESTUDANTE], você pode contar a última vez em que o app te atrapalhou? | `st_decidir("st_d05_episodio", True)`; `add_friendship_point("st_estudante", 1)` |
| `st_05_entrevista` · linha 45 | Qual funcionalidade você mais quer: modo escuro ou medalhas? | `st_decidir("st_d05_episodio", False)` |
| `st_05_entrevista` · linha 52 | [NOME_ST_ESTUDANTE], me conta a última vez em que isso aconteceu? | Resposta: st_estudante "Ah, isso eu conto. Foi semana passada." |
| `st_05_entrevista` · linha 55 | Você usaria mais se a tela tivesse menos botões? | `st_decidir("st_d05_episodio", False)` |
| `st_05_entrevista` · linha 62 | [NOME_ST_ESTUDANTE], me conta a última vez em que isso aconteceu? | Resposta: st_estudante "Tá. Então deixa eu contar o que aconteceu semana passada." |
| `st_05_entrevista` · linha 87 | Pergunto o que ela precisa conseguir fazer naquela situação. | `st_decidir("st_d05_ambiguidade", True)` |
| `st_05_entrevista` · linha 93 | Anoto "o app deve ser fácil" e deixo o time decidir. | `st_decidir("st_d05_ambiguidade", False)` |
| `st_05_entrevista` · linha 99 | O que precisa acontecer para o problema que você contou não se repetir? | Resposta: st_estudante "Eu preciso conseguir apagar o gasto que lancei errado. Com uma pergunta antes, para não apagar o certo sem querer. E o total tem que mudar na hora." |
| `st_05_entrevista` · linha 104 | Troco por "moderno e intuitivo", que soa mais profissional. | `st_decidir("st_d05_ambiguidade", False)` |
| `st_05_entrevista` · linha 110 | O que precisa acontecer para o problema que você contou não se repetir? | Resposta: st_estudante "Eu preciso conseguir apagar o gasto que lancei errado. Com uma pergunta antes, para não apagar o certo sem querer. E o total tem que mudar na hora." |
| `st_05_entrevista` · linha 134 | Pergunto a cada um que resultado espera e proponho decidir pelo objetivo comum: estudantes que confiam no total e voltam a usar. | `st_decidir("st_d05_conflito", True)`; `add_friendship_point("st_ceo", 1)`; `add_friendship_point("st_estudante", 1)` |
| `st_05_entrevista` · linha 139 | Fico com o [NOME_ST_CEO]: ele decide o que vai para o demo day. | `st_decidir("st_d05_conflito", False)`; `add_friendship_point("st_ceo", 1)`; `add_friendship_point("st_estudante", 1)` |
| `st_05_entrevista` · linha 147 | Peço que cada um diga o que quer ver acontecer e procuro o que os dois têm em comum. | `add_friendship_point("st_estudante", 1)` |
| `st_05_entrevista` · linha 150 | Fico com a [NOME_ST_ESTUDANTE] e descarto o Open Finance. | `st_decidir("st_d05_conflito", False)`; `add_friendship_point("st_estudante", 1)`; `add_friendship_point("st_ceo", 1)` |
| `st_05_entrevista` · linha 158 | Peço que cada um diga o que quer ver acontecer e procuro o que os dois têm em comum. | `add_friendship_point("st_ceo", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 77 | `st_05_entrevista` | `if st_incidente_sabado` |
| 79 | `st_05_entrevista` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_office_relaxed fadein 1.0` |
| 9 | `scene bg casarao_reuniao_dia` |
| 14 | `show st_mentora neutral at left_zoom` |
| 19 | `play sound "audio/effects/abrindo_porta.ogg"` |
| 20 | `show st_estudante thinking at right_zoom` |
| 28 | `show st_ceo neutral at center_zoom` |
| 48 | `show st_mentora serious at left_zoom` |
| 58 | `show st_mentora serious at left_zoom` |
| 66 | `show st_estudante neutral at right_zoom` |
| 67 | `$ cg_mostrar("u2")` |
| 71 | `show st_estudante thinking at right_zoom` |
| 75 | `show st_mentora neutral at left_zoom` |
| 90 | `show st_mentora neutral at left_zoom` |
| 95 | `show st_mentora serious at left_zoom` |
| 101 | `show st_mentora thinking at left_zoom` |
| 106 | `show st_mentora serious at left_zoom` |
| 112 | `show st_mentora thinking at left_zoom` |
| 118 | `show st_estudante neutral at right_zoom` |
| 121 | `show st_ceo thinking at center_zoom` |
| 124 | `show st_estudante thinking at right_zoom` |
| 143 | `show st_mentora serious at left_zoom` |
| 154 | `show st_mentora serious at left_zoom` |
| 164 | `show st_mentora neutral at left_zoom` |
| 166 | `show st_ceo neutral at center_zoom` |
| 168 | `show st_ceo thinking at center_zoom` |
| 177 | `show st_estudante neutral at right_zoom` |
| 181 | `show st_ceo neutral at center_zoom` |

</details>

<!-- story-docs:end -->
<a id="cena-6"></a>

### Semana 2 · Classificação

Classificação de função, qualidade e ideia, com distratores e revisão orientada.

Fonte: [game/story/rota_startup/st_06_classificacao.rpy](../../game/story/rota_startup/st_06_classificacao.rpy).

<!-- story-docs:begin game/story/rota_startup/st_06_classificacao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_06_classificacao` · linha 37 | Funcional: é um comportamento que o app executa. | `st_decidir("st_d06_funcional", True)` |
| `st_06_classificacao` · linha 42 | Não funcional, porque é sobre a qualidade do total. | `st_decidir("st_d06_funcional", False)` |
| `st_06_classificacao` · linha 48 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "Funcional, então. Aí o teste é executar: excluir, confirmar e conferir se o gasto saiu e o total mudou." |
| `st_06_classificacao` · linha 51 | Ideia a validar. | `st_decidir("st_d06_funcional", False)` |
| `st_06_classificacao` · linha 57 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "Funcional. Ideia a validar é para o que ninguém contou ainda. Esse a [NOME_ST_ESTUDANTE] contou com valor e tudo." |
| `st_06_classificacao` · linha 69 | Não funcional, e precisa de número: abrir em até 2 segundos em 95% das vezes, num celular de entrada com 4G. | `st_decidir("st_d06_nao_funcional", True)` |
| `st_06_classificacao` · linha 74 | Funcional, porque fala da lista. | `st_decidir("st_d06_nao_funcional", False)` |
| `st_06_classificacao` · linha 80 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "Não funcional. E escreve o número junto: até 2 segundos em 95% das vezes, num celular de entrada com 4G. Sem número, não tem como medir." |
| `st_06_classificacao` · linha 83 | Não funcional, e "rápido" já é suficiente. | `st_decidir("st_d06_nao_funcional", False)` |
| `st_06_classificacao` · linha 89 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "A coluna estava certa; faltava a medida. Até 2 segundos em 95% das vezes, num celular de entrada com 4G. Agora dá para medir." |
| `st_06_classificacao` · linha 100 | Ideia a validar, que depende de restrições: consentimento do Open Finance, parceiro autorizado e LGPD. | `st_decidir("st_d06_ideia", True)` |
| `st_06_classificacao` · linha 105 | Funcional obrigatório da 1.0, porque o CEO pediu. | `st_decidir("st_d06_ideia", False)` |
| `st_06_classificacao` · linha 111 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "Ideia a validar, com as restrições do lado: consentimento do Open Finance, parceiro autorizado e LGPD. Ideia se testa conversando com estudante, não com código." |
| `st_06_classificacao` · linha 115 | Descartar, porque a [NOME_ST_ESTUDANTE] não quer. | `st_decidir("st_d06_ideia", False)` |
| `st_06_classificacao` · linha 121 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "Ideia a validar, com as restrições do lado: consentimento do Open Finance, parceiro autorizado e LGPD. Fica na parede até a gente ter evidência para um lado ou para o outro." |
| `st_06_classificacao` · linha 153 | Me mostra como você anotaria? | `add_friendship_point("st_qualidade", 1)` |
| `st_06_classificacao` · linha 161 | Posso mandar mensagem para a [NOME_ST_ESTUDANTE] confirmar onde foi? | `add_friendship_point("st_mentora", 1)`; `call mensagem_recebida_entrada("st_estudante") from _feedback_st_06_classificacao_162` |
| `st_06_classificacao` · linha 178 | É só uma anotação, depois eu lembro. | Resposta: st_qualidade "Daqui a três semanas ninguém lembra. Anotação é memória da equipe." |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 5 | `$ rw_audio_direct("social")` |
| 9 | `play music music_office_focused fadein 1.0` |
| 10 | `scene bg startup_coworking_manha` |
| 15 | `show st_mentora thinking at left_zoom` |
| 23 | `show st_qualidade neutral at right_zoom` |
| 30 | `$ rw_audio_direct("foco")` |
| 39 | `show st_qualidade neutral at right_zoom` |
| 44 | `show st_qualidade serious at right_zoom` |
| 53 | `show st_mentora serious at left_zoom` |
| 58 | `show st_qualidade neutral at right_zoom` |
| 71 | `show st_qualidade neutral at right_zoom` |
| 76 | `show st_qualidade serious at right_zoom` |
| 85 | `show st_qualidade serious at right_zoom` |
| 102 | `show st_mentora neutral at left_zoom` |
| 107 | `show st_mentora serious at left_zoom` |
| 112 | `show st_qualidade neutral at right_zoom` |
| 117 | `show st_mentora serious at left_zoom` |
| 122 | `show st_qualidade neutral at right_zoom` |
| 130 | `$ rw_audio_direct("social")` |
| 136 | `play music music_office_focused fadein 1.0` |
| 137 | `scene bg startup_coworking_tarde` |
| 143 | `show st_qualidade thinking at right_zoom` |
| 147 | `show st_qualidade serious at right_zoom` |
| 155 | `show st_qualidade neutral at right_zoom` |
| 163 | `show st_mentora neutral at left_zoom` |
| 168 | `show st_estudante portrait at retrato_remoto` |
| 179 | `show st_qualidade serious at right_zoom` |
| 181 | `show st_qualidade neutral at right_zoom` |
| 186 | `show st_mentora neutral at left_zoom` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 167 | `st_06_classificacao` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_06_classificacao_162` |

</details>

<!-- story-docs:end -->
<a id="cena-7"></a>

### Semana 2 · Social

Conversa social e café abrem interesses pessoais e vínculo com colegas.

Fonte: [game/story/rota_startup/st_07_social.rpy](../../game/story/rota_startup/st_07_social.rpy).

<!-- story-docs:begin game/story/rota_startup/st_07_social.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_07_social` · linha 29 | Como foi seu primeiro app, [NOME_ST_MOBILE]? | `add_friendship_point("st_mobile", 1)` |
| `st_07_social` · linha 38 | Como foi sair da sala de aula para a tecnologia, [NOME_ST_QUALIDADE]? | `add_friendship_point("st_qualidade", 1)` |
| `st_07_social` · linha 47 | Qual app de banco mais irrita vocês? | `add_friendship_point("st_mobile", 1)` |
| `st_07_social` · linha 81 | Topo assistir ao teste de usabilidade com os calouros. | `add_friendship_point("st_qualidade", 1)` |
| `st_07_social` · linha 86 | Topo a partida online de sábado. | `add_friendship_point("st_mobile", 1)` |
| `st_07_social` · linha 91 | Vou descansar no fim de semana. | Resposta: st_mobile "Justo. Descanso também entra na sprint." |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_coffee_break_energized fadein 1.0` |
| 9 | `scene bg cafe_casarao_tarde` |
| 14 | `show st_mobile neutral at left_zoom` |
| 18 | `show st_qualidade neutral at right_zoom` |
| 23 | `play sound "audio/effects/xicara_cafe.ogg"` |
| 31 | `show st_mobile thinking at left_zoom` |
| 34 | `show st_mobile neutral at left_zoom` |
| 40 | `show st_qualidade thinking at right_zoom` |
| 43 | `show st_qualidade neutral at right_zoom` |
| 49 | `show st_mobile neutral at left_zoom` |
| 53 | `show st_qualidade thinking at right_zoom` |
| 58 | `show st_mobile thinking at left_zoom` |
| 61 | `show st_mobile neutral at left_zoom` |
| 65 | `show st_mobile thinking at left_zoom` |
| 71 | `show st_qualidade neutral at right_zoom` |
| 83 | `show st_qualidade neutral at right_zoom` |
| 88 | `show st_mobile neutral at left_zoom` |
| 92 | `show st_mobile neutral at left_zoom` |

</details>

<!-- story-docs:end -->
<a id="cena-8"></a>

### Semana 2 · Retorno ? casa ? semana 2

Reflexão e registros da semana de elicitação.

Fonte: [game/story/rota_startup/st_08_casa_sem2.rpy](../../game/story/rota_startup/st_08_casa_sem2.rpy).

<!-- story-docs:begin game/story/rota_startup/st_08_casa_sem2.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 6 | `st_08_casa_sem2` | `if im_retorno_apresentado(2)` |
| 9 | `st_08_casa_sem2` | `else` |
| 25 | `st_08_casa_sem2` | `if not im_retorno_apresentado(2)` |
| 50 | `st_08_casa_sem2` | `if st_incidente_sabado` |
| 52 | `st_08_casa_sem2` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 12 | `play music music_streets_focused fadein 1.0` |
| 13 | `scene bg transito_noite` |
| 16 | `play sound "audio/effects/bus.ogg"` |
| 27 | `call cenario_chegada("republica", forcar=True) from _st_s2_casa_legada` |
| 29 | `play music music_home_dreamy fadein 1.5` |
| 30 | `scene bg quarto_noite` |
| 35 | `show st_estudante portrait at retrato_remoto` |
| 46 | `show st_techlead portrait at retrato_remoto` |
| 73 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 21 | `st_08_casa_sem2` | `call screen av_documento_tela(anotacoes_documento("st_doc_anotacoes_sem2"))` |
| 27 | `st_08_casa_sem2` | `call cenario_chegada("republica", forcar=True) from _st_s2_casa_legada` |
| 34 | `st_08_casa_sem2` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_08_casa_sem2_35` |
| 45 | `st_08_casa_sem2` | `call mensagem_recebida_entrada("st_techlead") from _feedback_st_08_casa_sem2_46` |
| 64 | `st_08_casa_sem2` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-9"></a>

### Semana 3 · Histórias e critérios

Histórias, critérios e limites concretos de exclusão e cancelamento.

Fonte: [game/story/rota_startup/st_09_historias.rpy](../../game/story/rota_startup/st_09_historias.rpy).

<!-- story-docs:begin game/story/rota_startup/st_09_historias.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_09_historias` · linha 45 | "Como estudante que lançou um gasto por engano, quero excluí-lo com uma confirmação, para que o total do mês volte a ser confiável." | `st_decidir("st_d09_historia", True)` |
| `st_09_historias` · linha 49 | "Como sistema, quero um botão Excluir na lista de gastos." | `st_decidir("st_d09_historia", False)` |
| `st_09_historias` · linha 54 | Reescrevo dizendo quem é a pessoa, a ação e o benefício. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 58 | "Como usuário, quero um app fácil de usar." | `st_decidir("st_d09_historia", False)` |
| `st_09_historias` · linha 63 | Reescrevo dizendo quem é a pessoa, a ação e o benefício. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 76 | "Dado um total mensal de R$ 100 com um gasto de R$ 20, quando a estudante confirmar a exclusão, o gasto sai da lista e o total passa a R$ 80." | `st_decidir("st_d09_criterio", True)` |
| `st_09_historias` · linha 81 | "O app deve ter um painel moderno de educação financeira." | `st_decidir("st_d09_criterio", False)` |
| `st_09_historias` · linha 86 | Escrevo situação inicial, ação e resultado com valores. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 91 | "O botão Excluir deve ficar visível na lista." | `st_decidir("st_d09_criterio", False)` |
| `st_09_historias` · linha 96 | Escrevo situação inicial, ação e resultado com valores. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 129 | O gasto permanece e o total continua R$ 100; confirmo isso com a Bia. | `st_decidir("st_d09_limite", True)` |
| `st_09_historias` · linha 133 | O gasto some, mas o total só atualiza quando ela reabrir a tela. | `st_decidir("st_d09_limite", False)` |
| `st_09_historias` · linha 138 | Registro o caso do cancelamento e o resultado esperado, e confirmo com a Bia. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 142 | A janela fecha; não precisa conferir lista nem total. | `st_decidir("st_d09_limite", False)` |
| `st_09_historias` · linha 147 | Registro o caso do cancelamento e o resultado esperado, e confirmo com a Bia. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 157 | Organizar a ordem do total, dos lançamentos e das ações. | `call st_oficina_interface from _st09_oficina_interface` |
| `st_09_historias` · linha 159 | Manter a disposição atual. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 190 | Bora! | `add_friendship_point("st_mobile", 1)` |
| `st_09_historias` · linha 193 | Hoje prefiro revisar os critérios por conta própria, mas amanhã topo. | Resposta: st_mobile "Fechou, amanhã. Revisa mesmo, que eu vou te cobrar." |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `play music music_office_concentrated_1 fadein 1.0` |
| 10 | `scene bg startup_coworking_manha` |
| 16 | `show st_mentora neutral at left_zoom` |
| 22 | `show st_mobile neutral at right_zoom` |
| 29 | `show st_mentora thinking at left_zoom` |
| 35 | `show st_mentora neutral at left_zoom` |
| 40 | `show st_mentora thinking at left_zoom` |
| 47 | `show st_mentora neutral at left_zoom` |
| 51 | `show st_mentora serious at left_zoom` |
| 56 | `show st_mentora neutral at left_zoom` |
| 60 | `show st_mentora serious at left_zoom` |
| 65 | `show st_mentora neutral at left_zoom` |
| 71 | `show st_mobile thinking at right_zoom` |
| 78 | `show st_mobile neutral at right_zoom` |
| 83 | `show st_mobile serious at right_zoom` |
| 88 | `show st_mobile neutral at right_zoom` |
| 93 | `show st_mobile serious at right_zoom` |
| 98 | `show st_mobile neutral at right_zoom` |
| 103 | `show st_mobile neutral at right_zoom` |
| 106 | `show expression "images/artifacts/st_app_gastos.png" as st_prototipo at artefato_tela` |
| 117 | `show st_estudante portrait at retrato_remoto` |
| 123 | `show st_mentora thinking at left_zoom` |
| 131 | `show st_mentora neutral at left_zoom` |
| 135 | `show st_mentora serious at left_zoom` |
| 140 | `show st_mentora neutral at left_zoom` |
| 144 | `show st_mobile serious at right_zoom` |
| 149 | `show st_mentora neutral at left_zoom` |
| 164 | `show st_mobile thinking at right_zoom` |
| 166 | `show st_mentora thinking at left_zoom` |
| 176 | `show st_estudante portrait at retrato_remoto` |
| 185 | `show st_mobile neutral at right_zoom` |
| 196 | `show st_mentora neutral at left_zoom` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 34 | `st_09_historias` | `call amb_atividade("st_amb_total") from _amb_st09` |
| 116 | `st_09_historias` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_09_historias_117` |
| 125 | `st_09_historias` | `call pista_lembrar("st_p_cancelar") from _pl_st09_limite` |
| 158 | `st_09_historias` | `call st_oficina_interface from _st09_oficina_interface` |
| 175 | `st_09_historias` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_09_historias_176` |

</details>

<!-- story-docs:end -->
<a id="cena-10"></a>

### Semana 3 · Almoço

Almoço com escolhas de companhia e conversa, separadas da avaliação técnica.

Fonte: [game/story/rota_startup/st_10_almoco.rpy](../../game/story/rota_startup/st_10_almoco.rpy).

<!-- story-docs:begin game/story/rota_startup/st_10_almoco.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_10_almoco` · linha 30 | Com Otávio e Davi. | `add_friendship_point("st_techlead", 1)`; `add_friendship_point("st_mobile", 1)` |
| `st_10_almoco` · linha 48 | Como vocês resolviam a mensagem duplicada? | `add_friendship_point("st_techlead", 1)` |
| `st_10_almoco` · linha 52 | Davi, você usaria SMS banking hoje? | `add_friendship_point("st_mobile", 1)` |
| `st_10_almoco` · linha 67 | Com Tainá e Lorena. | `add_friendship_point("st_mentora", 1)`; `add_friendship_point("st_qualidade", 1)` |
| `st_10_almoco` · linha 83 | O que você aprendeu no atendimento do banco? | `add_friendship_point("st_mentora", 1)` |
| `st_10_almoco` · linha 87 | Como é um teste de usabilidade na prática? | `add_friendship_point("st_qualidade", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 57 | `st_10_almoco` | `if get_friendship_point("st_techlead") >= 4` |
| 60 | `st_10_almoco` | `if get_friendship_point("st_mobile") >= 4` |
| 93 | `st_10_almoco` | `if get_friendship_point("st_mentora") >= 4` |
| 96 | `st_10_almoco` | `if get_friendship_point("st_qualidade") >= 4` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `play music music_coffee_break_friendly fadein 1.0` |
| 10 | `scene bg copa_casarao_almoco` |
| 16 | `show st_mentora neutral at left_zoom` |
| 19 | `show st_mobile neutral at right_zoom` |
| 34 | `show st_techlead neutral at left_zoom` |
| 35 | `show st_mobile neutral at right_zoom` |
| 42 | `show st_techlead thinking at left_zoom` |
| 58 | `show st_techlead neutral at left_zoom` |
| 71 | `show st_mentora neutral at left_zoom` |
| 72 | `show st_qualidade neutral at right_zoom` |
| 77 | `show st_mentora thinking at left_zoom` |
| 89 | `show st_qualidade thinking at right_zoom` |
| 94 | `show st_mentora neutral at left_zoom` |
| 97 | `show st_qualidade neutral at right_zoom` |
| 106 | `show st_ceo neutral at center_zoom` |
| 115 | `show bg copa_casarao_almoco at Transform(zoom=2.0, xalign=1.0, yalign=0.5)` |
| 119 | `show st_qualidade thinking at left_zoom` |
| 120 | `show st_techlead neutral at right_zoom` |
| 124 | `show st_qualidade neutral at left_zoom` |

</details>

<!-- story-docs:end -->
<a id="cena-11"></a>

### Semana 3 · Inspeção

Inspeção de ambiguidades, ausências e inconsistências; escrita livre de requisito e critério.

Fonte: [game/story/rota_startup/st_11_inspecao.rpy](../../game/story/rota_startup/st_11_inspecao.rpy).

<!-- story-docs:begin game/story/rota_startup/st_11_inspecao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_11_inspecao` · linha 38 | Ambíguo: "muito" precisa de referência, por exemplo, ao atingir 80% do orçamento do mês. | `st_decidir("st_d11_ambiguo", True)` |
| `st_11_inspecao` · linha 42 | Inconsistente com outro requisito. | `st_decidir("st_d11_ambiguo", False)` |
| `st_11_inspecao` · linha 47 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 51 | Está bom, o dev escolhe o limite. | `st_decidir("st_d11_ambiguo", False)` |
| `st_11_inspecao` · linha 56 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 70 | Ausente: falta a confirmação, o cancelamento e o recálculo do total que combinamos com a Bia. | `st_decidir("st_d11_ausente", True)` |
| `st_11_inspecao` · linha 74 | Redundante com o RF04, que fala de editar gasto. | `st_decidir("st_d11_ausente", False)` |
| `st_11_inspecao` · linha 79 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 83 | Está completo e dá para testar. | `st_decidir("st_d11_ausente", False)` |
| `st_11_inspecao` · linha 88 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 102 | Inconsistentes: o RF08 contradiz o RNF02. Precisamos decidir finalidade e prazo com o Otávio. | `st_decidir("st_d11_inconsistente", True)` |
| `st_11_inspecao` · linha 106 | O RF08 é só ambíguo; falta dizer onde guarda. | `st_decidir("st_d11_inconsistente", False)` |
| `st_11_inspecao` · linha 111 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 115 | Não é problema, métrica é importante para o demo day. | `st_decidir("st_d11_inconsistente", False)` |
| `st_11_inspecao` · linha 120 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 185 | Agradeço à Lorena pelo checklist. | `add_friendship_point("st_qualidade", 1)` |
| `st_11_inspecao` · linha 188 | Comento que é cansativo, mas útil. | Resposta: st_qualidade "Cansa menos do que consertar em produção. Pergunta para o Otávio sobre a sexta-feira de 2009." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 138 | `st_11_inspecao` | `if st_inspecao_acertos >= 2` |
| 140 | `st_11_inspecao` | `else` |
| 165 | `st_11_inspecao` | `if st_escrita_concluida` |
| 168 | `st_11_inspecao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 7 | `$ rw_audio_direct("social")` |
| 11 | `play music music_office_focused_2 fadein 1.0` |
| 12 | `scene bg startup_coworking_tarde` |
| 17 | `show st_mentora neutral at left_zoom` |
| 22 | `show st_qualidade thinking at right_zoom` |
| 24 | `$ rw_audio_direct("foco")` |
| 40 | `show st_qualidade neutral at right_zoom` |
| 44 | `show st_qualidade serious at right_zoom` |
| 49 | `show st_qualidade neutral at right_zoom` |
| 53 | `show st_mentora serious at left_zoom` |
| 58 | `show st_qualidade neutral at right_zoom` |
| 65 | `show st_mentora thinking at left_zoom` |
| 72 | `show st_mentora neutral at left_zoom` |
| 76 | `show st_qualidade serious at right_zoom` |
| 81 | `show st_qualidade neutral at right_zoom` |
| 85 | `show st_qualidade serious at right_zoom` |
| 90 | `show st_qualidade neutral at right_zoom` |
| 104 | `show st_qualidade neutral at right_zoom` |
| 108 | `show st_qualidade serious at right_zoom` |
| 113 | `show st_qualidade neutral at right_zoom` |
| 117 | `show st_mentora serious at left_zoom` |
| 122 | `show st_qualidade neutral at right_zoom` |
| 125 | `show st_mentora neutral at left_zoom` |
| 129 | `show st_techlead portrait at retrato_remoto` |
| 142 | `$ rw_audio_direct("social")` |
| 145 | `show st_mentora thinking at left_zoom` |
| 163 | `show st_mentora neutral at left_zoom` |
| 172 | `scene bg startup_coworking_noite` |
| 179 | `show st_qualidade neutral at right_zoom` |
| 189 | `show st_qualidade serious at right_zoom` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 29 | `st_11_inspecao` | `call screen av_documento_tela(checklist_outra_rota("startup"))` |
| 94 | `st_11_inspecao` | `call vn_reacao_startup from _vn_startup_cancelamento` |
| 128 | `st_11_inspecao` | `call mensagem_recebida_entrada("st_techlead") from _feedback_st_11_inspecao_129` |
| 159 | `st_11_inspecao` | `call exercicio_escrita(ST_ESCRITA_ID, ST_ESCRITA_PEDIDO) from _st_11_exercicio_escrita` |

</details>

<!-- story-docs:end -->
<a id="cena-12"></a>

### Semana 3 · Retorno ? casa ? semana 3

Retomada do texto e reflexão do processo de especificação.

Fonte: [game/story/rota_startup/st_12_casa_sem3.rpy](../../game/story/rota_startup/st_12_casa_sem3.rpy).

<!-- story-docs:begin game/story/rota_startup/st_12_casa_sem3.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_12_casa_sem3` · `else` · linha 40 | Retomar o rascunho agora | `call exercicio_escrita(ST_ESCRITA_ID, ST_ESCRITA_PEDIDO) from _st_12_exercicio_escrita`; `st_sincronizar_escrita()` |
| `st_12_casa_sem3` · `else` · linha 48 | Deixar para depois | Resposta: "{i}Hoje não. O pedido continua guardado no notebook, e a semana foi longa.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 28 | `st_12_casa_sem3` | `if st_escrita_concluida` |
| 36 | `st_12_casa_sem3` | `else` |
| 43 | `st_12_casa_sem3` | `if st_escrita_concluida` |
| 46 | `st_12_casa_sem3` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `play music music_streets_focused fadein 1.0` |
| 10 | `scene bg transito_noite` |
| 19 | `play music music_home_reflecting fadein 1.5` |
| 20 | `scene bg quarto_noite` |
| 55 | `show st_qualidade portrait at retrato_remoto` |
| 69 | `play music music_home_dreamy fadein 1.0` |
| 70 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 41 | `st_12_casa_sem3` | `call exercicio_escrita(ST_ESCRITA_ID, ST_ESCRITA_PEDIDO) from _st_12_exercicio_escrita` |
| 54 | `st_12_casa_sem3` | `call mensagem_recebida_entrada("st_qualidade") from _feedback_st_12_casa_sem3_55` |
| 66 | `st_12_casa_sem3` | `call presenca_elenco_conversa(3) from _presenca_startup_s3` |
| 67 | `st_12_casa_sem3` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-13"></a>

### Semana 4 · Arquitetura

Duplicação por sincronização, idempotência, dinheiro e negociação do Open Finance sem prometer antes de investigar.

Fonte: [game/story/rota_startup/st_13_arquitetura.rpy](../../game/story/rota_startup/st_13_arquitetura.rpy).

<!-- story-docs:begin game/story/rota_startup/st_13_arquitetura.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_13_arquitetura` · `if not _st13_bancada` · linha 88 | Bloquear lançamentos quando o celular estiver sem internet. | `st_decidir("st_d13_idempotencia", False)` |
| `st_13_arquitetura` · `if not _st13_bancada` · linha 94 | Faço cada lançamento ter uma identidade própria desde o celular. | Resposta: st_techlead "Isso. Agora o servidor consegue reconhecer um pedido repetido." |
| `st_13_arquitetura` · `if not _st13_bancada` · linha 97 | O celular gera um identificador único no momento do lançamento; o servidor ignora repetições com o mesmo id. | `st_decidir("st_d13_idempotencia", True)` |
| `st_13_arquitetura` · `if not _st13_bancada` · linha 102 | O servidor apaga gastos com o mesmo valor e a mesma data. | `st_decidir("st_d13_idempotencia", False)` |
| `st_13_arquitetura` · `if not _st13_bancada` · linha 108 | Faço cada lançamento ter uma identidade própria desde o celular. | Resposta: st_techlead "Isso. Agora o servidor consegue reconhecer um pedido repetido." |
| `st_13_arquitetura` · linha 128 | Texto, do jeito que aparece na tela: “R$ 20,00”. | `st_decidir("st_d13_valor", False)` |
| `st_13_arquitetura` · linha 133 | Guardo em centavos inteiros e formato só na tela. | Resposta: st_techlead "Isso. O banco guarda número; a tela mostra o “R$”." |
| `st_13_arquitetura` · linha 136 | Número decimal de ponto flutuante, que já aceita os centavos. | `st_decidir("st_d13_valor", False)` |
| `st_13_arquitetura` · linha 141 | Guardo em centavos inteiros e formato só na tela. | Resposta: st_techlead "Isso. Conta com inteiro não tem sobra." |
| `st_13_arquitetura` · linha 144 | Número inteiro em centavos: R$ 20,00 vira 2000. | `st_decidir("st_d13_valor", True)` |
| `st_13_negociacao` · linha 192 | Incluir a importação e manter o prazo, sem falar de capacidade. | `st_acordo_ruins += 1`; `jump st_13_negociacao` |
| `st_13_negociacao` · linha 202 | Recusar o pedido, porque a especificação já está fechada. | `st_acordo_ruins += 1`; `jump st_13_negociacao` |
| `st_13_negociacao` · linha 210 | Propor “base primeiro”: exclusão segura e duplicado na 1.0; a importação vira investigação. | `jump st_13_negociacao`; `st_confirmar_acordo("base_primeiro")` |
| `st_13_negociacao` · linha 217 | Rever o acordo antes de confirmar. | `jump st_13_negociacao` |
| `st_13_negociacao` · linha 219 | Confirmar o acordo com Vinícius, Davi e Tainá. | `st_confirmar_acordo("base_primeiro")` |
| `st_13_negociacao` · linha 222 | Propor “investigar agora”: Otávio estuda a parceria por uma semana e a data da 1.0 é renegociada. | `jump st_13_negociacao`; `st_confirmar_acordo("investigar_agora")` |
| `st_13_negociacao` · linha 229 | Rever o acordo antes de confirmar. | `jump st_13_negociacao` |
| `st_13_negociacao` · linha 231 | Confirmar o acordo com Vinícius, Davi e Tainá. | `st_confirmar_acordo("investigar_agora")` |
| `st_13_negociacao` · linha 268 | Agradeço ao Otávio pela paciência em reproduzir o bug. | `add_friendship_point("st_techlead", 1)` |
| `st_13_negociacao` · linha 274 | Pergunto ao Davi como ele vai montar a fila de sincronização. | `add_friendship_point("st_mobile", 1)` |
| `st_13_negociacao` · linha 280 | Vou direto registrar a decisão no documento. | Resposta: st_mentora "Registro de decisão é ouro daqui a seis meses." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 54 | `st_13_arquitetura` | `if st_viu_duplicado` |
| 56 | `st_13_arquitetura` | `else` |
| 62 | `st_13_arquitetura` | `if not renpy.is_skipping()` |
| 66 | `st_13_arquitetura` | `if not _st13_bancada` |
| 72 | `st_13_arquitetura` | `if _st13_bancada` |
| 74 | `st_13_arquitetura` | `else` |
| 78 | `st_13_arquitetura` | `if _st13_bancada and not renpy.is_skipping()` |
| 81 | `st_13_arquitetura` | `else` |
| 84 | `st_13_arquitetura` | `if not _st13_bancada` |
| 114 | `st_13_arquitetura` | `if _st13_bancada or not st_d13_idempotencia` |
| 242 | `st_13_negociacao` | `if st_acordo_opcao == "base_primeiro"` |
| 244 | `st_13_negociacao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_2 fadein 1.0` |
| 11 | `scene bg startup_coworking_manha` |
| 17 | `show st_techlead neutral at center_zoom` |
| 21 | `show st_mobile neutral at right_zoom` |
| 25 | `show st_mentora neutral at left_zoom` |
| 34 | `show expression "images/artifacts/st_diagrama_arquitetura.png" as st_diagrama at artefato_tela` |
| 49 | `show st_techlead serious at center_zoom` |
| 50 | `show st_mobile thinking at right_zoom` |
| 90 | `show st_mobile serious at right_zoom` |
| 99 | `show st_techlead neutral at center_zoom` |
| 104 | `show st_techlead thinking at center_zoom` |
| 111 | `show st_techlead neutral at center_zoom` |
| 112 | `show st_mobile neutral at right_zoom` |
| 121 | `show st_techlead thinking at center_zoom` |
| 130 | `show st_mobile serious at right_zoom` |
| 146 | `show st_techlead neutral at center_zoom` |
| 150 | `show st_techlead serious at center_zoom` |
| 166 | `scene bg startup_coworking_tarde` |
| 171 | `show st_ceo neutral at right_zoom` |
| 176 | `show st_mentora thinking at left_zoom` |
| 177 | `show st_mobile thinking at center_zoom` |
| 194 | `show st_mobile serious at center_zoom` |
| 196 | `show st_ceo thinking at right_zoom` |
| 198 | `show st_mentora serious at left_zoom` |
| 204 | `show st_ceo thinking at right_zoom` |
| 206 | `show st_mentora serious at left_zoom` |
| 212 | `show st_ceo thinking at right_zoom` |
| 214 | `show st_mobile neutral at center_zoom` |
| 224 | `show st_mobile neutral at center_zoom` |
| 226 | `show st_ceo thinking at right_zoom` |
| 236 | `show st_mentora neutral at left_zoom` |
| 237 | `show st_mobile neutral at center_zoom` |
| 238 | `show st_ceo neutral at right_zoom` |
| 261 | `show st_techlead neutral at center_zoom` |
| 262 | `show st_mobile neutral at right_zoom` |
| 276 | `show st_mobile thinking at right_zoom` |
| 281 | `show st_mentora neutral at left_zoom` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 64 | `st_13_arquitetura` | `call st_fluxo_bancada("rastro") from _st13_fluxo_rastro` |
| 76 | `st_13_arquitetura` | `call pista_lembrar("st_p_tunel") from _pl_st13_idempotencia` |
| 79 | `st_13_arquitetura` | `call st_fluxo_bancada("correcao") from _st13_fluxo_correcao` |

</details>

<!-- story-docs:end -->
<a id="cena-14"></a>

### Semana 4 · Comemoração

Festa dos mil estudantes; contribuição e convivência não resolvem defeitos do produto.

Fonte: [game/story/rota_startup/st_14_comemoracao.rpy](../../game/story/rota_startup/st_14_comemoracao.rpy).

<!-- story-docs:begin game/story/rota_startup/st_14_comemoracao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_14_comemoracao` · linha 31 | Monto a playlist com o Davi. | `add_friendship_point("st_mobile", 1)` |
| `st_14_comemoracao` · linha 36 | Escrevo no quadro os nomes dos beta testers que mais mandaram feedback, com a Bia no topo. | `add_friendship_point("st_qualidade", 1)` |
| `st_14_comemoracao` · linha 46 | Preparo o guaraná com gelo e os copos para todo mundo. | `add_friendship_point("st_mentora", 1)` |
| `st_14_comemoracao` · linha 81 | “Aos mil, e aos que vão continuar usando.” | `add_friendship_point("st_techlead", 1)` |
| `st_14_comemoracao` · linha 88 | “Ao time que me recebeu tão bem.” | `add_friendship_point("st_mentora", 1)` |
| `st_14_comemoracao` · linha 95 | “Ao próximo bug que a gente vai achar antes do usuário.” | `add_friendship_point("st_qualidade", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 119 | `st_14_comemoracao` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `play music music_coffee_break_energized fadein 1.0` |
| 10 | `scene bg startup_terraco_noite` |
| 17 | `show st_ceo neutral at center_zoom` |
| 22 | `show st_mobile neutral at right_zoom` |
| 23 | `show st_mentora neutral at left_zoom` |
| 39 | `show st_qualidade neutral at right_zoom` |
| 60 | `show st_qualidade thinking at left_zoom` |
| 61 | `show st_techlead neutral at right_zoom` |
| 73 | `show st_ceo neutral at center_zoom` |
| 83 | `show st_techlead neutral at right_zoom` |
| 90 | `show st_mentora neutral at left_zoom` |
| 97 | `show st_qualidade neutral at left_zoom` |
| 111 | `$ rw_audio_direct("conversa")` |
| 114 | `show st_techlead thinking at center_zoom` |
| 129 | `play music music_home_dreamy fadein 1.5` |
| 130 | `scene bg quarto_noite` |
| 135 | `show st_estudante portrait at retrato_remoto` |
| 144 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 134 | `st_14_comemoracao` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_14_comemoracao_135` |
| 142 | `st_14_comemoracao` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-15"></a>

### Semana 5 · Gestão

Plano com capacidade limitada, riscos de lojas e métricas que retratem uso real.

Fonte: [game/story/rota_startup/st_15_gestao.rpy](../../game/story/rota_startup/st_15_gestao.rpy).

<!-- story-docs:begin game/story/rota_startup/st_15_gestao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_15_gestao` · `else` · linha 91 | Refaço o plano com os dois itens que a Bia confirmou como necessidade. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_15_gestao` · linha 110 | Registrar cada risco com dono, gatilho e plano: pico de cadastros no semestre, revisão das lojas e textos de privacidade. | `st_decidir("st_d15_riscos", True)` |
| `st_15_gestao` · linha 114 | Resolver os riscos quando aparecerem; somos rápidos. | `st_decidir("st_d15_riscos", False)` |
| `st_15_gestao` · linha 120 | Escolho os riscos que podem atrasar o lançamento e dou um dono e um gatilho para cada um. | Resposta: st_mentora "Isso. Poucos riscos, cada um com alguém cuidando." |
| `st_15_gestao` · linha 123 | Fazer uma planilha com todos os riscos possíveis, sem dono. | `st_decidir("st_d15_riscos", False)` |
| `st_15_gestao` · linha 131 | Escolho os riscos que podem atrasar o lançamento e dou um dono e um gatilho para cada um. | Resposta: st_mentora "Isso. Poucos riscos, cada um com alguém cuidando." |
| `st_15_gestao` · linha 170 | Total de downloads. | `st_decidir("st_d15_metrica", False)` |
| `st_15_gestao` · linha 176 | Escolho um número que mostre se o estudante voltou e confiou no total. | Resposta: st_ceo "Gente voltando e confiando. Isso responde a pergunta que todo fundo faz." |
| `st_15_gestao` · linha 180 | Retenção semanal (estudantes que voltam a lançar gastos) e quantos fecharam o mês com o total conferido. | `st_decidir("st_d15_metrica", True)` |
| `st_15_gestao` · linha 185 | Número de funcionalidades entregues. | `st_decidir("st_d15_metrica", False)` |
| `st_15_gestao` · linha 193 | Escolho um número que mostre se o estudante voltou e confiou no total. | Resposta: st_ceo "Gente voltando e confiando. Isso responde a pergunta que todo fundo faz." |
| `st_15_gestao` · linha 241 | “Com honestidade: a ansiedade aparece, mas o plano ajudou.” | `add_friendship_point("st_mentora", 1)` |
| `st_15_gestao` · linha 247 | “Tudo tranquilo!” | Resposta: st_mentora "Que bom. Se mudar, me fala." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 35 | `st_15_gestao` | `if st_acordo_opcao == "investigar_agora"` |
| 37 | `st_15_gestao` | `else` |
| 64 | `st_15_gestao` | `if st_plano_cobertura == len(ST_PLANO_NECESSARIOS)` |
| 74 | `st_15_gestao` | `else` |
| 81 | `st_15_gestao` | `if st_plano_cobertura == 0` |
| 83 | `st_15_gestao` | `elif 0 not in st_plano_selecionados` |
| 85 | `st_15_gestao` | `else` |
| 209 | `st_15_gestao` | `if mentoria_passos.get("startup", 0) >= 3` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_focused fadein 1.0` |
| 11 | `$ localidades_conteudo_limpar()` |
| 12 | `scene bg casarao_reuniao_dia` |
| 17 | `show st_mentora neutral at left_zoom` |
| 18 | `show st_techlead neutral at center_zoom` |
| 19 | `show st_mobile neutral at right_zoom` |
| 42 | `show st_mentora thinking at left_zoom` |
| 43 | `show st_qualidade neutral at right_zoom` |
| 65 | `show st_mentora neutral at left_zoom` |
| 70 | `show st_estudante portrait at retrato_remoto` |
| 80 | `show st_estudante portrait at retrato_remoto` |
| 88 | `show st_mentora serious at left_zoom` |
| 100 | `show st_mentora neutral at left_zoom` |
| 101 | `show st_mobile thinking at right_zoom` |
| 116 | `show st_mobile serious at right_zoom` |
| 125 | `show st_qualidade serious at center_zoom` |
| 134 | `show st_mobile neutral at right_zoom` |
| 149 | `show st_ceo neutral at right_zoom` |
| 155 | `show expression "images/artifacts/st_painel_metricas.png" as st_painel at artefato_tela` |
| 161 | `show st_ceo thinking at right_zoom` |
| 162 | `show st_qualidade thinking at left_zoom` |
| 172 | `show st_qualidade serious at left_zoom` |
| 177 | `show st_ceo neutral at right_zoom` |
| 182 | `show st_ceo neutral at right_zoom` |
| 187 | `show st_techlead serious at center_zoom` |
| 194 | `show st_ceo neutral at right_zoom` |
| 197 | `show st_qualidade neutral at left_zoom` |
| 204 | `show st_mentora neutral at center_zoom` |
| 223 | `$ localidades_conteudo_limpar()` |
| 224 | `scene bg startup_coworking_tarde` |
| 229 | `$ localidades_conteudo_mostrar("coworking", "kanban")` |
| 232 | `show st_mentora thinking at center_zoom` |
| 243 | `show st_mentora neutral at center_zoom` |
| 248 | `show st_mentora neutral at center_zoom` |
| 263 | `play music music_home_reflecting fadein 1.5` |
| 264 | `$ localidades_conteudo_limpar()` |
| 265 | `scene bg quarto_noite` |
| 274 | `play music music_home_dreamy fadein 1.0` |
| 275 | `$ localidades_conteudo_limpar()` |
| 276 | `scene black` |
| 284 | `$ localidades_conteudo_limpar()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 55 | `st_15_gestao` | `call atividade_planejamento("st_plano", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS, 2) from _st_15_plano_primeiro` |
| 69 | `st_15_gestao` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_15_gestao_67` |
| 77 | `st_15_gestao` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_15_gestao_75` |
| 79 | `st_15_gestao` | `call st_kanban_ensaio_bia(st_plano_selecionados) from _st_15_ensaio_bia` |
| 93 | `st_15_gestao` | `call atividade_planejamento("st_plano", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS, 2, retomar=True) from _st_15_plano_revisao` |
| 138 | `st_15_gestao` | `call screen av_documento_tela(anotacoes_documento("st_doc_riscos"))` |
| 165 | `st_15_gestao` | `call pista_lembrar("st_p_bolsa") from _pl_st15_metrica` |
| 214 | `st_15_gestao` | `call screen av_documento_tela(av_documentos_didaticos("startup")[0])` |
| 228 | `st_15_gestao` | `call screen artefatos_vivos_tela(rota="startup", em_cena=True)` |
| 258 | `st_15_gestao` | `call im_intermissao(5) from _im_startup_s5` |
| 272 | `st_15_gestao` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-16"></a>

### Semana 6 · Codificação

Escolha de abordagem, teste, PR pequeno e revisão. A oficina preserva configuração e evidência do app.

Fonte: [game/story/rota_startup/st_16_codificacao.rpy](../../game/story/rota_startup/st_16_codificacao.rpy).

<!-- story-docs:begin game/story/rota_startup/st_16_codificacao.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_16_codificacao` · linha 45 | Escrevo primeiro os testes do critério e do caso limite (R$ 100 vira R$ 80; cancelar mantém R$ 100) e abro um PR pequeno. | `st_escolher_abordagem("teste_pr")` |
| `st_16_codificacao` · linha 51 | Codifico rápido e testo depois no celular do Davi. | `st_escolher_abordagem("rapida")` |
| `st_16_codificacao` · linha 57 | Aproveito para reescrever a tela de gastos com uma biblioteca nova de animações. | `st_escolher_abordagem("reescrever")` |
| `st_16_codificacao` · `if st_abordagem != "teste_pr"` · linha 71 | Começo pelos dois testes da Bia e deixo o PR do tamanho do cartão. | `st_escolher_abordagem("teste_pr")` |
| `st_16_codificacao` · `if universidade_estado_tema("criterio", "startup") == "preparada"` · linha 93 | Reler a pergunta da aula antes de abrir a bancada. | Resposta: "Na margem da folha você lê: “A tela diz que cancelou. O que a lista e o total da Bia mostram?”" |
| `st_16_codificacao` · `if universidade_estado_tema("criterio", "startup") == "preparada"` · linha 98 | Abrir a bancada. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_16_codificacao` · linha 152 | O log grava e-mail, descrição e valor do gasto, que são dados pessoais. Sugiro registrar só o id e o status, e incluir um teste enviando o mesmo id duas vezes. | `st_decidir("st_d16_review", True)` |
| `st_16_codificacao` · linha 160 | Aprovo: o CI passou e o Davi tem mais experiência. | `st_decidir("st_d16_review", False)` |
| `st_16_codificacao` · linha 166 | Comento "isso está estranho, refaz". | `st_decidir("st_d16_review", False)` |
| `st_16_codificacao` · `if not st_d16_review` · linha 180 | Aponto a linha, explico o risco e sugiro a correção. | Resposta: "{i}Você escreve: \"Linha 42: o log grava e-mail, descrição e valor do gasto. São dados pessoais e iriam para o monitoramento. Sugestão: registrar só o id e o status. Falta também um teste que envie o mesmo id duas vezes.\"{/i}" |
| `st_16_codificacao` · linha 198 | "Valeu, ajustei o nome." | `add_friendship_point("st_mobile", 1)` |
| `st_16_codificacao` · linha 203 | Explico por que escolhi o nome e pergunto o que ele acha. | `add_friendship_point("st_mobile", 1)` |
| `st_16_codificacao` · linha 209 | Ajusto sem responder. | Resposta: st_mobile "Tudo certo, mas um \"ok\" ajuda a fechar a conversa." |
| `st_16_codificacao` · `visível se pista_tem("st_p_leitor")` · linha 213 | "Ajustei. E lembrei do clube: no leitor de tela, a lixeira dizia só 'botão'." | `pista_usar("st_p_leitor")`; `add_friendship_point("st_mobile", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 22 | `st_16_codificacao` | `if energia_cansaco()` |
| 63 | `st_16_codificacao` | `if st_abordagem != "teste_pr"` |
| 91 | `st_16_codificacao` | `if universidade_estado_tema("criterio", "startup") == "preparada"` |
| 94 | `st_16_codificacao` | `if universidade_caderno["startup"]["criterio"]["ideia"] == "resposta_visivel"` |
| 96 | `st_16_codificacao` | `else` |
| 109 | `st_16_codificacao` | `if _st_comparacao` |
| 113 | `st_16_codificacao` | `if _st_comparacao["presente"]` |
| 115 | `st_16_codificacao` | `else` |
| 117 | `st_16_codificacao` | `if _st_concluido` |
| 119 | `st_16_codificacao` | `else` |
| 172 | `st_16_codificacao` | `if not st_d16_review` |
| 234 | `st_16_codificacao` | `if rast_lacuna_achada("st_rast_exclusao")` |
| 236 | `st_16_codificacao` | `else` |
| 253 | `st_16_codificacao` | `if st_oficina_gastos.get("concluido") and st_gastos_pronto()` |
| 255 | `st_16_codificacao` | `else` |
| 271 | `st_16_codificacao` | `if "st_p_leitor" in pistas_usadas` |
| 274 | `st_16_codificacao` | `else` |
| 277 | `st_16_codificacao` | `if st_abordagem_primeira == "teste_pr"` |
| 279 | `st_16_codificacao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_1 fadein 1.0` |
| 11 | `scene bg startup_coworking_manha` |
| 17 | `show st_mobile neutral at left_zoom` |
| 18 | `show st_techlead neutral at right_zoom` |
| 29 | `show expression "images/artifacts/st_app_gastos.png" as tela_app at artefato_tela` |
| 36 | `show st_mobile neutral at left_zoom` |
| 37 | `show st_techlead thinking at right_zoom` |
| 47 | `show st_techlead neutral at right_zoom` |
| 53 | `show st_techlead serious at right_zoom` |
| 59 | `show st_mobile serious at left_zoom` |
| 64 | `show st_techlead neutral at right_zoom` |
| 86 | `show st_mobile neutral at left_zoom` |
| 105 | `show st_mobile neutral at left_zoom` |
| 129 | `scene bg startup_coworking_tarde` |
| 135 | `show st_mobile neutral at left_zoom` |
| 136 | `show st_techlead neutral at right_zoom` |
| 146 | `show st_techlead thinking at right_zoom` |
| 154 | `show st_mobile serious at left_zoom` |
| 157 | `show st_techlead neutral at right_zoom` |
| 162 | `show st_techlead serious at right_zoom` |
| 168 | `show st_mobile serious at left_zoom` |
| 173 | `show st_techlead neutral at right_zoom` |
| 182 | `show st_mobile neutral at left_zoom` |
| 185 | `show st_techlead neutral at right_zoom` |
| 191 | `show st_mobile thinking at left_zoom` |
| 200 | `show st_mobile neutral at left_zoom` |
| 206 | `show st_mobile neutral at left_zoom` |
| 210 | `show st_mobile neutral at left_zoom` |
| 216 | `show st_mobile thinking at left_zoom` |
| 227 | `show st_techlead thinking at center_zoom` |
| 233 | `show st_techlead neutral at center_zoom` |
| 245 | `show st_qualidade neutral at center_zoom` |
| 251 | `show st_qualidade thinking at center_zoom` |
| 258 | `scene bg startup_coworking_noite` |
| 264 | `show st_mobile neutral at left_zoom` |
| 265 | `show st_qualidade neutral at center_zoom` |
| 266 | `show st_techlead neutral at right_zoom` |
| 301 | `play music music_home_reflecting fadein 1.5` |
| 303 | `scene bg quarto_noite` |
| 316 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 103 | `st_16_codificacao` | `call st_oficina_exclusao from _st16_oficina_exclusao` |
| 232 | `st_16_codificacao` | `call rast_atividade("st_rast_exclusao") from _rast_st16` |
| 288 | `st_16_codificacao` | `call st_reserva_transferencia from _st16_reserva_transferencia` |
| 298 | `st_16_codificacao` | `call im_intermissao(6) from _im_startup_s6` |
| 312 | `st_16_codificacao` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-17"></a>

### Semana 7 · Testes e segurança

Carga do início do semestre, token, segurança e exclusão de conta: consequências retornam no lançamento.

Fonte: [game/story/rota_startup/st_17_testes_seguranca.rpy](../../game/story/rota_startup/st_17_testes_seguranca.rpy).

<!-- story-docs:begin game/story/rota_startup/st_17_testes_seguranca.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_17_testes_seguranca` · linha 43 | Simular dez vezes os cadastros e lançamentos de um dia normal, concentrados no horário do almoço, medindo se a lista abre em até 2 segundos. | `st_decidir("st_d17_carga", True)` |
| `st_17_testes_seguranca` · linha 49 | Pedir para cinco colegas abrirem o app ao mesmo tempo. | `st_decidir("st_d17_carga", False)` |
| `st_17_testes_seguranca` · linha 55 | Não precisa: serverless escala sozinho. | `st_decidir("st_d17_carga", False)` |
| `st_17_testes_seguranca` · `if not st_d17_carga` · linha 69 | Reproduzo o volume e o horário do pico e meço contra a meta de 2 segundos. | Resposta: st_qualidade "Agora o resultado diz alguma coisa, passe ou falhe. Roda à tarde, depois dos outros testes." |
| `st_17_testes_seguranca` · linha 97 | No armazenamento seguro do sistema do celular (Keychain no iPhone, Keystore no Android), com validade curta; o app nunca pede senha do banco. | `st_decidir("st_d17_token", True)` |
| `st_17_testes_seguranca` · linha 101 | No armazenamento comum do app, para facilitar. | `st_decidir("st_d17_token", False)` |
| `st_17_testes_seguranca` · linha 107 | Pedir a senha do banco e guardá-la criptografada no servidor. | `st_decidir("st_d17_token", False)` |
| `st_17_testes_seguranca` · `if not st_d17_token` · linha 120 | Uso o cofre do sistema e o consentimento da instituição, sem senha. | Resposta: st_techlead "Isso. Dado que você não guarda não vaza. E chave guardada no cofre vaza bem menos." |
| `st_17_testes_seguranca` · linha 140 | Apagar conta e dados financeiros no prazo do RNF02, revogar consentimentos, manter só o que a lei obriga, e explicar isso a ela. | `st_decidir("st_d17_exclusao", True)` |
| `st_17_testes_seguranca` · linha 145 | Desativar a conta, mas manter os gastos para métricas. | `st_decidir("st_d17_exclusao", False)` |
| `st_17_testes_seguranca` · linha 151 | Apagar só do celular dela. | `st_decidir("st_d17_exclusao", False)` |
| `st_17_testes_seguranca` · `if not st_d17_exclusao` · linha 164 | Apago nos dois lugares, revogo o consentimento e confirmo para a Bia. | Resposta: st_techlead "Isso. E vira uma tela de verdade: Configurações, Minha conta, Excluir conta. Com o prazo escrito." |
| `st_17_testes_seguranca` · linha 207 | Peço à Lorena para reproduzirmos juntos. | `add_friendship_point("st_qualidade", 1)` |
| `st_17_testes_seguranca` · linha 216 | Peço ao Otávio para olhar os logs da sincronização comigo. | `add_friendship_point("st_techlead", 1)` |
| `st_17_testes_seguranca` · linha 226 | Tento resolver por conta própria até tarde. | `energia_gastar(2, _("ficou até tarde sozinho"))`; `im_hora_extra_somar(60)`; `call mensagem_recebida_entrada("st_qualidade") from _feedback_st_17_testes_seguranca_233` |
| `st_17_testes_seguranca` · `visível se rast_lacuna_achada("st_rast_exclusao")` · linha 242 | Rodar o teste que você pediu na semana passada | `add_friendship_point("st_qualidade", 0.5)` |
| `st_17_testes_seguranca` · `visível se pista_tem("st_p_logs")` · linha 249 | Peço os logs ao Otávio e conferimos também o relatório de falhas que mandava o e-mail | `pista_usar("st_p_logs")`; `add_friendship_point("st_techlead", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 22 | `st_17_testes_seguranca` | `if st_oficina_gastos` |
| 23 | `st_17_testes_seguranca` | `if st_oficina_gastos.get("concluido") and st_gastos_pronto()` |
| 25 | `st_17_testes_seguranca` | `else` |
| 27 | `st_17_testes_seguranca` | `if energia_cansaco()` |
| 35 | `st_17_testes_seguranca` | `if rast_lacuna_achada("st_rast_exclusao")` |
| 61 | `st_17_testes_seguranca` | `if not st_d17_carga` |
| 73 | `st_17_testes_seguranca` | `if st_d17_carga` |
| 79 | `st_17_testes_seguranca` | `else` |
| 85 | `st_17_testes_seguranca` | `if st_acordo_opcao == "investigar_agora"` |
| 87 | `st_17_testes_seguranca` | `else` |
| 113 | `st_17_testes_seguranca` | `if not st_d17_token` |
| 157 | `st_17_testes_seguranca` | `if not st_d17_exclusao` |
| 201 | `st_17_testes_seguranca` | `if not rast_lacuna_achada("st_rast_exclusao")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_2 fadein 1.0` |
| 11 | `scene bg startup_coworking_manha` |
| 17 | `show st_qualidade neutral at left_zoom` |
| 18 | `show st_techlead neutral at right_zoom` |
| 29 | `show st_qualidade thinking at left_zoom` |
| 45 | `show st_qualidade neutral at left_zoom` |
| 51 | `show st_qualidade serious at left_zoom` |
| 57 | `show st_techlead serious at right_zoom` |
| 62 | `show st_qualidade thinking at left_zoom` |
| 70 | `show st_qualidade neutral at left_zoom` |
| 76 | `show st_techlead thinking at right_zoom` |
| 82 | `show st_techlead neutral at right_zoom` |
| 103 | `show st_techlead serious at right_zoom` |
| 109 | `show st_techlead serious at right_zoom` |
| 114 | `show st_techlead thinking at right_zoom` |
| 121 | `show st_techlead neutral at right_zoom` |
| 128 | `show st_estudante portrait at retrato_remoto` |
| 134 | `show st_qualidade neutral at left_zoom` |
| 147 | `show st_techlead serious at right_zoom` |
| 153 | `show st_qualidade serious at left_zoom` |
| 158 | `show st_techlead thinking at right_zoom` |
| 165 | `show st_techlead neutral at right_zoom` |
| 171 | `show st_estudante portrait at retrato_remoto` |
| 189 | `scene bg startup_coworking_tarde` |
| 197 | `show st_qualidade serious at left_zoom` |
| 209 | `show st_qualidade neutral at left_zoom` |
| 218 | `show st_techlead neutral at right_zoom` |
| 228 | `scene bg startup_coworking_noite` |
| 235 | `show st_qualidade portrait at retrato_remoto` |
| 252 | `show st_techlead neutral at right_zoom` |
| 262 | `play music music_home_reflecting fadein 1.5` |
| 263 | `scene bg quarto_noite` |
| 276 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 38 | `st_17_testes_seguranca` | `call pista_lembrar("st_p_conexoes") from _pl_st17_carga` |
| 127 | `st_17_testes_seguranca` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_17_testes_seguranca_128` |
| 170 | `st_17_testes_seguranca` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_17_testes_seguranca_170` |
| 187 | `st_17_testes_seguranca` | `call im_intermissao(7) from _im_startup_s7` |
| 234 | `st_17_testes_seguranca` | `call mensagem_recebida_entrada("st_qualidade") from _feedback_st_17_testes_seguranca_233` |
| 272 | `st_17_testes_seguranca` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
<a id="cena-18"></a>

### Semana 8 · Lançamento

Liberação gradual, aprovação das lojas, pico do semestre e demo day. O histórico da oficina define resultado técnico; decisões anteriores mudam dificuldades narradas.

Fonte: [game/story/rota_startup/st_18_lancamento.rpy](../../game/story/rota_startup/st_18_lancamento.rpy).

<!-- story-docs:begin game/story/rota_startup/st_18_lancamento.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_18_lancamento` · linha 34 | Enviar às lojas com antecedência, liberar aos poucos (10%, depois 50%, depois 100%), deixar o que é novo atrás de feature flag e acompanhar falhas e o tempo de abertura da lista. | `st_decidir("st_d18_rollout", True)` |
| `st_18_lancamento` · linha 40 | Liberar para 100% hoje à noite, de uma vez, para os números subirem antes do demo day. | `st_decidir("st_d18_rollout", False)` |
| `st_18_lancamento` · linha 46 | Esperar o demo day passar para lançar com calma. | `st_decidir("st_d18_rollout", False)` |
| `st_18_lancamento` · `if not st_d18_rollout` · linha 60 | Libero em etapas, com a novidade desligável e o painel aberto. | Resposta: st_mentora "Isso. Dez por cento hoje, metade amanhã, todo mundo na quarta cedo, se o painel deixar." |
| `st_18_lancamento` · linha 176 | Ensaio a fala da Bia com a Tainá. | `add_friendship_point("st_mentora", 1)` |
| `st_18_lancamento` · linha 184 | Confiro o painel de métricas com o Otávio. | `add_friendship_point("st_techlead", 1)` |
| `st_18_lancamento` · linha 191 | Testo o celular da demo com o Davi. | `add_friendship_point("st_mobile", 1)` |
| `st_18_lancamento` · linha 198 | Reviso com a Lorena se os slides têm contraste e legenda. | `add_friendship_point("st_qualidade", 1)` |
| `st_18_lancamento` · `visível se pista_tem("st_p_retencao")` · linha 205 | Ensaio com o Vinícius e a Tainá a resposta sobre retenção, a única pergunta do ensaio na Maré | `pista_usar("st_p_retencao")`; `add_friendship_point("st_mentora", 1)`; `add_friendship_point("st_ceo", 0.5)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 24 | `st_18_lancamento` | `if energia_cansaco()` |
| 52 | `st_18_lancamento` | `if not st_d18_rollout` |
| 77 | `st_18_lancamento` | `if st_d17_exclusao` |
| 82 | `st_18_lancamento` | `else` |
| 116 | `st_18_lancamento` | `if st_d17_carga` |
| 121 | `st_18_lancamento` | `else` |
| 242 | `st_18_lancamento` | `if "st_p_retencao" in pistas_usadas` |
| 247 | `st_18_lancamento` | `if st_acordo_opcao == "investigar_agora"` |
| 249 | `st_18_lancamento` | `else` |
| 273 | `st_18_lancamento` | `if _st_entrega` |
| 274 | `st_18_lancamento` | `if projeto_avaliar("startup")["status"] == "consistente"` |
| 276 | `st_18_lancamento` | `else` |
| 278 | `st_18_lancamento` | `if mentoria_conq_startup` |
| 300 | `st_18_lancamento` | `if _st_status == "consistente"` |
| 302 | `st_18_lancamento` | `elif _st_status == "revisao"` |
| 304 | `st_18_lancamento` | `elif _st_status == "pendente"` |
| 306 | `st_18_lancamento` | `else` |
| 310 | `st_18_lancamento` | `if _st_reserva["estado"] == "concluido"` |
| 311 | `st_18_lancamento` | `if _st_reserva["defeito_visto"]` |
| 313 | `st_18_lancamento` | `else` |
| 315 | `st_18_lancamento` | `elif _st_reserva["estado"] == "pendente"` |
| 317 | `st_18_lancamento` | `if _st_reserva["estado"] != "nao_feito" or universidade_estado_tema("criterio", "startup") != "nova"` |
| 324 | `st_18_lancamento` | `if get_friendship_point("st_mentora") >= 6` |
| 331 | `st_18_lancamento` | `if get_friendship_point("st_techlead") >= 6` |
| 338 | `st_18_lancamento` | `if get_friendship_point("st_mobile") >= 6` |
| 345 | `st_18_lancamento` | `if get_friendship_point("st_qualidade") >= 6` |
| 352 | `st_18_lancamento` | `if st_conq_equipe` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_motivated fadein 1.0` |
| 11 | `$ localidades_conteudo_limpar()` |
| 12 | `scene bg startup_coworking_manha` |
| 18 | `show st_mentora neutral at left_zoom` |
| 19 | `show st_mobile neutral at center_zoom` |
| 20 | `show st_techlead neutral at right_zoom` |
| 36 | `show st_techlead neutral at right_zoom` |
| 42 | `show st_techlead serious at right_zoom` |
| 48 | `show st_mentora serious at left_zoom` |
| 53 | `show st_mobile thinking at center_zoom` |
| 61 | `show st_mentora neutral at left_zoom` |
| 64 | `show st_mobile neutral at center_zoom` |
| 74 | `show st_qualidade neutral at left_zoom` |
| 96 | `play music music_office_concentrated_2 fadein 1.0` |
| 97 | `$ localidades_conteudo_limpar()` |
| 100 | `scene bg startup_coworking_tarde` |
| 105 | `show expression "images/artifacts/st_painel_metricas.png" as tela_painel at artefato_tela` |
| 110 | `$ localidades_conteudo_mostrar("coworking", "metricas")` |
| 112 | `show st_qualidade thinking at left_zoom` |
| 113 | `show st_techlead thinking at right_zoom` |
| 122 | `$ rw_audio_direct("problema")` |
| 125 | `show st_mobile serious at center_zoom` |
| 131 | `$ rw_audio_direct("recuperacao")` |
| 146 | `$ localidades_conteudo_limpar()` |
| 148 | `scene bg transito_tarde` |
| 154 | `$ localidades_conteudo_limpar()` |
| 156 | `scene bg demo_day_auditorio` |
| 162 | `show st_ceo neutral at left_zoom` |
| 163 | `show st_estudante neutral at right_zoom` |
| 178 | `show st_mentora neutral at left_zoom` |
| 179 | `show st_estudante neutral at right_zoom` |
| 186 | `show st_techlead neutral at right_zoom` |
| 193 | `show st_mobile neutral at center_zoom` |
| 200 | `show st_qualidade thinking at left_zoom` |
| 209 | `show st_mentora neutral at left_zoom` |
| 210 | `show st_ceo thinking at right_zoom` |
| 224 | `show bg demo_day_auditorio at demoday_luz(0.62)` |
| 229 | `show st_ceo neutral at demoday_palco` |
| 255 | `show st_estudante neutral at demoday_palco` |
| 258 | `$ cg_mostrar("u5")` |
| 291 | `show bg demo_day_auditorio at demoday_luz(1.0)` |
| 296 | `show st_mentora neutral at center_zoom` |
| 298 | `$ rw_audio_direct("resultado")` |
| 325 | `show st_mentora neutral at left_zoom` |
| 332 | `show st_techlead neutral at right_zoom` |
| 339 | `show st_mobile neutral at left_zoom` |
| 346 | `show st_qualidade neutral at right_zoom` |
| 353 | `show st_mentora neutral at left_zoom` |
| 354 | `show st_mobile neutral at center_zoom` |
| 355 | `show st_techlead neutral at right_zoom` |
| 366 | `play music music_home_reflecting fadein 1.5` |
| 368 | `$ localidades_conteudo_limpar()` |
| 369 | `scene bg quarto_noite` |
| 382 | `$ localidades_conteudo_limpar()` |
| 383 | `scene black` |
| 391 | `$ localidades_conteudo_limpar()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 29 | `st_18_lancamento` | `call pista_lembrar("st_p_loja") from _pl_st18_rollout` |
| 142 | `st_18_lancamento` | `call im_intermissao(8) from _im_startup_s8` |
| 238 | `st_18_lancamento` | `call screen av_documento_tela(notebook_documento("st_doc_coorte"))` |
| 265 | `st_18_lancamento` | `call screen projeto_painel("startup", em_cena=True, publicar=True)` |
| 271 | `st_18_lancamento` | `call screen st_produto_previa` |
| 378 | `st_18_lancamento` | `call screen contacts_screen` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · mentoria

Fonte: [game/story/intermissoes/startup/mentoria.rpy](../../game/story/intermissoes/startup/mentoria.rpy).

<!-- story-docs:begin game/story/intermissoes/startup/mentoria.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_startup_mentoria_2` · linha 95 | "O que você acha?" | Resposta: st_npc_rayane "Acho que é arrastando. Tô arrastando... não vai." |
| `im_startup_mentoria_2` · linha 99 | Apontar o lugar certo na tela | Resposta: st_npc_rayane "Ah, tá. Pronto." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `im_startup_mentoria_1` | `if im_op["poi"] == "terraco"` |
| 17 | `im_startup_mentoria_1` | `else` |
| 59 | `im_startup_mentoria_1` | `if energia_cansaco()` |
| 75 | `im_startup_mentoria_2` | `if im_op["poi"] == "terraco"` |
| 77 | `im_startup_mentoria_2` | `else` |
| 86 | `im_startup_mentoria_2` | `if im_semana_atual <= 5` |
| 88 | `im_startup_mentoria_2` | `else` |
| 113 | `im_startup_mentoria_2` | `if im_semana_atual <= 5` |
| 115 | `im_startup_mentoria_2` | `else` |
| 136 | `im_startup_mentoria_3` | `if im_op["poi"] == "terraco"` |
| 138 | `im_startup_mentoria_3` | `else` |
| 151 | `im_startup_mentoria_3` | `if im_semana_atual <= 5` |
| 159 | `im_startup_mentoria_3` | `if im_semana_atual <= 4` |
| 161 | `im_startup_mentoria_3` | `else` |
| 163 | `im_startup_mentoria_3` | `else` |
| 179 | `im_startup_mentoria_3` | `if energia_cansaco()` |
| 191 | `im_startup_mentoria_4` | `if im_op["poi"] == "terraco"` |
| 193 | `im_startup_mentoria_4` | `else` |
| 222 | `im_startup_mentoria_4` | `if im_semana_atual >= 8` |
| 226 | `im_startup_mentoria_4` | `else` |
| 255 | `im_startup_mentoria_5` | `if im_op["poi"] == "terraco"` |
| 257 | `im_startup_mentoria_5` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 19 | `show st_qualidade neutral at left_zoom` |
| 20 | `show st_estudante neutral at right_zoom` |
| 24 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at center_zoom` |
| 26 | `show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana` |
| 30 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at center_zoom` |
| 36 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane` |
| 39 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane` |
| 42 | `show st_qualidade thinking` |
| 47 | `show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana at center_zoom` |
| 50 | `show st_estudante thinking` |
| 53 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at center_zoom` |
| 56 | `show st_qualidade neutral` |
| 57 | `show st_estudante neutral` |
| 79 | `show st_qualidade neutral at left_zoom` |
| 92 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane at center_zoom` |
| 96 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 100 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane` |
| 102 | `show st_qualidade serious` |
| 105 | `show st_qualidade neutral` |
| 109 | `show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana at center_zoom` |
| 111 | `show st_qualidade thinking` |
| 117 | `show st_qualidade neutral` |
| 121 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane at center_zoom` |
| 140 | `show st_qualidade neutral at left_zoom` |
| 143 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at center_zoom` |
| 146 | `show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana` |
| 149 | `show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana` |
| 154 | `show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana` |
| 156 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana` |
| 158 | `show st_qualidade thinking` |
| 166 | `show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana` |
| 168 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana` |
| 170 | `show st_qualidade thinking` |
| 175 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana` |
| 177 | `show st_qualidade neutral` |
| 195 | `show st_qualidade neutral at left_zoom` |
| 196 | `show st_estudante neutral at right_zoom` |
| 199 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at center_zoom` |
| 203 | `show expression npc_sprite("st_npc_italo", "neutral") as st_npc_italo at center_zoom` |
| 207 | `show expression npc_sprite("st_npc_italo", "neutral") as st_npc_italo` |
| 210 | `show expression npc_sprite("st_npc_italo", "thinking") as st_npc_italo` |
| 213 | `show st_qualidade thinking` |
| 218 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at center_zoom` |
| 221 | `show st_estudante thinking` |
| 224 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 228 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 231 | `show expression npc_sprite("st_npc_italo", "neutral") as st_npc_italo at center_zoom` |
| 233 | `show st_qualidade neutral` |
| 236 | `show st_estudante neutral` |
| 237 | `show expression npc_sprite("st_npc_italo", "positive") as st_npc_italo` |
| 240 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at center_zoom` |
| 259 | `show st_qualidade neutral at left_zoom` |
| 260 | `show st_estudante neutral at right_zoom` |
| 263 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at center_zoom` |
| 266 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 268 | `show st_qualidade thinking` |
| 273 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 276 | `show st_qualidade neutral` |
| 282 | `show st_mobile portrait at retrato_remoto` |
| 287 | `show st_estudante neutral at right_zoom` |
| 289 | `show st_qualidade neutral` |
| 291 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at center_zoom` |
| 295 | `show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana at center_zoom` |
| 299 | `show st_estudante thinking` |
| 302 | `show st_estudante neutral` |
| 305 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at center_zoom` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 67 | `im_startup_mentoria_1` | `call convivencia_trocar_contato("st_npc_joana")` |
| 68 | `im_startup_mentoria_1` | `call convivencia_trocar_contato("st_npc_rayane")` |
| 128 | `im_startup_mentoria_2` | `call convivencia_trocar_contato("st_npc_rayane")` |
| 129 | `im_startup_mentoria_2` | `call convivencia_trocar_contato("st_npc_joana")` |
| 184 | `im_startup_mentoria_3` | `call convivencia_trocar_contato("st_npc_joana")` |
| 247 | `im_startup_mentoria_4` | `call convivencia_trocar_contato("st_npc_rayane")` |
| 248 | `im_startup_mentoria_4` | `call convivencia_trocar_contato("st_npc_italo")` |
| 281 | `im_startup_mentoria_5` | `call mensagem_recebida_entrada("st_mobile") from _feedback_mentoria_281` |
| 313 | `im_startup_mentoria_5` | `call convivencia_trocar_contato("st_npc_rayane")` |
| 314 | `im_startup_mentoria_5` | `call convivencia_trocar_contato("st_npc_joana")` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · retornos_pessoas

Fonte: [game/story/intermissoes/startup/retornos_pessoas.rpy](../../game/story/intermissoes/startup/retornos_pessoas.rpy).

<!-- story-docs:begin game/story/intermissoes/startup/retornos_pessoas.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_startup_retorno_italo` · linha 15 | Anotar a diferença entre lembrar e entender na primeira vez | Resposta: st_npc_italo "Então não coloca que todo mundo entende só porque eu consegui agora. Eu treinei." |
| `im_startup_retorno_italo` · linha 17 | Pedir que ele explique a tarefa com as próprias palavras | Resposta: st_npc_italo "Eu comprei o almoço. Quero guardar quanto foi e conferir quanto já saiu neste mês. Sem adivinhar o nome de cada botão." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 2 | `im_startup_retorno_italo` | `if not npc_retorno_disponivel("st_npc_italo")` |
| 24 | `im_startup_retorno_italo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 4 | `show st_npc_italo retorno_neutral at center_zoom` |
| 8 | `show st_npc_italo retorno_positive` |
| 12 | `show st_npc_italo retorno_thinking` |
| 18 | `show st_npc_italo retorno_neutral` |
| 20 | `show st_npc_italo retorno_neutral` |
| 26 | `show st_npc_italo retorno_positive` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 31 | `im_startup_retorno_italo` | `call convivencia_trocar_contato("st_npc_italo")` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s01

Fonte: [game/story/intermissoes/startup/s01.rpy](../../game/story/intermissoes/startup/s01.rpy).

<!-- story-docs:begin game/story/intermissoes/startup/s01.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_startup_s1_conversar_st_mentora` · linha 164 | Por que tanta gente desinstala o app. | Resposta: st_mentora "Essa é das boas. Ninguém aqui sabe responder ainda, só tem palpite." |
| `im_startup_s1_conversar_st_mentora` · linha 166 | Se o total errado acontece sempre ou só às vezes. | Resposta: st_mentora "Ótima. A gente só tem as reclamações. Ninguém viu acontecer ainda." |
| `im_startup_s1_conversar_st_mentora` · linha 168 | Como saber o que o estudante precisa, e não o que a gente acha. | Resposta: st_mentora "Essa é a pergunta do meu trabalho inteiro. Bom começo." |
| `im_startup_s1_conversar_st_ceo` · linha 222 | "Um milhão de estudantes." | Resposta: st_ceo "Ótimo! Número redondo gruda. Era essa a ideia!" |
| `im_startup_s1_conversar_st_ceo` · linha 225 | "Que é um app de dinheiro. Não sei bem para quê." | Resposta: st_ceo "Ai. Justo. Muito justo. Eu falo de mercado antes de falar de quem usa." |
| `im_startup_s1_conversar_st_ceo` · linha 228 | "A parte em que você contava moeda no fim do mês." | Resposta: st_ceo "Sério? Essa parte dura quinze segundos! Talvez devesse durar mais." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 36 | `im_startup_descansar_cafe` | `if energia_cansaco()` |
| 41 | `im_startup_descansar_cafe` | `else` |
| 49 | `im_startup_descansar_terraco` | `if im_semana_atual == 6` |
| 50 | `im_startup_descansar_terraco` | `if game_hour < 19` |
| 52 | `im_startup_descansar_terraco` | `else` |
| 54 | `im_startup_descansar_terraco` | `if energia_cansaco()` |
| 57 | `im_startup_descansar_terraco` | `else` |
| 65 | `im_startup_descansar_ponto` | `if energia_cansaco()` |
| 69 | `im_startup_descansar_ponto` | `elif im_semana_atual == 1` |
| 73 | `im_startup_descansar_ponto` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `scene bg startup_coworking_tarde` |
| 13 | `show st_mentora neutral at center_zoom` |
| 16 | `show st_mentora thinking at center_zoom` |
| 20 | `show st_mentora neutral at center_zoom` |
| 34 | `play sound "audio/effects/xicara_cafe.ogg"` |
| 85 | `show st_mobile neutral at left_zoom` |
| 90 | `show st_mobile thinking at left_zoom` |
| 93 | `show st_mobile neutral at left_zoom` |
| 105 | `show st_mobile neutral at left_zoom` |
| 108 | `play sound "audio/effects/teclado.ogg"` |
| 111 | `show st_mobile thinking at left_zoom` |
| 118 | `show st_mobile neutral at left_zoom` |
| 124 | `show st_mobile thinking at left_zoom` |
| 128 | `show st_mobile neutral at left_zoom` |
| 135 | `show st_techlead neutral at right_zoom` |
| 139 | `show st_techlead thinking at right_zoom` |
| 142 | `show st_techlead neutral at right_zoom` |
| 155 | `show st_mentora neutral at left_zoom` |
| 160 | `show st_mentora thinking at left_zoom` |
| 170 | `show st_mentora neutral at left_zoom` |
| 184 | `show st_mentora neutral at left_zoom` |
| 195 | `show st_qualidade neutral at right_zoom` |
| 200 | `show st_qualidade thinking at right_zoom` |
| 206 | `show st_qualidade neutral at right_zoom` |
| 215 | `show st_ceo neutral at center_zoom` |
| 226 | `show st_ceo thinking at center_zoom` |
| 230 | `show st_ceo thinking at center_zoom` |
| 233 | `show st_ceo base_positive at center_zoom` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 171 | `im_startup_s1_conversar_st_mentora` | `call objeto_emprestimo_caneta("st_mentora") from _objeto_caneta_startup` |
| 175 | `im_startup_s1_conversar_st_mentora` | `call objeto_devolver_caneta("st_mentora") from _objeto_caneta_startup_volta` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s02

Fonte: [game/story/intermissoes/startup/s02.rpy](../../game/story/intermissoes/startup/s02.rpy).

<!-- story-docs:begin game/story/intermissoes/startup/s02.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 12 | `im_startup_abertura_2` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `scene bg startup_coworking_tarde` |
| 17 | `show st_techlead neutral at right_zoom` |
| 21 | `show st_techlead thinking at right_zoom` |
| 34 | `show st_techlead serious at right_zoom` |
| 38 | `show st_mobile neutral at left_zoom` |
| 43 | `show st_techlead neutral at right_zoom` |
| 54 | `show st_techlead neutral at right_zoom` |
| 59 | `show st_techlead thinking at right_zoom` |
| 64 | `show st_techlead neutral at right_zoom` |
| 73 | `show st_mobile neutral at left_zoom` |
| 77 | `show st_mobile thinking at left_zoom` |
| 81 | `show st_mobile neutral at left_zoom` |
| 91 | `show st_ceo neutral at center_zoom` |
| 95 | `show st_ceo thinking at center_zoom` |
| 101 | `show st_ceo neutral at center_zoom` |
| 121 | `show st_mentora neutral at left_zoom` |
| 126 | `show st_mentora thinking at left_zoom` |
| 130 | `show st_mentora neutral at left_zoom` |
| 139 | `show st_estudante neutral at right_zoom` |
| 144 | `show st_estudante thinking at right_zoom` |
| 148 | `show st_estudante base_positive at right_zoom` |
| 157 | `show st_qualidade neutral at left_zoom` |
| 161 | `show st_qualidade thinking at left_zoom` |
| 166 | `show st_estudante neutral at right_zoom` |
| 174 | `show st_qualidade neutral at left_zoom` |
| 179 | `show st_estudante thinking at right_zoom` |
| 183 | `show st_qualidade thinking at left_zoom` |
| 193 | `show st_qualidade neutral at left_zoom` |
| 198 | `show st_qualidade thinking at left_zoom` |
| 202 | `show st_qualidade neutral at left_zoom` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 117 | `im_startup_s2_estudar_sala_vidro` | `call interior_examinar("trocado_roteiro") from _interior_trocado_roteiro` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s03

Fonte: [game/story/intermissoes/startup/s03.rpy](../../game/story/intermissoes/startup/s03.rpy).

<!-- story-docs:begin game/story/intermissoes/startup/s03.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 12 | `im_startup_abertura_3` | `if energia_cansaco()` |
| 56 | `im_startup_s3_conversar_st_techlead` | `if st_incidente_sabado` |
| 58 | `im_startup_s3_conversar_st_techlead` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `scene bg startup_coworking_tarde` |
| 17 | `show st_mobile neutral at left_zoom` |
| 21 | `show st_mobile thinking at left_zoom` |
| 24 | `show st_mobile neutral at left_zoom` |
| 35 | `show st_mentora neutral at left_zoom` |
| 39 | `show st_mentora thinking at left_zoom` |
| 45 | `show st_mentora neutral at left_zoom` |
| 53 | `show st_techlead thinking at right_zoom` |
| 64 | `show st_techlead neutral at right_zoom` |
| 85 | `show st_ceo neutral at center_zoom` |
| 89 | `show st_ceo thinking at center_zoom` |
| 95 | `show st_ceo neutral at center_zoom` |
| 103 | `show st_estudante neutral at right_zoom` |
| 109 | `show st_estudante thinking at right_zoom` |
| 113 | `show st_estudante neutral at right_zoom` |
| 121 | `show st_qualidade neutral at left_zoom` |
| 127 | `show st_estudante neutral at right_zoom` |
| 136 | `show st_estudante thinking at right_zoom` |
| 141 | `show st_qualidade thinking at left_zoom` |
| 153 | `show st_qualidade neutral at left_zoom` |
| 157 | `show st_qualidade thinking at left_zoom` |
| 161 | `show st_qualidade neutral at left_zoom` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s04

Fonte: [game/story/intermissoes/startup/s04.rpy](../../game/story/intermissoes/startup/s04.rpy).

<!-- story-docs:begin game/story/intermissoes/startup/s04.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_startup_s4_conversar_st_ceo` · linha 54 | Ajudo a deixar o texto mais simples. | Resposta: "{i}Você troca “confiam na GranaGo para cuidar do dinheiro” por “mil estudantes já entraram na GranaGo”. Entrar é fato; confiar ainda precisa de número.{/i}" |
| `im_startup_s4_conversar_st_ceo` · linha 57 | Pergunto quantos desses mil voltam a usar. | Resposta: st_ceo "Mil! ..." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 12 | `im_startup_abertura_4` | `if energia_cansaco()` |
| 47 | `im_startup_s4_conversar_st_ceo` | `if game_hour < 15` |
| 50 | `im_startup_s4_conversar_st_ceo` | `else` |
| 63 | `im_startup_s4_conversar_st_ceo` | `if game_hour < 15` |
| 66 | `im_startup_s4_conversar_st_ceo` | `else` |
| 82 | `im_startup_s4_conversar_st_mentora` | `if st_acordo_opcao == "investigar_agora"` |
| 85 | `im_startup_s4_conversar_st_mentora` | `else` |
| 101 | `im_startup_s4_estudar_sala_vidro` | `if energia_cansaco()` |
| 103 | `im_startup_s4_estudar_sala_vidro` | `else` |
| 121 | `im_startup_s4_conversar_st_techlead` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `scene bg startup_coworking_tarde` |
| 21 | `show st_mobile retorno at left_zoom` |
| 28 | `show st_mobile retorno_thinking at left_zoom` |
| 32 | `show st_mobile retorno_positive at left_zoom` |
| 43 | `show st_ceo retorno at right_zoom` |
| 58 | `show st_ceo retorno_thinking at right_zoom` |
| 62 | `show st_ceo retorno_positive at right_zoom` |
| 75 | `show st_mentora retorno at left_zoom` |
| 81 | `show st_mentora retorno_thinking at left_zoom` |
| 88 | `show st_mentora retorno_positive at left_zoom` |
| 113 | `show st_techlead retorno at right_zoom` |
| 119 | `show st_techlead retorno_thinking at right_zoom` |
| 123 | `show st_techlead retorno_positive at right_zoom` |
| 134 | `show st_estudante retorno at left_zoom` |
| 139 | `show st_estudante retorno_thinking at left_zoom` |
| 142 | `show st_estudante retorno_positive at left_zoom` |
| 152 | `show st_estudante neutral at left_zoom` |
| 162 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane at center_zoom` |
| 165 | `show st_estudante thinking at left_zoom` |
| 170 | `show st_qualidade thinking at right_zoom` |
| 182 | `show st_qualidade neutral at right_zoom` |
| 187 | `show st_qualidade thinking at right_zoom` |
| 190 | `show st_qualidade neutral at right_zoom` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s05

Fonte: [game/story/intermissoes/startup/s05.rpy](../../game/story/intermissoes/startup/s05.rpy).

<!-- story-docs:begin game/story/intermissoes/startup/s05.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_startup_s5_conversar_st_mobile` · linha 91 | Rio junto: o pão de queijo dourado é bom demais. | Resposta: st_mobile "Né? Levei uma tarde nesse pão de queijo. Tem até brilho." |
| `im_startup_s5_conversar_st_mobile` · linha 94 | Lembro que as medalhas não morreram, só foram para depois. | Resposta: st_mobile "Depois da 1.0. Eu sei, eu sei. Eu tava na sala." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 10 | `im_startup_abertura_5` | `if energia_cansaco()` |
| 119 | `im_startup_s5_conversar_st_mentora` | `if energia_cansaco()` |
| 132 | `im_startup_s5_estudar_sala_vidro` | `if energia_cansaco()` |
| 216 | `im_startup_s5_conversar_st_qualidade` | `if mentoria_feitos() >= 3` |
| 219 | `im_startup_s5_conversar_st_qualidade` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 19 | `show st_techlead neutral at right_zoom` |
| 24 | `show st_techlead thinking at right_zoom` |
| 31 | `show st_techlead serious at right_zoom` |
| 34 | `show st_techlead neutral at right_zoom` |
| 44 | `show st_techlead neutral at right_zoom` |
| 48 | `show st_techlead thinking at right_zoom` |
| 51 | `show st_techlead neutral at right_zoom` |
| 59 | `show st_mobile serious at left_zoom` |
| 65 | `show st_mobile thinking at left_zoom` |
| 71 | `show st_mobile serious at left_zoom` |
| 75 | `show st_mobile neutral at left_zoom` |
| 85 | `show st_mobile serious at left_zoom` |
| 92 | `show st_mobile neutral at left_zoom` |
| 95 | `show st_mobile thinking at left_zoom` |
| 97 | `show st_mobile neutral at left_zoom` |
| 109 | `show st_mentora neutral at left_zoom` |
| 113 | `show st_mentora thinking at left_zoom` |
| 117 | `show st_mentora neutral at left_zoom` |
| 142 | `show st_ceo neutral at right_zoom` |
| 147 | `play sound "audio/effects/cell_vibration.ogg"` |
| 149 | `show st_ceo thinking at right_zoom` |
| 154 | `show st_ceo neutral at right_zoom` |
| 165 | `show st_estudante thinking at left_zoom` |
| 171 | `show st_estudante neutral at left_zoom` |
| 182 | `show st_estudante neutral at left_zoom` |
| 186 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at center_zoom` |
| 190 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane` |
| 192 | `show st_estudante thinking at left_zoom` |
| 194 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane` |
| 198 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 210 | `show st_qualidade neutral at right_zoom` |
| 213 | `show st_qualidade thinking at right_zoom` |
| 217 | `show st_qualidade neutral at right_zoom` |
| 221 | `show st_qualidade neutral at right_zoom` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s06

Fonte: [game/story/intermissoes/startup/s06.rpy](../../game/story/intermissoes/startup/s06.rpy).

<!-- story-docs:begin game/story/intermissoes/startup/s06.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 10 | `im_startup_abertura_6` | `if energia_cansaco()` |
| 50 | `im_startup_s6_conversar_st_mobile` | `if energia_cansaco()` |
| 65 | `im_startup_s6_ajudar_st_techlead` | `if pista_tem("st_p_conexoes")` |
| 67 | `im_startup_s6_ajudar_st_techlead` | `else` |
| 109 | `im_startup_s6_estudar_sala_vidro` | `if energia_cansaco()` |
| 121 | `im_startup_s6_conversar_st_estudante` | `if mentoria_feitos() >= 1` |
| 123 | `im_startup_s6_conversar_st_estudante` | `else` |
| 149 | `im_startup_s6_observar_cafe` | `if mentoria_feitos() < 1` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 19 | `show st_mobile neutral at left_zoom` |
| 25 | `show st_mobile thinking at left_zoom` |
| 30 | `show st_mobile serious at left_zoom` |
| 34 | `show st_mobile neutral at left_zoom` |
| 43 | `show st_mobile neutral at left_zoom` |
| 48 | `show st_mobile thinking at left_zoom` |
| 52 | `show st_mobile neutral at left_zoom` |
| 60 | `show st_techlead neutral at right_zoom` |
| 69 | `show st_techlead thinking at right_zoom` |
| 76 | `show st_techlead serious at right_zoom` |
| 78 | `show st_techlead neutral at right_zoom` |
| 87 | `show st_techlead neutral at right_zoom` |
| 91 | `show st_techlead thinking at right_zoom` |
| 94 | `show st_techlead neutral at right_zoom` |
| 119 | `show st_estudante neutral at left_zoom` |
| 126 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at center_zoom` |
| 129 | `show st_estudante thinking at left_zoom` |
| 133 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at center_zoom` |
| 135 | `show st_estudante neutral at left_zoom` |
| 147 | `show st_estudante neutral at left_zoom` |
| 155 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at center_zoom` |
| 157 | `show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana` |
| 163 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at center_zoom` |
| 165 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 167 | `show st_estudante thinking at left_zoom` |
| 170 | `show st_estudante neutral at left_zoom` |
| 184 | `show st_mentora neutral at left_zoom` |
| 188 | `show st_mentora thinking at left_zoom` |
| 191 | `show st_mentora neutral at left_zoom` |
| 200 | `show st_qualidade neutral at right_zoom` |
| 204 | `show st_qualidade thinking at right_zoom` |
| 208 | `show st_qualidade neutral at right_zoom` |
| 220 | `show st_ceo neutral at right_zoom` |
| 228 | `show st_ceo thinking at right_zoom` |
| 236 | `show st_ceo neutral at right_zoom` |
| 246 | `show st_ceo neutral at right_zoom` |
| 249 | `show st_ceo thinking at right_zoom` |
| 252 | `show st_ceo neutral at right_zoom` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s07

Fonte: [game/story/intermissoes/startup/s07.rpy](../../game/story/intermissoes/startup/s07.rpy).

<!-- story-docs:begin game/story/intermissoes/startup/s07.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 11 | `im_startup_abertura_7` | `if energia_cansaco()` |
| 33 | `im_startup_s7_conversar_st_techlead` | `if energia_cansaco()` |
| 57 | `im_startup_s7_ajudar_st_mobile` | `if pista_tem("st_p_loja")` |
| 60 | `im_startup_s7_ajudar_st_mobile` | `else` |
| 69 | `im_startup_s7_ajudar_st_mobile` | `if energia_cansaco()` |
| 122 | `im_startup_s7_conversar_st_mentora` | `if energia_cansaco()` |
| 156 | `im_startup_s7_observar_bandejao` | `if st_d17_carga` |
| 158 | `im_startup_s7_observar_bandejao` | `else` |
| 200 | `im_startup_s7_ajudar_st_ceo` | `if pista_tem("st_p_retencao")` |
| 202 | `im_startup_s7_ajudar_st_ceo` | `else` |
| 221 | `im_startup_s7_ajudar_st_ceo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 20 | `show st_techlead neutral at center_zoom` |
| 24 | `show st_techlead thinking` |
| 29 | `show st_techlead neutral` |
| 45 | `show st_mobile neutral at center_zoom` |
| 50 | `show st_mobile thinking` |
| 55 | `show st_mobile neutral` |
| 77 | `show st_mobile thinking at center_zoom` |
| 83 | `show st_mobile neutral` |
| 97 | `show st_mobile neutral at right_zoom` |
| 111 | `show st_mentora thinking at center_zoom` |
| 116 | `show st_mentora neutral` |
| 133 | `show st_estudante neutral at center_zoom` |
| 138 | `show st_estudante thinking` |
| 141 | `show st_estudante neutral` |
| 151 | `show st_estudante neutral at right_zoom` |
| 160 | `show st_estudante thinking` |
| 166 | `show st_estudante neutral` |
| 175 | `show st_qualidade pesquisa_neutral at center_zoom` |
| 179 | `show st_qualidade pesquisa_thinking` |
| 184 | `show st_qualidade pesquisa_positive` |
| 196 | `show st_ceo neutral at center_zoom` |
| 209 | `show st_ceo thinking at center_zoom` |
| 216 | `show st_ceo serious` |
| 218 | `show st_ceo neutral` |
| 229 | `show st_ceo neutral at center_zoom` |
| 233 | `show st_ceo thinking` |
| 237 | `show st_ceo neutral` |

</details>

<!-- story-docs:end -->
### Atividades opcionais · s08

Fonte: [game/story/intermissoes/startup/s08.rpy](../../game/story/intermissoes/startup/s08.rpy).

<!-- story-docs:begin game/story/intermissoes/startup/s08.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_startup_s8_conversar_st_mentora` · linha 70 | Pediria ajuda mais cedo, em vez de tentar tudo por conta própria primeiro. | Resposta: st_mentora "Boa. Pedir cedo custa cinco minutos de vergonha. Pedir tarde custa uma noite." |
| `im_startup_s8_conversar_st_mentora` · linha 74 | Ia mais vezes ao bandejão ver a Bia usando o app. | Resposta: st_mentora "Também acho. Toda vez que alguém foi lá, voltou com alguma coisa que a entrevista não pegou." |
| `im_startup_s8_conversar_st_mentora` · linha 78 | Testaria o pico com mais folga, antes de tudo ficar apertado. | Resposta: st_mentora "Isso. O teste veio, mas veio colado no lançamento. Folga também é requisito." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 9 | `im_startup_abertura_8` | `if st_d17_carga` |
| 11 | `im_startup_abertura_8` | `else` |
| 14 | `im_startup_abertura_8` | `if energia_cansaco()` |
| 27 | `im_startup_s8_conversar_st_mobile` | `if not st_d17_carga` |
| 43 | `im_startup_s8_conversar_st_techlead` | `if st_d17_carga` |
| 47 | `im_startup_s8_conversar_st_techlead` | `else` |
| 85 | `im_startup_s8_conversar_st_mentora` | `if energia_cansaco()` |
| 136 | `im_startup_s8_observar_bandejao` | `if mentoria_feitos() >= 4` |
| 138 | `im_startup_s8_observar_bandejao` | `else` |
| 154 | `im_startup_s8_conversar_st_qualidade` | `if not st_d17_carga` |
| 156 | `im_startup_s8_conversar_st_qualidade` | `else` |
| 187 | `im_startup_s8_ajudar_st_ceo` | `if pista_tem("st_p_retencao")` |
| 191 | `im_startup_s8_ajudar_st_ceo` | `else` |
| 200 | `im_startup_s8_ajudar_st_ceo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 23 | `show st_mobile neutral at center_zoom` |
| 28 | `show st_mobile thinking` |
| 30 | `show st_mobile neutral` |
| 41 | `show st_techlead neutral at center_zoom` |
| 48 | `show st_techlead thinking` |
| 52 | `show st_techlead neutral` |
| 65 | `show st_mentora neutral at center_zoom` |
| 71 | `show st_mentora thinking` |
| 75 | `show st_mentora thinking` |
| 79 | `show st_mentora thinking` |
| 82 | `show st_mentora neutral` |
| 96 | `show st_estudante thinking at center_zoom` |
| 100 | `show st_estudante neutral` |
| 112 | `show st_qualidade neutral at left_zoom` |
| 113 | `show st_estudante neutral at right_zoom` |
| 123 | `show st_estudante thinking at right_zoom` |
| 134 | `show st_qualidade thinking at left_zoom` |
| 148 | `show st_qualidade neutral at center_zoom` |
| 152 | `show st_qualidade thinking` |
| 158 | `show st_qualidade neutral` |
| 170 | `show st_ceo neutral at center_zoom` |
| 179 | `show st_ceo serious at center_zoom` |
| 183 | `show st_ceo neutral` |
| 192 | `show st_ceo thinking` |
| 197 | `show st_ceo neutral` |
| 209 | `show st_ceo thinking at center_zoom` |
| 213 | `show st_ceo neutral` |
| 216 | `show st_ceo thinking` |
| 219 | `show st_ceo neutral` |

</details>

<!-- story-docs:end -->
## Fontes complementares

- [game/data/routes.rpy](../../game/data/routes.rpy) · produto, equipe, registros e conquistas.
- [game/data/intermissoes_startup.rpy](../../game/data/intermissoes_startup.rpy) · ações semanais e agenda.
- [game/logic/entrega_projeto.rpy](../../game/logic/entrega_projeto.rpy) e [game/logic/avaliacao_projeto.rpy](../../game/logic/avaliacao_projeto.rpy) · publicação e resultado do projeto.
- [game/data/audio_local.json](../../game/data/audio_local.json) e [game/logic/audio_local.rpy](../../game/logic/audio_local.rpy) · direção sonora contextual.
- [game/data/figurinos_integracao.rpy](../../game/data/figurinos_integracao.rpy) e [game/data/figurinos_expressoes.rpy](../../game/data/figurinos_expressoes.rpy) · composição de personagens.
- [Arco comum de Joice](joice.md) · [Favores](favores/README.md) · [Abertura e epílogo](abertura-e-epilogo.md)
