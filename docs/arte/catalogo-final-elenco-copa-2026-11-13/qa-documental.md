# Catálogo final de elenco e Copa — 13/11

## Acompanhamento desta frente

TodoWrite indisponível. A coordenação única permanece no plano dos corpos inteiros, em andamento até o commit do coordenador.

- Concluído: leitura dos contratos e dos resultados finais; delimitação de fontes atuais e histórico.
- Concluído: matrizes, ocorrências e páginas atuais.
- Concluído: 38 testes de inventário/ocorrências; 856 arquivos/hashes, 2.925 links HTML e 83 movimentos históricos com integridade. As verificações adicionais exigem 62 provas atuais e separam as copas de cozinha do campeonato.
- Concluído: desktop 1440×1000 e mobile 390×844 nas três páginas, sem overflow horizontal; lightbox aberto por Enter, foco em Fechar e Escape devolvendo foco ao card. Capturas desktop/mobile do lightbox inspecionadas e preservadas em WebP. Páginas auxiliares inspecionadas em mobile e medidas em desktop. Nenhum erro de console observado na página de navegação.
- Concluído: determinismo dos quatro arquivos de dados/matriz; nova geração byte a byte idêntica e `build_full_catalog.py --check` aprovado.
- Concluído: lista seletiva por SHA-256; entrega ao coordenador, sem commit.

## Evidência que governa o estado

Sete corpos: 42 sprites, duas roupas por pessoa, três gestos por roupa; 121 casos/569 asserções SDK, cinco testes CPU, lint13h10 limpo. Copa: 18 sprites esportivos A/B e duas CGs finais, 28 casos/207 asserções, três checks legados/13 asserções, 82 testes CPU e lint13h42 limpo. Esses recortes não são uma campanha inteira nem audição: os testes usam áudio dummy. Os sete retratos antigos continuam preservados para apresentação sem corpo local.

O jogo contém 15 favores jogáveis. A Copa do Aterro deixou de ser proposta após autorização e implementação; os documentos de concepção e os 14 favores da campanha histórica permanecem datados. Os estudos civis rejeitados não são a roupa esportiva final.

Fontes estão congeladas no checkout sobre `619e2be`, ainda sem commit desta rodada. Manifestos dos produtores e logs/capturas originais no X são conferidos por hash. Ausência ou alteração invalida o check; captura de reação não é apresentada como captura individual de todos os gestos.

Não foram usados SDK, Docker ou WSL nesta tarefa. Arte, runtime, áudio externo e arquivos autorais estão fora da ownership documental.

## Resultado e fontes

A matriz atual contém 856 arquivos: 663 com referência estática, 108 reservas, sete arquivados e 78 com execução amostrada válida. As 62 artes desta entrega estão nesse último grupo; não se transfere aprovação aos demais arquivos. `ocorrencias-evidencias.json` acrescenta evidências sem reescrever o registro histórico de mainquests. Fontes de produção e teste, arte e captura original são revalidadas a cada geração.

`build_full_catalog.py` agora reconhece `COPA_POSES` e as pessoas da Copa; distingue os sete corpos dos antigos retratos sem corpo. `build_locality_catalog.py` associa nomes/poses e lugares exatos, sem confundir poses genéricas entre personagens. As páginas HTML são fontes mantidas diretamente; o trecho compartilhado está em `atualizacao-fragmento.html.in`. Os JS de dados são gerados, não editados manualmente. As matrizes anteriores permanecem históricas.

Os testes antigos falharam inicialmente porque esperavam apenas arquivos rastreados, nomes de personagens anteriores à Copa e ausência de corpos nos sete. As expectativas foram atualizadas com as declarações e manifestos atuais; a suíte completa passou após corrigir também o reconhecimento dos caminhos dinâmicos da Copa. Nenhum erro foi encoberto por promover referência estática a execução.

## Retenção e limites

Quatro prévias WebP pequenas são documentais: duas reduções do motor da Copa e dois lightboxes do navegador. Os originais do motor permanecem no X, com os hashes fornecidos pelos integradores. Links `file:///X:/...` são próprios para consulta local; navegadores servidos por HTTP podem bloqueá-los. Isso não autoriza mover evidência sem registrar novo caminho e hash.

Sem worktree, branch, container ou imagem Docker criados nesta frente. Nenhum arquivo de outro dono removido. Logs/checks temporários no X ficam retidos para revisão do coordenador; a aba criada para inspeção foi fechada. Não foram alterados os 63 autorais, a prévia de áudio externa ou os arquivos de limpeza do integrador Copa. A única coordenação continua em andamento no plano dos corpos até commit real do root.
