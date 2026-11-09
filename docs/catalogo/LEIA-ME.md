# Catálogo visual e preservação

Abra `index.html` diretamente em um navegador. Não precisa de servidor, instalação ou conexão. Mantenha esta pasta dentro do repositório: as imagens usam caminhos relativos para `game/images/`. O catálogo não envia mensagens ao backend do jogo nem altera saves.

## Fonte correta

Esta apresentação documenta o jogo completo em `GitHub/Renpy Projects/Requirements-Whisper`, baseline `d6b9403` de 2 de novembro de 2026. O autor confirmou essa cópia como base de evolução em 9 de novembro.

O checkout `GitHub/Requirements-Whisper` tinha um histórico antigo e recebeu uma prévia diferente: Laboratório, Gastos e Chamados. Isso não preservou as histórias Saúde, Startup e Corporativo. Não mesclar essa prévia inteira nem substituir a abertura ou o mapa por seus hubs. Avaliar as melhorias individualmente e portá-las para os sistemas existentes.

O catálogo distingue artes existentes, comportamento localizado no código, demonstrações HTML e propostas ainda não integradas. Um mockup não comprova que o fluxo rodou no Ren'Py. Poses, expressões e aliases não comprovam roupas alternativas.

## Conteúdo e evidências

- `index.html`, `catalogo.css`, `catalogo.js`: apresentação e interações documentais.
- `oficinas.html`, `oficinas.css`, `oficinas.js`: mockups interativos das propostas para Saúde, Startup e Corporativo. Estado apenas em memória, sem integração com o jogo.
- `visual-manifest.json`: personagens, poses, aliases, fundos, transições, mapa e objetos, com fontes, dimensões e hashes.
- `map-manifest.json`: lugares, bairros, trajetos, custos, agendas e sublocais por rota/semana, extraídos dos dados originais.
- `data.js`: os mesmos dois manifestos carregáveis por `file://`, sem `fetch`.
- `preservation-contract.json`: sentinelas estáticas dos comportamentos que precisam continuar existindo.
- [Comparação das fontes](../recuperacao/RECUPERACAO-FONTES.md), [mapa e intermissões](../recuperacao/RECUPERACAO-MAPA.md) e [mecânicas, histórias e elenco](../recuperacao/RECUPERACAO-MECANICAS.md): auditoria detalhada.
- [Plano das três rotas](../plans/2026-11-09-integracao-tres-rotas.md) e [plano de arte e mundo](../plans/2026-11-09-integracao-arte-mundo.md): próximos trabalhos, sem confundir proposta com implementação.
- [Verificação desta entrega](VERIFICACAO.md): resultados, correções e limites da revisão.

## Atualização sem apagar a referência

1. Confirmar a raiz do projeto e os commits de `main` e do remoto. A raiz correta contém `game/script.rpy` e `game/data/mapa_cidade.rpy`.
2. Comparar a mudança com a abertura, as três rotas, o mapa, a mochila e as conversas. Registrar explicitamente qualquer alteração de contrato; não mudar o documento só para justificar uma regressão.
3. Atualizar os dados e hashes afetados nos manifestos com a arte real. Regerar `data.js` com esses mesmos objetos; não manter duas versões diferentes do catálogo.
4. Executar `python tools/check_catalog_preservation.py` na raiz. O verificador aponta ausências e divergências; não corrige nem aprova mudanças automaticamente.
5. Abrir o HTML, conferir teclado, largura estreita, mapa, elenco, imagens e demonstrações. Se houver mudança no jogo, executar também o lint e os percursos no motor com saves isolados. Não usar o teste do documento como substituto do teste do jogo.
6. Registrar resultado e limitações, revisar as diferenças e integrar na main local. Não apagar a versão anterior antes de preservar o que ainda precisa ser comparado.

## Percursos que a revisão deve preservar

- Novo jogo abre o quarto, apresenta o personagem e os itens; a vaga escolhida leva à rota correspondente.
- A mochila permanece como objeto visual à esquerda; hover/foco e clique têm papéis distintos.
- Celular abre contatos; conhecer alguém não significa que essa pessoa está disponível para conversar naquele momento.
- O mapa mantém lugares, NPCs, atividades e agendas semanais. Visitar um lugar não reinicia a história da rota.
- Deslocamento, atividade, energia e relógio têm efeitos coerentes; ônibus e metrô continuam reconhecíveis.
- Os registros e decisões do projeto reaparecem no notebook e influenciam retornos, avaliação e finais.
- Movimento reduzido, leitura, teclado, salvar/carregar e retorno de chat continuam utilizáveis.

O verificador cobre apenas parte desses contratos. Diversão, ritmo, naturalidade e qualidade visual continuam exigindo avaliação humana.
