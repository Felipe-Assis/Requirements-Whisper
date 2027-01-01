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
