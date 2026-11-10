# Revisão do elenco e companhia animal

Documento de trabalho de 10/11/2026. Todos os novos personagens, figurinos e encontros continuam propostas; nenhum runtime é alterado nesta revisão.

TodoWrite não está disponível. Acompanhamento equivalente:

1. Concluído: descrições de Malu alinhadas no caderno e nos planos; Pingo incluído como companhia opcional de Bento, sem item ou adoção automática.
2. Concluído: seis artes revisadas recebidas, comparação de transparência e gato preto com escolha de nome integrados ao caderno. Procedência final sob responsabilidade do agente de arte.
3. Concluído: sugestões, nome próprio por Enter, limite de 24 caracteres, vazio com mensagem, texto literal sem interpretar HTML, reinício e descarte ao recarregar conferidos em 390 px.
4. Concluído: seis NPCs conferidos em claro/escuro e conjunto no celular, testes registrados e fontes entregues ao coordenador.

## Direção aprovada

Manter o nome Malu e representar um homem branco com roupa esportiva. Harmonizar os seis NPCs com as proporções do elenco existente. Joice mantém cabelo preto e identidade; remover halo nas três imagens novas. Os agentes de arte preservam os estudos anteriores e a procedência.

Pingo é o cachorro vira-lata caramelo de Bento, já acolhido e cuidado por ele. Sua presença em um encontro de orientação é opcional, com espaço para repousar e sem prometer adoção. O protagonista pode observar de longe, conversar sobre água ou pedir autorização para uma foto; Bento acompanha e pode preferir outro momento. Nenhuma dessas ações coloca um animal na mochila ou concede pontos de amizade automaticamente.

O gato preto aparece em outro lugar: jardim do prédio de Joice. Ela já o conhece e há pessoas que cuidam dele. Protagonista e Joice podem escolher juntos um apelido, sem definir propriedade ou adoção. O caderno oferece Nori, Café e Eclipse, ou nome próprio de até 24 caracteres, aplicado como texto simples. Reiniciar ou recarregar apaga a escolha; não há gravação de savegame nem publicação. É um encontro complementar às propostas existentes, sem transformar o pacote em 15 missões obrigatórias.

Na implementação futura, diálogos de retorno, mensagens de Joice e lembranças devem consultar o apelido realmente escolhido. Sem nome combinado, usar “o gato do jardim”, sem preencher um nome padrão. A persistência pertence à futura integração com o estado da partida; a demonstração HTML não a implementa.

## Apresentação

Reutilizar a tipografia, cores e cartões do caderno. Acrescentar Pingo junto à proposta animal, com imagem conceitual e contexto narrativo. Uma comparação dobrável sobre fundo claro e escuro permite observar as bordas das imagens de Joice; não afirmar correção só porque o PNG possui alpha. As cenas clicáveis permanecem simulações locais, sem saves ou efeito na campanha.

## Aceite

Descrições e pronomes de Malu coerentes no HTML, JavaScript e planos. Imagens novas identificadas como conceitos e referências antigas como históricas. Joice revisada conferida sobre claro/escuro; demais proporções revisadas pelos agentes de arte. Pingo nunca é prêmio, item ou atalho de adoção. Teclado, links e composição em 1440 px e 390 px continuam utilizáveis.

## Verificações realizadas

`node --check docs/catalogo/sidequests.js` e `git diff --check` passaram. Playwright em contexto isolado verificou 1440 × 1000 e 390 × 844: 31 links locais responderam, imagens carregaram, sem âncoras ausentes, IDs duplicados, erro JavaScript ou rolagem horizontal da página.

As três imagens de Joice foram observadas no próprio HTML sobre `#f7f8f6` e `#17212b`: cabelo preto, bordas limpas e roupas/chinelos/bolha preservados. Pingo foi observado no cenário com Bento, no cartão claro e sobre escuro, em desktop e celular. O gato foi observado no cartão e na composição responsiva. As provas permanentes de revisão visual e a procedência pertencem às pastas das artes.

Após receber os seis PNGs finais, o grupo foi conferido no HTML sobre claro e `#17212b`, com imagens a 550 px. Malu e Bento também foram observados sobre preto puro a 800 px, sem brilho claro amplo aparente. Corpo inteiro e margens preservados; Malu aparece como homem branco de roupa esportiva. A revisão em 390 px não mostrou texto excedendo a largura dos cartões nem rolagem horizontal da página. As imagens continuam conceitos, sem integração ao runtime.

O teste de nome conferiu Café, nome próprio por Enter, entrada literal `<b>Lua</b>` sem criar elementos HTML, limite de 24 caracteres, erro de vazio, reinício e descarte ao recarregar. A alternância claro/escuro e a inspeção de Pingo funcionaram por teclado; pedir foto respeitou a resposta de Bento e deixar descansar não criou item ou prêmio. As verificações são do caderno documental, não do jogo.
