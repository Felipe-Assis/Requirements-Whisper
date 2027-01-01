# Cobertura das suítes fora dos lotes

**186 das 187 suítes de comportamento aprovadas, 3.774 casos nas suítes verdes.** Resultado acumulado por alvo de teste, sem somar tentativas repetidas nem as três suítes extras de câmera e rede. A primeira entrega 6f15612cc entrou em 08a1e4f23. A segunda vai até d7556a1ad. Lint final limpo, saída 0 em recibos/lint.3.txt.

## Suítes sem recibo verde nesta frente

- favores_campanha — limite de 1.200 s em Saúde/E, saída 124. A coordenação assumiu a repetição em partes. Não incluí o resultado de outra frente na contagem.

## J18 — d7556a1ad

A seta tapava “60 fichas” durante o jogo na terceira sala. As duas execuções de rede_centro falharam em quadros diferentes. A legenda do alvo era obrigatória e o posicionamento de 5d52953aa usava uma posição ocupada quando não encontrava uma livre. Na primeira sala, “sem o código” também podia sumir com Texto maior porque a conta da largura omitia o fundo e as margens.

| Mesmo quadro 2040, sequência 0 e Texto maior | Resultado |
|---|---|
| [Antes](rede-antes.png) | A seta cobre letras. A verificação da tela em rw_diagnostico.2.txt confirma a interseção. |
| [Depois](rede-depois.png) | A legenda cabe acima da conta. Nenhuma interseção na tela em rw_diagnostico.4.txt. |

As imagens foram capturadas da tela real com o movimento congelado no mesmo passo de 1/30 s, sem a faixa de pausa. A arena e as barras seguem a composição aprovada em J18, maior que a versão antiga de referencias/rede/sala3_maior.png. Em RedeArena.segue agora há posições junto às bordas do crachá. Se o rótulo do alvo ainda não couber, ele tenta uma versão menor, com quebra de linha. Só nessa segunda tentativa, para crachás empilhados a até 40 unidades, vale a mesma regra de distância já usada em rw_rede_rotulos_batidos. Todos os corpos continuam sendo obstáculos. O cálculo entre as portas reserva o espaço do fundo e das margens. Nada mudou nas regras, no conteúdo das mensagens ou nos controles do jogo.

- Mantive o percurso aleatório e acrescentei seta_entre_contas em game/tests/rede.rpy, com as sequências 7 e 22. A primeira falhou no original em quatro posições, inclusive contra o sino e uma pessoa (rede_antes.3.txt). A segunda também expôs a sobreposição em testes intermediários. As tentativas .2 de rede_antes e rede_depois usaram um parâmetro invisível dentro de python hide e foram descartadas. O caso definitivo usa um laço local e restaura a fonte aleatória em finally.
- Na última prova, 28 partidas automatizadas em 14 sequências com as duas letras não tiveram colisões nem textos faltantes (rw_varredura.5.txt). Passaram rede_centro 35/35 e rede 60/60. As amostras não esgotam as trajetórias possíveis. O pedido da coordenação sobre transições ficou com a frente das janelas, sem novos ajustes aqui.


Orca ctx_8f30e7a829ad. Modelo pedido e configurado gpt-6.3-astra, esforço high. Ren’Py 8.5.3. Corrigi a posição dos rótulos de J18 em game/scripts/mechanics/rede_arena.rpy. As demais mudanças ficam em game/tests. Nenhuma fala, mídia ou tradução nova. A coordenação integra na main.

## Inventário e execução

classes.tsv classifica as 258 entradas de faltam.txt. São 186 de comportamento, 43 de captura, 4 de medição, 24 dependentes de outra versão e a agregadora global, sem casos próprios. Os ganchos dela rodam nas demais. As três exclusões do pedido estão indicadas. mapa_presenca é a linha adicional. São 187 alvos de comportamento, incluindo testes que também tiram fotos.

resumo.tsv mantém as tentativas. Em recibos/<suíte>.<tentativa>.txt, a última linha traz o código e a duração com a fila. O catálogo inclui casos de outras suítes, que o SDK conta como pulados. Os perfis ficaram isolados por execução nas cópias descartáveis projeto e rodada, sem saves do jogador. Para as suítes de captura na rodada usei --overwrite-screenshots em perfis novos, como em junta6.sh. Comparei as imagens de J18. As demais provas são automatizadas.

Os primeiros nove alvos usaram 3eaad352. Passaram cgs_final 3/3 com RW_CGS_FINAL=1, mapa_presenca 21/21, cgs_ganchos 25/25, ponta_a_ponta 8/8, joice_percurso 6/6, evolucao_corporativo 25/25 e favores_joice_trio 121/121. audio_favores_percursos falhou ao iniciar o SDK e passou sozinho com 63/63 e 378 verificações. favores_campanha saiu com 124 após 1200 s em Saúde/E. A coordenação assumiu a repetição em partes.

Demais lotes a partir de cbc5ed926, com inglês f960216a. Incorporei a junta em 57cfe3330 e d296eab41 em 4f9c042a6. A junção 612554d14 contém main f10b3e057. O segundo lote parte de 08a1e4f23 e inclui main f424ce3a9 em d0bf3f23e. O histórico de tentativas inclui a repetição sem correção de corpos_favores e gestos_figurinos_retornos que já estavam em outra fila ao retomar o lote.

## C14 — 47038eff6

Pelo voto de 01/01, em evo_camera.rpy comparei os bytes de duas fotos da mesma cena parada. Na segunda foto forcei a janela de fala e duas escolhas sintéticas pelo overlay do motor. A escolha visível normalmente bloqueia a câmera em foto_disponivel. A prova recoloca o menu durante a captura e restaura a configuração em finally. Nenhum encaixe pendente de C14. Os avisos e as respostas do Papo pertencem às frentes 2C e 2F.

- evo_camera_foto_sem_caixa_nem_escolhas.3 passou. Em cópia isolada removi de foto_capturar uma proteção por vez e sem_overlay.2 e sem_window.2 falharam na igualdade das fotos, saída 1. Restaurei fotos.rpy e conferi o hash. evo_camera 79/79, evo_camera_sinal 1/1, lint.2 limpo.
- A chamada inicial com ponto em vez de :: não selecionou o caso. Na primeira mutação a falha deliberada dentro do visor deixava o processo aberto. Encerrei só os dois processos de teste e movi a comparação para depois do retorno à fala. A segunda prova encerrou normalmente.

## Falhas reproduzidas e decisões

- c0548404f, audio_favor_piloto.rpy e audio_favores_entrega.rpy. O commit cb7508bf1 acrescentou a pausa dramática ao estado de mixagem. Passei a verificar os três campos. Após repor os seis áudios de referência do Git na cópia, as falhas de expectativa se repetiram. Resultado final de 6/6 e 22/22.
- c5f604610, fachadas_transporte.rpy. Em 711ad559f as viagens passaram a respeitar a preferência de transições mesmo com o movimento reduzido. As três falhas de scene_5, st_12 e co_12 se repetiram. O teste verifica as duas passagens e passou em 144/144.
- 8ef1d2a76, figurinos.rpy e gestos_figurinos.rpy. Índice 19 nos dois testes. Após f89300400 e fb79f2129, Rafael faz os gestos antes dos menus de apelido e de troca de contato. O teste agora confere também Fael. No outro percurso o piloto avançava enquanto o teste fechava Contatos, tela alterada em c724a24be. O piloto agora só assume após o fechamento. Passaram 31/31 e 23/23.

## Evidência de outras frentes e preparação local

- camera25d, evo_objetos e evo_gestos passaram na repetição com as mudanças da junta de 922a1480d, d08df2e2b e bfe51114e/1835f49f4. gestos_figurinos_joice passou 8/8 após repor o manifesto e as três referências do Git só na cópia.
- evo_abertura usava nomes repetidos de captura entre parâmetros. Houve 14 falhas de imagem com 226 verificações aprovadas. Em f2e2ce764, evo_abertura.rpy, distingui as fotos por variante. A terceira execução, com o ajuste no ramo e sem sobrescrever capturas, passou em 61/61 e 282 verificações.

- terraço às 18h nas semanas 1 e 6, duas falhas iniciais. A junta já traz o poente em 802cb5900. terraco_diurno 10/10.
- b94621a7c, cgs.rpy. A pose após a foto na orla é banco_neutral, aprovada em 61782bcd9 e bc089fe6c. O café mantém passeio_positive. Duas falhas repetidas, depois 38/38.
- b9ff782d1, corpos_favores.rpy. Desde 0ae4e1364, a roupa de passeio volta na continuidade do ateliê. Quatro falhas com Nina, depois 62/62.
- 9c0964b0d, favores_historias.rpy. O piloto agora responde às telas de digitação e indicação do balcão de 8318f821b. gestos_figurinos_npcs travava em dois encontros de Sônia, depois passou em 43/43.
- 6f15612cc, audio_local.rpy. A prova N3 de 74aa27678 falhou em lote e passou sozinha. O contato entrou na fila após a resposta. O coletor de memória parou a amostragem por 2,5 s, tempo suficiente para o aviso terminar. Ver audio_tempo.1.txt e n3-tempo/intervalos.json em recibos. Antecipei a coleta completa para antes do caso. audio_reacoes 19/19 com as mesmas 62 verificações e a ordem preservada em n3-final/n3_load.json.
- 63d7191dc, preservacao_integracao.rpy. Duas falhas sem o slot de QA. Restaurei a cópia sintética d6b9403-abertura.save do Git conferindo o SHA-256 de docs/validacao/integracao-percursos.md. Na cópia descartável a confirmação do SDK aceitou esse arquivo e recusou confiar na chave para outros saves. Não automatizei essa decisão no repositório. As tentativas paradas na confirmação foram encerradas após o relatório de falha. No comando test, ecbc2a999 substitui o despertador por rw_ab_partida. Atualizei a espera e acrescentei a verificação do retorno _scene_1_quarto. Passaram o caso isolado e o lote completo 3/3 com 37 verificações em preservacao_integracao.4.txt.
- f11be48c2, voz_cena.rpy. Três falhas repetidas de retomada. A semana já iniciada usa a saudação de volta de 7118bef6c, ID semana_d8e28896 no catálogo. Mantive o teste de reprodução e o de espera na web. Passaram 21/21.
- 946688587, r28_personagens_capturas.rpy. As duas versões de cena_co18 paravam à espera da fala anterior a bbba3df0f. A nova cita o chamado 48213. Passaram 42/42.

### Referências de Joice

Em PowerShell na raiz do ramo, com $copia apontando para a cópia exclusiva do jogo, estes comandos repõem os quatro arquivos que a suíte confere por hash. O arquivo ZIP fica na própria cópia descartável.

```powershell
git archive --format=zip --output="$copia/joice-qa.zip" HEAD -- docs/arte/joice-gestos-extras.json docs/arte/sidequests/joice/casual-preto-chiclete.png docs/arte/sidequests/joice/casual-preto.png docs/arte/sidequests/joice/praia.png
Expand-Archive -LiteralPath "$copia/joice-qa.zip" -DestinationPath $copia -Force
```

## Python

Rodada final em recibos/python-final. Passaram 82 de 88 módulos, incluindo localização e janelas. Seis dependem de arquivos de docs/arte ou docs/catalogo ausentes no worktree enxuto. São test_catalogo_extras_manifest, test_catalog_preservation, test_harmonizacao, test_interiores_integracao, test_revisao_rayane_italo e test_varal_serie. A coordenação verifica esses módulos e test_full_catalog na cópia principal. O último foi excluído expressamente por segurança.

## Limpeza

Removi scripts e marcadores temporários da raiz desta frente. Nenhum processo de jogo da frente ficou ativo. A política local bloqueou a exclusão recursiva das duas cópias descartáveis mesmo com os caminhos literais. A coordenação recebeu o aviso para concluir a remoção de X:/dev-tmp/requirements-whisper/evolucao/cobertura/projeto e X:/dev-tmp/requirements-whisper/evolucao/cobertura/rodada. Conservar recibos, relatório, arquivos TSV e as duas fotos.
