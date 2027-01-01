# Lugares abertos: entrega

Branch `evo/abertos`, ponta `905054da2`, com `evo/junta` em `2efdbf4f7` dentro. Junta sem conflito com a `evo/junta` atual (`6366581d1`), mas as suítes não rodaram sobre essa combinação. Modelo `claude-opus-5-6`, esforço `high`. Nenhum texto novo para traduzir.

## Parecer final: os três ajustes (`65713be1a`)

1. **Borda do Aterro.** O que árvore, poste e chão andam a mais agora some aos poucos perto da borda de onde a arte é puxada. Teste `camera_na_borda`, nos dois extremos e nas três luzes: reprova no código anterior (diferença entre os lados da dobra de 3 a 8) e passa agora (12 a 28). Nenhum outro lugar usa esse recuo. No mesmo enquadramento havia uma sombra clara do poste no lugar antigo dele, também corrigida. Restam contornos muito leves de folhas no alto, só no extremo da câmera.
2. **Rede do gol.** Os fios saíram da máscara de água e os vãos ficaram. O mesmo defeito existia no guarda-corpo do terraço (dia e poente) e no gol ao longe de `campo_beira`; corrigidos juntos. Teste `grade_parada_na_agua`, fios que mudam: gol 47% -> 0%, chegada 45% -> 0%, terraço 23% -> 0,1%; a água nos vãos segue em 98% a 100%. Em `campo_beira` a malha é fina demais para medir, e a água dentro dela fica parada.
3. **Movimento desligado.** Barca e duas cabines aparecem paradas sobre a ilustração, sem redesenho contínuo. À noite elas usam o cabo que a arte pinta, mais alto que o de dia. Teste `mesmo_conteudo_parado`, três luzes: as três peças estão lá e a tela não muda em 1,2 s.

## Parecer anterior: as quatro correções (`9bbc0b7aa`, `1835f49f4`)

1. **Teste com RwAmbiente dentro de RwPlano.** O auxiliar desce até o ambiente e confere erro nas duas camadas. `cenario_inteiro_vivo` 18/18.
2. **Bondinho visível na fala.** Com as duas cabines escondidas, uma entra no vão; cabine à vista não salta. Fases 0, 12, 24, 27 e 38: 5/5, duas vezes. `905054da2` faz o teste esperar pelo relógio da cena, porque a fase 38 reprovou uma vez com a máquina cheia.
3. **Pontas do cabo no terraço.** Levadas até sob a encosta; também no campo. `bondinho_no_cabo` 13/13.
4. **Água em todas as visitas, com as 18h.** Cada lugar e hora tem partes obrigatórias, e parte ausente reprova. `vivo_depois_da_chegada` 16/16, com água entre 94% e 100% também sob a câmera.

## Suítes no código final

evo_abertos (todos os casos), evo_lugares 27/27, evo_revisao 30/30, evo_mercado 31/31, evo_gestos 7/7, localidades_cenarios 25/25, conferir_fundos 2/2, lint limpo. Sete módulos Python ligados ao movimento passam.
Antes dos três ajustes, sobre as quatro correções: evo_mar 21/21, luz_ambientes 17/17 e 54/54 no caso de fundo_seco_copa que tinha estourado o tempo.
`vida_retorno` não chegou a rodar.

## Repasses

- `vida_lugares` (acabamento): sete interiores escuros reprovam com a máquina cheia. Na `evo/junta` pura também: 5 de 7 em carga, 7 de 7 com folga.
- `evo_objetos::feira` (2 casos): falha igual na `evo/junta` pura.
- `terraco_diurno`, 18h (2 casos): o teste espera "dia" e o jogo dá "poente" desde `4990b207`. Trocar o esperado em `(1, 18, "dia")` e `(6, 18, "dia")`.
- `camera25d::rollback`: falha também na base.
- Sete módulos Python falham só por arquivos de docs ausentes: test_catalog_preservation, test_catalogo_extras_manifest, test_harmonizacao, test_interiores_integracao, test_localizacao, test_revisao_rayane_italo e test_varal_serie.
- `pendencias/encaixes.py` (folhas soltas na web) espera a coordenação. A linha 418 de `encaixes.md`, "Lugares abertos inteiros", está cumprida.

Detalhe por item em `achados.tsv`. Imagens em `planos/`: `borda.png`, `poste.png`, `redes.png`, `parado.png`, `correcoes.png`, `correcoes_sobe.png`.

## Quarta rodada: três itens (ponta `d2d348d85`, com a `evo/junta` até `7fcc704aa`)

1. **Contorno de folhas no Aterro (`ac527d7a9`).** Atrás da árvore há agora céu inteiro, nas três luzes e nos dois extremos. O contorno da copa foi refeito: uma linha reta cortava as folhas pendentes, que não andavam com o resto. Saíram também o fio claro no tronco, uma mancha de folha à noite e a faixa borrada atrás do poste, sobre os morros. `camera_na_borda` mede o contorno: 8,0% de dia e 8,1% à tarde antes, 0,6% e 0,1% agora. À noite a medida dá zero nos dois casos, porque quase não há contraste; ali a prova é a captura. Imagens: `planos/folhas_antes.png` e `planos/folhas_depois.png`.
2. **`evo_objetos::feira` (`d08df2e2b`): era o jogo.** Sem transição, as flores da frente nunca apareciam: a camada da frente do lugar anterior só era trocada na fala seguinte, e a troca levava as flores. O defeito existe desde `6b3bfcab2`. O teste passou a acusar em `85dec45fa`, que tirou a fala sobre preto da abertura e fez o teste partir do quarto, que tem camada da frente. Com transições ligadas, a fusão já evitava o problema. A correção, em `objeto_foco`, vale para todas as cenas com objeto próximo. 4/4 (antes 2/4).
3. **`terraco_diurno` às 18h (`802cb5900`): mudança de propósito.** `4990b207a` diz no título que combina a luz do terraço com a hora do relógio e usa `sol_baixo()`, de 17:30 a 19:00, como a regra fixada. Os dois casos esperam "poente". 10/10.

O item 4 (`camera25d::rollback`) ficou com a coordenação.

Suítes sobre a junção: evo_abertos (todos os casos), evo_lugares 27, evo_revisao 30, evo_mercado 31, evo_gestos 7, evo_objetos 4, terraco_diurno 10, localidades_cenarios 25, planos_g2 35, cenario_frente 4, escritorios_profundidade 2 e lint limpo. Parte delas rodou antes da última junção, que só trouxe o guia, o autopiloto e textos do menu.

**Repasse à frente da luz:** `conferir_fundos::registros_do_jogo` reprova: `transicao_elevador` e `transicao_elevador_noite` entraram em LUZ_PLANOS e SOMBRA_PLANOS (`5ba7e2369`, `7ac8f8b0b`) sem imagem, vida_lugares e som. Já está na `evo/junta`; este ramo não muda esses arquivos.

`vida_retorno` (254 interiores): todos passam, em três rodadas que somam a lista (129 + 62 + 63). Ao dividir com RW_PARTE, apague antes o `vida_lugares.rpyc` da cópia: a divisão fica gravada na compilação.

Cópias de teste, saves e capturas apagados; as imagens de prova ficam em `planos/`.
