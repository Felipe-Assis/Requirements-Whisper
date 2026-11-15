# Revisão independente — lote parcial E1/E2 de Terra

Base `main...e31ac42`, branch `Felipe-Assis/jogabilidade-terra`; o merge `92fcd33` traz a arte aprovada e os commits da frente até `e31ac42`. Foram lidos brief, relatório final, diff e fontes/testes pertinentes; não houve alteração em checkout, commit, merge nem execução repetida das suítes. Este parecer não fecha E1/E2 global.

**SPEC do lote: não aprovado**, por um caso concreto de R24 em que um caminho inválido ainda pode interromper a campanha. Os contratos de mapa, checklist, retornos e alternância têm evidências positivas descritas abaixo; a proteção de tecla mantida e a integração ainda precisam de verificações específicas.

**QUALIDADE: não aprovada para integração como lote concluído**, pela mesma falha e pelos limites de teste indicados. Não identifiquei Critical confirmado.

## Achados

### Important — fallback de percurso não protege a continuação do incidente de sábado
`game/story/rota_startup/st_03_casa_sem1.rpy:123` mostra `im_trajeto_telas`, cuja tela usa fallback para imagem inexistente ou inválida; em `:125-126`, porém, o código volta a passar o caminho não vazio a `cenario_cobrir`. `game/logic/cenarios_novos.rpy:38-40` lança exceção se o arquivo não for carregável. Se as variantes específicas do ônibus forem inválidas/ausentes e o caminho anterior for não vazio mas inválido, a tela de trajeto usa o mapa e o jogo falha antes do incidente. O teste de `game/tests/fachadas_transporte.rpy:294` cobre a tela isolada, não esta continuação. Corrigir a continuação com fallback carregável e testar o fluxo real de sábado em transições ligadas e desligadas com ambos os caminhos de ônibus indisponíveis, verificando incidente, fachada e custo único.

### Minor — orientação da chegada Startup pode sugerir outro meio
`game/story/rota_startup/st_01_chegada.rpy:4-7` apresenta o trajeto calculado República → casarão por ônibus (`game/data/mapa_cidade.rpy:96`), seguido de “Você desce perto do metrô”. Isso pode descrever a localização, mas a formulação permite entender que o jogador acabou de sair do metrô. Ajustar a frase para deixar o meio e o marco geográfico inequívocos; verificar a sequência integrada.

## Evidências e auditoria

- `im_mapa` inicializa lista como falsa; a regressão cobre texto normal/maior, preferência antiga verdadeira, alternância e retorno do interior. O checklist tem cinco perguntas, é reabrível pelo marco antigo ou nova flag e o teste compara aprendizagem e registros antes/depois da consulta.
- As seis rotas/semana de retorno têm teste de encerramento, skip e estado antigo; a prova cruzada grava com seis cenas da versão `8e083b2` e carrega na versão atual. Não é um save real nem uma build histórica integral. O ramo Startup conserva o incidente de sexta em ponto legado e registra sábado em partida nova; a verificação de falas posteriores cobre os dois indicadores.
- A alternância guarda escolha no segmento e histórico em estado de jogo; testes distinguem opções simuladas, os quatro arquivos reais, save/load e rollback. Não altera os campos de meio, horário ou custo no mutador. R24 funciona na tela isolada com caminho ausente/inválido; a continuação de sábado é a exceção descrita acima.
- Testes antigos: os valores de som foram atualizados para `RW_AUDIO_ASSETS` efetivamente instalado pelo init; os caminhos noturnos e o fallback `None` refletem `cenario_transicao`. A mudança das opções em 30 minutos acrescenta as duas visitas que cabem e preserva verificação de custo e das conversas; o teste de mapa removeu o encerramento, mas outra suíte testa saída e retorno. Não vi supressão de falha encoberta nessas mudanças, embora as asserções por constantes do mesmo sistema não substituam audição.
- O relatório do autor registra 30 casos/175 asserções em `intermissoes` antes da integração dos fundos, 77/348 em `fachadas_transporte` e 54/138 em `retornos_continuidade` depois; 16 testes Python e lint final sem diagnósticos. São resultados relatados, não reexecutados nesta revisão. Os seis saves sintéticos existem no savedir indicado, que foi preservado. Não houve campanha integral, audição nem validação humana declarada.
- Inspecionei as seis capturas reais do motor: ônibus azul diurno e vermelho noturno, metrô de dia/noite, fallback e cartão. A faixa inferior contrasta com calçada e via; o cabeçalho de local anterior não aparece, e o aviso de conquista no alto não cobre faixa ou texto central. A leitura de `09:00 → 09:00` e `20:00 → 20:00` corresponde ao instante inicial da animação dos fixtures com duração artificial de 30 s, não comprova relógio parado em viagem real. As composições estáticas não demonstram navegação, som nem tempo real.
- O convite de Sonnet é chamado antes da saída na `scene_1_quarto` de sua branch; a tela consulta horários dos dados, mas as branches não foram integradas nem testadas juntas. Verificar convite/horário → trajeto → fachada → recepção e save/load das três rotas após integração.

## Limites e trabalho restante

O teste `protege_clique_herdado` em `game/tests/fachadas_transporte.rpy:206` envia dois eventos separados e verifica bloqueio antes de 0,35 s; não prova que Enter mantido através da abertura e do prazo não pule por repetição. Injetar KEYDOWN inicial e eventos repetidos após 0,35 s, liberando só ao final; repetir para cartão e animação, auto/skip, e verificar também clique deliberado após proteção. A matriz acessível de mute, movimento reduzido, transições, teclado, save/load e rollback integrado segue aberta, assim como as 18 âncoras, os demais documentos longos, itálico e camadas; não é defeito afirmar que este lote é parcial.

A pasta `X:/dev-tmp/Requirements-Whisper/terra-mapa-20261114-red` e o worktree permanecem sob responsabilidade do coordenador por bloqueio automático de limpeza e preservação de evidência. Não tentei contornar o bloqueio ou limpar recursos de outras frentes.
