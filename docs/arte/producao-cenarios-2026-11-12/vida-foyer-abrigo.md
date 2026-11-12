# Vida contextual — foyer e abrigo

Entrega de arte de 12/11/2026, dispatch `ctx_40515b6871e1`. Integração: `ctx_33c1729bbc0a`. Prompts completos, hashes e contrato estão em `vida-foyer-abrigo.json`.

## Abrigo

Novo arquivo: `game/images/favores/bg/aterro_abrigo_exposicao.png`, 1536 × 1024. O original `aterro_abrigo.png` permanece intacto e ativo no mesmo caminho. Nenhuma referência foi movida.

A variante acrescenta dois visitantes anônimos masculinos nos extremos, quatro estudos genéricos de folhas/formas nos painéis laterais e um portfólio com caixa de materiais junto à coluna esquerda. Não representa Dora, Iara ou Joice, nem fixa fotografias das três janelas ou resultados escolhidos pelo jogador. A corda central e o corredor continuam livres.

Contrato confirmado pelo integrador em `msg_99a13020f837`: somente dia e etapa realizada do varal. Preservar a base vazia no preparo, intimidade, chuva e demais contextos; não produzir noite sem consumidor. A decisão exata de seleção pertence ao integrador. A mera existência do arquivo não comprova uso.

`game/story/favores/07_varal.rpy` exige passagem livre e distingue rodízio, história da tarde e segunda etapa. `game/scripts/mechanics/materiais_cenas.rpy`, função de composição do varal, mantém as fotografias como camadas condicionais: três apenas depois da troca realizada; uma na história; nenhuma na segunda etapa pendente. As obras genéricas laterais desta variante são independentes dessas fotografias.

QA visual: referência e saída final abertas com `view_image`; estrutura, enquadramento, parque, iluminação e cores visualmente preservados. Figuras aproximadamente em x115–165 e x1365–1430, fora da corda x510–1030. A inspeção não demonstra igualdade de pixels nem substitui teste com sprites e diálogo. Não executei SDK. Integração e captura real ainda devem confirmar oclusão e estado.

## Foyer

Não foi necessário gerar outro fundo. A captura `evidencias-runtime-localidades/vida9-celina_preparo_acolher.png` mostra que Celina existe e pode aparecer; o integrador identificou fundos opacos de `im_interior` e `favor_explorar` encobrindo as camadas master na visita comum. Corrigir esse caminho e a presença de atendimento é trabalho de runtime. Pintar Celina na base criaria duplicação.

Reutilizar a moldura atual e seu quad nativo: TL(1221,233), TR(1411,172), BR(1411,506), BL(1221,500), sobre base 1536 × 1024. O helper `foyer_cartaz_dinamico` em `game/scripts/mechanics/coworking_tela.rpy` usa material 600 × 900, título em (35,35), largura 530, e imagem em (40,240), 520 × 600, com `contain`. Manter a transformação para a tela pelo helper existente, sem aplicar essas coordenadas diretamente em 1920 × 1080.

Usar as artes existentes de Quando a rua acorda, Maré de Estrelas, Ponte das Nuvens e Cidade Orbital listadas no JSON. Portão é o primeiro quadro de Quando a rua acorda, não um quinto filme. Os primeiros quadros dos outros três filmes foram inspecionados e servem como imagem de programação sem antecipar seus finais. Título e seleção precisam acompanhar a sessão real. No favor, manter cartaz de curta/roda/comentada e autorização conforme `localidades_conteudo`, em `game/scripts/mechanics/conteudos_localidades.rpy`; não anunciar trecho ainda não autorizado.

## Handoff e limites

Caminho e hash da variante enviados ao integrador em `msg_7e112db1c6b9`. Confirmar em captura real: exposição diurna realizada usa variante; preparo/intimidade ficam vazios; fotos continuam condicionais; Celina e cartaz aparecem na visita comum; seleção de filme muda o cartaz sem duplicar atendente. Não alterei runtime, HTML, áudio, CG, SDK ou arquivos alheios. Não há nova captura temporária ou fonte duplicada no repositório; a fonte gerada permanece no local padrão registrado no manifesto e a entrega final está no projeto.
