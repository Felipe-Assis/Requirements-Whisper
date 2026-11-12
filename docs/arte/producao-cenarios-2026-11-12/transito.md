# Trânsito ativo — produção e QA, 12/11/2026

Entrega restrita aos três arquivos ativos `game/images/bg/transito_manha.png`, `transito_tarde.png` e `transito_noite.png`. Decisão: **refinar** as três bases. O legado `transito_dia.png` não foi alterado.

## Produção

Cada original foi aberto com view_image antes de gerar e preservado em `originais-transito/`. A manhã foi produzida e inspecionada primeiro; serviu como referência adicional de acabamento para tarde e noite, mantendo como alvo a imagem original de cada horário. Ferramenta: **image_gen built-in**, três chamadas e três saídas aceitas. Prompts integrais, referências, origem nativa e hashes antes/depois estão em `transito.json`.

A intervenção preserva o modelo branco/azul do ônibus, câmera em três quartos, posição das rodas, espelhos, para-brisa, carros/táxi/van, avenida com palmeiras e montanha. Melhora separação de vidro, pintura, borracha, metal e asfalto, reflexos e profundidade do interior. Nenhuma troca de geografia por orla, mar ou novo destino.

| Arquivo | Resultado inspecionado |
| --- | --- |
| transito_manha.png | Carroceria branca neutra, azul distinto do vidro, reflexos de palmeiras/céu sobre interior visível, borracha e rodas com volume, asfalto fosco e sombra de contato. |
| transito_tarde.png | Sol baixo localizado com preenchimento mais neutro nas sombras; conserva pedestres e trânsito do original, sem banho laranja uniforme. É fim de tarde, não 14h universal. |
| transito_noite.png | Conserva chuva, edifícios, postes e tráfego noturno preexistentes. Luz de cabine, faróis e postes produz reflexos localizados, água fragmentada e gotas no vidro, com interior ainda reconhecível. Não é noite seca. |

As três saídas são PNGs nativos 1536×1024, copiados byte a byte para o projeto; igualdade de SHA-256 com as saídas do gerador confirmada. Sem filtros, recortes ou pós-processamento. O original de cada variante permanece no repositório; arquivos gerenciados pelo gerador também foram preservados conforme instrução da ferramenta.

## Consumo e limites reais

Aliases declarados em `game/data/backgrounds.rpy:34–36`, via bg_cobrir. O crop central atual retém y80–944 antes de ampliar para 1920×1080: pela inspeção nativa, ônibus, rodas e destino permanecem dentro dessa faixa, mas isso não substitui QA da tela no motor com HUD e diálogo. Nenhum SDK foi iniciado.

Consumidores exatos aparecem também em `auditoria-restantes.json`. Exemplos: manhã em st_01_chegada e scene_5_preparacao_entrevista; noite nos retornos domésticos das três rotas e no ramo de scene_18_codificacao_implementacao; tarde em scene_21_avaliacao_final e st_18_lancamento.

Limites herdados e comunicados ao integrador:

- `st_18_lancamento:140–142` usa tarde junto de 14h20: preferir a manhã neutra para este horário; não tratar fim de tarde como qualquer tarde.
- `transito_noite` já contém chuva e edifícios ausentes nas bases diurnas. Não foi apagada essa diferença de geografia/clima, pois a tarefa pediu preservação. Evitar dissolução temporal alinhada e uso como noite seca universal.
- `intermissoes_corporativo.rpy:48–49` usa trânsito para **Parque do Aterro**; ônibus na avenida não é fundo de convivência no parque. Essa localidade exige fundo próprio/contextual pelo integrador, fora da ownership.
- `intermissoes_startup.rpy:26` usa a imagem para ponto do calçadão; a vista mostra trânsito, não abrigo/plataforma. Conferir intenção antes de tratá-la como destino permanente.
- `mapa_cidade.rpy:129–133` ainda registra transito_tarde para ônibus/metrô/calçada. Conferir seletor efetivo, pois as transições específicas já existem; este rastreio de dados não afirma que os três são exibidos no runtime atual.
- Painel de destino permanece incidental, com pontos/traços pouco legíveis. Não usar essas marcas geradas como nome de linha, bairro ou informação ao jogador; destino funcional pertence à UI.

A inspeção confirma melhora de acabamento, não identidade pixel a pixel: há pequenas variações de nuvens, textura, reflexos e detalhe de passageiros/condutor, sem mudança do veículo ou trajeto principal.

## Entrega e divisão de trabalho

Manifesto: `transito.json`. Auditoria complementar: `auditoria-restantes.md/json`, com alias → arquivo → localidade/prédio → cena/horário, recomendações de manter/refinar/separar e camadas contextuais. Comunicada ao integrador ctx_025ed6959295 e ao coordenador antes de qualquer produção extra.

Sem alterações em runtime, HTML, áudio, CG ou imagens das famílias auditadas; sem commits. Não foram criados temporários no C: ou no repositório além dos originais duráveis exigidos. Sem Docker e sem SDK. QA no motor, seleção de horário/clima e integração ficam com o coordenador.

TodoWrite indisponível: inspeção/rastreio, produção/QA visual e manifestos/verificação concluídos.

