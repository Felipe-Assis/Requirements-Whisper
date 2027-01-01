# Cobertura de suítes — em execução

Base conjunta 3eaad352, com main 656cad1b já contida. GPT-6.3-Astra High pedido e configurado pelo Orca, ctx_8f30e7a829ad. Sem mudança em telas, história, imagens ou traduções.

## Inventário

O arquivo classes.tsv traz as 258 linhas de faltam.txt e identifica mapa_presenca como adicional. Foram classificadas 186 de comportamento na lista, 43 de captura, 4 de medição, 24 dependentes de outra versão e 1 agregadora sem casos próprios (global). As três exclusões do brief continuam indicadas. Os casos de salvamento e abertura em outro processo da mesma versão entram como comportamento. Mantive no lote os testes que também fazem capturas e verificam regras. O alvo é de 187 suítes incluindo mapa_presenca.

## Verificação

Em andamento na cópia descartável projeto, sem saves locais, com perfis por tentativa. Recibos em recibos/<suíte>.<tentativa>.txt. A última linha registra o código de saída e a duração com a espera. Arquivo sem essa linha indica execução pendente. C14 segue o voto de 01/01 sobre foto sem a caixa.

## C14 ? 47038eff6

O voto de 01/01 pede testar o conte?do da foto no celular. Acrescentei apenas game/tests/evo_camera.rpy. O caso foto_sem_caixa_nem_escolhas compara os bytes do visor sobre a mesma cena parada. Primeiro desliga a janela autom?tica. Depois for?a a janela de fala e oferece duas escolhas pelo overlay do motor. Restaura a configura??o em finally. A compara??o ? feita depois de fechar a c?mera. A visibilidade de choice j? bloqueia abrir a c?mera normal (game/logic/fotos.rpy, foto_disponivel). O teste faz o menu ressurgir na intera??o da captura, sem mudar essa regra.

- No jogo intacto, evo_camera_foto_sem_caixa_nem_escolhas.3.txt passou com as duas asser??es. As duas muta??es em c?pia descart?vel falharam exatamente em com_interface == sem_interface, sa?da 1 em sem_overlay.2.txt e sem_window.2.txt. Fotos.rpy foi restaurado e o hash conferido. lint.2.txt limpo, sa?da 0.
- A chamada inicial usou ponto em vez de :: e n?o executou o caso. Na primeira prova, a falha deliberada dentro do visor deixava o processo sem responder depois do relat?rio. Encerrei s? esses dois processos e movi a compara??o para depois do retorno ? fala. A segunda prova encerrou normalmente.
- Nenhuma tela, fala ou string de produto nova. Os dois textos das op??es s?o apenas entradas sint?ticas de teste. O encaixe de avisos e respostas do Papo (2C/2F) est? fora desta prova de C14.

## Lotes

At? favores_joice_trio, base 3eaad352. Passaram cgs_final 3/3 com RW_CGS_FINAL=1, mapa_presenca 21/21, cgs_ganchos 25/25, ponta_a_ponta 8/8, joice_percurso 6/6, evolucao_corporativo 25/25 e favores_joice_trio 121/121. audio_favores_percursos falhou ao iniciar o SDK e passou sozinho com 63/63 e 378 verifica??es. favores_campanha saiu com 124 ap?s 1200 s na combina??o Sa?de/E. A coordena??o assumiu a repeti??o em lote43.

As pr?ximas provas e C14 j? usam evo/junta 1c2952f3a integrado em cbc5ed926, com ingl?s f960216a. Em evo_abertura, 226 verifica??es passaram, mas as capturas parametrizadas dividem nomes (ex. ab_40_pia). O motor comparou casos diferentes e registrou 14 falhas de captura. Repeti??o e demais lotes usam --overwrite-screenshots em perfil descart?vel de cada su?te como em junta6.sh da coordena??o. O motor contabiliza os casos n?o selecionados do cat?logo como pulados. A coluna passaram de resumo.tsv informa os casos aprovados no alvo.

## Python

Na base inicial passaram 80 de 87 m?dulos. Ap?s a jun??o do ingl?s, 81 de 87 em recibos/python-cbc5ed9, incluindo os 12 testes de localiza??o. N?o executei test_full_catalog por instru??o da coordena??o. test_catalogo_extras_manifest, test_catalog_preservation, test_harmonizacao, test_interiores_integracao, test_revisao_rayane_italo e test_varal_serie dependem de docs/arte ou docs/catalogo ausentes neste worktree. Coordena??o repete na c?pia principal.
