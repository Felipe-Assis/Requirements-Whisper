# Áudio de favores, requisitos e atividades

Atualização do coordenador: a proposta de foco delimitado foi implementada nos helpers e nas seis cenas descritas; um novo sinal curto de conclusão foi produzido. O texto abaixo preserva a análise e o registro do worker; os resultados integrados estão em [audio-trilhas-entrega.md](audio-trilhas-entrega.md).

Varredura de 11/11/2026, seguida de implementação autorizada dos limites de atividade. A leitura cobre o resolvedor, os mutadores de favores, os fluxos completos de classificação nas três rotas, inspeção/escrita e os limites das atividades compartilhadas. Exemplos sociais foram lidos com suas escolhas, recusas e consequências. Não houve escuta: os juízos de timbre abaixo são intenção de direção, não avaliação auditiva dos arquivos. As referências da análise identificam as linhas anteriores à inserção dos novos comandos.

## Checklist desta entrega

- [x] Conferir o comportamento atual de aceite, conclusão e recompensas.
- [x] Ler classificação e inspeção no contexto das conversas e consequências.
- [x] Localizar atividades, saídas e retomadas fora do escritório.
- [x] Comparar alternativas e propor pontos concretos de entrada/saída.
- [x] Separar reaproveitamento, assets opcionais e verificação futura.
- [x] Marcar foco e retorno social nas seis cenas de classificação/inspeção.
- [x] Preservar atividade em escopo dinâmico nos helpers compartilhados.
- [x] Verificar os limites e restauração por testes estruturais sem SDK.

TodoWrite não está disponível nesta sessão; o checklist registra o andamento desta tarefa documental.

Implementação: `rw_audio_activity` é local ao contexto do `call`, por `renpy.dynamic`, nos helpers de escrita, planejamento, ambiguidade, rastreabilidade e oficinas. Escrita e oficinas com devolutiva restauram o valor anterior antes desse diálogo; `return` restaura o contexto inclusive em chamadas aninhadas. As seis cenas usam `social → foco → social`. A escrita posterior pode reabrir foco mesmo quando a cena já voltou a `social`; o resolvedor precisa dar prioridade à atividade explícita nesse caso. Não há mutação em redraw nem troca de música por cada opção. `tools/test_audio_activity_direction.py` verifica esses contratos; não substitui uma passagem interativa de save/load e cancelamentos.

## Decisão proposta

Sim: escolher e revisar requisitos merece uma música de concentração, mais contida que o tema de convivência. Já existem `saude_foco`, `startup_foco` e `corporativo_foco`; a primeira ação deve ser aplicar esses três loops no intervalo certo. A diferença pode vir da direção e da duração de uso, sem produzir outra trilha.

Para “quest concluída”, manter um sinal curto e reconhecível. `favor_complete` já existe e já toca no ponto correto. Uma música completa de vitória para toda conclusão seria inadequada: os favores encerram compromissos humanos, muitas vezes com dúvidas ainda abertas, e podem continuar em encontros posteriores. Reservar trilhas completas de celebração para acontecimentos narrativos escritos como celebração, já tratados no resolvedor.

Alternativas consideradas:

| Alternativa | Resultado | Avaliação |
| --- | --- | --- |
| Foco pela cena técnica inteira | Poucos pontos de direção, mas café, amizade, insegurança e despedida herdam concentração | Comportamento atual; amplo demais |
| Foco só enquanto aparece o menu `trabalho` | Fácil de detectar visualmente, mas a música entra e sai entre pergunta, resposta e correção | Evitar |
| Foco pelo bloco da atividade, incluindo leitura e feedback | Mantém continuidade durante o raciocínio e devolve o tema ao convívio | Recomendada |

## O que já funciona

- `game/logic/favores.rpy:67`: `favor_aceitar` exige ID válido e ainda não aceito. Grava a escolha, emite evento/aviso e só então chama `rw_audio_ui("favor_accept", 3)` na linha 89. `favor_iniciar`, linha 94, reutiliza esse caminho. Repetir não toca som.
- `game/logic/favores.rpy:134`: `favor_concluir` exige favor válido, aceito e não concluído. Grava resultado/semana, emite evento/aviso e chama `favor_complete` na linha 149. Retorna `False` antes do áudio quando a conclusão já existe. Esse é o ponto de disparo; não adicionar som ao desenho da tela ou à consulta do notebook.
- `game/logic/audio_local.rpy:327`: o observador de favores omite deliberadamente `aceito`/`concluido`, já tocados pelo mutador. Manter esse contrato evita duplicação.
- `game/logic/audio_local.rpy:38`: o sinal de UI toca em `rw_notice`, sem loop, volume relativo .7; há limite de .22 s por prioridade. `rw_audio_allowed`, linha 35, bloqueia skip/rollback. Conclusão é sinal de interface sobre a música, não mudança de música.
- `game/data/audio_local.json:193` e `:195`: `favor_accept.wav` e `favor_complete.wav` já estão registrados; os três focos estão em `:17`, `:39` e `:44`.
- `game/scripts/mechanics/favores_screen.rpy:9` e `:36`: avisos visuais de aceite/conclusão duram quatro segundos. O prazo do aviso não deve determinar a duração de um loop musical.

## A lacuna atual está no intervalo de uso

`game/logic/audio_local.rpy:189` lista cenas técnicas inteiras. A condição da linha 194 exige BG com prefixo de escritório/startup/sala de reuniões e label listado; exclui `corporativo` em sala de reuniões. Retorna `route + "_foco"`, ganho .4 e transição de 1.5 s. Não exige atividade em andamento. Assim a classificação já recebe foco, mas ele também acompanha trechos de conversa dentro do mesmo label.

O resolvedor tem prioridades úteis que devem ser preservadas: momentos de problema/recuperação no lançamento (`:183`), celebrações (`:177–182`), silêncio corporativo (`:169`) e avaliação final reflexiva (`:171–176`). Foco de atividade deve ser uma condição específica após esses momentos narrativos, sem suplantá-los. Não classificar automaticamente toda expressão `serious` como tensão: é uma pose de explicação e correção em várias respostas.

`rw_audio_tick`, linha 244, calcula `(bg, route, label, stage, cinema, moment)` e usa `if_changed=True` na linha 281. `rw_audio_direct`, linha 160, já grava momento com dono narrativo; `rw_audio_story_label`, linha 151, e o callback de labels, linha 141, preservam o chamador de helpers. Há estrutura suficiente para direção por momento. Ampliar esse caminho é mais simples que criar canais de música paralelos ou outra engine.

## Mapa de entradas e saídas: requisitos

As linhas são âncoras do código lido; inserir direção antes da primeira linha indicada e restaurar depois do bloco indicado.

| Fluxo | Entrada do foco | Saída e razão |
| --- | --- | --- |
| Saúde: classificação | `game/story/act2_levantamento/scene_7_avaliacao_requisitos.rpy:59`, leitura do Item 1 | Após `:132`, registro da classificação. Manter foco durante três itens, revisão dos erros e feedback. O convite ao café e a despedida a partir de `:136` recebem tema de escritório |
| Startup: classificação | `game/story/rota_startup/st_06_classificacao.rpy:28`, entrega do primeiro post-it | Após `:122`, síntese dos demais post-its. Voltar a startup antes do salto para almoço/tarde `:126`; a conversa sobre como reagir à crítica em `:140` não é outra prova. O registro final `:189` não deve reabrir foco |
| Corporativo: classificação | `game/story/rota_corporativo/co_06_avaliacao.rpy:44`, “Agora você” | Após explicação dos tipos em `:114`, antes da lembrança pessoal e menu de conversa `:115`. O relato de 2009 e o fechamento às 18h não pedem tensão nem vitória |
| Saúde: inspeção | `game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy:19`, checklist/documento | Até `:169`, registro da inspeção. A escrita posterior em `:223` constitui outro bloco com seu próprio limite |
| Startup: inspeção | `game/story/rota_startup/st_11_inspecao.rpy:23`, checklist | Até a devolutiva condicionada a `st_inspecao_acertos`, `:132–135`. RF08 bloqueado aguardando Otávio não é fracasso e não recebe fanfarra. Reabrir foco para escrita `:152`; restaurar antes da mentora comentar rascunho/pendência |
| Corporativo: inspeção | `game/story/rota_corporativo/co_11_inspecao.rpy:24`, checklist | Manter através da consulta à dona da regra e sua resposta. Restaurar antes da brincadeira sobre avatar `:128`. A escrita de `:145` é outro bloco; restaurar antes da devolutiva de rascunho/pendência em `:150` e da conversa sobre insegurança `:168` |

Nos três fluxos, erro de classificação leva a explicação e correção dentro da mesma atividade. Preservar o mesmo foco nesses ramos; não alternar para `*_tensao` porque o jogador errou. São situações de aprendizagem sem urgência operacional.

## Atividades compartilhadas e retomada em casa

| Limite existente | Comportamento proposto |
| --- | --- |
| `game/scripts/mechanics/learning_activities.rpy:110`, `exercicio_escrita` | Entrar no foco antes da instrução de redigir. Cobrir dois inputs, revisão e o retorno `reescrever` em `:132`. Sair antes do feedback final após `escrita_guardar` em `:135`; tanto `confirmado` quanto `pendente` devolvem o tema do lugar, sem vitória automática |
| `game/scripts/mechanics/ambiguidade.rpy:222`, `amb_atividade` | Entrar ao iniciar; manter durante marcar, conferir, revisão e escolha de substituições `:225–239`. Sair depois da tela de resultado `:244`, antes do `return` |
| `game/scripts/mechanics/rastreabilidade.rpy:271`, `rast_atividade` | Entrar ao iniciar; manter no `jump .quadro` quando faltam ligações e na tela fechada `:278`. Sair antes do `return`. `rast_lembrar`, `:284`, é uma pista breve posterior, não reinicia trilha |
| `game/scripts/mechanics/learning_activities.rpy:146`, `atividade_planejamento` | Cobrir todo o ciclo escolher/conferir/revisar; sair no retorno `:163`. Não tocar conclusão em cada seleção |
| `game/scripts/mechanics/oficina_saude.rpy:17` | Foco durante `sa_oficina_cadastro_tela(em_cena=True)`, sair antes da devolutiva `:18–23`, que pode declarar pendência. O ensaio não aprova o projeto inteiro |
| `game/scripts/mechanics/oficina_trocado.rpy:8` e `:14` | Foco ao abrir `st_gastos_tela`/`st_interface_tela`; restaurar na saída. O resultado guardado `:11` não implica sucesso universal |
| `game/scripts/mechanics/oficina_farol.rpy:224`, `:236`, `:247` | Foco durante cada `co_oficina_farol` (`resolucao`, `perfis`, `reabertura`), devolvendo a direção anterior antes das falas condicionais de evidência/pendência |

A escrita também é chamada em casa: `game/story/rota_startup/st_12_casa_sem3.rpy:41`. A implementação não pode depender apenas de BG de escritório ou lista de labels técnicos. O foco acompanha o ato de escrever, e ao guardar volta à música de casa/noite. Os inputs preservam o texto em store e usam `renpy.retain_after_load` (`learning_activities.rpy:172–174`); carregar não pode perder essa informação nem transformá-la em confirmação.

`screen choice(items, tipo=None)`, `game/screens.rpy:273`, já recebe classificação de menu e desenha selos usando `menu_tipo` na linha 305. Isso serve para localizar escolhas, mas não delimita o intervalo narrativo completo. Não disparar música no getter `menu_tipo`, na avaliação da screen, em hover ou em todo `Return`.

## Favores: significado do fechamento e da recompensa

| Caso lido com consequências | Direção proposta |
| --- | --- |
| `game/story/favores/10_portfolio.rpy:43–50`: Nara aprova a revisão ou mantém rascunho; só a primeira conclui. O exemplar e a oficina são oferecidos no retorno, `:70–71` | `favor_complete` curto na aprovação; manter música da galeria. Nenhuma fanfarra por guardar rascunho ou por aceitar a existência da oferta |
| `game/story/favores/05_jantar.rpy:45–58`: Lia consegue sentar, tarefa termina no horário, há segundos só de talheres; depois receita e decisão sobre a panela | Sinal de conclusão discreto, sem substituir a música da república por celebração. Preservar a pausa e a conversa |
| `game/story/favores/14_animais.rpy:69–88`: retorno confirma uma apresentação honesta; convivência com outros animais segue em aberto. Bento senta; a conclusão não é adoção | Manter `patio_animal`; conclusão curta. Caderno e passeio são ofertas separadas; o cão precisa querer sair na continuidade |
| `game/story/favores/06_cineclube.rpy:21–43`: curta, trecho autorizado separado ou roda de relatos; a longa pode seguir pendente | Manter os momentos `projecao`/`conversa` atuais e a ausência de música na exibição. `favor_complete` confirma a tarefa combinada, não o recebimento da longa |
| `game/story/favores/02_prova.rpy:23–55`, `:57–80`: pode rever ou pedir reposição; só há conclusão após entrega e devolutiva, inclusive sem revisão da nota | Preservar silêncio musical atual durante `etapa == "evento"` (`audio_local.rpy:228`). Não impor loop sério sobre a prova. Conclusão não significa nota 10 e não depende de aceitar a folha |

`game/story/favores/00_comum.rpy:144` oferece presente com aceite/recusa explícitos. Só aceitar chama `favor_entregar`; esse mutador em `favores.rpy:177` rejeita duplicatas e emite `recebido`. O observador já toca `item_receive`. Recusar não é derrota e não precisa de som negativo.

`favor_historia_acesso`, `00_comum.rpy:155`, registra interesse em conferir uma janela; não realiza a visita. Embora exista asset `reward_access`, não tocar automaticamente esse sinal na oferta ou no getter de disponibilidade. Se usado no futuro, ligá-lo à confirmação concreta da reserva/acesso pelo mutador correspondente; evitar prometer musicalmente algo que ainda depende da agenda.

Não aplicar foco a toda `favor_folha`: a mesma tela apresenta filme, lembrança, leitura, foto e escolhas de cuidado. `00_comum.rpy:15–20` permite `game_menu -> Return(False)`; várias histórias retornam sem realizar a tarefa. Qualquer futura aplicação de foco em um favor específico deve marcar o trecho de produção/revisão, limpar no cancelamento e manter as conversas posteriores no tema do local.

## Contrato mínimo de implementação futura

1. Reaproveitar `rw_audio_direct` e o resolvedor atual. Marcar blocos de trabalho com momento explícito (`atividade`) e voltar ao momento narrativo anterior ao sair; reduzir a regra ampla de labels técnicos para não manter foco no resto da cena. Os nomes são proposta de implementação, não API existente.
2. Em atividade compartilhada, preservar o par dono/momento de entrada em variável dinâmica local e restaurá-lo ao retornar. Não trocar o dono para `amb_atividade`/`exercicio_escrita`: a restauração por arquivo no tick usa o label narrativo do chamador. Restaurar apenas `None` faria uma atividade aninhada apagar `problema`/`recuperacao` do chamador.
3. Resolver foco por rota em bloco ativo inclusive fora de escritório. Preservar ambiente e detalhes do lugar; apenas a família musical muda. Usar o ganho/transição já adotados (.4 / 1.5 s) como ponto inicial, sujeito à escuta.
4. Manter atividade ao abrir preferências, salvar, carregar e voltar ao mesmo trabalho. Modal não constitui conclusão. Cancelar a atividade, guardar pendente, sair por `Return(False)` ou retornar ao chamador encerra o foco. Reentrar retoma o foco, sem repetir sinal de recompensa.
5. `rw_audio_after_load`, `audio_local.rpy:320`, já invalida contexto e mix; o próximo tick deve recomputar a música a partir do estado salvo da atividade. Não guardar um caminho de música antigo como autoridade: o tema de retorno vem do BG/rota/momento atuais. O estado de atividade pertence ao save/rollback, assim como `rw_audio_moment` já pertence.
6. Não reproduzir SFX de prêmio ao reconstruir estado após load/rollback ou abrir notebook. `rw_audio_allowed` já cobre supressão; a idempotência continua no mutador. Evitar fila nova de recompensas só para corrigir possível competição no canal: verificar primeiro se conclusão, item e conquista no mesmo frame realmente ocultam feedback relevante.

## Assets e prioridade

**Necessários para a proposta inicial: zero.** Reutilizar os três focos e o sinal de conclusão existentes. São 44 famílias musicais no manifesto atual; quantidade não resolve a abrangência do disparo.

**Opcional após escuta comparativa:** se `favor_complete` não comunica fechamento suficiente, produzir uma única vinheta de 1–2 s, calorosa e contida, sem aplausos, metais ou cauda longa. Substituir o asset no mesmo ponto idempotente. Isso é SFX musical curto, não uma 45ª trilha em loop.

**Opcional apenas se os focos existentes forem leves demais:** revisar/derivar `saude_foco`, `startup_foco` e `corporativo_foco` preservando seus motivos, com menos melodia, pulso suave e espaço para leitura. Primeiro comparar com os temas de cada rota; não criar uma faixa genérica “requisitos sérios” que apague a identidade das campanhas. Tensão deve continuar restrita a problema operacional real, como lançamento com falha, não erro pedagógico.

## Verificação quando a proposta for implementada

- Percorrer classificação correta e com correção nas três rotas: um único intervalo de foco; o diálogo social seguinte devolve o tema.
- Percorrer escrita confirmar/pendente/reescrever, incluindo retomada em `st_12_casa_sem3`; salvar/carregar com input aberto, abrir preferências e voltar, rollback antes/depois da saída.
- Repetir conferência em ambiguidade/rastreabilidade e sair das oficinas com pendência; sem reinício de loop a cada interação nem sinal de vitória indevido.
- Aceitar e concluir favor duas vezes: um sinal por mudança real; abrir notebook não toca conclusão. Carregar favor já concluído não repete prêmio.
- Conferir Nara com rascunho/entrega e presente recusado, Lia com o fim da tarefa, Bento sem adoção, cineclube nos três formatos e prova interrompida/devolvida. Preservar silêncios e temas de lugar.
- Ler `RW_AUDIO_LOG` para confirmar contexto/música/sinais e escutar transições. Esta entrega valida somente a análise documental; não afirma execução desses testes.
