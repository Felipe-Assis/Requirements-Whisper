Mais um pedido, curto e no mesmo espirito das janelas. Voce avisou que onibus_noite_vermelho e transicao_onibus_noite continuam parados. Fui ver: im_preparar_variante (game/logic/intermissao.rpy:545) sorteia o quadro da viagem entre as artes da cidade, que sao vivas, e os quadros antigos: images/evolucao/jogabilidade/transicoes/ (4) e images/bg/transicao_*.png (13). Entao uma viagem sai viva e a seguinte sai parada. O dono pediu o mesmo cuidado em todas as cenas.

1. Junte a ponta da evo/junta (4864adf83 ou mais nova) no seu ramo.
2. MECA primeiro, na tela real da viagem (im_transicao e im_deslocamento, com animacoes ligadas): para cada quadro que o sorteio pode trazer, em dia, tarde e noite, quantos pontos mudam DENTRO do que deveria se mexer (fora o movimento da camera). Tabela vivo/parado.
3. De vida aos parados com os sistemas que ja existem (rw_vivo, RwPlano com mascara de copa, RwAmbiente, o correr da paisagem que cidade_onibus_janela_* ja usa). Nada de sistema novo, nada de mudar composicao ou arte. O que cada quadro pede:
   - Dentro de veiculo andando (transicao_onibus*, transicao_metro, metro_noite_vagao): a paisagem ou as luzes correm do lado de fora, alcas balancam de leve; gente, bancos e barras firmes. No metro em tunel, so os riscos de luz.
   - Parado na rua (onibus_dia_azul, onibus_noite_vermelho, metro_dia_plataforma, transicao_calcada*, transicao_campus*): copa, palmeira, nuvem; a noite, janela que apaga e reflexo no asfalto molhado; mar e ponte ao fundo no campus.
   - Escada do casarao (transicao_escada*): folha na janela do alto e na do salao, luz que passa no degrau.
   - Saguao: o de dia voce ja fez; o da noite so aparece na viagem e merece o mesmo.
   A viagem dura poucos segundos: o movimento precisa ser visivel logo no comeco, sem exagero.
4. Movimento desligado: mesma imagem, parada. Transicoes desligadas: cartao estatico como hoje.
5. Teste que percorra tudo o que o sorteio pode trazer e reprove quadro parado, para isso nao voltar. Se fundo ou arte ganhar nome novo, registre em todos os cadastros (conferir_fundos e tools.audio.test_bindings acusam).
6. Um antes e depois por quadro em EVO/janelas/provas/viagens, olhado um a um: so se mexe o que deve. Meca tambem o custo por quadro; o limite e o mesmo da fachada mais pesada.
Use ate quatro jogos ao mesmo tempo, sempre pelo EVO/vez.sh. Rode junto cidade_viva, fachadas_transporte, cenarios_novos, intermissoes, conferir_fundos e lint. fachadas_transporte::narrativa_viagem_sem_fade tem tres casos em investigacao pela frente de cobertura: nao mexa neles. Mande merge_ready com o SHA.
