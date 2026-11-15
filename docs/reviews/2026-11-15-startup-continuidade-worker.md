# Continuidade Startup: relatório do worker

## Estado atual

- [x] Investigar consulta, retorno, relógio e transição de semana.
- [x] Mostrar sábado e a saída do casarão antes do incidente, com câmera restaurada.
- [x] Corrigir o local exibido pelo HUD na chegada e no resumo e evitar recuo na volta legada.
- [x] Manter a consulta acessível com personagens, em botão compacto no canto, sem competir com escolhas e artefatos.
- [x] Apresentar partida, chegada e duração da viagem, além de cartões de dia coerentes com as cenas datadas.
- [x] Arquivar capturas verificadas e registrar a procedência; a falha intermitente de save não foi reproduzida nas repetições e sua causa permanece desconhecida.

## Validação com o helper commitado

A frente `82e6c696c0073469a716e0723bc27edc2dc21674` foi combinada em snapshot com o commit de celular `6a408f7fd5a87bfe756e4f3a3a4db4e3db7bdfc2`. No HUD, o snapshot preservou a condição local deste trabalho e acrescentou a guarda de rollback do commit de celular; essa composição precisa ser preservada na integração real. A chamada de `st_03` exige o label `mensagem_recebida_entrada` desse commit e passa o identificador string `st_mentora`.

Ren'Py 8.5.3 executou sequencialmente seis seletores: mensagem 1/1, matriz de save 6/6, incidente e câmera 1/1, viradas 10/10, save no ponto de parada 1/1 e consulta com personagem 1/1; lint também terminou sem erro. Os logs completos, comandos, hashes e manifesto de 428 fontes estão em [validacao-6a408f7](2026-11-15-startup-continuidade-capturas/validacao-6a408f7/); as fontes foram conferidas novamente após os testes e não mudaram. Os logs tiveram finais de linha normalizados pelo Git; `resultados.json` registra o hash da saída original e o hash do blob versionado. Isto valida a composição no snapshot, não uma integração já feita na main; o timeout histórico não reapareceu e permanece sem causa comprovada.

O snapshot adicional e seus dois savedirs ficam em `X:/dev-tmp/requirements-whisper/startup-continuidade-worker-a9c6/verify-6a`; permanecem no diretório cuja limpeza foi anteriormente bloqueada, sem nova tentativa. A limpeza e integração final cabem ao coordenador, respeitando esse bloqueio.

## Registro inicial (histórico)

O resumo aparecia antes de `im_encerrar` limpar `im_local`, mesmo apó a fachada da república. O relógio animado mostrava o início e um instante intermediário como se fossem os extremos da viagem; agora apresenta a chegada prevista. O `centered` sobre preto introduzia sábado sem mostrar a saída e podia herdar câmera de cena anterior.

Validação com Ren'Py 8.5.3 em snapshot de fontes no X:, assets consultados por searchpath, savedir primário e secundário isolados: lint sem erros; `startup_incidente_e_outro_dia` 1/1, `startup_skip_legado_tem_sexta_e_sabado` 1/1, `encerrar_cidade_apresenta_uma_volta` 6/6, `consulta_nao_cobre_personagem` 1/1. `salvar_no_retorno_legado_nao_recobra` teve 5 casos aprovados e timeout em `startup`, semana 2, ao aguardar a fala após carregar; não se concluiu a causa. Duas execuções amplas foram interrompidas e não contam como aprovadas. Não foram produzidas capturas. Sem Docker.

A limpeza de `X:/dev-tmp/requirements-whisper/startup-continuidade-worker-a9c6` foi bloqueada pela política ao tentar executar o comando; diretório preservado, sem nova tentativa. Responsável: worker desta tarefa. Contém snapshot, saves sintéticos e saídas de teste.

## Indicador de dia e mensagem remota (registro anterior)

O mesmo cartão apresenta dia e semana sobre o quarto pela manhã, no sábado da semana 1 e antes da primeira cena de cada semana seguinte da Startup. Ele dura 2,8 s com movimento e 1,4 s sem movimento, aceita clique/Enter e não é aberto durante skip; o mapeamento usa terça na semana 6 e quarta na semana 7, conforme as cenas. A mensagem de Tainá chama `mensagem_recebida_entrada("st_mentora")` antes do retrato; a integração exige o helper do worker de celular.

No snapshot isolado, com a versão de trabalho do helper copiada para o teste: lint sem erros, indicador 2/2, ponto de parada 3/3, incidente de sábado 1/1 e sinal antes da fala 1/1. As capturas do indicador com movimento ligado e desligado foram verificadas em `X:/dev-tmp/requirements-whisper/startup-continuidade-worker-a9c6/indicador-True.png` e `indicador-False.png`; permanecem no diretório cuja limpeza já foi bloqueada. O teste anterior de save da semana 2 continua pendente de investigação.

## Revisão posterior: consulta, relógio e save (registro anterior)

A consulta voltou a ficar disponível com personagens. O rótulo compacto ocupa o canto superior direito abaixo do relógio; continua oculto em escolhas e telas/artefatos concorrentes. A transição animada exibe partida e chegada com rótulos distintos, junto à duração do trajeto. O indicador passou a ser usado nas três rotas, com os dias explícitos das cenas seguintes quando conhecidos.

O timeout de save/load registrado acima não foi reproduzido: a matriz original passou 6/6 em um savedir novo e 6/6 no savedir anterior. O caso anterior usava um único slot para seis parâmetros; agora cada par rota/semana usa seu próprio slot e o teste confere rota e retorno apresentado logo após carregar; essa matriz também passou 6/6. O isolamento elimina uma fonte possível de interferência, mas não prova a causa do timeout observado; não foi identificado defeito reproduzível no save de produção.

Testes pontuais adicionais no mesmo snapshot: consulta com personagem 1/1, seis viradas semanais nas três rotas 6/6, incidente com câmera inicialmente aproximada 1/1, e chegada e resumo 1/1. As capturas e procedência estão em `2026-11-15-startup-continuidade-capturas/README.md`; a do resumo evidencia aviso de energia sobre o título, encaminhado ao responsável pelo HUD. A validação final da mensagem remota continua dependente do commit definitivo do helper do outro worker.

## Auditoria de viradas entre semanas

O cartão passa a representar a primeira cena datada conhecida após o ponto de parada, com o relógio atualizado antes de abri-lo. A tabela usa a semana de origem; a semana de destino é a seguinte. O sábado da Startup semana 1 continua dentro de `st_03`, depois da sexta e antes do incidente.

| Rota e origem | Destino, dia e hora | Cenário |
| --- | --- | --- |
| Startup 1 | `st_04`, segunda 09:30 | coworking |
| Startup 2 | `st_09`, segunda 09:00 | coworking |
| Startup 3 | `st_13`, segunda 10:00 | coworking |
| Startup 4 | `st_15`, segunda 09:30 | sala de reuniões |
| Startup 5 | `st_16`, terça 10:00 | coworking |
| Startup 6 | `st_17`, quarta 09:00 | coworking |
| Startup 7 | `st_18`, segunda 09:00 | coworking |
| Corporativo 1 e 2 | `co_04` / `co_09`, segunda 09:00 | escritório |
| Corporativo 3 | `co_13`, terça 09:00 | sala de reuniões |
| Corporativo 4 | `co_15`, segunda 09:00 | sala de reuniões |
| Corporativo 5 | `co_16`, segunda 09:00 | escritório |
| Corporativo 6 | `co_17`, segunda 09:15 | escritório |
| Corporativo 7 | intermissão 8, sexta 18:00 | escritório noturno |
| Saúde 2 | noite de terça na semana 3, 18:30, apenas quando disponível, ainda não concluída e não pulada | campus noturno |

As demais viradas da Saúde não receberam dia inventado: o roteiro não o fixa e `docs/design/intermissoes-saude.md` ressalva que S6-S8 variam conforme a história. Se a noite de terça não estiver disponível, a semana 3 também não recebe esse cartão. O teste `intermissoes::ponto_de_parada` passou 10/10, verificando dia, semana, relógio e fundo nas três rotas; `saude_sem_noite_nao_inventa_dia` e `saude_noite_pulada_nao_inventa_campus` passaram 1/1 cada e `startup_incidente_e_outro_dia` passou 1/1 com câmera previamente aproximada; `ponto_salvo_avanca_uma_vez` passou 1/1 com save/load antes da virada.
