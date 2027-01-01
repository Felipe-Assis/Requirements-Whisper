# A ladeira com vento, mar e luz

Branch `evo/ar-ladeira`, modelo Claude Opus 5.6, esforço alto. Brief em `docs/evolucao-2026-12-28/achados/auditoria-final/pedidos/ar-ladeira.md`.

## O que mudou

- **Largo e escada** (`91f22e5d`, `5805d015`, `e273d81a`, `1807ef3b`): vento na copa, no varal e no toldo, nuvens, pipa no ar com a linha presa à mão, pétalas e folhas. De vez em quando vem uma rajada; à noite a lâmpada da birosca falha e uma janela do morro se apaga e volta.
- **Laje, janela, balcão e chão de giz** (`174ddf0b`): mar com barco, aves, cortina, roupa e sombra da copa.
- **Chegada** (`152d15dc`): as letras falsas eram o cobogó de uma varanda escondida atrás do muro. Virou mureta lisa nas três luzes. Saíram também os restos colados atrás das flores.
- **Laje com a câmera** (`72bd4fa4`): casa e chão continuam atrás da mureta, sem cerca repetida nem tira azul.
- **Visita pelo mapa** (`852f7465`, `e451032d`, `553de50b`): o largo e a praia ficavam parados na revisita e no painel, porque o mapa usava a imagem registrada, que é parada para a miniatura e a foto. Agora `im_mostrar_local`, o painel e a troca de luz usam a composição viva. A luz dourada do largo passou a valer também quando o tempo corre com a pessoa lá.
- **Sala do Pontes** (`f1a7acd1`): retirei o meu vento. A tabela de lugares já anima essas vistas, e o meu somava um segundo vento e deslocava o enquadramento de dia.

## Provas

- **Janelas do morro** (`5999516b`): o teste lê o número de cada janela na máscara. As quatro escurecem: 133→43, 143→51, 149→58 e 127→53.
- **Mapa inteiro** (`game/tests/mapa_vivo.rpy`): cada lugar que o mapa abre nas três rotas e oito semanas, às 9h, 14h, 17h45 e 20h, medido na história, na visita e no painel. Foram 174 medidas e nenhum lugar vivo na história fica parado na visita ou no painel. O largo muda de 3.147 a 4.031 pontos na visita e de 1.110 a 2.775 no painel; a praia, 3.786 e 2.109 ou mais.
  Antes do conserto, às 9h, estavam parados no mapa: largo, praia, entrada do Pontes, praça, orla, frente da empresa e fachada do Instituto. Os cinco últimos foram resolvidos por `evo/abertos`.
- **Troca de luz** (`mapa_vivo::troca_de_luz`, `b63135ac`): largo para dourada e noite, praia para tarde. Com o conserto, 3.295, 3.791 e 3.821 pontos mudam; sem ele, zero nos três.
- **Câmera**: 33 posições extremas vistas no jogo (`extremos/`, `extremos2/`), sem sobras.
- **Cena parada**: diferença zero na composição do largo e da laje depois dos consertos de arte.
- **Suítes do jogo**: passam `ar_ladeira` 11, `evo_ladeira` 55, `prova_ladeira` 1, `evo_abertos` 78, `evo_robo` 54, `evo_cenas` 19, `evo_voltas` 39, `campeonato` 28, `evo_ligacoes` 120, `evo_lugar_chegada` 27, `evo_lugar_titulo` 17, `camera25d` 34, `evo_mar` 21, `evo_fotos` 138, `favores_portas` 52, `informacoes_cenarios` 41, `evo_movimento` 4, `audio_local` 13. `evo_ladeira`, `evo_ligacoes`, lint e custo rodaram em `743077cd`; a troca de luz, no conteúdo de `b63135ac`; as demais, em `e1a0cf95` mais a troca de luz. Entre essas versões só entraram guia, menus, sombra na calçada, piloto e testes. `conferir_fundos` passa 1 e falha 1 (item 1 dos encaixes).
- **Python**: 80 de 87 módulos passam. Os outros 7 só acusam documentos que não estão no Git: `test_catalog_preservation`, `test_catalogo_extras_manifest`, `test_harmonizacao`, `test_interiores_integracao`, `test_localizacao`, `test_revisao_rayane_italo`, `test_varal_serie`. Lint limpo.
- **Custo por quadro**: limite de 2,68 ms (1,3 vez a fachada mais pesada, 2,06). Largo 1,63 a 1,72; escada 2,59; laje 1,97 a 2,41; janela, balcão e chão de giz 0,67 a 1,17; painel aberto sobre o largo 1,68.
- **Filmes**: `filmes/`, 18 pares de antes e depois, 960x540, 5 s. Os recortes conferidos estão em `docs/evolucao-2026-12-28/achados/auditoria-final/acabamento/pontos-conferidos-ladeira.tsv`.

## Encaixes e avisos

1. `conferir_fundos` falha na junta: `transicao_elevador` e `transicao_elevador_noite` estão em `game/data/luz_planos.rpy` e `game/data/sombra_planos.rpy`, mas não têm imagem, vida nem som com esse nome. Os dois arquivos são iguais aos de `evo/junta`; não mexi.
2. `game/tests/evo_celular.rpy:1082`: as 21 combinações de `fim_da_semana` gravam `parada_resumo` com o mesmo nome. Numa pasta de capturas, 20 falham comparadas com a primeira. O nome precisa de rota e semana. Não mexi.
3. `RW_PARTE` na linha do `parameter` (`game/tests/vida_lugares.rpy`) fica gravada no `.rpyc`: rodei `1/2` com o arquivo já compilado e o motor seguiu a lista inteira. Na prova do mapa a parte é lida durante o teste.
4. Sombra junto aos pés na laje dourada: ficou com `evo/luz-gente`. A minha proposta está em `encaixe-sombra-laje.patch`.

Textos novos para tradução: nenhum.

## Pendências

- Não medi no navegador nem em máquina livre: havia até nove jogos rodando.
- `evo/junta` avançou para `85307281` (copa do Aterro e feira) depois das últimas rodadas. Entra sem conflito, mas não rodei as suítes com ela.
- Apaguei as três cópias do jogo, os saves de teste e as capturas de suíte. Ficaram em `evolucao/ar-ladeira/` os filmes, as posições extremas, os logs e os scripts de medida; podem sair quando a frente entrar na junta. O worktree espera a integração.
