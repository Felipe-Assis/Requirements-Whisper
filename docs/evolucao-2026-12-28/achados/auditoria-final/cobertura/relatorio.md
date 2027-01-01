# Cobertura das suítes fora dos lotes

Orca ctx_8f30e7a829ad. Modelo pedido e configurado gpt-6.3-astra, esforço high. Ren’Py 8.5.3. Alterei somente testes em game/tests. Nenhuma tela, história, mídia ou tradução mudou. A coordenação integra na main.

## Inventário e execução

classes.tsv classifica as 258 entradas de faltam.txt. São 186 de comportamento, 43 de captura, 4 de medição, 24 dependentes de outra versão e a agregadora global, sem casos próprios. Os ganchos dela rodam nas demais. As três exclusões do pedido estão indicadas. mapa_presenca é a linha adicional. São 187 alvos de comportamento, incluindo testes que também tiram fotos.

resumo.tsv mantém as tentativas. Em recibos/<suíte>.<tentativa>.txt, a última linha traz o código e a duração com a fila. O catálogo inclui casos de outras suítes, que o SDK conta como pulados. Os perfis ficaram isolados por execução nas cópias descartáveis projeto e rodada, sem saves do jogador. Para as suítes de captura na rodada usei --overwrite-screenshots em perfis novos, como em junta6.sh. Não houve comparação visual manual.

Os primeiros nove alvos usaram 3eaad352. Passaram cgs_final 3/3 com RW_CGS_FINAL=1, mapa_presenca 21/21, cgs_ganchos 25/25, ponta_a_ponta 8/8, joice_percurso 6/6, evolucao_corporativo 25/25 e favores_joice_trio 121/121. audio_favores_percursos falhou ao iniciar o SDK e passou sozinho com 63/63 e 378 verificações. favores_campanha saiu com 124 após 1200 s em Saúde/E. A coordenação assumiu a repetição em partes.

Demais lotes a partir de cbc5ed926, com inglês f960216a. Incorporei a junta em 57cfe3330 e d296eab41 em 4f9c042a6. A junção 612554d14 também contém main f10b3e057. O histórico de tentativas inclui a repetição sem correção de corpos_favores e gestos_figurinos_retornos que já estavam em outra fila ao retomar o lote.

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
- evo_abertura usava nomes repetidos de captura entre parâmetros. Houve 14 falhas de imagem com 226 verificações aprovadas. Na cópia de teste acrescentei os parâmetros aos destinos. Passaram 61/61 e 282 verificações sem alterar o produto.
