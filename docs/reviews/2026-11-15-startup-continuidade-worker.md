# Continuidade Startup: relatório do worker

- [x] Investigar consulta, retorno, relógio e transição de semana.
- [x] Mostrar a passagem para sábado na república e a saída do casarão antes do incidente obrigatório; restaurar a câmera e manter labels de saves.
- [x] Retirar o local antigo do HUD durante a chegada e o resumo; evitar recuo do relógio na volta legada.
- [x] Mover a consulta e ocultá-la enquanto há personagens ou outros elementos em primeiro plano; apresentar o horário final do trajeto animado.
- [ ] Revisão visual no motor com capturas ainda pendente.
- [ ] Investigar o timeout isolado do teste de save da Startup semana 2 antes de declarar toda a matriz aprovada.

O resumo aparecia antes de `im_encerrar` limpar `im_local`, mesmo apó a fachada da república. O relógio animado mostrava o início e um instante intermediário como se fossem os extremos da viagem; agora apresenta a chegada prevista. O `centered` sobre preto introduzia sábado sem mostrar a saída e podia herdar câmera de cena anterior.

Validação com Ren'Py 8.5.3 em snapshot de fontes no X:, assets consultados por searchpath, savedir primário e secundário isolados: lint sem erros; `startup_incidente_e_outro_dia` 1/1, `startup_skip_legado_tem_sexta_e_sabado` 1/1, `encerrar_cidade_apresenta_uma_volta` 6/6, `consulta_nao_cobre_personagem` 1/1. `salvar_no_retorno_legado_nao_recobra` teve 5 casos aprovados e timeout em `startup`, semana 2, ao aguardar a fala após carregar; não se concluiu a causa. Duas execuções amplas foram interrompidas e não contam como aprovadas. Não foram produzidas capturas. Sem Docker.

A limpeza de `X:/dev-tmp/requirements-whisper/startup-continuidade-worker-a9c6` foi bloqueada pela política ao tentar executar o comando; diretório preservado, sem nova tentativa. Responsável: worker desta tarefa. Contém snapshot, saves sintéticos e saídas de teste.

## Indicador de dia e mensagem remota

O mesmo cartão apresenta dia e semana sobre o quarto pela manhã, no sábado da semana 1 e antes da primeira cena de cada semana seguinte da Startup. Ele dura 2,8 s com movimento e 1,4 s sem movimento, aceita clique/Enter e não é aberto durante skip; o mapeamento usa terça na semana 6 e quarta na semana 7, conforme as cenas. A mensagem de Tainá chama `mensagem_recebida_entrada("st_mentora")` antes do retrato; a integração exige o helper do worker de celular.

No snapshot isolado, com a versão de trabalho do helper copiada para o teste: lint sem erros, indicador 2/2, ponto de parada 3/3, incidente de sábado 1/1 e sinal antes da fala 1/1. As capturas do indicador com movimento ligado e desligado foram verificadas em `X:/dev-tmp/requirements-whisper/startup-continuidade-worker-a9c6/indicador-True.png` e `indicador-False.png`; permanecem no diretório cuja limpeza já foi bloqueada. O teste anterior de save da semana 2 continua pendente de investigação.
