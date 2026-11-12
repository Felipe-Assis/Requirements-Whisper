# Gatilhos das trilhas por situação

11/11/2026. Integração das oito variantes de `audio-trilhas-lugares-situacoes.md`. Esta frente não gera nem aprova os arquivos sonoros: o instalador fornece os oito IDs, e a audição no SDK continua necessária.

TodoWrite indisponível nesta sessão. Checklist desta frente:

- [x] Ler especificação, plano e parecer independente.
- [x] Ler integralmente os seis roteiros autorizados, incluindo escolhas, consequências, convergências e despedidas.
- [x] Revisar a alteração parcial do resolvedor e completar marcadores mínimos.
- [x] Verificar regras, continuidade, silêncio e volume com testes CPU.
- [ ] Coordenador: instalar as oito variantes e verificar percursos, fades, loops e mix no SDK.

## Identidade e atividade

O arquivo `game/logic/audio_local.rpy` mantém a seleção por lugar e acrescenta `rw_audio_direction`. Os trechos técnicos já relacionados no parecer independente usam `saude_foco`, `startup_foco` ou `corporativo_foco` dentro do escritório. O tema atravessa as imagens de manhã/tarde sem reiniciar: `play(..., if_changed=True)` preserva a reprodução quando o caminho é o mesmo. Casa, arquivo, servidores e salas externas conservam sua identidade; reuniões corporativas preservam CAB. Um teste vermelho esperado, correção de resposta e bancada incompleta não acionam tensão.

Aniversário da Saúde, festa dos mil cadastros no terraço e homenagem corporativa usam as três variantes de celebração de cada rota. A apresentação da Startup mantém `startup_apresentacao`; o debriefing usa `epilogo_reflexivo`, inclusive quando a bancada exige revisão. A avaliação corporativa e a conversa final da Saúde também recebem o tema reflexivo. Proximidade com os colegas, aplauso e convite para voltar não são evidência técnica.

`rw_audio_direct(momento)` guarda o par `(cena, momento)` em variável `default`, acompanhando save e rollback. O marcador só vale para a cena que o emitiu. Labels locais e oficinas não substituem o dono; ao retornar, o arquivo do statement restaura a cena do chamador. Intermissões recebem dono próprio. A resolução continua separada da reprodução.

## Leitura dos roteiros e marcadores

| Roteiro lido integralmente | Antes, escolha e consequência | Marcador e justificativa |
| --- | --- | --- |
| `rota_startup/st_18_lancamento.rpy` | Segunda: liberação gradual e revisão das lojas. Quarta: o ramo com ajuste de carga absorve o pico; somente `not st_d17_carga` sofre lentidão por vinte minutos. Depois, intermissão, ônibus, pitch, demonstração da bancada e despedida. | `problema` fica exclusivamente no ramo lento. `recuperacao` entra depois do retorno a 1,6 segundo. O pico preparado mantém foco. `resultado` entra no debriefing, antes da avaliação de status. O aplauso anterior é incondicional e conserva apresentação. |
| `rota_corporativo/co_18_implantacao_avaliacao.rpy` | Backup, publicação desligada e carga histórica. Os dois ramos de risco encontram caracteres corrompidos. Escolhas incorretas levam à reformulação; todos revertem só a carga. Seguem acolhimento do colega, testes, ativação e avaliação de segunda. | `problema` começa na constatação dos caracteres. `recuperacao` vem depois da reversão de seis minutos; retorna foco contido. O plantão anterior conserva sua faixa. Não há celebração automática: histórico ficou para outra janela e a bancada ainda tem avaliação própria. |
| `rota_corporativo/co_14_comemoracao.rpy` | Preparação, surpresa, parabéns e anúncio de aposentadoria. O silêncio dá lugar à discussão da memória do legado. Wiki, brinde e piada convergem para o bolo; depois, reflexão em casa. | `silencio` antes da descrição do ar-condicionado retira a música e troca `office_gathering` por `escritorio_noite`, leito existente de AC sem vozes/teclado. `celebracao` retorna somente na chamada para o bolo. O fundo decorado continua igual durante a virada. |
| `act5_implementacao/scene_20_deploy_final.rpy` | Checklist, pausa no café, infraestrutura e bug no teste final. Há correção direta, cooperação, pista e rollback com novo deploy após noventa minutos. Todos convergem para a mensagem de sucesso, depois festejam. | `celebracao` imediatamente antes da mensagem de deploy concluído. Até ali, foco no escritório e identidade do café na pausa. A comemoração é pela implantação; a avaliação final vem depois. |
| `rota_startup/st_14_comemoracao.rpy` | Festa dos mil cadastros, ressalva sobre retenção de 22%, brinde e conversa sobre descanso às 20h40, antes da volta para casa. | `conversa` às 20h40 reduz a mesma celebração de `.44` para `.30`, sem reinício. Não transforma cansaço em fracasso. Leitura integral adicional solicitada pelo coordenador. |
| `favores/06_cineclube.rpy` | Preparação identifica cópias diferentes e combina curta, sessão comentada ou roda. A comentada exibe o filme e o trecho autorizado depois dos créditos. A roda não projeta. Encerramento leva a foto consentida, relato, presente e visitas posteriores. | `projecao` envolve somente a folha que representa a exibição, nas opções curta/comentada. `conversa` vem após essa folha e antes da primeira fala de Ademar. Na comentada, o trecho depois dos créditos está dentro da mesma folha, portanto o projetor permanece até seu fim. `presente` explicita o encerramento. Presente e conversa continuam sem trilha decorativa. Preparação não simula sessão pública. |

O mapa de favores pode manter `favor_cine_sala_acesa` durante o evento aberto (`favor_sala_bg`). Por isso o projetor aceita as imagens acesa/escura, dia/noite: é o marcador de exibição que determina a atividade. A ambiência da sala permanece; a camada de projetor termina antes da fala de Ademar.

As outras cenas técnicas seguem a leitura e os limites documentados em `audio-trilhas-revisao-independente.md`; esta frente não alterou suas falas ou escolhas. A conversa tardia no terraço recebeu marcador adicional a pedido do coordenador, após leitura integral do sexto roteiro.

## Ganhos e transições

A produção coordenada usa cerca de **−20 LUFS** para bases e variantes. Os ganhos abaixo pressupõem essa normalização uniforme; a audição deve confirmar o balanço real.

Ganhos do canal musical: base `.55`, foco/plantão `.40`, celebração/apresentação `.44`, tensão/reflexão `.38`, escuta `.35`. Fades: foco/celebração/escuta `1,5 s`, tensão `1,2 s`, reflexão `1,8 s`; bases mantêm `1 s`. O canal para suavemente no silêncio. Esses ganhos se combinam com o mixer do usuário: não alteram preferências, portanto música no zero continua no zero.

A voz aplica fator `.44` sobre o ganho musical atual, com entrada em `.18 s` e recuperação em `.6 s`. A troca de situação atualiza o ganho mesmo quando não muda a presença de voz. Ambiência e atmosfera preservam o ducking existente. Voltar ao menu restaura o ganho base; carregar save força nova aplicação da mixagem, mantendo o marcador salvo.

## Evidência e limites

`python -m unittest discover -s tools -p test_audio_music_direction.py -v` cobre identidade das três rotas, tensão restrita ao problema, recuperação, celebração após deploy, resultado reflexivo, silêncio com AC, retorno do bolo, projeção curta/comentada/roda, conversa/presente, salas especiais, restauração após helpers e ganho com voz/load. Os testes carregam as funções Python extraídas por AST e oferecem caminhos fictícios para as oito variantes quando ainda não instaladas; não provam existência, qualidade sonora ou comportamento do SDK.

O coordenador deve atualizar o teste antigo `tools/test_audio_local.py`: extrair também `rw_audio_direction`, esperar `saude_foco` na cena 10 e passar `moment="projecao"` ao testar o projetor. A entrega desta frente não executa modelos nem SDK e não produz masters, caches ou relatórios intermediários.
