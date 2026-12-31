# Frente Encaixe 2: o que a caixa de fala escondia

Com a opção Só o texto, a parte de baixo das cenas fica à mostra. Corrija cada caso, olhando antes e depois, com caixa e sem caixa, normal e Texto maior. Fotos em `X:/dev-tmp/requirements-whisper/evolucao/provas/caixa/defeitos/`.

1. `st_02_reuniao_ciclo.rpy:33` a `137`: o corpo do Otávio sentado termina num corte reto. É o mais visível. Precisa das pernas ou de um apoio desenhado que as cubra com motivo.
2. `st_15_gestao.rpy:46`, `107` a `140`: a perna de Lorena e Davi termina em ponta ao lado da mesa.
3. `st_16b_duas_noites.rpy:66`, `71`, `155`: o corpo do Otávio acaba na quina da mesa.
4. `st_01_chegada.rpy:99`, `126` e `st_16_codificacao.rpy:37`: a mesa some enquanto o aplicativo está na tela.
5. `st_14_comemoracao.rpy:36`: os pés da Tainá encostam na mesinha.
6. `co_18_implantacao_avaliacao.rpy:332` a `393`: pessoas grandes demais para a entrada da torre.
7. Texto e cena não combinam: Rayane "sentada na mureta" em pé (`convivencia.rpy:529`), Dra. Michelle "no computador" em pé (`intermissoes/saude/s04.rpy:150`), Rosângela "não levanta da cadeira" em pé (`intermissoes/corporativo/s02.rpy:114`). Prefira acertar a pose; mude a frase só se a pose não existir e a frase nova soar bem.
8. `st_vidro_coluna`, em `planos_startup.rpy`: o título branco "Consentimento" aparece cortado. Veja se ainda acontece.
9. Depois dos nove, percorra as três rotas em Só o texto e procure outros cortes. Conserte os claros e liste os duvidosos.

As linhas são de 30/12 e podem ter andado. Arte nova só completa a que existe: mesma pose, proporção, traço e roupa. Âncora, sombra dos pés e boca acompanham. Cada texto mudado mantém o `id` da tradução.

**Reservados:** poses, posições, escalas e âncoras nessas cenas, `planos_startup.rpy` e imagens novas. As falas são das frentes 3A, 3B e 3C, que vão trabalhar nos mesmos arquivos: mude só a linha necessária e faça um commit por caso.

**Suítes:** `evo_caixa`, `evo_sombra`, `evo_sombra_fluxo`, `evo_quadro`, `evo_cenas`, `rotas`, `rostos_vivos` e `tools.test_sombra_solas`. Entregue uma folha antes e depois por caso. Astra 6.3 faz, Opus 5.6 revisa.
