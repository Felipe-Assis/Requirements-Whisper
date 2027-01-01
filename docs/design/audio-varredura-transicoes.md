# Sono, encerramento e deslocamentos

Integração posterior: as seis deixas de fim de dia e duas chegadas foram conectadas em 1.8.0-trilhas. O novo sinal `day_end` tem 1,2 segundo; as chegadas reutilizam o aviso existente. Esta análise registra a decisão antes da implementação; as verificações efetivamente executadas estão na entrega de áudio.

Em 31/12/2026 o som de fim de dia passou a sair de `fecha_semana`, nas 24 semanas das três rotas, e as seis deixas por fala foram retiradas. As linhas abaixo sobre `day_end` descrevem o estado anterior.

Varredura estática em 11/11/2026. Escopo: busca nas cenas das três rotas e leitura dos retornos para casa, fechamentos de semana e fluxos centrais de relógio, energia, agenda e intermissão. Foram lidos os retornos das semanas 1–3 completos, festas da semana 4, primeira chegada de cada rota, finais das semanas 5–7 e suas ramificações de cansaço. Não houve escuta dos arquivos nem playthrough nesta frente; os nomes dos assets indicam intenção, não qualidade sonora comprovada.

## Critério e entrega

- [x] Conferir transportes e sons já instalados.
- [x] Separar descanso real de diálogo sobre descansar e de recuperação numérica.
- [x] Ler contexto antes/depois das âncoras propostas e conferir a cadeia de chamadas.
- [x] Entregar deixas exatas e decisões sobre reaproveitamento.
- [ ] Integração no runtime e verificação pelo coordenador.

TodoWrite não estava disponível nesta sessão. Este checklist registra o andamento desta frente, sem substituir a verificação final do trabalho integrado.

`game/data/audio_transition_cues.json` contém seis fechamentos e duas chegadas. Texto sem tags, como o callback atual já normaliza; fonte e linha são evidência de autoria, e a comparação deve usar arquivo + personagem + texto exato. `character: null` é narrador. Nenhuma proposta se baseia apenas em cor do fundo, relógio, label ou presença de um objeto.

O `day_end` deve ser um acento discreto de encerramento, sem significar aprovação, ganho de energia ou sono consumado. Não é ronco, respiração nem interruptor inventado. A única produção nova justificada é um earcon curto e suave: cerca de 1–2 segundos, timbre quente pouco brilhante, desaceleração/resolução sem fanfarra, sem voz e sem repetição. Volume inicial sugerido: 0,25–0,35, sujeito à escuta com a música da casa. Não mascarar a frase nem cortar a cauda no fade. Há música de casa/noite, mas não havia asset/evento explícito de fim de dia na versão inspecionada.

`scene_arrive` pode reaproveitar `travel_arrive` como confirmação breve de chegada. Não deve produzir automaticamente passos, porta ou elevador: uma chegada narrada não especifica esses gestos. A noite do campus começa diretamente na sala, depois de `im_iniciar`, e não usa o motor de transporte. A chegada da Saúde acontece em `scene_2_escritorio`, alcançada por salto de `scene_1_quarto`; o `call` comentado em `script.rpy` não torna essa cena morta.

## O que já funciona e deve ser reaproveitado

| Situação | Caminho existente | Decisão |
| --- | --- | --- |
| Caminhar entre POIs e prédios | `im_deslocar` → `im_trajeto_telas` → `rw_audio_transport`/`rw_audio_transport_stop` | Manter um único trajeto, sem adicionar deixa ao primeiro texto do conteúdo. |
| Metrô e ônibus do mapa | Ambiências próprias em `rw_travel`; ambientes do local param durante o percurso | Preservar canal exclusivo; não reproduzir também no canal `sound`. |
| Campus, calçada, escada e elevador | `MAPA_MEIOS` recebe `walk_campus`, `walk_sidewalk`, `walk_stairs`, `elevator_move` no init de áudio | Reaproveitar; não gerar novo pacote de passos. |
| Chegada ao café ou prédio | `som_chegada` já vem de `MAPA_SOM_CAFE`/`MAPA_SOM_PORTA` | Não adicionar `scene_arrive` ao mesmo conteúdo. |
| Primeira escada da Startup | `steps.ogg` remapeado para `walk_tile` no exterior; deixa explícita `walk_wood` no segundo andar | Não repetir `scene_arrive` nessa linha: o detalhe da madeira já foi coberto. |
| Ônibus nos retornos narrativos | Muitos `play sound bus.ogg`, remapeados para som local; fundo de trânsito também resolve contexto | Conferir mix em escuta antes de aumentar densidade. Não adicionar partida/chegada por cada frase que cita ônibus. |
| Descanso de uma hora na intermissão | Conteúdo → `im_aplicar_recompensa`: avanço de minutos e `energia_ganhar(+2)` | Pode continuar com a ambiência do local; não usar `day_end`. |

Os arquivos de passos existentes distinguem campus, calçada, escada, piso e madeira. O ganho concreto vem da escolha do piso e do silêncio entre movimentos, não de tocar passos em toda mudança de imagem. A compatibilidade global de `steps.ogg → walk_tile` é genérica: locais de madeira precisam de uma âncora específica, como a já presente no casarão.

## Limites de tempo e descanso

`set_time`, `advance_minutes` e `time_at_least` não representam sozinhos sono, viagem nem fim do dia. Uma mudança para 7h pode ser retomada de cena; uma mudança para 22h30 pode ser plantão. Não ligar áudio a esses helpers gerais.

`im_pagar_deslocamento` cobra os minutos do trajeto. `im_aplicar_recompensa` avança os minutos da ação uma vez; só então dá energia pelo descanso. `im_pagar_acao` já registra a cobrança. Qualquer áudio integrado deve observar a ação concluída, sem cobrar minutos, conceder energia ou modificar esse registro.

`im_encerrar` recupera energia de fim de semana apenas no bloco principal/legado; isso pode acontecer antes de a narrativa mostrar a volta para casa. Não significa deitar nem terminar a noite. `im_encerrar_cedo` premia ir embora mais cedo; também não é sono. `agenda_fechar_noite` fecha presença e `agenda_noite` restaura música antes de voltar ao chamador; depois ainda pode haver uma cena no escritório ou uma volta para casa. Não usar esses mutadores como gatilho universal de dormir.

`im_ir_para_casa` já inclui transporte e porta, mas deliberadamente não cobra minutos do bloco encerrado. Não avançar o relógio para compensar áudio. Existe possível redundância narrativa: na Saúde, `im_intermissao` pode devolver o jogador de casa e `scene_4/9/13` ainda mostram ônibus e cobram seu trajeto. Corrigir isso exigiria decidir continuidade do roteiro; esta frente apenas registra a condição e evita criar uma terceira viagem sonora.

## Onde cada fechamento cai

| Âncora | Contexto e relógio | Por que é adequada |
| --- | --- | --- |
| Saúde, semana 1: “Por agora, é hora de descansar.” | Já na cama; contatos, cozinha e retorno ao quarto terminaram; depois avança 10 min e apaga a cena | Fechamento real; não na mensagem anterior do colega. |
| Saúde, semana 2: fecha notebook e finalmente descansa | Depois dos contatos; noite iniciada às 21h, com 35 + 25 + 10 + 10 min no roteiro | Última atividade antes do preto. |
| Saúde, semana 4: fecha notebook lembrando risadas | Depois de chegar em casa e anotar a festa; não fixa hora de dormir | Fechamento narrativo; não afirmar recuperação de energia. |
| Corporativo, semana 1: apaga a luz | `set_time(22, 0)` imediatamente antes | Sono/encerramento explícito após contatos. |
| Corporativo, semana 2: fecha notebook e apaga a luz | `set_time(22, 0)` imediatamente depois | Ação atual inequívoca. |
| Startup, semana 2: fecha notebook na última anotação | `advance_minutes(35)` imediatamente antes; após contatos; em seguida preto | Encerramento claro, sem alegar que já adormeceu. |

O corpus proposto tem um evento por fechamento. Se outra frente acrescentar `laptop_close` à mesma fala, escolher uma das duas deixas ou separar a execução deliberadamente; não empilhar dois efeitos por padrão.

## Casos rejeitados e alternativas

| Caso | Decisão e motivo |
| --- | --- |
| “Antes de dormir”, seguido de `call screen contacts_screen` | Ainda há atividade interativa; disparar ali encerraria o dia antes da conversa. |
| “Vou descansar; tenho prova na quinta” em `co_15` | É escolha de disponibilidade, seguida de RFC, ensaio e sexta-feira; não é a hora de dormir. |
| Saúde, `scene_17`: fechar notebook para descansar um pouco | Em seguida há resumo do quiz, recompensas, conversa e rastreabilidade. Reaproveitar eventualmente `laptop_close`; não `day_end`. |
| Saúde, `scene_18`: descansar e acordar cedo | Um ramo chama `scene_18_2` e retorna; o outro vira a noite e salta às 7h. Não disparar num fechamento comum às ramificações. A fala de decisão poderia receber um acento em integração explícita, mas falta confirmação de sono ocorrido para o JSON. |
| Startup, terraço: deita no puff e acorda dez minutos depois | Cochilo dentro de uma ação de descanso; `im_aplicar_recompensa` já cobra 60 min da ação. Sem earcon de terminar o dia nem ganho extra por “dez minutos”. |
| Fim das semanas 3, 5, 6 e 7 em várias rotas | Cartões são reflexão e pausa; há noite, tarde, manhã após virada e plantão. Não mapear texto “Fim da Semana” globalmente para sono. |
| Corporativo, festa: luz apagada antes de “parabéns” | Preparação da surpresa, não fim de dia. |
| Metrô lembrado no diálogo, ônibus em caso de teste, servidor que “acorda/dorme” | Relato, metáfora ou teste; não criar deslocamento real. |
| Descansos na praça e no ponto com caminhada no texto | A chegada ao POI já passou pelo trajeto. Um novo passo só se a ação interna for distinta e a escuta mostrar espaço; prioridade baixa, fora do JSON. |

Sem nova produção, a alternativa é manter a cauda de `casa_noite` e o fade existente nos seis fechamentos. É coerente, mas não acrescenta o gesto sonoro específico pedido. Reaproveitar `ui_back`, `achievement_unlocked` ou `reward_object` para dormir comunica navegação/recompensa e foi descartado.

## Verificação a fazer na integração

1. Resolver fonte + personagem + texto normalizado; conferir que cada âncora aparece uma só vez no script de origem.
2. Executar cada `day_end` após a volta dos contatos, nunca no acesso ao menu de contatos; não repetir por redraw ou rollback. Salvar/carregar não deve disparar uma nova deixa sem uma nova linha narrativa.
3. Na agenda, tocar chegada apenas quando a noite entra de fato; modo `persistent.im_pular` deve continuar sem a chegada, pois retorna antes da fala.
4. Ouvir uma noite com conversa, um cochilo do terraço, um retorno pelo mapa e um percurso com metrô/escada. Confirmar que `rw_travel` encerra e que a ambiência do destino volta sem dois loops de transporte.
5. Conferir o ramo da virada na Saúde e a festa do Corporativo: nenhum `day_end` às 7h, durante plantão ou ao apagar luz para a surpresa.

Esta frente não alterou runtime, instalador, SDK nem roteiro. As deixas são dados preparados para integração; a escuta e a execução continuam pendentes.
