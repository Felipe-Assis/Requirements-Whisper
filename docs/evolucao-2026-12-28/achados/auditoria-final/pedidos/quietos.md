# Vinte e quatro lugares que passam no teste e parecem parados

## O achado
`vida_lugares::movimento` exige 10 pontos mudando 2 níveis em 255. Nos recibos dos lotes 55 e 61 (`EVO/provas/lote55` e `lote61`, linhas `MOVIMENTO lugar câmera pontos média máximo`), 24 dos 257 lugares variam no máximo 4 níveis em 0,8 s em pelo menos uma das medidas (câmera parada ou em movimento). Dois ou três níveis ninguém vê. `favor_cine_sala_escura_noite` chegou a 1 nível e falhou no lote 61 (não é regressão: sempre mediu de 9 a 17 pontos).

Lugares: favor_cine_sala_escura, _noite e _publico; favor_cine_sala_acesa, _noite e _publico; favor_cine_sala_projecao e _publico; favor_cine_cabine_g3; favor_cine_foyer_noite; compasso_escritorio_janela_noite; saude_atendimento_noite; favor_galeria_bancada_noite; favor_galeria_balcao_g3 e _noite; cafe_torre_mesa_noite; cafe_torre_terreo_noite; cozinha_noite_mesa; gente_metro; animais_sala_noite; laboratorio_visita_noite; laboratorio_monitor; campus_sala_quadro_noite; favor_mercado_salao_noite.

## O pedido
1. Meça cada um por 8 s (um quadro a cada 0,25 s), com câmera parada e com a câmera que a história usa: amplitude por ponto, área e em que peça está. Movimento lento pode medir pouco em 0,8 s e aparecer bem no ciclo; esse fica como está. Entregue a tabela antes e depois.
2. Onde o ciclo inteiro continuar imperceptível, ajuste com o que já existe (`data/vida_lugares.json`, `ar_lugares.rpy`, `movimento_interiores.rpy`, `RwVivo`, máscaras). Não crie sistema novo, não repinte arte, não mude composição. Cada coisa se mexe pelo que é: a luz dos degraus respira, a projeção do cinema oscila na tela e no feixe, a janela distante acende e apaga, o monitor muda de linha, o reflexo anda, a cortina cede à brisa. Com a câmera em movimento a vida do lugar não pode sumir: se só cai nesse caso, procure a camada que o plano aproximado esconde.
3. Medida do dono: quem para e olha percebe; quem lê não se distrai. Referência: lugares vizinhos já aprovados da mesma família. Nada de piscar rápido. Movimento desligado mostra o mesmo conteúdo, parado.
4. Olhe as fotos: dois instantes opostos do ciclo, lado a lado, de cada lugar mexido, em `EVO/quietos/`.
5. Faça o teste acusar isso: além do limite atual, exija variação visível no ciclo, com limite tirado das medidas dos lugares aprovados, e prove que ele reprova o cinema escuro de hoje. Mantenha a suíte no mesmo tempo, aproximadamente (são 257 lugares): meça por mais tempo só quando a leitura curta ficar abaixo do limite.

Suítes: `vida_lugares` (RW_PARTE 1/4 a 4/4; a divisão fica gravada na compilação, recompile entre partes), `vida_retorno`, `cenarios_vida`, `evo_luz_lugares`, `camera25d`, lint. Não toque em `movimento_ambientes.rpy`, `intermissao.rpy`, `mapa_screen.rpy`, nem na sala dos servidores: outras frentes estão neles. Mande merge_ready com o SHA.
