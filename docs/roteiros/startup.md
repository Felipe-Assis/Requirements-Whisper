# Startup — GranaGo

O aplicativo GranaGo ajuda universitários a acompanhar gastos. Um almoço duplicado e a impossibilidade de excluir com segurança revelam um problema de confiança no total. Ao longo de oito semanas, a equipe investiga, especifica, corrige, testa e lança uma versão antes do começo do semestre, chegando ao demo day da Aceleradora Maré.

**Entrada:** escolha da vaga em `scene_1_quarto`, com `chosen_job="startup"`. A abertura comum retorna à cadeia de [game/story/rota_startup/rota_startup.rpy](../../game/story/rota_startup/rota_startup.rpy).

## Elenco e relações

Tainá (`st_mentora`), Otávio (`st_techlead`), Davi (`st_mobile`) e Lorena (`st_qualidade`) compõem a equipe. Vinícius (`st_ceo`) e Bia (`st_estudante`) são stakeholders. Joana, Rayane e Ítalo participam do Clube das Testers em intermissões.

## Oito semanas, cena a cena

| Semana | Cena / label | Acontecimento |
|---|---|---|
| 1 | [Chegada](#cena-1) · `st_01_chegada` | Chegada ao casarão, apresentação da equipe e da cultura de trabalho da GranaGo. Antes das apresentações, dá para mexer no rascunho do aplicativo ou recusar. |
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
| 4 | [Comemoração](#cena-14) · `st_14_comemoracao` | Festa dos mil estudantes; contribuição e convivência não resolvem defeitos do produto. No sábado, se os dois favores ainda estão abertos, Danilo e Guto convidam para o mesmo horário (`st_sabado_semana4`). |
| 5 | [Gestão](#cena-15) · `st_15_gestao` | Plano com capacidade limitada, riscos de lojas e métricas que retratem uso real. A Bia volta com um caso para o requisito escrito na semana 3 (`st_bia_volta`). |
| 6 | [Codificação](#cena-16) · `st_16_codificacao` | Escolha de abordagem, teste, PR pequeno e revisão. A oficina preserva configuração e evidência do app. A pessoa escolhe a versão candidata, e Rafa pode testá-la em casa (`st_rafa_cozinha`). |
| 7 | [Testes e segurança](#cena-17) · `st_17_testes_seguranca` | Carga do início do semestre, token, segurança e exclusão de conta: consequências retornam no lançamento. A Bia lê o aviso sobre os dados (`st_aviso_bia`); o envio às lojas é na quinta. |
| 8 | [Lançamento](#cena-18) · `st_18_lancamento` | Liberação gradual, aprovação das lojas, pico do semestre e demo day. O histórico da oficina define resultado técnico; decisões anteriores mudam dificuldades narradas. Na quarta vêm o plantão (`st_plantao_quarta`) e a frase que a Bia segue ao pé da letra; na quinta, a volta pelo túnel (`st_tunel_volta`). |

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
| `st_01_chegada` · linha 149 | As avaliações dos estudantes. Quero entender o que está dando errado. | `add_friendship_point("st_mentora", 1)` |
| `st_01_chegada` · linha 153 | O app em si. Quero ver como ele é construído. | `add_friendship_point("st_mobile", 1)` |
| `st_01_chegada` · linha 159 | Como vocês aguentam o ritmo com tão pouca gente? | `add_friendship_point("st_techlead", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 189 | `st_01_chegada` | `if cena_olhar_feito("startup_coworking", "tocar")` |
| 195 | `st_01_chegada` | `if cena_olhar_visto("startup_coworking", "parede")` |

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
| 14 | `scene bg startup_coworking_aberto` |
| 16 | `$ cg_mostrar("u1")` |
| 25 | `show st_mentora chegada at planos_posicao(center_zoom)` |
| 41 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 42 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 60 | `scene bg startup_coworking_chegada` |
| 61 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 66 | `show st_mobile chegada at planos_posicao(right_zoom)` |
| 79 | `show st_qualidade thinking at planos_posicao(right_zoom)` |
| 91 | `show st_mobile thinking at planos_posicao(right_zoom)` |
| 96 | `show expression "images/artifacts/st_app_gastos_beta.png" as st_tela_app at artefato_tela` |
| 106 | `show st_mobile neutral at planos_posicao(right_zoom)` |
| 108 | `show st_qualidade serious at planos_posicao(center_zoom)` |
| 121 | `show st_mentora thinking at planos_posicao(left_zoom)` |
| 123 | `show expression "images/artifacts/st_painel_metricas.png" as st_painel at artefato_tela` |
| 131 | `$ localidades_conteudo_mostrar("coworking", "metricas")` |
| 136 | `show st_mentora serious at planos_posicao(left_zoom)` |
| 139 | `show st_mobile neutral at planos_posicao(right_zoom)` |
| 143 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 155 | `show st_mobile thinking at planos_posicao(right_zoom)` |
| 161 | `show st_techlead neutral at planos_posicao(center_zoom)` |
| 171 | `show st_mobile neutral at planos_posicao(right_zoom)` |
| 183 | `scene bg startup_coworking_aberto` |
| 184 | `$ localidades_conteudo_mostrar("coworking", "metricas")` |
| 188 | `$ localidades_conteudo_mostrar("coworking", "metricas")` |
| 190 | `show st_mobile thinking at planos_posicao(right_zoom)` |
| 196 | `show st_mentora thinking at planos_posicao(left_zoom)` |
| 203 | `$ localidades_conteudo_limpar()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 4 | `st_01_chegada` | `call im_viagem_inicial("casarao", 9, 0) from _im_viagem_inicial_startup` |
| 6 | `st_01_chegada` | `call cenario_chegada("casarao", forcar=True) from _cn_st_chegada` |
| 187 | `st_01_chegada` | `call cena_olhar("startup_coworking") from _cena_olhar_startup_coworking` |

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
| `st_02_reuniao_ciclo` · linha 102 | A menor versão que resolve um problema real e nos deixa aprender com estudantes de verdade. | `st_decidir("st_d02_mvp", True)` |
| `st_02_reuniao_ciclo` · linha 106 | O app completo, só que sem acabamento, para lançar logo. | `st_decidir("st_d02_mvp", False)` |
| `st_02_reuniao_ciclo` · linha 110 | Um protótipo bonito para impressionar os investidores. | `st_decidir("st_d02_mvp", False)` |
| `st_02_reuniao_ciclo` · `if not st_d02_mvp` · linha 121 | Então o MVP precisa resolver um problema e gerar aprendizado com gente real? | Resposta: st_mentora "Exato. Pensa no total do mês." |
| `st_02_reuniao_ciclo` · linha 135 | Fazendo junto, em par. | `add_friendship_point("st_mobile", 1)` |
| `st_02_reuniao_ciclo` · linha 138 | Observando e anotando primeiro. | `add_friendship_point("st_mentora", 1)` |
| `st_02_reuniao_ciclo` · linha 141 | Vendo os usuários usarem o app. | `add_friendship_point("st_qualidade", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 117 | `st_02_reuniao_ciclo` | `if not st_d02_mvp` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_office_concentrated_1 fadein 1.0` |
| 9 | `scene bg casarao_reuniao_dia` |
| 15 | `show st_ceo neutral at st_anda("porta", "perto", 1.4)` |
| 21 | `play sound "audio/effects/phone_rining.ogg"` |
| 30 | `scene bg casarao_reuniao_quadro` |
| 31 | `show st_techlead sentado at st_lugar("sentado")` |
| 34 | `show st_mobile neutral at st_lugar("mesa") behind st_techlead` |
| 37 | `show st_mentora neutral at st_lugar("quadro")` |
| 42 | `show st_mentora quadro at st_lugar("quadro")` |
| 58 | `show expression "images/artifacts/st_quadro_kanban.png" as st_kanban at artefato_tela` |
| 70 | `show st_mentora neutral at st_lugar("quadro")` |
| 71 | `show st_techlead sentado at st_lugar("sentado")` |
| 78 | `show st_mobile thinking at st_lugar("mesa") behind st_techlead` |
| 87 | `show st_qualidade neutral at st_lugar("mesa") behind st_techlead` |
| 95 | `show st_mentora neutral at st_lugar("quadro")` |
| 112 | `show st_qualidade serious at st_lugar("mesa")` |
| 115 | `show st_qualidade neutral at st_lugar("mesa")` |
| 131 | `show st_mobile neutral at st_lugar("meio") behind st_qualidade` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 5 | `st_02_reuniao_ciclo` | `call cidade_trajeto("republica", "casarao", hora=(10, 0)) from _cv_st_quarta` |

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
| 22 | `st_03_casa_sem1` | `if not im_retorno_apresentado(1)` |
| 37 | `st_03_casa_sem1` | `if not im_retorno_apresentado(1)` |
| 131 | `st_03_casa_sem1` | `if not st_viu_duplicado` |
| 159 | `st_incidente_onibus` | `if renpy.is_skipping()` |
| 161 | `st_incidente_onibus` | `else` |
| 201 | `st_incidente_onibus` | `if toques != 1` |
| 208 | `st_incidente_onibus` | `if toques < 2` |
| 224 | `st_incidente_onibus` | `if toques == 1` |
| 230 | `st_incidente_onibus` | `else` |
| 232 | `st_incidente_onibus` | `for _n in range(2)` |
| 243 | `st_incidente_onibus` | `if apontou` |
| 258 | `st_incidente_onibus` | `if toques == 0` |
| 260 | `st_incidente_onibus` | `elif toques == 1` |
| 262 | `st_incidente_onibus` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 7 | `scene bg quarto_noite` |
| 16 | `play music music_streets_focused fadein 1.5` |
| 17 | `scene bg transito_noite` |
| 25 | `play sound "audio/effects/bus.ogg"` |
| 41 | `play music music_home_reflecting fadein 2.0` |
| 42 | `scene bg quarto_noite` |
| 46 | `scene bg quarto_noite_mesa` |
| 59 | `scene bg quarto_noite` |
| 64 | `show st_mentora portrait at retrato_remoto` |
| 78 | `scene bg cozinha_noite` |
| 82 | `scene bg cozinha_noite_mesa` |
| 83 | `show npc_roommate retorno at sa_lugar(right_zoom)` |
| 86 | `show npc_roommate retorno_positive` |
| 89 | `show npc_roommate retorno_thinking` |
| 91 | `show npc_roommate retorno_positive` |
| 104 | `scene black` |
| 105 | `show ultima_imagem st_1` |
| 112 | `scene black` |
| 120 | `scene bg transito_noite` |
| 124 | `call cenario_chegada("republica", forcar=True) from _st_s1_casa_legada` |
| 125 | `scene bg quarto_noite` |
| 134 | `scene bg quarto_manha` |
| 139 | `scene expression cenario_cobrir(cenario_fachada("casarao")) as bg` |
| 149 | `scene expression im_transicao_fundo(st_sabado_desl) as bg` |
| 151 | `call cenario_chegada("republica", forcar=True) from _st_sabado_chegada` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 55 | `st_03_casa_sem1` | `call screen av_documento_tela(anotacoes_documento("st_doc_anotacoes_sem1"))` |
| 63 | `st_03_casa_sem1` | `call mensagem_recebida_entrada("st_mentora") from _st_s1_mensagem_mentora` |
| 76 | `st_03_casa_sem1` | `call screen contacts_screen` |
| 88 | `st_03_casa_sem1` | `call convivencia_trocar_contato("npc_roommate")` |
| 124 | `st_03_casa_sem1` | `call cenario_chegada("republica", forcar=True) from _st_s1_casa_legada` |
| 136 | `st_03_casa_sem1` | `call im_indicador_dia("sabado", 1) from _st_s1_dia_sabado` |
| 147 | `st_03_casa_sem1` | `call im_trajeto_telas(st_sabado_desl) from _st_sabado_trajeto` |
| 150 | `st_03_casa_sem1` | `call st_incidente_onibus from _st_sabado_incidente` |
| 151 | `st_03_casa_sem1` | `call cenario_chegada("republica", forcar=True) from _st_sabado_chegada` |
| 163 | `st_incidente_onibus` | `call screen st_onibus_salvar` |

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
| `st_04_preparacao` · linha 75 | Perguntas abertas sobre situações recentes, com os dados das avaliações para confirmar o que ouvirmos. | `st_decidir("st_d04_roteiro", True)` |
| `st_04_preparacao` · linha 80 | Levar o desenho da tela nova para eles aprovarem. | `st_decidir("st_d04_roteiro", False)` |
| `st_04_preparacao` · linha 87 | Troco por perguntas sobre a última vez que o problema aconteceu e levo os números como apoio. | Resposta: st_mentora "Agora sim. O desenho fica pra depois, quando a gente souber o que ele tem que resolver." |
| `st_04_preparacao` · linha 90 | Um questionário de sim ou não com a lista de funcionalidades. | `st_decidir("st_d04_roteiro", False)` |
| `st_04_preparacao` · linha 96 | Troco por perguntas sobre a última vez que o problema aconteceu e levo os números como apoio. | Resposta: st_mentora "Perfeito! Com um caso de verdade fica bem mais fácil entender esses números." |
| `st_04_preparacao` · linha 117 | Ofereço um café para a [NOME_ST_MENTORA] antes da entrevista. | `add_friendship_point("st_mentora", 1)` |
| `st_04_preparacao` · linha 121 | Pergunto à [NOME_ST_QUALIDADE] qual avaliação mais a marcou. | `add_friendship_point("st_qualidade", 1)` |
| `st_04_preparacao` · linha 127 | Fico revisando o roteiro em silêncio. | Resposta: st_mentora "Tá certo, concentra aí. Só não esquece de beber uma água antes da entrevista." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 45 | `st_04_preparacao` | `if st_incidente_sabado` |
| 47 | `st_04_preparacao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_office_relaxed fadein 1.0` |
| 9 | `scene bg startup_coworking_manha` |
| 12 | `show st_qualidade postit at st_lugar("longe")` |
| 22 | `scene bg startup_coworking_parede` |
| 24 | `show st_qualidade postit at st_lugar("vidro")` |
| 32 | `show st_mentora neutral at st_lugar("perto")` |
| 37 | `show st_mentora serious at st_lugar("perto")` |
| 40 | `show st_mentora thinking at st_lugar("perto")` |
| 50 | `show st_qualidade neutral at st_lugar("vidro")` |
| 52 | `show st_qualidade postit at st_lugar("vidro")` |
| 66 | `scene bg startup_coworking_chegada` |
| 67 | `show st_qualidade thinking at st_lugar("atras")` |
| 68 | `show st_mentora sentada at st_lugar("lado")` |
| 82 | `show st_qualidade serious at st_lugar("atras")` |
| 103 | `play sound "audio/effects/xicara_cafe.ogg"` |
| 108 | `scene bg startup_coworking_manha` |
| 109 | `show st_qualidade neutral at planos_posicao(right_zoom)` |
| 110 | `show st_mentora neutral at st_lugar("corredor")` |
| 123 | `show st_qualidade thinking at planos_posicao(right_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 136 | `st_04_preparacao` | `call joice_cel_st_s2 from _jc_gancho_st_s2` |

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
| `st_05_entrevista` · linha 54 | [NOME_ST_ESTUDANTE], você pode contar a última vez em que o app te atrapalhou? | `st_decidir("st_d05_episodio", True)`; `add_friendship_point("st_estudante", 1)` |
| `st_05_entrevista` · linha 59 | Qual funcionalidade você mais quer: modo escuro ou medalhas? | `st_decidir("st_d05_episodio", False)` |
| `st_05_entrevista` · linha 66 | [NOME_ST_ESTUDANTE], me conta a última vez em que o app te atrapalhou? | Resposta: st_estudante "Ah, isso eu conto. Foi semana passada." |
| `st_05_entrevista` · linha 69 | Você usaria mais se a tela tivesse menos botões? | `st_decidir("st_d05_episodio", False)` |
| `st_05_entrevista` · linha 76 | [NOME_ST_ESTUDANTE], me conta a última vez em que o app te atrapalhou? | Resposta: st_estudante "Tá. Então deixa eu contar o que aconteceu semana passada." |
| `st_05_entrevista` · linha 91 | (Ficar em silêncio.) | `cam25_foco(0.52, 0.34, 1.26, t=2.0, desfoque=3.0)`; `call pausa_de_conversa from _st_05_pausa`; `call pausa_de_conversa from _st_05_pausa_2` |
| `st_05_entrevista` · linha 98 | (Continuar em silêncio.) | `call pausa_de_conversa from _st_05_pausa_2` |
| `st_05_entrevista` · linha 101 | Isso ajuda muito. Posso anotar com as suas palavras? | Resposta: st_estudante "Pode. Desse jeito mesmo." |
| `st_05_entrevista` · linha 103 | E o que você fez nesses três dias? | Resposta: st_estudante "Voltei a anotar do meu jeito. Dá mais trabalho, mas o almoço só aparece uma vez." |
| `st_05_entrevista` · linha 105 | Um botão de apagar resolveria? | Resposta: st_estudante "Resolvia o almoço repetido. Mas eu ia continuar sem saber se o total tá certo." |
| `st_05_entrevista` · linha 121 | Pergunto o que ela precisa conseguir fazer naquela situação. | `st_decidir("st_d05_ambiguidade", True)` |
| `st_05_entrevista` · linha 127 | Anoto "o app deve ser fácil" e deixo o time decidir. | `st_decidir("st_d05_ambiguidade", False)` |
| `st_05_entrevista` · linha 133 | O que precisa acontecer para o problema que você contou não se repetir? | Resposta: st_estudante "Eu preciso conseguir apagar o gasto que eu lancei errado. Mas com uma pergunta antes, pra eu não apagar o certo sem querer. E o total tem que mudar na hora." |
| `st_05_entrevista` · linha 138 | Troco por "moderno e intuitivo", que soa mais profissional. | `st_decidir("st_d05_ambiguidade", False)` |
| `st_05_entrevista` · linha 144 | O que precisa acontecer para o problema que você contou não se repetir? | Resposta: st_estudante "Eu preciso conseguir apagar o gasto que eu lancei errado. Mas com uma pergunta antes, pra eu não apagar o certo sem querer. E o total tem que mudar na hora." |
| `st_05_entrevista` · linha 174 | Pergunto a cada um que resultado espera e proponho decidir pelo objetivo comum: estudantes que confiam no total e voltam a usar. | `st_decidir("st_d05_conflito", True)`; `add_friendship_point("st_ceo", 1)`; `add_friendship_point("st_estudante", 1)` |
| `st_05_entrevista` · linha 179 | Fico com o [NOME_ST_CEO]: ele decide o que vai para o demo day. | `st_decidir("st_d05_conflito", False)`; `add_friendship_point("st_ceo", 1)`; `add_friendship_point("st_estudante", 1)` |
| `st_05_entrevista` · linha 187 | Peço que cada um diga o que quer ver acontecer e procuro o que os dois têm em comum. | `add_friendship_point("st_estudante", 1)` |
| `st_05_entrevista` · linha 190 | Fico com a [NOME_ST_ESTUDANTE] e descarto o Open Finance. | `st_decidir("st_d05_conflito", False)`; `add_friendship_point("st_estudante", 1)`; `add_friendship_point("st_ceo", 1)` |
| `st_05_entrevista` · linha 198 | Peço que cada um diga o que quer ver acontecer e procuro o que os dois têm em comum. | `add_friendship_point("st_ceo", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 111 | `st_05_entrevista` | `if st_incidente_sabado` |
| 113 | `st_05_entrevista` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_office_relaxed fadein 1.0` |
| 9 | `scene bg casarao_reuniao_dia` |
| 14 | `show st_mentora neutral at st_lugar("perto")` |
| 19 | `play sound "audio/effects/abrindo_porta.ogg"` |
| 20 | `show st_estudante thinking at st_anda("porta", "entrada", 1.4)` |
| 35 | `scene bg casarao_reuniao_mesa` |
| 36 | `show st_estudante sentada at st_lugar("frente")` |
| 37 | `show st_mentora sentada at st_lugar("lado")` |
| 39 | `show st_ceo neutral at st_lugar("janela") behind st_estudante` |
| 62 | `show st_mentora sentada at st_lugar("lado")` |
| 72 | `show st_mentora sentada at st_lugar("lado")` |
| 80 | `show st_estudante sentada at st_lugar("frente")` |
| 81 | `$ cg_mostrar("u2")` |
| 85 | `show st_estudante sentada at st_lugar("frente")` |
| 109 | `show st_mentora sentada at st_lugar("lado")` |
| 124 | `show st_mentora sentada at st_lugar("lado")` |
| 129 | `show st_mentora sentada at st_lugar("lado")` |
| 135 | `show st_mentora sentada at st_lugar("lado")` |
| 140 | `show st_mentora sentada at st_lugar("lado")` |
| 146 | `show st_mentora sentada at st_lugar("lado")` |
| 152 | `show st_estudante sentada at st_lugar("frente")` |
| 157 | `show st_ceo mesa at st_lugar("apoio")` |
| 162 | `show st_estudante sentada at st_lugar("frente")` |
| 183 | `show st_mentora sentada at st_lugar("lado")` |
| 194 | `show st_mentora sentada at st_lugar("lado")` |
| 205 | `show st_mentora sentada at st_lugar("lado")` |
| 208 | `show st_ceo mesa at st_lugar("apoio")` |
| 210 | `show st_ceo mesa at st_lugar("apoio")` |
| 221 | `show st_estudante sentada at st_lugar("frente")` |
| 225 | `show st_ceo mesa at st_lugar("apoio")` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 93 | `st_05_entrevista` | `call pausa_de_conversa from _st_05_pausa` |
| 99 | `st_05_entrevista` | `call pausa_de_conversa from _st_05_pausa_2` |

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
| `st_06_classificacao` · linha 43 | Funcional: é um comportamento que o app executa. | `st_decidir("st_d06_funcional", True)` |
| `st_06_classificacao` · linha 48 | Não funcional, porque é sobre a qualidade do total. | `st_decidir("st_d06_funcional", False)` |
| `st_06_classificacao` · linha 54 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "Então é funcional. Aí o teste é executar mesmo: eu excluo, confirmo e vejo se o gasto saiu e o total mudou." |
| `st_06_classificacao` · linha 57 | Ideia a validar. | `st_decidir("st_d06_funcional", False)` |
| `st_06_classificacao` · linha 63 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "É funcional. A [NOME_ST_ESTUDANTE] contou o que aconteceu, com valor e tudo! Ideia a validar é pro que ninguém contou ainda." |
| `st_06_classificacao` · linha 75 | Não funcional, e precisa de número: abrir em até 2 segundos em 95% das vezes, num celular de entrada com 4G. | `st_decidir("st_d06_nao_funcional", True)` |
| `st_06_classificacao` · linha 80 | Funcional, porque fala da lista. | `st_decidir("st_d06_nao_funcional", False)` |
| `st_06_classificacao` · linha 86 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "Então é não funcional. E escreve o número junto: até 2 segundos em 95% das vezes, num celular de entrada com 4G. Sem o número, como é que eu meço?" |
| `st_06_classificacao` · linha 89 | Não funcional, e "rápido" já é suficiente. | `st_decidir("st_d06_nao_funcional", False)` |
| `st_06_classificacao` · linha 95 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "A coluna tava certa, só faltava a medida. Até 2 segundos em 95% das vezes, num celular de entrada com 4G. Agora dá pra medir." |
| `st_06_classificacao` · linha 108 | Ideia a validar, que depende de restrições: consentimento do Open Finance, parceiro autorizado e LGPD. | `st_decidir("st_d06_ideia", True)` |
| `st_06_classificacao` · linha 113 | Funcional obrigatório da 1.0, porque o CEO pediu. | `st_decidir("st_d06_ideia", False)` |
| `st_06_classificacao` · linha 119 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "Então vai pra ideia a validar, com as restrições do lado: consentimento do Open Finance, parceiro autorizado e LGPD. E antes de escrever código, a gente conversa com estudante." |
| `st_06_classificacao` · linha 123 | Descartar, porque a [NOME_ST_ESTUDANTE] não quer. | `st_decidir("st_d06_ideia", False)` |
| `st_06_classificacao` · linha 129 | Coloco o post-it na coluna que permite testar do jeito certo. | Resposta: st_qualidade "Então vai pra ideia a validar, com as restrições do lado: consentimento do Open Finance, parceiro autorizado e LGPD. E fica na parede até a gente ter evidência, pra um lado ou pro outro." |
| `st_06_classificacao` · linha 163 | Me mostra como você anotaria? | `add_friendship_point("st_qualidade", 1)` |
| `st_06_classificacao` · linha 171 | Posso mandar mensagem para a [NOME_ST_ESTUDANTE] confirmar onde foi? | `add_friendship_point("st_mentora", 1)`; `call mensagem_recebida_entrada("st_estudante") from _feedback_st_06_classificacao_162` |
| `st_06_classificacao` · linha 188 | É só uma anotação, depois eu lembro. | Resposta: st_qualidade "Ih, daqui a três semanas ninguém lembra mais. E todo mundo aqui vai usar essa anotação, eu inclusive." |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 5 | `$ rw_audio_direct("social")` |
| 9 | `play music music_office_focused fadein 1.0` |
| 10 | `scene bg startup_coworking_manha` |
| 16 | `scene bg startup_coworking_parede` |
| 17 | `show st_mentora thinking at st_lugar("vidro")` |
| 27 | `show st_qualidade neutral at st_lugar("perto")` |
| 35 | `$ rw_audio_direct("foco")` |
| 45 | `show st_qualidade neutral at st_lugar("perto")` |
| 50 | `show st_qualidade serious at st_lugar("perto")` |
| 59 | `show st_mentora serious at st_lugar("vidro")` |
| 64 | `show st_qualidade neutral at st_lugar("perto")` |
| 77 | `show st_qualidade neutral at st_lugar("perto")` |
| 82 | `show st_qualidade serious at st_lugar("perto")` |
| 91 | `show st_qualidade serious at st_lugar("perto")` |
| 110 | `show st_mentora neutral at st_lugar("vidro")` |
| 115 | `show st_mentora serious at st_lugar("vidro")` |
| 120 | `show st_qualidade neutral at st_lugar("perto")` |
| 125 | `show st_mentora serious at st_lugar("vidro")` |
| 130 | `show st_qualidade neutral at st_lugar("perto")` |
| 138 | `$ rw_audio_direct("social")` |
| 144 | `play music music_office_focused fadein 1.0` |
| 146 | `scene bg startup_coworking_mesa_tarde` |
| 151 | `show st_qualidade sentada at st_lugar("sentada")` |
| 156 | `show st_qualidade sentada at st_lugar("sentada")` |
| 165 | `show st_qualidade sentada at st_lugar("sentada")` |
| 173 | `show st_mentora neutral at st_lugar("longe")` |
| 178 | `show st_estudante portrait at retrato_remoto` |
| 189 | `show st_qualidade sentada at st_lugar("sentada")` |
| 191 | `show st_qualidade sentada at st_lugar("sentada")` |
| 198 | `scene bg startup_coworking_parede_tarde` |
| 200 | `show st_mentora neutral at st_lugar("meio")` |
| 201 | `show st_qualidade positive at st_lugar("perto")` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 177 | `st_06_classificacao` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_06_classificacao_162` |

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
| `st_07_social` · linha 44 | Como foi seu primeiro app, [NOME_ST_MOBILE]? | `add_friendship_point("st_mobile", 1)` |
| `st_07_social` · linha 53 | Como foi sair da sala de aula para a tecnologia, [NOME_ST_QUALIDADE]? | `add_friendship_point("st_qualidade", 1)` |
| `st_07_social` · linha 62 | Qual app de banco mais irrita vocês? | `add_friendship_point("st_mobile", 1)` |
| `st_07_social` · linha 99 | Topo assistir ao teste de usabilidade com o pessoal do primeiro ano. | `add_friendship_point("st_qualidade", 1)` |
| `st_07_social` · linha 104 | Topo a partida online de sábado. | `add_friendship_point("st_mobile", 1)`; `st_partida_combinada = True` |
| `st_07_social` · linha 110 | Vou descansar no fim de semana. | Resposta: st_mobile "Justo. Descanso também entra na sprint." |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_coffee_break_energized fadein 1.0` |
| 9 | `scene bg startup_coworking_tarde` |
| 14 | `show st_mobile neutral at planos_pessoa(800, 1190, 0.64)` |
| 19 | `show st_qualidade neutral at planos_pessoa(1150, 1090, 0.52)` |
| 25 | `play sound "audio/effects/xicara_cafe.ogg"` |
| 29 | `scene bg cafe_casarao_tarde` |
| 32 | `scene bg cafe_casarao_mesinha` |
| 33 | `show st_mobile sentado at st_lugar("esquerda")` |
| 34 | `show st_qualidade sentada at st_lugar("direita")` |
| 46 | `show st_mobile sentado at st_lugar("esquerda")` |
| 49 | `show st_mobile sentado at st_lugar("esquerda")` |
| 55 | `show st_qualidade sentada at st_lugar("direita")` |
| 58 | `show st_qualidade sentada at st_lugar("direita")` |
| 64 | `show st_mobile sentado at st_lugar("esquerda")` |
| 68 | `show st_qualidade sentada at st_lugar("direita")` |
| 73 | `show st_mobile sentado at st_lugar("esquerda")` |
| 76 | `show st_mobile sentado at st_lugar("esquerda")` |
| 80 | `show st_mobile sentado at st_lugar("esquerda")` |
| 88 | `show st_qualidade sentada at st_lugar("direita")` |
| 101 | `show st_qualidade sentada at st_lugar("direita")` |
| 107 | `show st_mobile sentado at st_lugar("esquerda")` |
| 111 | `show st_mobile sentado at st_lugar("esquerda")` |
| 117 | `scene bg cafe_casarao_mesinha_noite` |
| 118 | `show st_mobile sentado at st_lugar("esquerda")` |
| 119 | `show st_qualidade sentada at st_lugar("direita")` |
| 132 | `scene expression cenario_cobrir(cenario_fachada("casarao")) as bg` |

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
| 17 | `st_08_casa_sem2` | `else` |
| 35 | `st_08_casa_sem2` | `if not im_retorno_apresentado(2)` |
| 47 | `st_08_casa_sem2` | `if im_ja_feita(2, "conversar", None, "st_estudante", "startup")` |
| 49 | `st_08_casa_sem2` | `else` |
| 65 | `st_08_casa_sem2` | `if st_incidente_sabado` |
| 67 | `st_08_casa_sem2` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `play music music_home_dreamy fadein 1.5` |
| 9 | `scene bg quarto_noite` |
| 20 | `play music music_streets_focused fadein 1.0` |
| 21 | `scene bg transito_noite` |
| 24 | `play sound "audio/effects/bus.ogg"` |
| 37 | `call cenario_chegada("republica", forcar=True) from _st_s2_casa_legada` |
| 39 | `play music music_home_dreamy fadein 1.5` |
| 40 | `scene bg quarto_noite` |
| 45 | `show st_estudante portrait at retrato_remoto` |
| 61 | `show st_techlead portrait at retrato_remoto` |
| 89 | `scene black` |
| 90 | `show ultima_imagem st_2` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 14 | `st_08_casa_sem2` | `call screen av_documento_tela(anotacoes_documento("st_doc_anotacoes_sem2"))` |
| 29 | `st_08_casa_sem2` | `call screen av_documento_tela(anotacoes_documento("st_doc_anotacoes_sem2"))` |
| 37 | `st_08_casa_sem2` | `call cenario_chegada("republica", forcar=True) from _st_s2_casa_legada` |
| 44 | `st_08_casa_sem2` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_08_casa_sem2_35` |
| 60 | `st_08_casa_sem2` | `call mensagem_recebida_entrada("st_techlead") from _feedback_st_08_casa_sem2_46` |
| 77 | `st_08_casa_sem2` | `call momento_mudei_de_numero from _momento_numero_startup` |
| 80 | `st_08_casa_sem2` | `call screen contacts_screen` |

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
| `st_09_historias` · linha 53 | "Como estudante que lançou um gasto por engano, quero excluí-lo com uma confirmação, para que o total do mês volte a ser confiável." | `st_decidir("st_d09_historia", True)` |
| `st_09_historias` · linha 57 | "Como sistema, quero um botão Excluir na lista de gastos." | `st_decidir("st_d09_historia", False)` |
| `st_09_historias` · linha 62 | Reescrevo dizendo quem é a pessoa, a ação e o benefício. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 66 | "Como usuário, quero um app fácil de usar." | `st_decidir("st_d09_historia", False)` |
| `st_09_historias` · linha 71 | Reescrevo dizendo quem é a pessoa, a ação e o benefício. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 84 | "Dado um total mensal de R$ 100 com um gasto de R$ 20, quando a estudante confirmar a exclusão, o gasto sai da lista e o total passa a R$ 80." | `st_decidir("st_d09_criterio", True)` |
| `st_09_historias` · linha 89 | "O app deve ter um painel moderno de educação financeira." | `st_decidir("st_d09_criterio", False)` |
| `st_09_historias` · linha 94 | Escrevo situação inicial, ação e resultado com valores. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 99 | "O botão Excluir deve ficar visível na lista." | `st_decidir("st_d09_criterio", False)` |
| `st_09_historias` · linha 104 | Escrevo situação inicial, ação e resultado com valores. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 146 | O gasto permanece e o total continua R$ 100. Confirmo isso com a Bia. | `st_decidir("st_d09_limite", True)` |
| `st_09_historias` · linha 150 | O gasto some, mas o total só atualiza quando ela reabrir a tela. | `st_decidir("st_d09_limite", False)` |
| `st_09_historias` · linha 155 | Registro o caso do cancelamento e o resultado esperado, e confirmo com a Bia. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 159 | A janela fecha. Não precisa conferir lista nem total. | `st_decidir("st_d09_limite", False)` |
| `st_09_historias` · linha 164 | Registro o caso do cancelamento e o resultado esperado, e confirmo com a Bia. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 174 | Organizar a ordem do total, dos lançamentos e das ações. | `call st_oficina_interface from _st09_oficina_interface` |
| `st_09_historias` · linha 176 | Manter a disposição atual. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_09_historias` · linha 217 | Bora! | `add_friendship_point("st_mobile", 1)`; `st_pareou_confirmacao = True` |
| `st_09_historias` · linha 221 | Hoje prefiro revisar os critérios por conta própria, mas amanhã topo. | Resposta: st_mobile "Beleza, fica pra amanhã. Mas revisa mesmo, que eu vou cobrar." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 237 | `st_09_historias` | `if st_pareou_confirmacao` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `play music music_office_concentrated_1 fadein 1.0` |
| 10 | `scene bg startup_coworking_manha` |
| 14 | `scene bg startup_coworking_parede` |
| 20 | `show st_mentora neutral at st_lugar("perto")` |
| 27 | `show st_mobile neutral at st_lugar("vidro")` |
| 34 | `show st_mentora thinking at st_lugar("perto")` |
| 43 | `show st_mentora neutral at st_lugar("perto")` |
| 48 | `show st_mentora thinking at st_lugar("perto")` |
| 55 | `show st_mentora neutral at st_lugar("perto")` |
| 59 | `show st_mentora serious at st_lugar("perto")` |
| 64 | `show st_mentora neutral at st_lugar("perto")` |
| 68 | `show st_mentora serious at st_lugar("perto")` |
| 73 | `show st_mentora neutral at st_lugar("perto")` |
| 79 | `show st_mobile thinking at st_lugar("vidro")` |
| 86 | `show st_mobile neutral at st_lugar("vidro")` |
| 91 | `show st_mobile serious at st_lugar("vidro")` |
| 96 | `show st_mobile neutral at st_lugar("vidro")` |
| 101 | `show st_mobile serious at st_lugar("vidro")` |
| 106 | `show st_mobile neutral at st_lugar("vidro")` |
| 115 | `scene bg startup_coworking_janela` |
| 116 | `show st_mentora neutral at st_lugar("atras")` |
| 117 | `show st_mobile sentado at st_lugar("digitando")` |
| 123 | `show expression "images/artifacts/st_app_gastos.png" as st_prototipo at artefato_tela` |
| 134 | `show st_estudante portrait at retrato_remoto` |
| 140 | `show st_mentora thinking at st_lugar("atras")` |
| 148 | `show st_mentora neutral at st_lugar("atras")` |
| 152 | `show st_mentora serious at st_lugar("atras")` |
| 157 | `show st_mentora neutral at st_lugar("atras")` |
| 161 | `show st_mobile sentado at st_lugar("digitando")` |
| 166 | `show st_mentora neutral at st_lugar("atras")` |
| 181 | `show st_mobile sentado at st_lugar("digitando")` |
| 183 | `show st_mentora thinking at st_lugar("atras")` |
| 191 | `scene bg startup_coworking_parede` |
| 193 | `show st_mentora serious at st_lugar("vidro")` |
| 194 | `show st_mobile neutral at st_lugar("perto")` |
| 201 | `show st_estudante portrait at retrato_remoto` |
| 212 | `show st_mobile neutral at st_lugar("perto")` |
| 224 | `show st_mentora neutral at st_lugar("vidro")` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 42 | `st_09_historias` | `call amb_atividade("st_amb_total") from _amb_st09` |
| 133 | `st_09_historias` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_09_historias_117` |
| 142 | `st_09_historias` | `call pista_lembrar("st_p_cancelar") from _pl_st09_limite` |
| 175 | `st_09_historias` | `call st_oficina_interface from _st09_oficina_interface` |
| 200 | `st_09_historias` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_09_historias_176` |
| 236 | `st_09_historias` | `call joice_cel_st_s3 from _jc_gancho_st_s3` |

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
| `st_10_almoco` · linha 32 | Com Otávio e Davi. | `add_friendship_point("st_techlead", 1)`; `add_friendship_point("st_mobile", 1)`; `cam25_foco(0.28, 0.34, 1.10, t=2.4)`; `cam25_foco(0.84, 0.34, 1.10, t=1.6)`; `cam25_sai(1.6)` |
| `st_10_almoco` · linha 57 | Como vocês resolviam a mensagem duplicada? | `add_friendship_point("st_techlead", 1)` |
| `st_10_almoco` · linha 61 | Davi, você usaria SMS banking hoje? | `add_friendship_point("st_mobile", 1)` |
| `st_10_almoco` · linha 72 | Com Tainá e Lorena. | `add_friendship_point("st_mentora", 1)`; `add_friendship_point("st_qualidade", 1)`; `cam25_foco(0.28, 0.34, 1.12, t=3.2)`; `cam25_foco(0.84, 0.34, 1.08, t=2.0)`; `cam25_sai(1.0)` |
| `st_10_almoco` · linha 94 | O que você aprendeu no atendimento do banco? | `add_friendship_point("st_mentora", 1)` |
| `st_10_almoco` · linha 98 | Como é um teste de usabilidade na prática? | `add_friendship_point("st_qualidade", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 66 | `st_10_almoco` | `if get_friendship_point("st_techlead") >= 4` |
| 69 | `st_10_almoco` | `if get_friendship_point("st_mobile") >= 4` |
| 104 | `st_10_almoco` | `if get_friendship_point("st_mentora") >= 4` |
| 107 | `st_10_almoco` | `if get_friendship_point("st_qualidade") >= 4` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `play music music_coffee_break_friendly fadein 1.0` |
| 10 | `scene bg copa_casarao_almoco` |
| 17 | `show st_mentora neutral at st_lugar("atras")` |
| 21 | `show st_mobile neutral at st_lugar("perto")` |
| 37 | `scene bg copa_casarao_mesa` |
| 38 | `show st_mentora sentada at st_lugar("fundo_esquerda")` |
| 39 | `show st_qualidade sentada at st_lugar("fundo_direita")` |
| 40 | `show st_techlead sentado at st_lugar("esquerda")` |
| 41 | `show st_mobile sentado at st_lugar("direita")` |
| 50 | `show st_techlead sentado at st_lugar("esquerda")` |
| 67 | `show st_techlead sentado at st_lugar("esquerda")` |
| 76 | `scene bg copa_casarao_mesa` |
| 77 | `show st_techlead sentado at st_lugar("fundo_esquerda")` |
| 78 | `show st_mobile sentado at st_lugar("fundo_direita")` |
| 79 | `show st_mentora sentada at st_lugar("esquerda")` |
| 80 | `show st_qualidade sentada at st_lugar("direita")` |
| 86 | `show st_mentora sentada at st_lugar("esquerda")` |
| 100 | `show st_qualidade sentada at st_lugar("direita")` |
| 105 | `show st_mentora sentada at st_lugar("esquerda")` |
| 108 | `show st_qualidade sentada at st_lugar("direita")` |
| 113 | `show st_ceo neutral at st_lugar("entre") behind st_mentora, st_mobile, st_techlead, st_qualidade` |
| 125 | `scene bg copa_casarao_mesa` |
| 126 | `show st_mentora sentada at st_lugar("fundo_esquerda")` |
| 127 | `show st_mobile sentado at st_lugar("fundo_direita")` |
| 128 | `show st_qualidade sentada at st_lugar("esquerda")` |
| 129 | `show st_techlead sentado at st_lugar("direita")` |
| 135 | `show st_qualidade sentada at st_lugar("esquerda")` |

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
| `st_11_inspecao` · linha 43 | Ambíguo: "muito" precisa de referência, por exemplo, ao atingir 80% do orçamento do mês. | `st_decidir("st_d11_ambiguo", True)` |
| `st_11_inspecao` · linha 47 | Inconsistente com outro requisito. | `st_decidir("st_d11_ambiguo", False)` |
| `st_11_inspecao` · linha 52 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 56 | Está bom, o dev escolhe o limite. | `st_decidir("st_d11_ambiguo", False)` |
| `st_11_inspecao` · linha 61 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 77 | Ausente: falta a confirmação, o cancelamento e o recálculo do total que combinamos com a Bia. | `st_decidir("st_d11_ausente", True)` |
| `st_11_inspecao` · linha 81 | Redundante com o RF04, que fala de editar gasto. | `st_decidir("st_d11_ausente", False)` |
| `st_11_inspecao` · linha 86 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 90 | Está completo e dá para testar. | `st_decidir("st_d11_ausente", False)` |
| `st_11_inspecao` · linha 95 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 109 | Inconsistentes: o RF08 contradiz o RNF02. Precisamos decidir finalidade e prazo com o Otávio. | `st_decidir("st_d11_inconsistente", True)` |
| `st_11_inspecao` · linha 113 | O RF08 é só ambíguo. Falta dizer onde guarda. | `st_decidir("st_d11_inconsistente", False)` |
| `st_11_inspecao` · linha 118 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 122 | Não é problema, métrica é importante para o demo day. | `st_decidir("st_d11_inconsistente", False)` |
| `st_11_inspecao` · linha 127 | Releio com a pergunta do checklist que encaixa e corrijo a frase. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_11_inspecao` · linha 197 | Agradeço à Lorena pelo checklist. | `add_friendship_point("st_qualidade", 1)` |
| `st_11_inspecao` · linha 200 | Comento que é cansativo, mas útil. | Resposta: st_qualidade "Cansa, mas consertar em produção cansa muito mais. Pergunta pro Otávio daquela sexta-feira de 2009." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 145 | `st_11_inspecao` | `if st_inspecao_acertos >= 2` |
| 147 | `st_11_inspecao` | `else` |
| 174 | `st_11_inspecao` | `if st_escrita_concluida` |
| 177 | `st_11_inspecao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 7 | `$ rw_audio_direct("social")` |
| 13 | `play music music_office_focused_2 fadein 1.0` |
| 14 | `scene bg startup_coworking_tarde` |
| 20 | `scene bg startup_coworking_mesa_tarde` |
| 21 | `show st_mentora neutral at st_lugar("atras")` |
| 22 | `show st_qualidade sentada at st_lugar("sentada")` |
| 27 | `$ rw_audio_direct("foco")` |
| 45 | `show st_qualidade sentada at st_lugar("sentada")` |
| 49 | `show st_qualidade sentada at st_lugar("sentada")` |
| 54 | `show st_qualidade sentada at st_lugar("sentada")` |
| 58 | `show st_mentora serious at st_lugar("atras")` |
| 63 | `show st_qualidade sentada at st_lugar("sentada")` |
| 70 | `show st_mentora thinking at st_lugar("atras")` |
| 79 | `show st_mentora neutral at st_lugar("atras")` |
| 83 | `show st_qualidade sentada at st_lugar("sentada")` |
| 88 | `show st_qualidade sentada at st_lugar("sentada")` |
| 92 | `show st_qualidade sentada at st_lugar("sentada")` |
| 97 | `show st_qualidade sentada at st_lugar("sentada")` |
| 111 | `show st_qualidade sentada at st_lugar("sentada")` |
| 115 | `show st_qualidade sentada at st_lugar("sentada")` |
| 120 | `show st_qualidade sentada at st_lugar("sentada")` |
| 124 | `show st_mentora serious at st_lugar("atras")` |
| 129 | `show st_qualidade sentada at st_lugar("sentada")` |
| 132 | `show st_mentora neutral at st_lugar("atras")` |
| 136 | `show st_techlead portrait at retrato_remoto` |
| 149 | `$ rw_audio_direct("social")` |
| 153 | `show st_mentora thinking at st_lugar("atras")` |
| 172 | `show st_mentora neutral at st_lugar("atras")` |
| 181 | `scene bg startup_coworking_noite` |
| 189 | `show st_qualidade neutral at st_lugar("meio")` |
| 201 | `show st_qualidade serious at st_lugar("meio")` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 10 | `st_11_inspecao` | `call cidade_passagem("fachada", "casarao") from _cv_st_inspecao` |
| 34 | `st_11_inspecao` | `call screen av_documento_tela(checklist_outra_rota("startup"))` |
| 101 | `st_11_inspecao` | `call vn_reacao_startup from _vn_startup_cancelamento` |
| 135 | `st_11_inspecao` | `call mensagem_recebida_entrada("st_techlead") from _feedback_st_11_inspecao_129` |
| 168 | `st_11_inspecao` | `call exercicio_escrita(ST_ESCRITA_ID, ST_ESCRITA_PEDIDO) from _st_11_exercicio_escrita` |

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
| `st_12_casa_sem3` · `else` · linha 58 | Retomar o rascunho agora | `call exercicio_escrita(ST_ESCRITA_ID, ST_ESCRITA_PEDIDO) from _st_12_exercicio_escrita`; `st_sincronizar_escrita()` |
| `st_12_casa_sem3` · `else` · linha 66 | Deixar para depois | Resposta: "{i}Hoje não. O pedido continua guardado no notebook, e a semana foi longa.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 7 | `st_12_casa_sem3` | `if im_retorno_apresentado(3)` |
| 17 | `st_12_casa_sem3` | `else` |
| 46 | `st_12_casa_sem3` | `if st_escrita_concluida` |
| 54 | `st_12_casa_sem3` | `else` |
| 61 | `st_12_casa_sem3` | `if st_escrita_concluida` |
| 64 | `st_12_casa_sem3` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_home_reflecting fadein 1.5` |
| 11 | `scene bg quarto_noite` |
| 20 | `play music music_streets_focused fadein 1.0` |
| 21 | `scene bg transito_noite` |
| 32 | `play music music_home_reflecting fadein 1.5` |
| 33 | `scene bg quarto_noite` |
| 38 | `scene bg quarto_noite_mesa` |
| 73 | `show st_qualidade portrait at retrato_remoto` |
| 88 | `play music music_home_dreamy fadein 1.0` |
| 89 | `scene black` |
| 90 | `show ultima_imagem st_3` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 59 | `st_12_casa_sem3` | `call exercicio_escrita(ST_ESCRITA_ID, ST_ESCRITA_PEDIDO) from _st_12_exercicio_escrita` |
| 72 | `st_12_casa_sem3` | `call mensagem_recebida_entrada("st_qualidade") from _feedback_st_12_casa_sem3_55` |
| 85 | `st_12_casa_sem3` | `call presenca_elenco_conversa(3) from _presenca_startup_s3` |
| 86 | `st_12_casa_sem3` | `call screen contacts_screen` |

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
| `st_13_arquitetura` · `if not _st13_bancada` · linha 94 | Bloquear lançamentos quando o celular estiver sem internet. | `st_decidir("st_d13_idempotencia", False)` |
| `st_13_arquitetura` · `if not _st13_bancada` · linha 100 | Faço cada lançamento ter uma identidade própria desde o celular. | Resposta: st_techlead "Isso! Agora, quando o pedido chega repetido, o servidor reconhece." |
| `st_13_arquitetura` · `if not _st13_bancada` · linha 103 | O celular gera um identificador único no momento do lançamento. O servidor ignora repetições com o mesmo id. | `st_decidir("st_d13_idempotencia", True)` |
| `st_13_arquitetura` · `if not _st13_bancada` · linha 108 | O servidor apaga gastos com o mesmo valor e a mesma data. | `st_decidir("st_d13_idempotencia", False)` |
| `st_13_arquitetura` · `if not _st13_bancada` · linha 114 | Faço cada lançamento ter uma identidade própria desde o celular. | Resposta: st_techlead "Isso! Agora, quando o pedido chega repetido, o servidor reconhece." |
| `st_13_arquitetura` · linha 138 | Texto, do jeito que aparece na tela: “R$ 20,00”. | `st_decidir("st_d13_valor", False)` |
| `st_13_arquitetura` · linha 143 | Guardo em centavos inteiros e formato só na tela. | Resposta: st_techlead "Isso. O banco guarda só o número, e quem põe o “R$” é a tela." |
| `st_13_arquitetura` · linha 146 | Número de ponto flutuante (float), que já aceita os centavos. | `st_decidir("st_d13_valor", False)` |
| `st_13_arquitetura` · linha 151 | Guardo em centavos inteiros e formato só na tela. | Resposta: st_techlead "Isso. Com número inteiro não sobra nada na conta." |
| `st_13_arquitetura` · linha 154 | Número inteiro em centavos: R$ 20,00 vira 2000. | `st_decidir("st_d13_valor", True)` |
| `st_13_negociacao` · linha 214 | Incluir a importação e manter o prazo, sem falar de capacidade. | `st_acordo_ruins += 1`; `jump st_13_negociacao` |
| `st_13_negociacao` · linha 224 | Recusar o pedido, porque a especificação já está fechada. | `st_acordo_ruins += 1`; `jump st_13_negociacao` |
| `st_13_negociacao` · linha 232 | Propor “base primeiro”: exclusão segura e duplicado na 1.0. A importação vira investigação. | `jump st_13_negociacao`; `st_confirmar_acordo("base_primeiro")` |
| `st_13_negociacao` · linha 239 | Rever o acordo antes de confirmar. | `jump st_13_negociacao` |
| `st_13_negociacao` · linha 241 | Confirmar o acordo com Vinícius, Davi e Tainá. | `st_confirmar_acordo("base_primeiro")` |
| `st_13_negociacao` · linha 244 | Propor “investigar agora”: Otávio estuda a parceria por uma semana e a data da 1.0 é renegociada. | `jump st_13_negociacao`; `st_confirmar_acordo("investigar_agora")` |
| `st_13_negociacao` · linha 251 | Rever o acordo antes de confirmar. | `jump st_13_negociacao` |
| `st_13_negociacao` · linha 253 | Confirmar o acordo com Vinícius, Davi e Tainá. | `st_confirmar_acordo("investigar_agora")` |
| `st_13_negociacao` · linha 290 | Agradeço ao Otávio pela paciência em reproduzir o bug. | `add_friendship_point("st_techlead", 1)` |
| `st_13_negociacao` · linha 296 | Pergunto ao Davi como ele vai montar a fila de sincronização. | `add_friendship_point("st_mobile", 1)` |
| `st_13_negociacao` · linha 302 | Vou direto registrar a decisão no documento. | Resposta: st_mentora "Já tá registrando? Daqui a seis meses isso vai valer ouro." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 57 | `st_13_arquitetura` | `if st_viu_duplicado` |
| 59 | `st_13_arquitetura` | `else` |
| 65 | `st_13_arquitetura` | `if not renpy.is_skipping()` |
| 69 | `st_13_arquitetura` | `if not _st13_bancada` |
| 78 | `st_13_arquitetura` | `if _st13_bancada` |
| 80 | `st_13_arquitetura` | `else` |
| 84 | `st_13_arquitetura` | `if _st13_bancada and not renpy.is_skipping()` |
| 87 | `st_13_arquitetura` | `else` |
| 90 | `st_13_arquitetura` | `if not _st13_bancada` |
| 120 | `st_13_arquitetura` | `if _st13_bancada or not st_d13_idempotencia` |
| 264 | `st_13_negociacao` | `if st_acordo_opcao == "base_primeiro"` |
| 266 | `st_13_negociacao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_2 fadein 1.0` |
| 11 | `scene bg startup_coworking_parede` |
| 19 | `show st_techlead neutral at st_lugar("vidro")` |
| 24 | `show st_mobile neutral at st_lugar("perto")` |
| 28 | `show st_mentora neutral at st_lugar("meio")` |
| 37 | `show expression "images/artifacts/st_diagrama_arquitetura.png" as st_diagrama at artefato_tela` |
| 52 | `show st_techlead serious at st_lugar("vidro")` |
| 53 | `show st_mobile thinking at st_lugar("perto")` |
| 96 | `show st_mobile serious at st_lugar("perto")` |
| 105 | `show st_techlead neutral at st_lugar("vidro")` |
| 110 | `show st_techlead thinking at st_lugar("vidro")` |
| 117 | `show st_techlead neutral at st_lugar("vidro")` |
| 118 | `show st_mobile neutral at st_lugar("perto")` |
| 130 | `show st_techlead thinking at st_lugar("vidro")` |
| 140 | `show st_mobile serious at st_lugar("perto")` |
| 156 | `show st_techlead neutral at st_lugar("vidro")` |
| 160 | `show st_techlead serious at st_lugar("vidro")` |
| 177 | `scene bg startup_coworking_tarde` |
| 183 | `show st_ceo neutral at st_anda("longe", "corredor")` |
| 193 | `scene bg startup_coworking_mesa_tarde` |
| 194 | `show st_mentora thinking at st_lugar("entre")` |
| 195 | `show st_mobile sentado at st_lugar("lado")` |
| 196 | `show st_ceo mesa at st_lugar("apoio")` |
| 216 | `show st_mobile sentado at st_lugar("lado")` |
| 218 | `show st_ceo thinking at st_lugar("ponta")` |
| 220 | `show st_mentora serious at st_lugar("entre")` |
| 226 | `show st_ceo thinking at st_lugar("ponta")` |
| 228 | `show st_mentora serious at st_lugar("entre")` |
| 234 | `show st_ceo thinking at st_lugar("ponta")` |
| 236 | `show st_mobile sentado at st_lugar("lado")` |
| 246 | `show st_mobile sentado at st_lugar("lado")` |
| 248 | `show st_ceo thinking at st_lugar("ponta")` |
| 258 | `show st_mentora neutral at st_lugar("entre")` |
| 259 | `show st_mobile sentado at st_lugar("lado")` |
| 260 | `show st_ceo neutral at st_lugar("ponta")` |
| 283 | `show st_techlead sentado at st_lugar("sentada")` |
| 284 | `show st_mobile sentado at st_lugar("lado")` |
| 298 | `show st_mobile sentado at st_lugar("lado")` |
| 303 | `show st_mentora neutral at st_lugar("atras")` |
| 315 | `scene bg startup_coworking_parede_tarde` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 67 | `st_13_arquitetura` | `call st_fluxo_bancada("rastro") from _st13_fluxo_rastro` |
| 82 | `st_13_arquitetura` | `call pista_lembrar("st_p_tunel") from _pl_st13_idempotencia` |
| 85 | `st_13_arquitetura` | `call st_fluxo_bancada("correcao") from _st13_fluxo_correcao` |
| 174 | `st_13_arquitetura` | `call joice_cel_st_s4 from _jc_gancho_st_s4` |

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
| `st_14_comemoracao` · linha 41 | Monto a playlist com o Davi. | `add_friendship_point("st_mobile", 1)` |
| `st_14_comemoracao` · linha 46 | Escrevo no quadro os nomes dos beta testers que mais mandaram feedback, com a Bia no topo. | `add_friendship_point("st_qualidade", 1)` |
| `st_14_comemoracao` · linha 56 | Preparo o guaraná com gelo e os copos para todo mundo. | `add_friendship_point("st_mentora", 1)` |
| `st_14_comemoracao` · linha 105 | “Aos mil, e aos que vão continuar usando.” | `add_friendship_point("st_techlead", 1)` |
| `st_14_comemoracao` · linha 112 | “Ao time que me recebeu tão bem.” | `add_friendship_point("st_mentora", 1)` |
| `st_14_comemoracao` · linha 119 | “Ao próximo bug que a gente vai achar antes do usuário.” | `add_friendship_point("st_qualidade", 1)` |
| `st_14_lampada` · linha 204 | Achar a lâmpada queimada com o time. | `call jl_lampada_jogo from _jl_st_14_lampada_jogo`; `cam25_foco(0.80, 0.34, 1.08, t=1.6)`; `cam25_foco(0.50, 0.36, 1.10, t=1.6)`; `cam25_sai()` |
| `st_14_lampada` · linha 221 | Deixar com [NOME_ST_TECHLEAD]. | Resposta: st_techlead "Deixa comigo, são uns quatro testes." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 16 | `st_14_comemoracao` | `if (game_hour, game_minute) == (19, 10)` |
| 18 | `st_14_comemoracao` | `else` |
| 148 | `st_14_comemoracao` | `if energia_cansaco()` |
| 163 | `st_14_comemoracao` | `if jl_feitos.get("lampada")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `play music music_coffee_break_energized fadein 1.0` |
| 13 | `scene bg startup_terraco_noite` |
| 25 | `show st_ceo neutral at st_lugar("perto")` |
| 32 | `show st_mentora neutral at st_lugar("meio") behind st_ceo` |
| 33 | `show st_mobile neutral at st_lugar("caixa")` |
| 49 | `show st_qualidade neutral at st_lugar("caixa")` |
| 72 | `scene bg startup_terraco_mureta` |
| 73 | `show st_mobile neutral at st_lugar("fundo")` |
| 74 | `show st_ceo neutral at st_lugar("longe")` |
| 75 | `show st_techlead mureta at st_lugar("mureta")` |
| 76 | `show st_qualidade thinking at st_lugar("lado")` |
| 93 | `scene bg startup_terraco_noite` |
| 95 | `show st_ceo neutral at st_lugar("perto")` |
| 107 | `show st_techlead neutral at st_lugar("caixa")` |
| 114 | `show st_mentora neutral at st_lugar("caixa")` |
| 121 | `show st_qualidade neutral at st_lugar("caixa")` |
| 137 | `$ rw_audio_direct("conversa")` |
| 138 | `scene bg startup_terraco_mureta` |
| 142 | `show st_techlead mureta at st_lugar("mureta")` |
| 159 | `play music music_home_dreamy fadein 1.5` |
| 160 | `scene bg quarto_noite` |
| 167 | `show st_estudante portrait at retrato_remoto` |
| 177 | `scene black` |
| 178 | `show ultima_imagem st_4` |
| 185 | `scene black` |
| 193 | `scene bg startup_terraco_apagado` |
| 196 | `show st_techlead neutral at st_lugar("meio")` |
| 197 | `show st_mobile thinking at st_lugar("caixa")` |
| 209 | `scene bg startup_terraco_noite` |
| 210 | `show st_techlead neutral at st_lugar("meio")` |
| 211 | `show st_ceo neutral at st_lugar("caixa")` |
| 227 | `scene bg startup_terraco_noite` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 67 | `st_14_comemoracao` | `call st_14_lampada from _jl_st_14_lampada` |
| 134 | `st_14_comemoracao` | `call evolucao_vinicius_lata from _st14_vinicius_lata` |
| 166 | `st_14_comemoracao` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_14_comemoracao_135` |
| 174 | `st_14_comemoracao` | `call screen contacts_screen` |
| 208 | `st_14_lampada` | `call jl_lampada_jogo from _jl_st_14_lampada_jogo` |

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
| `st_15_gestao` · `else` · linha 93 | Refaço o plano com os dois itens que a Bia confirmou como necessidade. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_15_gestao` · linha 115 | Registrar cada risco com dono, gatilho e plano: pico de cadastros no semestre, revisão das lojas e textos de privacidade. | `st_decidir("st_d15_riscos", True)` |
| `st_15_gestao` · linha 119 | Deixar os dois últimos dias livres para resolver o que a loja apontar. | `st_decidir("st_d15_riscos", False)` |
| `st_15_gestao` · linha 125 | Escolho os riscos que podem atrasar o lançamento e dou um dono e um gatilho para cada um. | Resposta: st_mentora "Isso. Poucos riscos, e cada um com alguém cuidando." |
| `st_15_gestao` · linha 128 | Fazer uma planilha com todos os riscos possíveis, sem dono. | `st_decidir("st_d15_riscos", False)` |
| `st_15_gestao` · linha 136 | Escolho os riscos que podem atrasar o lançamento e dou um dono e um gatilho para cada um. | Resposta: st_mentora "Isso. Poucos riscos, e cada um com alguém cuidando." |
| `st_15_gestao` · linha 181 | Total de downloads. | `st_decidir("st_d15_metrica", False)` |
| `st_15_gestao` · linha 187 | Escolho um número que mostre se o estudante voltou e confiou no total. | Resposta: st_ceo "Gente voltando e confiando. É isso que todo fundo me pergunta!" |
| `st_15_gestao` · linha 191 | Retenção semanal (estudantes que voltam a lançar gastos) e quantos fecharam o mês com o total conferido. | `st_decidir("st_d15_metrica", True)` |
| `st_15_gestao` · linha 196 | Número de funcionalidades entregues. | `st_decidir("st_d15_metrica", False)` |
| `st_15_gestao` · linha 206 | Escolho um número que mostre se o estudante voltou e confiou no total. | Resposta: st_ceo "Gente voltando e confiando. É isso que todo fundo me pergunta!" |
| `st_15_gestao` · linha 262 | “Com honestidade: a ansiedade aparece, mas o plano ajudou.” | `add_friendship_point("st_mentora", 1)` |
| `st_15_gestao` · linha 268 | “Tudo tranquilo!” | Resposta: st_mentora "Que bom! Se mudar, me fala." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 35 | `st_15_gestao` | `if st_acordo_opcao == "investigar_agora"` |
| 37 | `st_15_gestao` | `else` |
| 66 | `st_15_gestao` | `if st_plano_cobertura == len(ST_PLANO_NECESSARIOS)` |
| 76 | `st_15_gestao` | `else` |
| 83 | `st_15_gestao` | `if st_plano_cobertura == 0` |
| 85 | `st_15_gestao` | `elif 0 not in st_plano_selecionados` |
| 87 | `st_15_gestao` | `else` |
| 223 | `st_15_gestao` | `if mentoria_passos.get("startup", 0) >= 3` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_focused fadein 1.0` |
| 11 | `$ localidades_conteudo_limpar()` |
| 12 | `scene bg casarao_reuniao_quadro` |
| 17 | `show st_mentora neutral at st_lugar("quadro")` |
| 18 | `show st_mobile neutral at st_lugar("mesa")` |
| 19 | `show st_techlead sentado at st_lugar("sentado")` |
| 42 | `show st_mentora thinking at st_lugar("quadro")` |
| 43 | `show st_qualidade neutral at st_lugar("mesa")` |
| 67 | `show st_mentora neutral at st_lugar("quadro")` |
| 72 | `show st_estudante portrait at retrato_remoto` |
| 82 | `show st_estudante portrait at retrato_remoto` |
| 90 | `show st_mentora serious at st_lugar("quadro")` |
| 102 | `show st_mentora neutral at st_lugar("quadro")` |
| 104 | `show st_mobile thinking at st_lugar("mesa")` |
| 121 | `show st_mobile serious at st_lugar("mesa")` |
| 130 | `show st_qualidade serious at st_lugar("meio") behind st_mobile` |
| 139 | `show st_mobile neutral at st_lugar("mesa")` |
| 152 | `scene bg casarao_reuniao_dia` |
| 156 | `show st_ceo neutral at st_anda("porta", "perto", 1.4)` |
| 162 | `show expression "images/artifacts/st_painel_metricas.png" as st_painel at artefato_tela` |
| 169 | `scene bg casarao_reuniao_mesa` |
| 170 | `show st_qualidade sentada at st_lugar("frente")` |
| 171 | `show st_ceo mesa at st_lugar("apoio")` |
| 183 | `show st_qualidade sentada at st_lugar("frente")` |
| 188 | `show st_ceo mesa at st_lugar("apoio")` |
| 193 | `show st_ceo mesa at st_lugar("apoio")` |
| 199 | `show st_techlead serious at st_lugar("janela") behind st_qualidade` |
| 203 | `show st_ceo mesa at st_lugar("apoio")` |
| 207 | `show st_ceo mesa at st_lugar("apoio")` |
| 210 | `show st_qualidade sentada at st_lugar("frente")` |
| 217 | `show st_mentora neutral at st_lugar("janela") behind st_qualidade` |
| 239 | `$ localidades_conteudo_limpar()` |
| 240 | `scene bg startup_coworking_tarde` |
| 246 | `scene bg startup_coworking_mesa_tarde` |
| 247 | `$ localidades_conteudo_mostrar("coworking", "kanban")` |
| 251 | `show st_mentora sentada at st_lugar("lado")` |
| 264 | `show st_mentora sentada at st_lugar("lado")` |
| 269 | `show st_mentora sentada at st_lugar("lado")` |
| 284 | `play music music_home_reflecting fadein 1.5` |
| 285 | `$ localidades_conteudo_limpar()` |
| 286 | `scene bg quarto_noite` |
| 290 | `scene bg quarto_noite_mesa` |
| 299 | `play music music_home_dreamy fadein 1.0` |
| 300 | `$ localidades_conteudo_limpar()` |
| 301 | `scene black` |
| 310 | `$ localidades_conteudo_limpar()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 57 | `st_15_gestao` | `call atividade_planejamento("st_plano", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS, 2) from _st_15_plano_primeiro` |
| 71 | `st_15_gestao` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_15_gestao_67` |
| 79 | `st_15_gestao` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_15_gestao_75` |
| 81 | `st_15_gestao` | `call st_kanban_ensaio_bia(st_plano_selecionados) from _st_15_ensaio_bia` |
| 95 | `st_15_gestao` | `call atividade_planejamento("st_plano", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS, 2, retomar=True) from _st_15_plano_revisao` |
| 143 | `st_15_gestao` | `call screen av_documento_tela(anotacoes_documento("st_doc_riscos"))` |
| 176 | `st_15_gestao` | `call pista_lembrar("st_p_bolsa") from _pl_st15_metrica` |
| 230 | `st_15_gestao` | `call screen av_documento_tela(av_documentos_didaticos("startup")[0])` |
| 244 | `st_15_gestao` | `call joice_cel_st_s5 from _jc_gancho_st_s5` |
| 245 | `st_15_gestao` | `call screen artefatos_vivos_tela(rota="startup", em_cena=True)` |
| 279 | `st_15_gestao` | `call im_intermissao(5) from _im_startup_s5` |
| 297 | `st_15_gestao` | `call screen contacts_screen` |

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
| `st_16_codificacao` · linha 50 | Escrevo primeiro os testes do critério e do caso limite (R$ 100 vira R$ 80, e cancelar mantém R$ 100) e abro um PR pequeno. | `st_escolher_abordagem("teste_pr")` |
| `st_16_codificacao` · linha 56 | Codifico rápido e testo depois no celular do Davi. | `st_escolher_abordagem("rapida")` |
| `st_16_codificacao` · linha 62 | Aproveito para reescrever a tela de gastos com uma biblioteca nova de animações. | `st_escolher_abordagem("reescrever")` |
| `st_16_codificacao` · `if st_abordagem != "teste_pr"` · linha 76 | Começo pelos dois testes da Bia e deixo o PR do tamanho do cartão. | `st_escolher_abordagem("teste_pr")` |
| `st_16_codificacao` · `if universidade_estado_tema("criterio", "startup") == "preparada"` · linha 98 | Reler a pergunta da aula antes de abrir a bancada. | Resposta: "Na margem da folha você lê: “A tela diz que cancelou. O que a lista e o total da Bia mostram?”" |
| `st_16_codificacao` · `if universidade_estado_tema("criterio", "startup") == "preparada"` · linha 103 | Abrir a bancada. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `st_16_codificacao` · linha 163 | O log grava e-mail, descrição e valor do gasto, que são dados pessoais. Sugiro registrar só o id e o status, e incluir um teste enviando o mesmo id duas vezes. | `st_decidir("st_d16_review", True)` |
| `st_16_codificacao` · linha 171 | Aprovo: o CI passou e o Davi tem mais experiência. | `st_decidir("st_d16_review", False)` |
| `st_16_codificacao` · linha 177 | Comento "isso está estranho, refaz". | `st_decidir("st_d16_review", False)` |
| `st_16_codificacao` · `if not st_d16_review` · linha 191 | Aponto a linha, explico o risco e sugiro a correção. | Resposta: "{i}Você escreve: \"Linha 42: o log grava e-mail, descrição e valor do gasto. São dados pessoais e iriam para o monitoramento. Sugestão: registrar só o id e o status. Falta também um teste que envie o mesmo id duas vezes.\"{/i}" |
| `st_16_codificacao` · linha 209 | "Valeu, ajustei o nome." | `add_friendship_point("st_mobile", 1)` |
| `st_16_codificacao` · linha 214 | Explico por que escolhi o nome e pergunto o que ele acha. | `add_friendship_point("st_mobile", 1)` |
| `st_16_codificacao` · linha 220 | Ajusto sem responder. | Resposta: st_mobile "Tudo certo! Só me manda um \"ok\" da próxima, pra eu saber que você viu." |
| `st_16_codificacao` · `visível se pista_tem("st_p_leitor")` · linha 224 | "Ajustei. E lembrei do clube: no leitor de tela, a lixeira dizia só 'botão'." | `pista_usar("st_p_leitor")`; `add_friendship_point("st_mobile", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 25 | `st_16_codificacao` | `if energia_cansaco()` |
| 68 | `st_16_codificacao` | `if st_abordagem != "teste_pr"` |
| 96 | `st_16_codificacao` | `if universidade_estado_tema("criterio", "startup") == "preparada"` |
| 99 | `st_16_codificacao` | `if universidade_caderno["startup"]["criterio"]["ideia"] == "resposta_visivel"` |
| 101 | `st_16_codificacao` | `else` |
| 114 | `st_16_codificacao` | `if _st_comparacao` |
| 118 | `st_16_codificacao` | `if _st_comparacao["presente"]` |
| 120 | `st_16_codificacao` | `else` |
| 122 | `st_16_codificacao` | `if _st_concluido` |
| 124 | `st_16_codificacao` | `else` |
| 183 | `st_16_codificacao` | `if not st_d16_review` |
| 245 | `st_16_codificacao` | `if rast_lacuna_achada("st_rast_exclusao")` |
| 247 | `st_16_codificacao` | `else` |
| 269 | `st_16_codificacao` | `if st_oficina_gastos.get("concluido") and st_gastos_pronto()` |
| 271 | `st_16_codificacao` | `else` |
| 290 | `st_16_codificacao` | `if "st_p_leitor" in pistas_usadas` |
| 293 | `st_16_codificacao` | `else` |
| 296 | `st_16_codificacao` | `if st_abordagem_primeira == "teste_pr"` |
| 298 | `st_16_codificacao` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_1 fadein 1.0` |
| 11 | `scene bg startup_coworking_manha` |
| 18 | `scene bg startup_coworking_janela` |
| 19 | `show st_techlead neutral at st_lugar("atras")` |
| 20 | `show st_mobile digitando at st_lugar("digitando")` |
| 29 | `show st_mobile sentado at st_lugar("digitando")` |
| 34 | `show expression "images/artifacts/st_app_gastos.png" as tela_app at artefato_tela` |
| 41 | `show st_mobile sentado at st_lugar("digitando")` |
| 42 | `show st_techlead thinking at st_lugar("atras")` |
| 52 | `show st_techlead neutral at st_lugar("atras")` |
| 58 | `show st_techlead serious at st_lugar("atras")` |
| 64 | `show st_mobile sentado at st_lugar("digitando")` |
| 69 | `show st_techlead neutral at st_lugar("atras")` |
| 91 | `show st_mobile sentado at st_lugar("digitando")` |
| 110 | `show st_mobile sentado at st_lugar("digitando")` |
| 134 | `scene bg startup_coworking_janela_tarde` |
| 135 | `show st_mobile digitando at st_lugar("digitando")` |
| 141 | `show st_mobile sentado at st_lugar("digitando")` |
| 143 | `show st_techlead neutral at st_lugar("atras")` |
| 155 | `show st_techlead thinking at st_lugar("atras")` |
| 165 | `show st_mobile sentado at st_lugar("digitando")` |
| 168 | `show st_techlead neutral at st_lugar("atras")` |
| 173 | `show st_techlead serious at st_lugar("atras")` |
| 179 | `show st_mobile sentado at st_lugar("digitando")` |
| 184 | `show st_techlead neutral at st_lugar("atras")` |
| 193 | `show st_mobile sentado at st_lugar("digitando")` |
| 196 | `show st_techlead neutral at st_lugar("atras")` |
| 202 | `show st_mobile digitando at st_lugar("digitando")` |
| 211 | `show st_mobile sentado at st_lugar("digitando")` |
| 217 | `show st_mobile sentado at st_lugar("digitando")` |
| 221 | `show st_mobile sentado at st_lugar("digitando")` |
| 227 | `show st_mobile digitando at st_lugar("digitando")` |
| 238 | `show st_techlead thinking at st_lugar("atras")` |
| 244 | `show st_techlead neutral at st_lugar("atras")` |
| 257 | `scene bg startup_coworking_tarde` |
| 259 | `show st_qualidade neutral at st_anda("longe", "corredor")` |
| 265 | `show st_qualidade thinking at st_lugar("corredor")` |
| 276 | `scene bg startup_coworking_mesa_tarde` |
| 277 | `show st_qualidade sentada at st_lugar("sentada")` |
| 283 | `show st_techlead neutral at st_lugar("ponta")` |
| 284 | `show st_mobile sentado at st_lugar("lado")` |
| 321 | `play music music_home_reflecting fadein 1.5` |
| 323 | `scene bg quarto_noite` |
| 339 | `scene black` |
| 340 | `show ultima_imagem st_6` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 108 | `st_16_codificacao` | `call st_oficina_exclusao from _st16_oficina_exclusao` |
| 243 | `st_16_codificacao` | `call rast_atividade("st_rast_exclusao") from _rast_st16` |
| 308 | `st_16_codificacao` | `call st_reserva_transferencia from _st16_reserva_transferencia` |
| 318 | `st_16_codificacao` | `call im_intermissao(6) from _im_startup_s6` |
| 332 | `st_16_codificacao` | `call screen contacts_screen` |
| 334 | `st_16_codificacao` | `call joice_projeto_startup from _joice_projeto_startup` |
| 336 | `st_16_codificacao` | `call st_16b_duas_noites from _st_16b_duas_noites` |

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
| `st_17_testes_seguranca` · linha 47 | Simular dez vezes os cadastros e lançamentos de um dia normal, concentrados no horário do almoço, medindo se a lista abre em até 2 segundos. | `st_decidir("st_d17_carga", True)` |
| `st_17_testes_seguranca` · linha 53 | Pedir para cinco colegas abrirem o app ao mesmo tempo. | `st_decidir("st_d17_carga", False)` |
| `st_17_testes_seguranca` · linha 59 | Não precisa: serverless escala sozinho. | `st_decidir("st_d17_carga", False)` |
| `st_17_testes_seguranca` · `if not st_d17_carga` · linha 73 | Reproduzo o volume e o horário do pico e meço contra a meta de 2 segundos. | Resposta: st_qualidade "Agora sim! Passando ou falhando, o resultado diz alguma coisa. Roda à tarde, depois dos outros testes." |
| `st_17_testes_seguranca` · linha 107 | No armazenamento seguro do sistema do celular (Keychain no iPhone, Keystore no Android), com validade curta. O app nunca pede senha do banco. | `st_decidir("st_d17_token", True)` |
| `st_17_testes_seguranca` · linha 111 | No armazenamento comum do app, para facilitar. | `st_decidir("st_d17_token", False)` |
| `st_17_testes_seguranca` · linha 117 | Pedir a senha do banco e guardá-la criptografada no servidor. | `st_decidir("st_d17_token", False)` |
| `st_17_testes_seguranca` · `if not st_d17_token` · linha 130 | Guardo o token no cofre do celular. Quem autoriza é a Bia, direto no banco, e o app não pede a senha dela. | Resposta: st_techlead "Isso. Senha a gente nem guarda, então não tem como vazar. E a chave fica bem mais segura no cofre." |
| `st_17_testes_seguranca` · linha 150 | Apagar conta e dados financeiros no prazo do RNF02, revogar consentimentos, se houver, manter só o que a lei obriga, e explicar isso a ela. | `st_decidir("st_d17_exclusao", True)` |
| `st_17_testes_seguranca` · linha 155 | Desativar a conta, mas manter os gastos para métricas. | `st_decidir("st_d17_exclusao", False)` |
| `st_17_testes_seguranca` · linha 161 | Apagar só do celular dela. | `st_decidir("st_d17_exclusao", False)` |
| `st_17_testes_seguranca` · `if not st_d17_exclusao` · linha 174 | Apago nos dois lugares, revogo o consentimento, se houver, e confirmo para a Bia. | Resposta: st_techlead "Isso. E vira uma tela de verdade: Configurações, Minha conta, Excluir conta. Com o prazo escrito lá." |
| `st_17_testes_seguranca` · linha 221 | Peço à Lorena para reproduzirmos juntos. | `add_friendship_point("st_qualidade", 1)` |
| `st_17_testes_seguranca` · linha 230 | Peço ao Otávio para olhar os logs da sincronização comigo. | `add_friendship_point("st_techlead", 1)` |
| `st_17_testes_seguranca` · linha 240 | Tento resolver por conta própria até tarde. | `energia_gastar(2, _("ficou até tarde sozinho"))`; `im_hora_extra_somar(60)`; `call mensagem_recebida_entrada("st_qualidade") from _feedback_st_17_testes_seguranca_233`; `st_bug_adiado = True` |
| `st_17_testes_seguranca` · `visível se rast_lacuna_achada("st_rast_exclusao")` · linha 257 | Rodar o teste que você pediu na semana passada | `add_friendship_point("st_qualidade", 0.5)` |
| `st_17_testes_seguranca` · `visível se pista_tem("st_p_logs")` · linha 264 | Peço os logs ao Otávio e conferimos também o relatório de falhas que mandava o e-mail | `pista_usar("st_p_logs")`; `add_friendship_point("st_techlead", 1)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 26 | `st_17_testes_seguranca` | `if st_oficina_gastos` |
| 27 | `st_17_testes_seguranca` | `if st_oficina_gastos.get("concluido") and st_gastos_pronto()` |
| 29 | `st_17_testes_seguranca` | `else` |
| 31 | `st_17_testes_seguranca` | `if energia_cansaco()` |
| 39 | `st_17_testes_seguranca` | `if rast_lacuna_achada("st_rast_exclusao")` |
| 65 | `st_17_testes_seguranca` | `if not st_d17_carga` |
| 77 | `st_17_testes_seguranca` | `if st_d17_carga` |
| 83 | `st_17_testes_seguranca` | `else` |
| 94 | `st_17_testes_seguranca` | `if st_acordo_opcao == "investigar_agora"` |
| 96 | `st_17_testes_seguranca` | `else` |
| 123 | `st_17_testes_seguranca` | `if not st_d17_token` |
| 167 | `st_17_testes_seguranca` | `if not st_d17_exclusao` |
| 205 | `st_17_testes_seguranca` | `if not st_d17_carga` |
| 214 | `st_17_testes_seguranca` | `if not rast_lacuna_achada("st_rast_exclusao")` |
| 313 | `st_17_envio_atrasa` | `if st_bug_adiado` |
| 315 | `st_17_envio_atrasa` | `if im_ja_feita(7, "ajudar", "sala_vidro", "st_mobile")` |
| 317 | `st_17_envio_atrasa` | `else` |
| 322 | `st_17_envio_quinta` | `if st_bug_adiado` |
| 324 | `st_17_envio_quinta` | `if im_ja_feita(7, "ajudar", "sala_vidro", "st_mobile")` |
| 326 | `st_17_envio_quinta` | `else` |
| 328 | `st_17_envio_quinta` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_concentrated_2 fadein 1.0` |
| 11 | `scene bg startup_coworking_manha` |
| 15 | `scene bg startup_coworking_chegada` |
| 16 | `show st_techlead sentado at st_lugar("ponta_sentada")` |
| 17 | `show st_qualidade sentada at st_lugar("lado")` |
| 33 | `show st_qualidade sentada at st_lugar("lado")` |
| 49 | `show st_qualidade sentada at st_lugar("lado")` |
| 55 | `show st_qualidade sentada at st_lugar("lado")` |
| 61 | `show st_techlead sentado at st_lugar("ponta_sentada")` |
| 66 | `show st_qualidade sentada at st_lugar("lado")` |
| 74 | `show st_qualidade sentada at st_lugar("lado")` |
| 80 | `show st_techlead sentado at st_lugar("ponta_sentada")` |
| 89 | `show st_techlead neutral at st_lugar("ponta")` |
| 113 | `show st_techlead serious at st_lugar("ponta")` |
| 119 | `show st_techlead serious at st_lugar("ponta")` |
| 124 | `show st_techlead thinking at st_lugar("ponta")` |
| 131 | `show st_techlead neutral at st_lugar("ponta")` |
| 138 | `show st_estudante portrait at retrato_remoto` |
| 144 | `show st_qualidade sentada at st_lugar("lado")` |
| 157 | `show st_techlead serious at st_lugar("ponta")` |
| 163 | `show st_qualidade sentada at st_lugar("lado")` |
| 168 | `show st_techlead thinking at st_lugar("ponta")` |
| 175 | `show st_techlead neutral at st_lugar("ponta")` |
| 181 | `show st_estudante portrait at retrato_remoto` |
| 200 | `scene bg startup_coworking_janela_tarde` |
| 201 | `show st_qualidade sentada at st_lugar("digitando")` |
| 223 | `show st_qualidade sentada at st_lugar("digitando")` |
| 232 | `show st_techlead neutral at st_lugar("atras")` |
| 242 | `scene bg startup_coworking_noite` |
| 249 | `show st_qualidade portrait at retrato_remoto` |
| 267 | `show st_techlead neutral at st_lugar("atras")` |
| 280 | `play music music_home_reflecting fadein 1.5` |
| 281 | `scene bg quarto_noite` |
| 294 | `scene black` |
| 299 | `show ultima_imagem st_7` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 42 | `st_17_testes_seguranca` | `call pista_lembrar("st_p_conexoes") from _pl_st17_carga` |
| 137 | `st_17_testes_seguranca` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_17_testes_seguranca_128` |
| 180 | `st_17_testes_seguranca` | `call mensagem_recebida_entrada("st_estudante") from _feedback_st_17_testes_seguranca_170` |
| 197 | `st_17_testes_seguranca` | `call im_intermissao(7) from _im_startup_s7` |
| 248 | `st_17_testes_seguranca` | `call mensagem_recebida_entrada("st_qualidade") from _feedback_st_17_testes_seguranca_233` |
| 276 | `st_17_testes_seguranca` | `call st_17_envio_atrasa from _st17_envio_atrasa` |
| 277 | `st_17_testes_seguranca` | `call encontro_vinicius from _st17_encontro_vinicius` |
| 290 | `st_17_testes_seguranca` | `call screen contacts_screen` |
| 297 | `st_17_testes_seguranca` | `call st_17_envio_quinta from _st17_envio_quinta` |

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
| `st_18_lancamento` · linha 39 | Com a 1.0 já enviada, esperar a aprovação das lojas. Ligar a exclusão nova por feature flag, aos poucos (10%, 50%, 100%), e acompanhar falhas e tempo de abertura da lista. | `st_decidir("st_d18_rollout", True)` |
| `st_18_lancamento` · linha 45 | Liberar para 100% hoje à noite, de uma vez, para os números subirem antes do demo day. | `st_decidir("st_d18_rollout", False)` |
| `st_18_lancamento` · linha 51 | Esperar o demo day passar para lançar com calma. | `st_decidir("st_d18_rollout", False)` |
| `st_18_lancamento` · `if not st_d18_rollout` · linha 65 | Libero em etapas, com a novidade desligável e o painel aberto. | Resposta: st_mentora "Isso. Dez por cento hoje, metade amanhã, e todo mundo na quarta cedo, se o painel deixar." |
| `st_18_lancamento` · linha 199 | Ensaio a fala da Bia com a Tainá. | `add_friendship_point("st_mentora", 1)` |
| `st_18_lancamento` · linha 207 | Confiro o painel de métricas com o Otávio. | `add_friendship_point("st_techlead", 1)` |
| `st_18_lancamento` · linha 214 | Testo o celular da demo com o Davi. | `add_friendship_point("st_mobile", 1)` |
| `st_18_lancamento` · linha 221 | Reviso com a Lorena se os slides têm contraste e legenda. | `add_friendship_point("st_qualidade", 1)` |
| `st_18_lancamento` · `visível se pista_tem("st_p_retencao")` · linha 228 | Ensaio com o Vinícius e a Tainá a resposta sobre retenção, a única pergunta do ensaio na Maré | `pista_usar("st_p_retencao")`; `add_friendship_point("st_mentora", 1)`; `add_friendship_point("st_ceo", 0.5)` |
| `st_18_foto` · linha 483 | Escolher a foto da equipe | `call jc_foto_jogo("startup") from _jc_st_18_foto_jogo` |
| `st_18_foto` · linha 492 | Deixar que [NOME_ST_MENTORA] escolha | Resposta: "{i}O celular dispara vinte e quatro vezes. Em quase todas, alguém está rindo ou de olho fechado.{/i}" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 26 | `st_18_lancamento` | `if energia_cansaco()` |
| 57 | `st_18_lancamento` | `if not st_d18_rollout` |
| 90 | `st_18_lancamento` | `if st_d17_exclusao` |
| 95 | `st_18_lancamento` | `else` |
| 131 | `st_18_lancamento` | `if st_d17_carga` |
| 136 | `st_18_lancamento` | `else` |
| 277 | `st_18_lancamento` | `if "st_p_retencao" in pistas_usadas` |
| 282 | `st_18_lancamento` | `if st_acordo_opcao == "investigar_agora"` |
| 284 | `st_18_lancamento` | `else` |
| 325 | `st_18_lancamento` | `if _st_entrega` |
| 326 | `st_18_lancamento` | `if projeto_avaliar("startup")["status"] == "consistente"` |
| 328 | `st_18_lancamento` | `else` |
| 330 | `st_18_lancamento` | `if mentoria_conq_startup` |
| 362 | `st_18_lancamento` | `if _st_status == "consistente"` |
| 364 | `st_18_lancamento` | `elif _st_status == "revisao"` |
| 366 | `st_18_lancamento` | `elif _st_status == "pendente"` |
| 368 | `st_18_lancamento` | `else` |
| 372 | `st_18_lancamento` | `if _st_reserva["estado"] == "concluido"` |
| 373 | `st_18_lancamento` | `if _st_reserva["defeito_visto"]` |
| 375 | `st_18_lancamento` | `else` |
| 377 | `st_18_lancamento` | `elif _st_reserva["estado"] == "pendente"` |
| 379 | `st_18_lancamento` | `if _st_reserva["estado"] != "nao_feito" or universidade_estado_tema("criterio", "startup") != "nova"` |
| 386 | `st_18_lancamento` | `if get_friendship_point("st_mentora") >= 6` |
| 394 | `st_18_lancamento` | `if get_friendship_point("st_techlead") >= 6` |
| 402 | `st_18_lancamento` | `if get_friendship_point("st_mobile") >= 6` |
| 410 | `st_18_lancamento` | `if get_friendship_point("st_qualidade") >= 6` |
| 420 | `st_18_lancamento` | `if st_conq_equipe` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `play music music_office_motivated fadein 1.0` |
| 11 | `$ localidades_conteudo_limpar()` |
| 12 | `scene bg startup_coworking_manha` |
| 19 | `show st_techlead neutral at st_lugar("canto")` |
| 20 | `show st_mobile neutral at st_lugar("passagem")` |
| 21 | `show st_mentora neutral at st_lugar("frente")` |
| 41 | `show st_techlead neutral at st_lugar("canto")` |
| 47 | `show st_techlead serious at st_lugar("canto")` |
| 53 | `show st_mentora serious at st_lugar("frente")` |
| 58 | `show st_mobile thinking at st_lugar("passagem")` |
| 66 | `show st_mentora neutral at st_lugar("frente")` |
| 69 | `show st_mobile neutral at st_lugar("passagem")` |
| 83 | `scene bg startup_coworking_chegada` |
| 84 | `show st_techlead neutral at st_lugar("ponta")` |
| 85 | `show st_qualidade sentada at st_lugar("sentada")` |
| 86 | `show st_mobile sentado at st_lugar("lado")` |
| 110 | `play music music_office_concentrated_2 fadein 1.0` |
| 111 | `$ localidades_conteudo_limpar()` |
| 114 | `scene bg startup_coworking_tarde` |
| 119 | `show expression "images/artifacts/st_painel_metricas.png" as tela_painel at artefato_tela` |
| 124 | `scene bg startup_coworking_mesa_tarde` |
| 125 | `$ localidades_conteudo_mostrar("coworking", "metricas")` |
| 126 | `show st_qualidade sentada at st_lugar("sentada")` |
| 127 | `show st_techlead thinking at st_lugar("ponta")` |
| 137 | `$ rw_audio_direct("problema")` |
| 140 | `show st_mobile sentado at st_lugar("lado")` |
| 146 | `$ rw_audio_direct("recuperacao")` |
| 162 | `$ localidades_conteudo_limpar()` |
| 164 | `scene bg transito_tarde` |
| 170 | `$ localidades_conteudo_limpar()` |
| 173 | `scene bg demo_day_auditorio` |
| 180 | `show st_ceo neutral at st_lugar("fila")` |
| 181 | `show st_estudante neutral at st_lugar("fila_direita")` |
| 192 | `scene bg demo_day_coxia` |
| 201 | `show st_mentora neutral at st_lugar("lado")` |
| 202 | `show st_estudante neutral at st_lugar("perto")` |
| 209 | `show st_techlead neutral at st_lugar("perto")` |
| 216 | `show st_mobile neutral at st_lugar("lado")` |
| 223 | `show st_qualidade thinking at st_lugar("perto")` |
| 232 | `show st_mentora neutral at st_lugar("lado")` |
| 233 | `show st_ceo thinking at st_lugar("perto")` |
| 248 | `show bg demo_day_coxia at demoday_luz(0.62)` |
| 250 | `$ rw_audio_direct("palco")` |
| 254 | `show st_ceo neutral at st_anda("longe", "pulpito", 1.6)` |
| 265 | `scene bg demo_day_auditorio` |
| 269 | `show st_ceo neutral at demoday_palco` |
| 289 | `scene bg demo_day_coxia` |
| 290 | `show bg demo_day_coxia at demoday_luz(0.62)` |
| 292 | `show st_ceo neutral at st_lugar("pulpito")` |
| 298 | `show st_ceo neutral at st_anda("pulpito", "longe", 1.4)` |
| 300 | `show st_estudante neutral at st_anda("perto", "lado", 1.4)` |
| 309 | `$ cg_mostrar("u5")` |
| 313 | `show st_ceo neutral at st_lugar("longe")` |
| 314 | `show st_estudante neutral at st_lugar("lado")` |
| 336 | `scene bg demo_day_auditorio` |
| 339 | `show st_estudante neutral at demoday_palco` |
| 356 | `scene bg demo_day_coxia` |
| 358 | `show st_mentora neutral at st_lugar("lado")` |
| 360 | `$ rw_audio_direct("resultado")` |
| 387 | `show st_mentora neutral at st_lugar("lado")` |
| 395 | `show st_techlead neutral at st_lugar("perto")` |
| 403 | `show st_mobile neutral at st_lugar("lado")` |
| 411 | `show st_qualidade neutral at st_lugar("perto")` |
| 421 | `show st_mentora neutral at st_lugar("perto")` |
| 422 | `show st_mobile neutral at st_lugar("lado")` |
| 423 | `show st_techlead neutral at st_lugar("longe")` |
| 437 | `play music music_home_reflecting fadein 1.5` |
| 439 | `$ localidades_conteudo_limpar()` |
| 441 | `scene bg quarto_noite` |
| 456 | `$ localidades_conteudo_limpar()` |
| 457 | `scene black` |
| 465 | `$ localidades_conteudo_limpar()` |
| 474 | `show st_mentora neutral at st_lugar("lado")` |
| 475 | `show st_ceo positive at st_lugar("perto")` |
| 487 | `show st_ceo corrida at foto_vem(1330, 1072, 0.62)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 34 | `st_18_lancamento` | `call pista_lembrar("st_p_loja") from _pl_st18_rollout` |
| 158 | `st_18_lancamento` | `call im_intermissao(8) from _im_startup_s8` |
| 172 | `st_18_lancamento` | `call cidade_passagem("fachada", "aceleradora") from _cv_st_aceleradora` |
| 246 | `st_18_lancamento` | `call evolucao_vinicius_caderno from _st18_vinicius_caderno` |
| 259 | `st_18_lancamento` | `call evolucao_vinicius_palco from _st18_vinicius_palco` |
| 273 | `st_18_lancamento` | `call screen av_documento_tela(notebook_documento("st_doc_coorte"))` |
| 317 | `st_18_lancamento` | `call screen projeto_painel("startup", em_cena=True, publicar=True)` |
| 323 | `st_18_lancamento` | `call screen st_produto_previa` |
| 418 | `st_18_lancamento` | `call evolucao_vinicius_despedida from _st18_vinicius_despedida` |
| 435 | `st_18_lancamento` | `call st_18_foto from _jc_st_18_foto` |
| 452 | `st_18_lancamento` | `call screen contacts_screen` |
| 491 | `st_18_foto` | `call jc_foto_jogo("startup") from _jc_st_18_foto_jogo` |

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
| `im_startup_mentoria_2` · linha 97 | "O que você acha?" | Resposta: st_npc_rayane "Acho que é arrastando. Tô arrastando... e não vai." |
| `im_startup_mentoria_2` · linha 101 | Apontar para a tela | Resposta: st_npc_rayane "Aqui? Ah, tá! Vou tentar." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `im_startup_mentoria_1` | `if im_op["poi"] == "terraco"` |
| 17 | `im_startup_mentoria_1` | `else` |
| 61 | `im_startup_mentoria_1` | `if energia_cansaco()` |
| 77 | `im_startup_mentoria_2` | `if im_op["poi"] == "terraco"` |
| 79 | `im_startup_mentoria_2` | `else` |
| 88 | `im_startup_mentoria_2` | `if im_semana_atual <= 5` |
| 90 | `im_startup_mentoria_2` | `else` |
| 115 | `im_startup_mentoria_2` | `if im_semana_atual <= 5` |
| 117 | `im_startup_mentoria_2` | `else` |
| 140 | `im_startup_mentoria_3` | `if im_op["poi"] == "terraco"` |
| 142 | `im_startup_mentoria_3` | `else` |
| 156 | `im_startup_mentoria_3` | `if im_semana_atual <= 5` |
| 164 | `im_startup_mentoria_3` | `if im_semana_atual <= 4` |
| 166 | `im_startup_mentoria_3` | `else` |
| 168 | `im_startup_mentoria_3` | `else` |
| 184 | `im_startup_mentoria_3` | `if energia_cansaco()` |
| 197 | `im_startup_mentoria_4` | `if im_op["poi"] == "terraco"` |
| 199 | `im_startup_mentoria_4` | `else` |
| 230 | `im_startup_mentoria_4` | `if im_semana_atual >= 8` |
| 234 | `im_startup_mentoria_4` | `else` |
| 263 | `im_startup_mentoria_5` | `if im_op["poi"] == "terraco"` |
| 265 | `im_startup_mentoria_5` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 19 | `show st_qualidade neutral at planos_posicao(left_zoom)` |
| 20 | `show st_estudante neutral at planos_posicao(right_zoom)` |
| 24 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at planos_posicao(center_zoom)` |
| 26 | `show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana` |
| 32 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)` |
| 38 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane` |
| 41 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane` |
| 44 | `show st_qualidade thinking` |
| 49 | `show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana at planos_posicao(center_zoom)` |
| 52 | `show st_estudante thinking` |
| 55 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at planos_posicao(center_zoom)` |
| 58 | `show st_qualidade neutral` |
| 59 | `show st_estudante neutral` |
| 81 | `show st_qualidade neutral at planos_posicao(left_zoom)` |
| 94 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane at planos_posicao(center_zoom)` |
| 98 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 102 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane` |
| 104 | `show st_qualidade serious` |
| 107 | `show st_qualidade neutral` |
| 111 | `show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana at planos_posicao(center_zoom)` |
| 113 | `show st_qualidade thinking` |
| 119 | `show st_qualidade neutral` |
| 125 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane at planos_posicao(center_zoom)` |
| 144 | `show st_qualidade neutral at planos_posicao(left_zoom)` |
| 147 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at planos_posicao(center_zoom)` |
| 150 | `show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana` |
| 153 | `show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana` |
| 159 | `show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana` |
| 161 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana` |
| 163 | `show st_qualidade thinking` |
| 171 | `show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana` |
| 173 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana` |
| 175 | `show st_qualidade thinking` |
| 180 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana` |
| 182 | `show st_qualidade neutral` |
| 201 | `show st_qualidade neutral at planos_posicao(left_zoom)` |
| 202 | `show st_estudante neutral at planos_posicao(right_zoom)` |
| 206 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)` |
| 210 | `show expression npc_sprite("st_npc_italo", "neutral") as st_npc_italo at planos_posicao(center_zoom)` |
| 215 | `show expression npc_sprite("st_npc_italo", "neutral") as st_npc_italo` |
| 218 | `show expression npc_sprite("st_npc_italo", "thinking") as st_npc_italo` |
| 221 | `show st_qualidade thinking` |
| 226 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)` |
| 229 | `show st_estudante thinking` |
| 232 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 236 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 239 | `show expression npc_sprite("st_npc_italo", "neutral") as st_npc_italo at planos_posicao(center_zoom)` |
| 241 | `show st_qualidade neutral` |
| 244 | `show st_estudante neutral` |
| 245 | `show expression npc_sprite("st_npc_italo", "positive") as st_npc_italo` |
| 248 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at planos_posicao(center_zoom)` |
| 267 | `show st_qualidade neutral at planos_posicao(left_zoom)` |
| 268 | `show st_estudante neutral at planos_posicao(right_zoom)` |
| 271 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)` |
| 274 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 277 | `show st_qualidade thinking` |
| 282 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 285 | `show st_qualidade neutral` |
| 292 | `show st_mobile portrait at retrato_remoto` |
| 297 | `show st_estudante neutral at planos_posicao(right_zoom)` |
| 299 | `show st_qualidade neutral` |
| 301 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)` |
| 305 | `show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana at planos_posicao(center_zoom)` |
| 309 | `show st_estudante thinking` |
| 312 | `show st_estudante neutral` |
| 315 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at planos_posicao(center_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 69 | `im_startup_mentoria_1` | `call convivencia_trocar_contato("st_npc_joana")` |
| 70 | `im_startup_mentoria_1` | `call convivencia_trocar_contato("st_npc_rayane")` |
| 132 | `im_startup_mentoria_2` | `call convivencia_trocar_contato("st_npc_rayane")` |
| 133 | `im_startup_mentoria_2` | `call convivencia_trocar_contato("st_npc_joana")` |
| 190 | `im_startup_mentoria_3` | `call convivencia_trocar_contato("st_npc_joana")` |
| 255 | `im_startup_mentoria_4` | `call convivencia_trocar_contato("st_npc_rayane")` |
| 256 | `im_startup_mentoria_4` | `call convivencia_trocar_contato("st_npc_italo")` |
| 291 | `im_startup_mentoria_5` | `call mensagem_recebida_entrada("st_mobile") from _feedback_mentoria_281` |
| 323 | `im_startup_mentoria_5` | `call convivencia_trocar_contato("st_npc_rayane")` |
| 324 | `im_startup_mentoria_5` | `call convivencia_trocar_contato("st_npc_joana")` |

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
| `im_startup_retorno_italo` · linha 17 | Anotar a diferença entre lembrar e entender na primeira vez | Resposta: st_npc_italo "Então não põe que todo mundo entende só porque eu consegui agora. Eu já tinha treinado." |
| `im_startup_retorno_italo` · linha 19 | Pedir que ele explique a tarefa com as próprias palavras | Resposta: st_npc_italo "Eu comprei o almoço, aí eu quero guardar quanto foi e ver quanto já saiu esse mês. Só que sem adivinhar o nome de cada botão." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 2 | `im_startup_retorno_italo` | `if not npc_retorno_disponivel("st_npc_italo")` |
| 26 | `im_startup_retorno_italo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 4 | `show st_npc_italo retorno_neutral at planos_posicao(center_zoom)` |
| 8 | `show st_npc_italo retorno_positive` |
| 12 | `show st_npc_italo retorno_thinking` |
| 20 | `show st_npc_italo retorno_neutral` |
| 22 | `show st_npc_italo retorno_neutral` |
| 28 | `show st_npc_italo retorno_positive` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 33 | `im_startup_retorno_italo` | `call convivencia_trocar_contato("st_npc_italo")` |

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
| `im_startup_s1_conversar_st_mentora` · linha 180 | Por que tanta gente desinstala o app. | Resposta: st_mentora "Essa é das boas. Aqui ninguém sabe responder ainda, só tem palpite." |
| `im_startup_s1_conversar_st_mentora` · linha 182 | Se o total errado acontece sempre ou só às vezes. | Resposta: st_mentora "Ótima. Por enquanto a gente só tem as reclamações, ninguém viu acontecer." |
| `im_startup_s1_conversar_st_mentora` · linha 184 | Como saber o que o estudante precisa, e não o que a gente acha. | Resposta: st_mentora "Ih, essa é a pergunta do meu trabalho inteiro. Bom começo." |
| `im_startup_s1_conversar_st_ceo` · linha 241 | "Um milhão de estudantes." | Resposta: st_ceo "Ótimo! Número redondo gruda, era essa a ideia!" |
| `im_startup_s1_conversar_st_ceo` · linha 244 | "Que é um app de dinheiro. Não sei bem para quê." | Resposta: st_ceo "Ai. Justo, muito justo. Eu falo de mercado antes de falar de quem usa." |
| `im_startup_s1_conversar_st_ceo` · linha 247 | "A parte em que você contava moeda no fim do mês." | Resposta: st_ceo "Sério? Mas essa parte só dura quinze segundos! Talvez devesse durar mais..." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 39 | `im_startup_descansar_cafe` | `if energia_cansaco()` |
| 44 | `im_startup_descansar_cafe` | `else` |
| 54 | `im_startup_descansar_terraco` | `if im_semana_atual == 6` |
| 55 | `im_startup_descansar_terraco` | `if game_hour < 19` |
| 57 | `im_startup_descansar_terraco` | `else` |
| 59 | `im_startup_descansar_terraco` | `if energia_cansaco()` |
| 62 | `im_startup_descansar_terraco` | `else` |
| 73 | `im_startup_descansar_ponto` | `if energia_cansaco()` |
| 77 | `im_startup_descansar_ponto` | `elif im_semana_atual == 1` |
| 81 | `im_startup_descansar_ponto` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `scene bg startup_coworking_tarde` |
| 13 | `show st_mentora neutral at planos_posicao(center_zoom)` |
| 16 | `show st_mentora thinking at planos_posicao(center_zoom)` |
| 20 | `show st_mentora neutral at planos_posicao(center_zoom)` |
| 36 | `play sound "audio/effects/xicara_cafe.ogg"` |
| 93 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 98 | `show st_mobile thinking at planos_posicao(left_zoom)` |
| 101 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 115 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 118 | `play sound "audio/effects/teclado.ogg"` |
| 121 | `show st_mobile thinking at planos_posicao(left_zoom)` |
| 129 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 135 | `show st_mobile thinking at planos_posicao(left_zoom)` |
| 139 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 147 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 151 | `show st_techlead thinking at planos_posicao(right_zoom)` |
| 155 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 169 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 176 | `show st_mentora thinking at planos_posicao(left_zoom)` |
| 186 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 200 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 212 | `show st_qualidade neutral at planos_posicao(right_zoom)` |
| 217 | `show st_qualidade thinking at planos_posicao(right_zoom)` |
| 224 | `show st_qualidade neutral at planos_posicao(right_zoom)` |
| 234 | `show st_ceo neutral at planos_posicao(center_zoom)` |
| 245 | `show st_ceo thinking at planos_posicao(center_zoom)` |
| 249 | `show st_ceo thinking at planos_posicao(center_zoom)` |
| 253 | `show st_ceo base_positive at planos_posicao(center_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 187 | `im_startup_s1_conversar_st_mentora` | `call objeto_emprestimo_caneta("st_mentora") from _objeto_caneta_startup` |
| 191 | `im_startup_s1_conversar_st_mentora` | `call objeto_devolver_caneta("st_mentora") from _objeto_caneta_startup_volta` |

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
| 13 | `im_startup_abertura_2` | `if energia_cansaco()` |
| 90 | `im_startup_s2_conversar_st_mobile` | `if st_partida_combinada` |
| 93 | `im_startup_s2_conversar_st_mobile` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `scene bg startup_coworking_tarde` |
| 19 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 25 | `show st_techlead thinking at planos_posicao(right_zoom)` |
| 38 | `show st_techlead serious at planos_posicao(right_zoom)` |
| 42 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 47 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 58 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 63 | `show st_techlead thinking at planos_posicao(right_zoom)` |
| 69 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 79 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 83 | `show st_mobile thinking at planos_posicao(left_zoom)` |
| 88 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 103 | `show st_ceo neutral at planos_posicao(center_zoom)` |
| 107 | `show st_ceo thinking at planos_posicao(center_zoom)` |
| 113 | `show st_ceo neutral at planos_posicao(center_zoom)` |
| 137 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 144 | `show st_mentora thinking at planos_posicao(left_zoom)` |
| 148 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 157 | `show st_estudante neutral at planos_posicao(right_zoom)` |
| 162 | `show st_estudante thinking at planos_posicao(right_zoom)` |
| 167 | `show st_estudante base_positive at planos_posicao(right_zoom)` |
| 177 | `show st_qualidade neutral at planos_posicao(left_zoom)` |
| 181 | `show st_qualidade thinking at planos_posicao(left_zoom)` |
| 186 | `show st_estudante neutral at planos_posicao(right_zoom)` |
| 194 | `show st_qualidade neutral at planos_posicao(left_zoom)` |
| 200 | `show st_estudante thinking at planos_posicao(right_zoom)` |
| 204 | `show st_qualidade thinking at planos_posicao(left_zoom)` |
| 215 | `show st_qualidade neutral at planos_posicao(left_zoom)` |
| 220 | `show st_qualidade thinking at planos_posicao(left_zoom)` |
| 224 | `show st_qualidade neutral at planos_posicao(left_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 133 | `im_startup_s2_estudar_sala_vidro` | `call interior_examinar("trocado_roteiro") from _interior_trocado_roteiro` |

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
| 13 | `im_startup_abertura_3` | `if energia_cansaco()` |
| 62 | `im_startup_s3_conversar_st_techlead` | `if st_incidente_sabado` |
| 64 | `im_startup_s3_conversar_st_techlead` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `scene bg startup_coworking_tarde` |
| 19 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 25 | `show st_mobile thinking at planos_posicao(left_zoom)` |
| 28 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 39 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 43 | `show st_mentora thinking at planos_posicao(left_zoom)` |
| 49 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 59 | `show st_techlead thinking at planos_posicao(right_zoom)` |
| 70 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 95 | `show st_ceo neutral at planos_posicao(center_zoom)` |
| 99 | `show st_ceo thinking at planos_posicao(center_zoom)` |
| 106 | `show st_ceo neutral at planos_posicao(center_zoom)` |
| 115 | `show st_estudante neutral at planos_posicao(right_zoom)` |
| 123 | `show st_estudante thinking at planos_posicao(right_zoom)` |
| 127 | `show st_estudante neutral at planos_posicao(right_zoom)` |
| 135 | `show st_qualidade neutral at planos_posicao(left_zoom)` |
| 141 | `show st_estudante neutral at planos_posicao(right_zoom)` |
| 150 | `show st_estudante thinking at planos_posicao(right_zoom)` |
| 155 | `show st_qualidade thinking at planos_posicao(left_zoom)` |
| 169 | `show st_qualidade neutral at planos_posicao(left_zoom)` |
| 173 | `show st_qualidade thinking at planos_posicao(left_zoom)` |
| 178 | `show st_qualidade neutral at planos_posicao(left_zoom)` |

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
| `im_startup_s4_conversar_st_ceo` · linha 56 | Ajudo a deixar o texto mais simples. | Resposta: "{i}Você corta a parte da confiança e deixa “mil estudantes se cadastraram na GranaGo”. É isso que o painel conta.{/i}" |
| `im_startup_s4_conversar_st_ceo` · linha 59 | Pergunto quantos desses mil voltam a usar. | Resposta: st_ceo "Mil! ..." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 13 | `im_startup_abertura_4` | `if energia_cansaco()` |
| 49 | `im_startup_s4_conversar_st_ceo` | `if game_hour < 15` |
| 52 | `im_startup_s4_conversar_st_ceo` | `else` |
| 66 | `im_startup_s4_conversar_st_ceo` | `if game_hour < 15` |
| 69 | `im_startup_s4_conversar_st_ceo` | `else` |
| 86 | `im_startup_s4_conversar_st_mentora` | `if st_acordo_opcao == "investigar_agora"` |
| 89 | `im_startup_s4_conversar_st_mentora` | `else` |
| 107 | `im_startup_s4_estudar_sala_vidro` | `if energia_cansaco()` |
| 109 | `im_startup_s4_estudar_sala_vidro` | `else` |
| 127 | `im_startup_s4_conversar_st_techlead` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `scene bg startup_coworking_tarde` |
| 23 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 29 | `show st_mobile thinking at planos_posicao(left_zoom)` |
| 33 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 46 | `show st_ceo neutral at planos_posicao(right_zoom)` |
| 60 | `show st_ceo thinking at planos_posicao(right_zoom)` |
| 64 | `show st_ceo neutral at planos_posicao(right_zoom)` |
| 79 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 84 | `show st_mentora thinking at planos_posicao(left_zoom)` |
| 92 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 120 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 125 | `show st_techlead thinking at planos_posicao(right_zoom)` |
| 129 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 142 | `show st_estudante retorno at planos_posicao(left_zoom)` |
| 147 | `show st_estudante retorno_thinking at planos_posicao(left_zoom)` |
| 150 | `show st_estudante retorno_positive at planos_posicao(left_zoom)` |
| 162 | `show st_estudante neutral at planos_posicao(left_zoom)` |
| 173 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane at planos_posicao(center_zoom)` |
| 176 | `show st_estudante thinking at planos_posicao(left_zoom)` |
| 182 | `show st_qualidade thinking at planos_posicao(right_zoom)` |
| 194 | `show st_qualidade neutral at planos_posicao(right_zoom)` |
| 199 | `show st_qualidade thinking at planos_posicao(right_zoom)` |
| 203 | `show st_qualidade neutral at planos_posicao(right_zoom)` |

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
| `im_startup_s5_fatura` · linha 70 | Perguntar o que é aquele gráfico | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `im_startup_s5_fatura` · linha 72 | Deixar o Otávio trabalhar | `return` |
| `im_startup_s5_fatura` · linha 91 | Umas três | Resposta: st_techlead "Bom número. É o mesmo que eu pus na função." |
| `im_startup_s5_fatura` · linha 93 | Mais do que devia | Resposta: st_techlead "Eu também. Na nuvem eu já pus limite. Em mim, ainda não." |
| `im_startup_s5_conversar_st_mobile` · linha 133 | Rio junto: o pão de queijo dourado é bom demais. | Resposta: st_mobile "Né? Levei uma tarde nesse pão de queijo! Tem até brilho." |
| `im_startup_s5_conversar_st_mobile` · linha 136 | Lembro que as medalhas não morreram, só foram para depois. | Resposta: st_mobile "Pra depois, eu sei, eu sei. Eu tava na sala." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 11 | `im_startup_abertura_5` | `if energia_cansaco()` |
| 164 | `im_startup_s5_conversar_st_mentora` | `if energia_cansaco()` |
| 179 | `im_startup_s5_estudar_sala_vidro` | `if energia_cansaco()` |
| 271 | `im_startup_s5_conversar_st_qualidade` | `if mentoria_feitos() >= 3` |
| 274 | `im_startup_s5_conversar_st_qualidade` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 21 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 26 | `show st_techlead thinking at planos_posicao(right_zoom)` |
| 33 | `show st_techlead serious at planos_posicao(right_zoom)` |
| 37 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 48 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 52 | `show st_techlead thinking at planos_posicao(right_zoom)` |
| 56 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 75 | `show st_techlead serious at planos_posicao(right_zoom)` |
| 80 | `show st_techlead thinking at planos_posicao(right_zoom)` |
| 86 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 99 | `show st_mobile serious at planos_posicao(left_zoom)` |
| 107 | `show st_mobile thinking at planos_posicao(left_zoom)` |
| 113 | `show st_mobile serious at planos_posicao(left_zoom)` |
| 117 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 127 | `show st_mobile serious at planos_posicao(left_zoom)` |
| 134 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 137 | `show st_mobile thinking at planos_posicao(left_zoom)` |
| 139 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 153 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 157 | `show st_mentora thinking at planos_posicao(left_zoom)` |
| 161 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 190 | `show st_ceo neutral at planos_posicao(right_zoom)` |
| 195 | `play sound "audio/effects/cell_vibration.ogg"` |
| 197 | `show st_ceo thinking at planos_posicao(right_zoom)` |
| 203 | `show st_ceo neutral at planos_posicao(right_zoom)` |
| 215 | `show st_estudante thinking at planos_posicao(left_zoom)` |
| 223 | `show st_estudante neutral at planos_posicao(left_zoom)` |
| 234 | `show st_estudante neutral at planos_posicao(left_zoom)` |
| 238 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)` |
| 242 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane` |
| 244 | `show st_estudante thinking at planos_posicao(left_zoom)` |
| 247 | `show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane` |
| 251 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 264 | `show st_qualidade neutral at planos_posicao(right_zoom)` |
| 267 | `show st_qualidade thinking at planos_posicao(right_zoom)` |
| 272 | `show st_qualidade neutral at planos_posicao(right_zoom)` |
| 276 | `show st_qualidade neutral at planos_posicao(right_zoom)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 58 | `im_startup_s5_conversar_st_techlead` | `call im_startup_s5_fatura from _im_startup_s5_fatura` |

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
| 11 | `im_startup_abertura_6` | `if energia_cansaco()` |
| 56 | `im_startup_s6_conversar_st_mobile` | `if energia_cansaco()` |
| 71 | `im_startup_s6_ajudar_st_techlead` | `if pista_tem("st_p_conexoes")` |
| 73 | `im_startup_s6_ajudar_st_techlead` | `else` |
| 120 | `im_startup_s6_estudar_sala_vidro` | `if energia_cansaco()` |
| 133 | `im_startup_s6_conversar_st_estudante` | `if mentoria_feitos() >= 1` |
| 135 | `im_startup_s6_conversar_st_estudante` | `else` |
| 164 | `im_startup_s6_observar_cafe` | `if mentoria_feitos() < 1` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 21 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 27 | `show st_mobile thinking at planos_posicao(left_zoom)` |
| 32 | `show st_mobile serious at planos_posicao(left_zoom)` |
| 37 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 47 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 54 | `show st_mobile thinking at planos_posicao(left_zoom)` |
| 58 | `show st_mobile neutral at planos_posicao(left_zoom)` |
| 66 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 75 | `show st_techlead thinking at planos_posicao(right_zoom)` |
| 83 | `show st_techlead serious at planos_posicao(right_zoom)` |
| 85 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 95 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 99 | `show st_techlead thinking at planos_posicao(right_zoom)` |
| 103 | `show st_techlead neutral at planos_posicao(right_zoom)` |
| 131 | `show st_estudante neutral at planos_posicao(left_zoom)` |
| 138 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at planos_posicao(center_zoom)` |
| 141 | `show st_estudante thinking at planos_posicao(left_zoom)` |
| 145 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at planos_posicao(center_zoom)` |
| 147 | `show st_estudante neutral at planos_posicao(left_zoom)` |
| 161 | `show st_estudante neutral at planos_posicao(left_zoom)` |
| 170 | `show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at planos_posicao(center_zoom)` |
| 173 | `show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana` |
| 179 | `show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at planos_posicao(center_zoom)` |
| 181 | `show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane` |
| 183 | `show st_estudante thinking at planos_posicao(left_zoom)` |
| 186 | `show st_estudante neutral at planos_posicao(left_zoom)` |
| 200 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 204 | `show st_mentora thinking at planos_posicao(left_zoom)` |
| 208 | `show st_mentora neutral at planos_posicao(left_zoom)` |
| 218 | `show st_qualidade neutral at planos_posicao(right_zoom)` |
| 222 | `show st_qualidade thinking at planos_posicao(right_zoom)` |
| 226 | `show st_qualidade neutral at planos_posicao(right_zoom)` |
| 240 | `show st_ceo neutral at planos_posicao(right_zoom)` |
| 248 | `show st_ceo thinking at planos_posicao(right_zoom)` |
| 256 | `show st_ceo neutral at planos_posicao(right_zoom)` |
| 268 | `show st_ceo neutral at planos_posicao(right_zoom)` |
| 271 | `show st_ceo thinking at planos_posicao(right_zoom)` |
| 275 | `show st_ceo neutral at planos_posicao(right_zoom)` |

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
| 12 | `im_startup_abertura_7` | `if energia_cansaco()` |
| 36 | `im_startup_s7_conversar_st_techlead` | `if energia_cansaco()` |
| 62 | `im_startup_s7_ajudar_st_mobile` | `if pista_tem("st_p_loja")` |
| 65 | `im_startup_s7_ajudar_st_mobile` | `else` |
| 74 | `im_startup_s7_ajudar_st_mobile` | `if energia_cansaco()` |
| 134 | `im_startup_s7_conversar_st_mentora` | `if energia_cansaco()` |
| 171 | `im_startup_s7_observar_bandejao` | `if st_d17_carga` |
| 173 | `im_startup_s7_observar_bandejao` | `else` |
| 219 | `im_startup_s7_ajudar_st_ceo` | `if pista_tem("st_p_retencao")` |
| 221 | `im_startup_s7_ajudar_st_ceo` | `else` |
| 241 | `im_startup_s7_ajudar_st_ceo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 22 | `show st_techlead neutral at planos_posicao(center_zoom)` |
| 26 | `show st_techlead thinking` |
| 31 | `show st_techlead neutral` |
| 49 | `show st_mobile neutral at planos_posicao(center_zoom)` |
| 54 | `show st_mobile thinking` |
| 59 | `show st_mobile neutral` |
| 83 | `show st_mobile thinking at planos_posicao(center_zoom)` |
| 89 | `show st_mobile neutral` |
| 105 | `show st_mobile neutral at planos_posicao(right_zoom)` |
| 121 | `show st_mentora thinking at planos_posicao(center_zoom)` |
| 128 | `show st_mentora neutral` |
| 145 | `show st_estudante neutral at planos_posicao(center_zoom)` |
| 150 | `show st_estudante thinking` |
| 153 | `show st_estudante neutral` |
| 166 | `show st_estudante neutral at planos_posicao(right_zoom)` |
| 175 | `show st_estudante thinking` |
| 182 | `show st_estudante neutral` |
| 192 | `show st_qualidade pesquisa_neutral at planos_posicao(center_zoom)` |
| 196 | `show st_qualidade pesquisa_thinking` |
| 202 | `show st_qualidade pesquisa_positive` |
| 215 | `show st_ceo neutral at planos_posicao(center_zoom)` |
| 228 | `show st_ceo thinking at planos_posicao(center_zoom)` |
| 235 | `show st_ceo serious` |
| 238 | `show st_ceo neutral` |
| 250 | `show st_ceo neutral at planos_posicao(center_zoom)` |
| 256 | `show st_ceo thinking` |
| 260 | `show st_ceo neutral` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 158 | `im_startup_s7_conversar_st_estudante` | `call im_startup_s7_conselho from _im_startup_s7_conselho` |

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
| `im_startup_s8_conversar_st_mentora` · linha 76 | Pediria ajuda mais cedo, em vez de tentar tudo por conta própria primeiro. | Resposta: st_mentora "Boa. Pedir ajuda cedo dá cinco minutos de vergonha. Deixar pra depois custa uma noite inteira." |
| `im_startup_s8_conversar_st_mentora` · linha 80 | Ia mais vezes ao bandejão ver a Bia usando o app. | Resposta: st_mentora "Também acho. Toda vez que alguém foi lá, voltou com alguma coisa que a entrevista não pegou." |
| `im_startup_s8_conversar_st_mentora` · linha 84 | Testaria o pico com mais folga, antes de tudo ficar apertado. | Resposta: st_mentora "É verdade. A gente fez o teste, mas fez colado no lançamento." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 10 | `im_startup_abertura_8` | `if st_d17_carga` |
| 12 | `im_startup_abertura_8` | `else` |
| 15 | `im_startup_abertura_8` | `if energia_cansaco()` |
| 29 | `im_startup_s8_conversar_st_mobile` | `if not st_d17_carga` |
| 47 | `im_startup_s8_conversar_st_techlead` | `if st_d17_carga` |
| 51 | `im_startup_s8_conversar_st_techlead` | `else` |
| 92 | `im_startup_s8_conversar_st_mentora` | `if energia_cansaco()` |
| 148 | `im_startup_s8_observar_bandejao` | `if mentoria_feitos() >= 4` |
| 150 | `im_startup_s8_observar_bandejao` | `else` |
| 166 | `im_startup_s8_conversar_st_qualidade` | `if not st_d17_carga` |
| 168 | `im_startup_s8_conversar_st_qualidade` | `else` |
| 202 | `im_startup_s8_ajudar_st_ceo` | `if pista_tem("st_p_retencao")` |
| 206 | `im_startup_s8_ajudar_st_ceo` | `else` |
| 215 | `im_startup_s8_ajudar_st_ceo` | `if energia_cansaco()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 25 | `show st_mobile neutral at planos_posicao(center_zoom)` |
| 30 | `show st_mobile thinking` |
| 32 | `show st_mobile neutral` |
| 45 | `show st_techlead neutral at planos_posicao(center_zoom)` |
| 52 | `show st_techlead thinking` |
| 56 | `show st_techlead neutral` |
| 71 | `show st_mentora neutral at planos_posicao(center_zoom)` |
| 77 | `show st_mentora thinking` |
| 81 | `show st_mentora thinking` |
| 85 | `show st_mentora thinking` |
| 88 | `show st_mentora neutral` |
| 104 | `show st_estudante thinking at planos_posicao(center_zoom)` |
| 110 | `show st_estudante neutral` |
| 122 | `show st_qualidade neutral at planos_posicao(left_zoom)` |
| 123 | `show st_estudante neutral at planos_posicao(right_zoom)` |
| 133 | `show st_estudante thinking at planos_posicao(right_zoom)` |
| 146 | `show st_qualidade thinking at planos_posicao(left_zoom)` |
| 160 | `show st_qualidade neutral at planos_posicao(center_zoom)` |
| 164 | `show st_qualidade thinking` |
| 170 | `show st_qualidade neutral` |
| 184 | `show st_ceo neutral at planos_posicao(center_zoom)` |
| 193 | `show st_ceo serious at planos_posicao(center_zoom)` |
| 197 | `show st_ceo neutral` |
| 207 | `show st_ceo thinking` |
| 212 | `show st_ceo neutral` |
| 225 | `show st_ceo thinking at planos_posicao(center_zoom)` |
| 229 | `show st_ceo neutral` |
| 233 | `show st_ceo thinking` |
| 236 | `show st_ceo neutral` |

</details>

<!-- story-docs:end -->
### Semana 6 · Programei em duas noites

Sexta, 14h, depois da visita de Joice: Vinícius mostra um app feito com IA sem revisão do código. A equipe fecha o acesso, avisa as 212 pessoas e guarda a ideia. Minijogo opcional: "Passa o celular".

Fonte: [game/story/rota_startup/st_16b_duas_noites.rpy](../../game/story/rota_startup/st_16b_duas_noites.rpy).

<!-- story-docs:begin game/story/rota_startup/st_16b_duas_noites.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `st_16b_duas_noites` · linha 52 | Ia, sim. Eu também ficaria abrindo o banco toda hora | Resposta: st_ceo "Tá vendo, pessoal? Não era só eu, meu!" |
| `st_16b_duas_noites` · linha 54 | Antes eu ia querer saber o que ele faz com o meu telefone | Resposta: st_ceo "Ele guarda pra mandar o aviso. Eu acho que é só isso... Boa pergunta, eu não fui olhar." |
| `st_16b_lista` · linha 97 | Pôr uma senha na página, manter o aviso no ar e revisar com calma na segunda. | `decisao("st_vc_ok_lista", False)`; `cam25_foco(0.42, 0.36, 1.14, t=1.8)`; `cam25_sai()` |
| `st_16b_lista` · linha 104 | Apagar a lista agora e pedir que as pessoas se inscrevam de novo depois. | `decisao("st_vc_ok_lista", False)`; `cam25_foco(0.62, 0.34, 1.14, t=1.8)`; `cam25_sai()` |
| `st_16b_lista` · linha 111 | Tirar do ar, ver na hospedagem quem abriu a lista e chamar a Tainá. | `st_vc_ok_lista = True`; `decisao("st_vc_ok_lista", True)` |
| `st_16b_lista` · `if not st_vc_ok_lista` · linha 120 | Tirar o app do ar, guardar a lista fechada, olhar os acessos na hospedagem e chamar a Tainá. | `st_vc_ok_lista = True` |
| `st_16b_codigo` · linha 160 | A ideia. O aviso entra na lista de pedidos e é refeito com teste e com alguém que leia o código. | `st_vc_ok_codigo = True`; `decisao("st_vc_ok_codigo", True)` |
| `st_16b_codigo` · linha 163 | O código. Vai para o GranaGo, e vocês revisam só a parte dos telefones. | `decisao("st_vc_ok_codigo", False)`; `cam25_foco(0.42, 0.36, 1.14, t=1.8)`; `cam25_sai()` |
| `st_16b_codigo` · linha 169 | Nada. E fica combinado que só quem programa usa IA para criar app. | `decisao("st_vc_ok_codigo", False)`; `cam25_foco(0.80, 0.34, 1.12, t=1.8)`; `cam25_sai()` |
| `st_16b_codigo` · `if not st_vc_ok_codigo` · linha 180 | Alguém leu, testou e responde pelo código. O aviso da bolsa pode ser refeito assim, mais para a frente. | `st_vc_ok_codigo = True` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 85 | `st_16b_duas_noites` | `if _return == "equipe"` |
| 115 | `st_16b_lista` | `if not st_vc_ok_lista` |
| 175 | `st_16b_codigo` | `if not st_vc_ok_codigo` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 15 | `play music music_office_concentrated_1 fadein 1.0` |
| 17 | `scene bg startup_coworking_manha` |
| 20 | `show st_ceo notebook at st_lugar("corredor")` |
| 26 | `scene bg startup_coworking_janela` |
| 27 | `show st_techlead neutral at st_lugar("atras")` |
| 28 | `show st_mobile sentado at st_lugar("digitando")` |
| 37 | `$ cg_mostrar("u6")` |
| 46 | `show st_mobile sentado at st_lugar("digitando")` |
| 47 | `show st_ceo notebook at st_lugar("atras")` |
| 57 | `$ rw_audio_direct("problema")` |
| 61 | `show st_ceo notebook_serio at st_lugar("atras")` |
| 64 | `show st_techlead thinking at st_lugar("perto")` |
| 80 | `$ rw_audio_direct("recuperacao")` |
| 82 | `show st_mobile sentado at st_lugar("digitando")` |
| 100 | `show st_mobile digitando at st_lugar("digitando")` |
| 106 | `show st_ceo notebook_serio at st_lugar("atras")` |
| 116 | `show st_techlead neutral at st_lugar("perto")` |
| 123 | `show st_mobile digitando at st_lugar("digitando")` |
| 124 | `show st_techlead neutral at st_lugar("perto")` |
| 133 | `scene bg startup_coworking_janela` |
| 134 | `show st_mobile sentado at st_lugar("digitando")` |
| 135 | `show st_techlead thinking at st_lugar("atras")` |
| 149 | `scene bg startup_coworking_janela` |
| 150 | `show st_mobile sentado at st_lugar("digitando")` |
| 151 | `show st_ceo notebook_serio at st_lugar("atras")` |
| 152 | `show st_techlead neutral at st_lugar("perto")` |
| 165 | `show st_mobile digitando at st_lugar("digitando")` |
| 176 | `show st_mobile sentado at st_lugar("digitando")` |
| 183 | `show st_mobile sentado at st_lugar("digitando")` |
| 196 | `scene bg startup_coworking_manha` |
| 197 | `show st_mentora neutral at st_lugar("meio")` |
| 198 | `show st_ceo thinking at st_lugar("passagem")` |
| 204 | `show st_ceo neutral at st_lugar("passagem")` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 73 | `st_16b_duas_noites` | `call pausa_de_conversa("sala") from _st_16b_pausa` |
| 77 | `st_16b_duas_noites` | `call st_16b_lista from _st_16b_lista` |
| 84 | `st_16b_duas_noites` | `call minijogo("celular") from _st_16b_celular` |
| 86 | `st_16b_duas_noites` | `call st_16b_teste_contado from _st_16b_teste_contado` |
| 88 | `st_16b_duas_noites` | `call st_16b_codigo from _st_16b_codigo` |
| 89 | `st_16b_duas_noites` | `call st_16b_fim from _st_16b_fim` |

</details>

<!-- story-docs:end -->

### Semanas 4 e 8 · Vinícius, a lata e o caderno

A lata da semana 4, o caderno da mãe, o corte do pitch de três minutos e a despedida.

Fonte: [game/story/rota_startup/evolucao_vinicius.rpy](../../game/story/rota_startup/evolucao_vinicius.rpy).

<!-- story-docs:begin game/story/rota_startup/evolucao_vinicius.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `evolucao_vinicius_lata` · linha 16 | Perguntar se ela já viu o app | `add_friendship_point("st_ceo", 1)` |
| `evolucao_vinicius_lata` · linha 19 | Perguntar quanto deu a pizza | `add_friendship_point("st_ceo", 1)` |
| `evolucao_vinicius_caderno` · linha 48 | O problema, quem volta a usar e a Bia com o app na mão | `st_pitch_corte = "essencial"` |
| `evolucao_vinicius_caderno` · linha 51 | Os oito slides, só que falando mais rápido | `st_pitch_corte = "rapido"` |
| `evolucao_vinicius_caderno` · linha 56 | O mercado e os próximos passos, que é o que investidor quer ver | `st_pitch_corte = "mercado"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 35 | `evolucao_vinicius_caderno` | `if im_ja_feita(6, "ajudar", "aceleradora", "st_ceo")` |
| 38 | `evolucao_vinicius_caderno` | `else` |
| 61 | `evolucao_vinicius_caderno` | `if im_ja_feita(6, "ajudar", "aceleradora", "st_ceo")` |
| 64 | `evolucao_vinicius_caderno` | `else` |
| 87 | `evolucao_vinicius_despedida` | `if st_pitch_corte` |
| 89 | `evolucao_vinicius_despedida` | `else` |
| 93 | `evolucao_vinicius_despedida` | `if st_pitch_corte` |
| 96 | `evolucao_vinicius_despedida` | `if get_friendship_point("st_ceo") >= 6` |
| 99 | `evolucao_vinicius_despedida` | `if st_pitch_corte` |
| 102 | `evolucao_vinicius_despedida` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 9 | `show st_ceo thinking at st_lugar("caixa")` |
| 22 | `show st_ceo neutral at st_lugar("caixa")` |
| 33 | `show st_ceo caderno_thinking at st_lugar("perto")` |
| 67 | `show st_ceo caderno_neutral at st_lugar("perto")` |
| 79 | `$ cg_mostrar("st_vinicius_palco")` |
| 88 | `show st_ceo caderno_neutral at st_lugar("perto")` |
| 90 | `show st_ceo neutral at st_lugar("perto")` |
| 100 | `show st_ceo caderno_thinking at st_lugar("perto")` |

</details>

<!-- story-docs:end -->

## Fontes complementares

- [game/data/routes.rpy](../../game/data/routes.rpy) · produto, equipe, registros e conquistas.
- [game/data/intermissoes_startup.rpy](../../game/data/intermissoes_startup.rpy) · ações semanais e agenda.
- [game/logic/entrega_projeto.rpy](../../game/logic/entrega_projeto.rpy) e [game/logic/avaliacao_projeto.rpy](../../game/logic/avaliacao_projeto.rpy) · publicação e resultado do projeto.
- [game/data/audio_local.json](../../game/data/audio_local.json) e [game/logic/audio_local.rpy](../../game/logic/audio_local.rpy) · direção sonora contextual.
- [game/data/figurinos_integracao.rpy](../../game/data/figurinos_integracao.rpy) e [game/data/figurinos_expressoes.rpy](../../game/data/figurinos_expressoes.rpy) · composição de personagens.
- [Arco comum de Joice](joice.md) · [Favores](favores/README.md) · [Abertura e epílogo](abertura-e-epilogo.md)
