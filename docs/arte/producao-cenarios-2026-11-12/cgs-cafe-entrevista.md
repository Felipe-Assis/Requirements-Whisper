# CGs café e entrevista — 2026-11-12

Entrega: `game/images/cgs/j2_cafe.png`, `j2_cafe_noite.png` e `u2.png`. Geradas com image_gen; bytes nativos preservados. Originais anteriores em `originais-cgs-cafe-entrevista/`. Prompts, fontes e hashes no JSON adjacente. Nenhuma alteração em runtime, áudio ou HTML; nenhum SDK ou commit executado.

## Correspondência narrativa e espacial

| CG | Consumidor | Correspondência |
|---|---|---|
| j2_cafe | foto_joice, preparar, local café, antes das 18h | Chuva difusa, café de esquina: balcão esquerdo, porta central, janela verde direita, mesa redonda e cadeira junto à janela |
| j2_cafe_noite | mesmo trecho, a partir das 18h | Mesmo enquadramento e pose; rua escura, postes e luminárias, chuva e reflexos próprios |
| u2 | st_05_entrevista, relato de gasto duplicado, cerca de 14h20 | Sala de reunião do Casarão: janela verde arqueada direita, mesa de vidro, cadeiras azuis, quadros e planta |

J2 conserva cabelo preto, rosto, proporções adultas, vestido mostarda, cinto claro, brincos, colar, unhas e mãos no colo; xícara, pires e açucareiro permanecem. É a escolha de cadeira/reflexo antes das fotos, sem selecionar ou publicar retrato. O reflexo não representa outra pessoa. A variante noturna foi alinhada ao integrador ctx_025ed6959295 após confirmação de consumidor depois das 18h; não implica chuva universal nem chuva em retorno/continuidade.

U2 conserva Tainá ouvindo com mão no queixo, Bia explicando com palma aberta e celular na outra mão, CEO de braços cruzados, roupas e acessórios, caderno laranja, mochila, garrafa lateral e chaveiro de boto. Copos e roteiro impresso correspondem à abertura da cena. Não há nova pessoa nem flashback de ônibus. A câmera vê a traseira do celular: não há superfície de tela para inserir dashboard ou afirmar correção do app; papel tem traços sem texto legível.

## QA visual e integração

Todas as referências foram vistas antes da geração e cada resultado inspecionado visualmente. Geometria e materiais aprovados para integração: janela/mesa distinguem os locais, vidro e cerâmica têm reflexos próprios, tecido tem textura e iluminação combina fontes quentes e frias sem filtro global. J2 diurna é nublada e escura pela chuva; usar a variante própria à noite.

CGs nativas 1672×941, próximas a 16:9. Em J2, rosto está aproximadamente em x1100–1310/y160–340 e mãos em x1115–1215/y640–700; caixa expandida pode ocultar mãos/parte inferior do vestido. Mesa/xícara ocupa x480–1055/y530–700. U2 mantém rostos entre y285–440 e gestos até y660; caderno/roteiro/copos ficam entre y625–760 e podem ser parcialmente cobertos pela caixa de diálogo. Não mover braços ou duplicar objetos em overlays; revisar oclusão no motor. Não foi feito teste de runtime nesta ownership.

Checklist: roteiro e referências conferidos; originais preservados; âncoras geradas e inspecionadas antes das variantes; hashes e dimensões verificados; integração e QA no motor ficam com integrador.
