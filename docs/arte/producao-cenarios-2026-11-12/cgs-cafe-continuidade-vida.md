# J2 — continuidade com café abastecido

Entrega estável de 12/11/2026: `game/images/cgs/j2_cafe.png` e `j2_cafe_noite.png`, ambas 1672×941. Duas edições localizadas via image_gen, usando cada CG original e o BG chuvoso correspondente. Originais imediatamente anteriores em `cgs-cafe-continuidade-vida-originais/`; prompts, referências, hashes e saídas nativas em `cgs-cafe-continuidade-vida.json`.

## Alteração e comparação

O fundo esquerdo agora apresenta vitrine com pães de queijo/croissants e fatias de bolo, louça nas prateleiras, jarras e gravura botânica, jarra metálica/panos de serviço. O mesmo atendente discreto dos BGs aparece atrás do balcão, parcialmente oculto pela máquina; essa área é visível nesta câmera. Não foi acrescentado reflexo dele nem outra pessoa. A máquina foi discretamente compactada para acomodar o serviço, seguindo o BG final.

Nas duas inspeções, Joice conserva identidade, cabelo preto cacheado, expressão, roupa mostarda, acessórios, mãos/gesto e proporções aprovadas. Mesa, cadeira, açucareiro e xícara com vapor continuam na composição; o único reflexo humano na janela é o de Joice já existente. A diurna conserva chuva e luz externa clara; a noturna conserva chuva, exterior escuro e reflexos dos postes. A revisão é visual: não se afirma igualdade pixel a pixel após geração.

## Recorte do jogo

O registro `game/data/cgs.rpy` usa `cg_cobrir`, com `fit="cover"` em1920×1080. Ambas foram renderizadas para inspeção nesse canvas com escala uniforme e centralização, sem alterar os PNGs ativos. As duas prévias foram abertas e vistas: cabelo/rosto, reflexo, objetos sobre a mesa e atendimento permanecem dentro do quadro. A proporção nativa1672×941 difere tão pouco de16:9 que o corte vertical total é inferior a1 pixel nativo.

As prévias foram temporárias em `X:/dev-tmp/Requirements-Whisper/j2-continuidade-vida/` e removidas após a inspeção. Isso valida o recorte de imagem, não execução do jogo ou sobreposição da caixa de diálogo; SDK não foi executado.

- [x] CGs originais e BGs finais vistos antes das edições.
- [x] Joice, objetos e reflexão comparados visualmente nas duas saídas.
- [x] Prévias fit-cover1920×1080 inspecionadas.
- [x] Dois PNGs decodificados e hashes iguais aos nativos.
- [x] Originais, hashes e prompts preservados; lote sem mutação restante.
- [ ] QA com interface no jogo, se necessário: integrador.

Não foram alterados BGs, roteiro, runtime, HTML, áudio ou outras CGs. Sem SDK ou commits. Este lote resolve a diferença de cenário registrada em `correcao-vida-cafes.md` sem recriar o evento narrativo.
