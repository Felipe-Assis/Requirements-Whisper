# Interiores: foto final da Saúde, janelas com copa parada e saguão do elevador

Base `evo/junta`, ramo `evo/janelas`. Modelo pedido e usado: claude-opus-5-6, esforço high.

Em andamento. Este arquivo é escrito aos poucos.

## Conferência a olho dos recortes com vento no cadastro e sem programa que desloque a copa

| Lugar | O que a arte mostra atrás do vidro | Decisão |
|---|---|---|
| campus_sala_noite | buganvílias, folhas e canteiro em onze vidros | máscara |
| bandejao_universitario_noite e _ocupado | copa no vão da esquerda, palmeiras e árvore no da direita | máscara |
| cafe_esquina_noite | árvore no vidro da porta e na vitrine | máscara sem toldo, luminárias e poste |
| cozinha_risoto_noite | copas abaixo dos prédios em três vidros | máscara; o vão ia até o caixilho |
| favor_republica_cozinha_noite | o mesmo pátio | máscara |
| escritorio_noite_bancada | árvores em sete vidros | máscara; o vão pegava o teto |
| laboratorio_noite_ativo | copa em catorze vidros | máscara sem postes, tronco e prédio |
| quarto_noite_mesa | galho no alto à direita, arbusto à esquerda e três copas | máscara; o morro ao longe fica parado |
| demo_day_auditorio | copas em três colunas de vidro | máscara. Não estava na lista da auditoria: só o sol do piso andava |
| casarao_reuniao_quadro | nenhuma folha: é a porta para a sala de dentro | cadastro corrigido; o vão caía na parede acima da porta |

## Grupo A dos 63 (34 lugares), conferidos a olho um a um

| Lugar | Folha atrás do vidro | Máscara |
|---|---|---|
| favor_republica_cozinha; favor_cozinha_mesa_g3 e _noite | pátio da cozinha | republica; risoto |
| startup_coworking_manha, _tarde, _noite, _aberto | árvores nos vidros do fundo | coworking |
| startup_sala_vidro_noite; startup_coworking_mesa_tarde; startup_coworking_parede_tarde | idem, em cada plano | sala_vidro; coworking_mesa; coworking_parede |
| joice_casa_tarde, joice_casa_vela | galho perto e árvores do morro | joice_casa; o morro distante, as casas e o trinco parados |
| joice_chao_tarde; joice_tapete_tarde | árvores entre as casas | joice_chao; joice_tapete |
| joice_sofa_chuva, _chuva_noite, _apagao, _vela | idem, com chuva | joice_sofa, contorno à mão |
| casarao_reuniao_dia; casarao_reuniao_mesa | copas amarelas e galho na bandeira da janela | casarao_dia; casarao_mesa |
| cidade_casarao_escada_gente | árvore atrás do caixilho, com pessoa e planta na frente | casarao_escada |
| mostra_auditorio; mostra_palco | árvores abaixo da persiana | mostra; mostra_palco |
| favor_republica_porta e _noite | copas sob os prédios | republica_porta |
| atelie_livre_noite, _camisas_noite; atelie_mesa_noite; atelie_mesa_camisas_noite | árvore da praça | uma por desenho: as folhas mudam do dia para a noite |
| favor_mercado_atelie_noite | árvore da praça | mercado_atelie |
| favor_cine_foyer_noite | árvore da calçada | cine_foyer; as janelas acesas seguem piscando |
| favor_galeria_balcao e _noite | samambaias e planta do corredor | galeria_balcao |
| favor_galeria_artistas_g3_noite | árvores da rua e samambaias do corredor | galeria_artistas |

O dia correspondente (ateliê, mercado, cinema, galeria) já se mexia pela cor e passou para a mesma máscara, para o dia e a noite andarem igual.

## Dois casos que a primeira rodada da suíte acusou

- `casarao_reuniao_quadro`: a porta dá para outra sala, sem folha. O que varia ali é a claridade, devagar: 143,5 a 144,2 de média na região em 3 s. O caso do vento não servia. Ganhou caso próprio, `claridade_da_porta`.
- `parada_mostra_o_mesmo` na recepção: a média ficou 8,2 acima do limite 8 que eu tinha escolhido sem olhar o programa. A sombra de nuvem do `rw.plano` escurece até 5%, e a diferença medida é 5% nos três canais. O limite agora é 3 + 5% da média, mais apertado nos lugares escuros.
