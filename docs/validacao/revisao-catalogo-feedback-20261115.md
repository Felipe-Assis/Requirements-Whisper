# Revisão explícita do contrato do catálogo — 15/11/2026

As 13 divergências correspondem às mudanças intencionais listadas abaixo, já integradas na main. Esta revisão registra os hashes atuais sem alterar os originais, manifestos históricos ou regras do verificador. Revisões anteriores permanecem em previous_reviews.

A coordenação conferiu o diff dos consumidores e amostras reais de Otávio, Edson, garrafa vazia e terraço dia/noite/festa; os contratos de procedência, testes Python e ensaios SDK estão nos relatórios próprios. Não houve inspeção humana de todas as poses em toda a campanha nem escuta de som. Imagens de teste e cenas preparadas não provam todos os percursos.

Evidências: docs/arte/otavio-barba-cheia-20261115/; docs/arte/edson-revisao-20261115/; docs/arte/terraco-diurno-20261115/; docs/validacao/celular-feedback-20261115/. Aprovações e propostas: docs/reviews/2026-11-15-feedback-paralelo-startup.md e imagens anexas.

| Fonte | Hash revisado anterior | Hash atual aceito |
|---|---|---|
| game/data/backgrounds.rpy | 4989381d6b0e54ca2e8d9fb11e3179079488d16fe6340cdc229cf88e68f9250d | ab9250cd9280662e840ba47934c83c0ed150178594c69dda8ddaea9b48e8d46b |
| game/data/intermissoes_startup.rpy | 66787e150dd13c97fe81145864a29f9610b7efc3470fb7583154ee7595344e50 | 5b1018d83727601f29ae334f50d5b4cae82c5ccee04b7656a9f61f4029c75db6 |
| game/data/items.rpy | 8f3984d86bbca44bd0f6023101ad88cc5d5d95909a1369874a037384734ef499 | 72f7adbbb7779d8fce1682789a983ccfa09dd62dd92cc2a499164b3e5e7e89aa |
| game/story/intermissoes/startup/mentoria.rpy | dff48b47552bd985f26a1242bad334aac927f7d111161054dcec6a493358e144 | 92ddd15f91b31cfd058c3053c7fac096c9c15664f912d089cd3c1ad56f57fe52 |
| game/images/characters/st_techlead/neutral.png | 3225880b9d7b24ae8326426b36028696fcb3c78c90c71a0b6cc9885b6308e367 | acf19761a2b178971d2923cfac5429a706f13b267d0e9f46f25a3ac09d1e9f44 |
| game/images/characters/st_techlead/thinking.png | 01260d41a3d3bbacb76a817931f604a67d6345d9bf60bfaa48d676f6a07a5a7d | 2690288a2295879d320b3b651423a2bb2c82200d15d1716e58b5ad52f76eb3ce |
| game/images/characters/st_techlead/serious.png | 0c1e560158c1ff6bcac81c1c57fb24c7812555af41af72f40071accdc1ab62aa | d03a8fd8517a356dd57a44a3f6ed3a95c6bf2534314f176a226846d53dc586dd |
| game/images/characters/st_techlead/portrait.png | 049252e01f21108afbc4b92352008812d511770e3107d375f9da89ab2eeb6aa0 | ab1141f6a20bc61ac578b14d9ad84b38cdabb2963da61787cf42d1d95dcda952 |
| game/images/evolucao/figurinos/st_techlead_retorno.png | 5612b574b7387833fd8667eb16a3974ee406621ecb366660803c88cde133be24 | 3d890092ebeb9859f31e9cbb1eba47201db589d37b7d872aadb11fefa847c82a |
| game/images/characters/co_solicitante/neutral.png | baf9286df519cab48096de1736d27f7b646428b8225e95eac5807f32707f1eb2 | 7461131ff46b4b34ebe9c1496605cd5009bdd15d518c74dc1cd67f72a9746ae1 |
| game/images/characters/co_solicitante/thinking.png | f055305029c98e8cd8c9ee83a7be484c2e3c41cf0fcb8b330bfc6c8d1b3d8208 | a041e4d86df1ddde7c3ee76764366a6e75c04d8234dd66251efd0196cbeb28f5 |
| game/images/characters/co_solicitante/portrait.png | 1cac72e165b202cc42ce49684861cada0570402831be26f207b5303cb7f35d1f | 4434c4d6fa3aee5a9e845e0ee7463a62a7e2406945c480fb5ca7da5e43d2f08e |
| game/images/evolucao/figurinos/co_solicitante_retorno.png | dc5bd9e1e36f37a8c9a558fcfe6e5018a7720fc22701642db75371baf9a1b447 | 72b4d75e24a12d15305b2620be4ce3bfa1fae37b4de6c693f55fef9f2f631c6e |

Justificativas por grupo:

- Terraço diurno: d08fe29; aliases e horário, preservando festa noturna.
- Garrafa: a2d8c80; imagens cheia/vazia consultam o estado binário existente.
- Celular: 6a408f7; entrada da mensagem com identificador string, sem mudar a fala.
- Otávio: a14a381; barba cheia aprovada, mesma identidade, expressões e figurinos.
- Edson: a2d8c80; proposta 2 aprovada, identidade visual e objetos preservados.
