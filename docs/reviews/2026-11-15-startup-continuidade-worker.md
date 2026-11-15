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
