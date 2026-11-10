# GranaGo, Compasso e a cidade — 10/11/2026

Versão de jogo: **1.4.3-identidades**. Base final: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`.

## Implementado

- GranaGo substitui Trocado e a proposta intermediária Miúdo nos nomes visíveis da rota startup. Logo violeta/lima, aplicativo, Kanban, métricas, arquitetura, oficinas e prévia de Joice seguem a mesma identidade.
- Compasso substitui Farol no módulo novo da rota corporativa. Usa ameixa/cobre e composição de central de chamados. SGC permanece o sistema legado da história.
- ByeByeFumo mantém o nome e o azul clínico. Símbolo, bancada, prévia e três ilustrações de interface foram harmonizados. A tela antiga continua disponível como referência histórica.
- Dez ilustrações de produto e três ícones atuais têm procedência registrada. Originais e a tentativa Miúdo estão arquivados; não são novos estados jogáveis.
- Atlas com identidades, capturas atuais e distinção das versões anteriores. A revisão anterior de Rayane já está integrada nesta base.

## Somente planejamento

As [14 histórias da cidade](../catalogo/sidequests.html) incluem o favor pessoal de Joice, portfólio de artista, loja, academia, voluntariado e cuidado animal. Têm personagens distribuídos, propostas de locais e variantes para as três rotas. Novas missões, personagens e destinos **não foram implementados** nesta etapa.

[Memórias da cidade](../design/conquistas-cidade-proposta.md) propõe consulta pela Mochila/notebook. Também é planejamento, sem conquistas novas no runtime.

## Verificação

- `python -m unittest discover -s tools -p 'test_*.py'`: **222 testes passaram**. A tentativa anterior por nomes de módulos falhou ao importar um helper; a descoberta a partir de `tools` usa o caminho esperado e executou a suíte completa.
- Ren’Py 8.5.3: cinco suítes focais, **45 casos e 216 asserções**; mais **oito casos de captura e seis asserções**. [Relatório e capturas](identidades-produtos.md).
- Contrato: **508 verificações estáticas**, sem falha ou drift. [Revisão dos renomes](revisao-renomes-produtos.md) preserva os hashes históricos.
- Atlas e sidequests conferidos em 1440 × 1000 e 390 × 844, sem overflow horizontal ou erros JavaScript; imagens, teclado e modal verificados.
- Comparações independentes das imagens conferiram textos, valores e estados. Ilustrações geradas podem ter pequenas diferenças de escala e layout; não são reproduções pixel a pixel nem resultados calculados da partida.

Os testes foram focais no motor, não uma nova partida humana completa das três rotas. Traduções locais antigas e serviços externos não foram revalidados. Nenhum Docker foi usado. As 63 alterações preexistentes do autor na main foram preservadas por conferência de hashes antes da integração.

## Procedência

[Ícones](../arte/identidades-produtos.json), [artefatos GranaGo/Compasso](../arte/artefatos-identidades.json) e [interfaces clínicas](../arte/saude-identidade-proveniencia.json) registram prompts, fontes e hashes. Geração pelo recurso image_gen integrado, sem API externa adicional.

## Temporários

A revisão automática rejeitou a limpeza de pastas de capturas/logs com “blocked by policy”, sem motivo adicional. Não houve tentativa de contornar o bloqueio. Pastas retidas no X: `identidades-cidade-nov10-qa/ui` e `identidades-atlas-check`, sob `X:/dev-tmp/requirements-whisper`. A integração acompanha o destino do worktree separadamente.
