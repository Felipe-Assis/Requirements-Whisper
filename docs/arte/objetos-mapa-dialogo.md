# Objetos, cidade e moldura

A integração usa uma base de pintura com textura, contornos discretos e cores naturais. Os arquivos antigos permanecem no acervo para comparação. Não foram substituídos personagens por personagens da campanha menor.

## Seleção e adaptação

- **Laptop e celular:** artes do doador, copiadas sem alteração da imagem. Os aliases do inventário e das cenas usam os novos arquivos. Objetos têm transforms próprios: o laptop aberto apoia na escrivaninha; objetos apresentados em detalhe ficam acima do diálogo, sem usar escala/alinhamento de NPC.
- **Caderno:** a primeira escolha do doador tinha um fundo gradiente opaco. A revisão rejeitou esse recorte para sobrepor ao quarto. Foi gerado um novo caderno fechado com capa azul-petróleo, textura e marcadores; os quatro cantos são transparentes.
- **Garrafa e caneta:** novas ilustrações feitas pelo gerador do Codex. A garrafa mantém a identidade azul do objeto anterior. A caneta ainda tem uma leve aura pintada; é usada no inventário e na apresentação em detalhe, não como objeto apoiado no cenário.
- **Moldura:** arte do doador, com recorte e bordas ajustados em `Frame` no motor. As margens não foram copiadas da campanha: nome e fala têm posições próprias, a caixa reserva 42 px para o menu rápido, e escolhas/artefatos deixam essa mesma reserva. O menu rápido ganhou fundo legível.
- **Cidade:** manhã preserva a base original. Tarde e noite são novas edições de iluminação da mesma composição. Os prédios em camadas recebem tonalização correspondente; marcadores e balões mantêm contraste. O seletor do atlas permite comparar as três artes, sem simular a agenda de uma partida.
- **Reflexão:** as três primeiras voltas para casa mostram um caderno de campo apenas com registros já descobertos. A tela sai antes da conversa seguinte. A encenação adicional de documentos e reações está descrita em `../validacao/revisao-visual-novel.md`.

Fontes, arquivos finais e SHA-256: [objetos-mapa-proveniencia.json](objetos-mapa-proveniencia.json). Artes são geradas/reaproveitadas; efeitos de escala, enquadramento e destaque são feitos pelo Ren’Py. Nenhuma imagem foi recortada ou retocada com Python.

## Conferência

`inspecao_arte` produz capturas da moldura normal/maior, objetos, campus e mapa às 9h, 15h e 20h. A inspeção encontrou e corrigiu a sobreposição de 22 px das escolhas, de 12 px dos artefatos no texto maior, e o enquadramento do laptop. Capturas de fixtures não são uma nova abertura: os testes configuram os estados necessários; o percurso completo continua começando no quarto.

Limites: os aliases antigos de notebook aberto/fechado compartilham a nova arte aberta no inventário. A coleta inicial continua usando o objeto fechado próprio na mesa. As roupas alternativas novas têm uma pose por ocasião; não representam um novo conjunto completo de emoções.
