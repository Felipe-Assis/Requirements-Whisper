# Refino Polo — copa e sala de reuniões

Entrega de 12/11/2026: quatro substituições e duas variantes noturnas novas, todas 1536×1024. Originais em `polo-refinos-originais/`; prompts completos, referências, hashes SHA-256, saídas nativas e tentativa corrigida em `polo-refinos.json`.

## Horários e consumidores confirmados

O integrador `dispatch:ctx_025ed6959295` confirmou na mensagem `msg_2f409896ac61` que os dois POIs não fecham nas intermissões: semanas 2/5/6 começam às 16h e duram 210 minutos, até 19h30. Solicitou ambas variantes noturnas nos nomes existentes; `im_poi_bg` seleciona sufixo temporal. As novas imagens ainda precisam de declaração/validação pelo integrador.

A copa é usada em `scene_8_cafe_informal` no meio da tarde e em `scene_20_deploy_final` antes do retorno ao escritório às 13h30. A sala aparece em `scene_3_reuniao_inicial` e em estudo/conversas das intermissões Saúde. Por isso a âncora tarde tem céu diurno e luz neutra, sem poente. Não encontrei chamada direta das variantes manhã no roteiro Saúde; mantive a família existente para o seletor temporal, sem inventar cena.

## Arquivos e QA visual

| Arquivo em `game/images/bg/` | Inspeção |
| --- | --- |
| `empresa_cafe_tarde.png` | Âncora: bancada em L, três bancos, poltrona e armários preservados; luz compatível com pausa diurna, materiais e campus baixo refinados. |
| `empresa_cafe_manha.png` | Mesma câmera e apoios; incidência oblíqua mais fresca e reflexos locais, sem poente. |
| `empresa_cafe_noite.png` | Teto aceso, exterior escuro, reflexo da luminária na janela; retiradas as faixas solares. |
| `sala_reunioes_tarde.png` | Âncora: mesa de vidro e nove cadeiras na disposição original, quadros/cortinas/plantas preservados; tecido, vidro e madeira refinados. |
| `sala_reunioes_manha.png` | Geometria mantida, luz de janela e sombra da planta, reflexo diurno no vidro. |
| `sala_reunioes_noite.png` | Luz interna e campus noturno; segunda geração corrigiu reflexo residual de céu diurno no tampo, preservando o quadro de paisagem. |

Quatro originais e a referência `escritorio_interior_tarde.png` foram vistos antes de gerar; ambas âncoras foram aprovadas visualmente antes das variantes. Sete saídas foram inspecionadas; uma foi corrigida. O prompt inicial da reunião contou oito cadeiras por engano: a inspeção das imagens confirma nove, como no original. Uma chamada com caminhos relativos falhou antes de gerar; foi repetida com caminhos absolutos.

## Apoios e limites

Na copa, canecas, pires e açucareiro foram retirados da bancada; o relógio e os papéis do mural também saíram para não fixar horário ou estado narrativo. Mantive os dois micro-ondas originais, a cafeteira sem café visível, torradeira, pia e dispenser como instalações. O trecho livre central de bancada recebe props condicionais. Região conservadora estimada em pixels nativos: polígono `(445,539), (806,526), (823,551), (456,572)`.

A reunião permanece sem documentos, computadores ou copos pintados. Região conservadora de apoio: `(540,555), (837,521), (1038,538), (716,631)`. Props sobre vidro exigem perspectiva, sombra e eventual reflexo; estas coordenadas são referências visuais, não hotspots certificados. Cadeiras e bancos continuam pintados no fundo: personagens sentados exigem poses e máscaras de oclusão próprias, não basta posicionar sprite em pé. A iluminação das poses também precisa acompanhar o período.

O enquadramento nativo 3:2 foi preservado; `bg_cobrir` pode recortar verticalmente em 16:9. Validar apoios, fontes maiores, sprites e caixa de diálogo no motor. A geometria foi mantida visualmente, sem prometer igualdade de contornos/texturas pixel a pixel entre gerações. Manhã/tarde diferem com moderação por pertencerem ao mesmo espaço; noite troca fontes de luz e reflexos, não é filtro azul.

## Verificações

- [x] Horários/acesso noturno confirmados antes das variantes.
- [x] Originais preservados e referências inspecionadas.
- [x] Duas âncoras aprovadas antes das variantes.
- [x] Seis PNGs decodificados, 1536×1024, hashes iguais aos nativos.
- [x] Prompts, referências, hashes e QA registrados.
- [ ] Integração dos novos nomes noturnos e QA com atores/props/interface: integrador.

Sem alterações em runtime, HTML, áudio, CGs ou cafés/reuniões de outras localidades. SDK e commits não executados. Nenhum temporário descartável foi criado; cópias de originais são parte da proveniência permanente.
