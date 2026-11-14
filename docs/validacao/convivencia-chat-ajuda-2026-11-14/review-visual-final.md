# Revisão visual independente — 14/11/2026

Parecer: **arte aprovada visualmente, sem falha bloqueante encontrada**. Há uma correção documental pequena no inventário de presença de `c2`; o PNG conserva os personagens visíveis e não precisa ser regenerado por esse motivo.

## Cobertura

Leitura da seção 3 do desenho aprovado, do relatório de produção (`task-3-report.md`, também disponível em `docs/arte/convivencia-2026-11-14/relatorio-final.md`) e dos registros de presença. Inspeção por `view_image` das quinze folhas de `docs/arte/convivencia-2026-11-14/qa/`: seis de sprites completos, seis de rostos, retratos, prova circular e CGs/fotografia. As folhas cobrem os 66 sprites, oito retratos, nove CGs e a fotografia narrativa.

Conferência adicional dos arquivos ativos `characters/helena/neutral.png`, `characters/st_ceo/portrait.png`, `cgs/u2.png`, `cgs/c2.png`, `cgs/c3.png`, `cgs/favor_mostra.png`, `cgs/favor_prova.png`, `cgs/favor_feira.png` e `cgs/favor_varal_chuva_noite.png` para resolver detalhes pequenos de olhos e identidade.

Capturas SDK vistas: `convivencia_nina_maior.png`, `chat_roteiro_startup_maior.png`, `contatos_completos_corporativo_maior.png` e `ajuda_granago_pergunta_aberta_maior.png`, em `sdk/capturas/integracao/` da pasta desta execução.

## Resultado por identidade

- Nina: pele retinta constante nas seis poses e no retrato, afro preto grande e muito volumoso, brincos visíveis, mesma leitura jovem e mesmos dois figurinos. O rosto continua reconhecível na cena do café; o menu de escolhas se sobrepõe à parte alta do sprite conforme a composição da tela, sem cortar o arquivo ou descaracterizá-la.
- Iara: pele clara, cabelo escuro comprido, argolas e figurinos coerentes entre poses/retrato e varal dia/noite.
- Ademar: cabelos e bigode grisalhos, pescoço e rosto com leitura de senhor idoso; desenho simples sem micro-rugas. Reconhecível entre roupa base/alternativa, retrato e fotografia sépia.
- Nair: pele clara, olhos azuis, cabelo grisalho cacheado e expressão meiga; mantém idade e corpo nas poses, retrato e feira dia/noite.
- Rosângela: olhos verdes coerentes nas poses e no retrato; cabelo, fones, acessórios e figurinos preservam a identidade.
- Rafa: cabelo preto e solto/despenteado nas duas roupas; leitura doméstica e identidade constantes.
- Vinícius: olhos cinza confirmados no retrato em tamanho próprio; corte ondulado mais arrumado, identidade e roupa coerentes nas poses e em `u2`.
- Ítalo: cachos curtos com laterais baixas, corpo esguio e mochila constantes nas seis poses.
- Helena: olhos cinza confirmados no sprite original em tamanho próprio e em `favor_mostra`/`favor_prova`; cabelo prateado, óculos amarelos, brincos e roupas coerentes.
- Dora: olhos verdes e mecha grisalha constantes nas poses/retrato e varal; preserva maturidade e identidade.
- Ingrid: olhos azuis nas poses/retrato e `c2`/`c3`; cabelo curto claro, corpo, roupas e acessórios coerentes.

Não observei troca indevida de figurino, idade ou corpo entre variantes, membros fundidos que prejudiquem a leitura, fundo opaco em sprites/retratos, recorte importante da figura ou mudança incoerente de horário entre CGs. O tratamento de cor quente nas CGs não foi confundido com uma mudança de identidade.

## Achado concreto: identificação documental incorreta em c2 — baixo

Arquivos: `docs/arte/convivencia-2026-11-14/cgs-revisao-presenca.json` (entrada `game/images/cgs/c2.png`) e `docs/arte/convivencia-2026-11-14/cgs-tarefas.json` (tarefa `cg_c2`).

O registro chama a pessoa ao centro-esquerda, de cabelo escuro e fones, de Rosângela (`co_supervisora`). A figura efetivamente desenhada em `game/images/cgs/c2.png` é Kauã: cabelo preso, barba curta, fones e moletom oliva, iguais ao retrato de Kauã visível na captura SDK `contatos_completos_corporativo_maior.png`. Ingrid à direita está correta, com olhos azuis. A pessoa ao centro-esquerda está de olhos fechados e foi conservada no PNG, de modo que a identificação errada do prompt não produziu divergência visual de olhos ou substituição pela Rosângela.

Correção recomendada: acrescentar uma errata de presença identificando Kauã e registrar que `c2` depende de Ingrid. Preservar o prompt histórico tal como foi executado, com a ressalva documental ao lado. Não regenerar a imagem só por esse erro de cadastro.

## Limites e preservação

Revisão visual somente leitura dos assets e código; único arquivo escrito foi este parecer no X:. Não gerei imagens, não executei motor nem repeti testes ou hashes, não alterei fontes/PNG, não fiz commit, limpeza ou subdelegação. As folhas fornecidas permitem conferir continuidade entre as variantes atuais; este parecer não substitui a comparação binária/histórica já registrada pela produção.
