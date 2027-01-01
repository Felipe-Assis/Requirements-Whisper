# Consulta do jogo e preservação

Para consultar as interfaces, atividades e capturas de execução atuais, abra [Catálogo das interações](interacoes.html). A página agrega os guias especializados abaixo e separa capturas verificadas de conteúdos documentados ou pendentes.

Para conhecer o jogo atual, abra [integral.html](integral.html). O [guia de consulta](INTEGRAL-LEIA-ME.md) apresenta os capítulos e a manutenção.

As seções abaixo descrevem o contrato de preservação do catálogo original. Abra `index.html` para consultar essa referência histórica. Não precisa de servidor, instalação ou conexão. Mantenha esta pasta dentro do repositório: as imagens usam caminhos relativos para `game/images/`. O catálogo não envia mensagens ao backend do jogo nem altera saves.

## Fonte da referência histórica

Esta apresentação documenta o jogo completo em `GitHub/Renpy Projects/Requirements-Whisper`, baseline `d6b9403` de 2 de novembro de 2026. O autor confirmou essa cópia como base de evolução em 9 de novembro.

O checkout `GitHub/Requirements-Whisper` tinha um histórico antigo e recebeu uma prévia diferente: Laboratório, Gastos e Chamados. Isso não preservou as histórias Saúde, Startup e Corporativo. Não mesclar essa prévia inteira nem substituir a abertura ou o mapa por seus hubs. Avaliar as melhorias individualmente e portá-las para os sistemas existentes.

O catálogo distingue artes existentes, comportamento localizado no código, demonstrações HTML e propostas ainda não integradas. Um mockup não comprova que o fluxo rodou no Ren'Py. Poses, expressões e aliases não comprovam roupas alternativas.

## Conteúdo e evidências

- `index.html`, `catalogo.css`, `catalogo.js`: apresentação e interações documentais.
- `oficinas.html`, `oficinas.css`, `oficinas.js`: mockups interativos das propostas para Saúde, Startup e Corporativo. Estado apenas em memória, sem integração com o jogo.
- `visual-manifest.json`: retrato histórico de personagens, poses, aliases, fundos, transições, mapa e objetos do original, com fontes, dimensões e hashes.
- `map-manifest.json`: retrato histórico dos lugares, bairros, trajetos, custos, agendas e sublocais por rota/semana do original.
- `data.js`: os mesmos dois manifestos carregáveis por `file://`, sem `fetch`.
- `preservation-contract.json`: sentinelas estáticas e pares explícitos de fontes originais/revisadas em `reviewed_source_changes`.
- `evolucao.html`, `evolucao.css`, `evolucao.js`: apresentação da integração que documenta, com capturas e arquivos novos; não substitui os manifestos do original.
- [Comparação das fontes](../recuperacao/RECUPERACAO-FONTES.md), [mapa e intermissões](../recuperacao/RECUPERACAO-MAPA.md) e [mecânicas, histórias e elenco](../recuperacao/RECUPERACAO-MECANICAS.md): auditoria detalhada.
- [Plano das três rotas](../plans/2026-11-09-integracao-tres-rotas.md) e [plano de arte e mundo](../plans/2026-11-09-integracao-arte-mundo.md): registros de planejamento; o estado atual está no guia e no código.
- [Verificação desta entrega](VERIFICACAO.md): resultados, correções e limites da revisão.

## Atualização sem apagar a referência

1. Confirmar a raiz do projeto e os commits de `main` e do remoto. A raiz correta contém `game/script.rpy` e `game/data/mapa_cidade.rpy`.
2. Comparar a mudança com a abertura, as três rotas, o mapa, a mochila e as conversas. Registrar explicitamente qualquer alteração de contrato; não mudar o documento só para justificar uma regressão.
3. Preservar `visual-manifest.json`, `map-manifest.json` e seu espelho `data.js` como referência do original. Documentar a evolução em separado. Para uma fonte intencionalmente alterada, inspecionar o diff e registrar no contrato seu hash original, o hash revisado, a justificativa e o documento de revisão. Não atualizar hashes apenas para apagar um alerta.
4. Executar `python tools/check_catalog_preservation.py` na raiz. O verificador aponta ausências e divergências; não corrige nem aprova mudanças automaticamente.
5. Abrir o HTML, conferir teclado, largura estreita, mapa, elenco, imagens e demonstrações. Se houver mudança no jogo, executar também o lint e os percursos no motor com saves isolados. Não usar o teste do documento como substituto do teste do jogo.
6. Registrar resultado e limitações, revisar as diferenças e integrar na main local. Não apagar a versão anterior antes de preservar o que ainda precisa ser comparado.

## Percursos que a revisão deve preservar

- Novo jogo abre o quarto, apresenta o personagem e os itens; a vaga escolhida leva à rota correspondente.
- A mochila permanece como objeto visual à esquerda; hover/foco e clique têm papéis distintos.
- O celular abre a tela inicial. Contatos aparece como Ligações no Corporativo. Quem está indisponível só permite reler conversas salvas.
- O mapa mantém lugares, NPCs, atividades e agendas semanais. Visitar um lugar não reinicia a história da rota.
- Deslocamento, atividade, energia e relógio têm efeitos coerentes; ônibus e metrô continuam reconhecíveis.
- Os registros e decisões do projeto reaparecem no notebook e influenciam retornos, avaliação e finais.
- Movimento reduzido, leitura, teclado, salvar/carregar e retorno de chat continuam utilizáveis.

O verificador cobre apenas parte desses contratos. Diversão, ritmo, naturalidade e qualidade visual continuam exigindo avaliação humana.

## Como a revisão de fontes é conferida

Rode `python tools/check_catalog_preservation.py --changes` para listar só os
arquivos rastreados que diferem de `reviewed_commit`, com o último commit de
cada um ou a indicação `sem commit`. A lista cobre fontes, imagens e outros
recursos do contrato, inclusive referências literais de mídia, e os manifestos.
Sem diferenças, a saída fica vazia. Para verificar as regras e os hashes,
rode o comando sem a opção. Depois de conferir o conjunto, registre o SHA
completo da versão examinada em `reviewed_commit`. Mantenha `baseline_commit`
como referência do original. Veja as revisões de [31/12](revisao-2026-12-31.md) e de [01/01](revisao-2027-01-01.md).

Cada entrada de `reviewed_source_changes` usa o caminho completo da fonte e os campos `original_sha256`, `reviewed_sha256`, `justification` e `review_document`. A fonte precisa fazer parte de `source_files`; o documento precisa existir em `docs/`. Quando um manifesto histórico cita essa fonte com hash, `original_sha256` precisa corresponder exatamente ao valor histórico. Os hashes dos arquivos são calculados sobre os bytes, inclusive as quebras de linha: o original catalogado usa CRLF.

O arquivo original continua válido. A evolução só é aceita se corresponder ao hash revisado documentado. Uma terceira versão retorna `source.review_drift`, resultado `REVIEW` e saída 2, até passar por outra revisão explícita. Metadados de revisão inválidos e mídias ausentes produzem `FAIL`, saída 1. Sucesso estático retorna `PASS`, saída 0. O comando não grava nem corrige contrato ou manifestos.

Imagens e áudios citados literalmente pelas fontes do contrato são conferidos por existência, inclusive quando são novos e ainda não pertencem ao manifesto histórico. A lista `assets` também fixa os hashes das 19 artes aprovadas em `game/images/evolucao/`, além dos assets originais. As fontes das camadas e figurinos fazem parte de `source_files`. Isso não resolve todos os nomes construídos em runtime; a proveniência e os testes do motor continuam necessários. A [revisão da preservação](../validacao/integracao-preservacao.md) registra as mudanças aceitas nesta integração.
