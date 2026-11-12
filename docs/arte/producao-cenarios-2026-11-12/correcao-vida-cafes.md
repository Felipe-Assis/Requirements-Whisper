# Vida e atendimento nos cafés públicos

Lote final de 12/11/2026, dez PNGs 1536×1024. Nenhuma imagem deste lote continua em mutação. Complemento autorizado pela coordenação em `msg_526fde93e16f` e `msg_2ff9ff6d7c11`, após as seis cozinhas documentadas em `correcao-vida-cozinhas.md`.

Originais imediatamente anteriores em `correcao-vida-cafes-originais/`; prompts completos, caminhos nativos, hashes SHA-256, referências e QA por arquivo em `correcao-vida-cafes.json`. Todas as cópias finais conferem com os bytes nativos do image_gen, sem filtro ou redimensionamento posterior.

## Consumidores e atendimento

O integrador confirmou em `msg_e0149883b9ba`: os cafés são públicos e abertos nas visitas atuais; não há estado fechado ou horário próprio de fechamento. Noite atende blocos até21h; dia antes16h, tarde16–18h, noite18h+. Chuva é contextual ao favor foto, incluindo noite. Em `msg_5da9c4444dbf`, confirmou ausência de NPC nomeado como atendente nos três lugares. Joice, mentora e solicitante são clientes; nenhum foi pintado no fundo.

## Entregas e decoração nova

| Família — arquivos em `game/images/bg/` | Mudança e QA |
| --- | --- |
| `cafe_esquina_manha.png`, `cafe_esquina_tarde.png`, `cafe_esquina_noite.png`, `cafe_esquina_chuva.png`, `cafe_esquina_chuva_noite.png` | Vitrine com pão de queijo, croissants e fatias de bolo; louça/jarras nas prateleiras, gravura botânica de café, jarra metálica e panos de serviço. Atendente discreto negro de cabelo curto grisalho, camisa cinza e avental verde, trabalhando atrás do balcão. Mesa e duas cadeiras da janela vazias. Chuva e noite revistas separadamente; rua seca nas variantes secas. |
| `cafe_casarao_dia.png`, `cafe_casarao_tarde.png`, `cafe_casarao_noite.png` | Pães de queijo, empadas e bolo de coco na vitrine; louça de serviço, cerâmica decorativa e duas gravuras de fachadas históricas. Atendente mulher de pele morena, coque baixo, camisa azul discreta e avental bege, ao fundo direito. Arcos, azulejos, mesa/cadeiras e passagem para escada preservados. |
| `cafe_torre_terreo_dia.png`, `cafe_torre_terreo_noite.png` | Minissanduíches, croissants e bolinhos; xícaras, jarra/pano e serviço de água. Duas gravuras botânicas sóbrias e pequena suculenta diferenciam o térreo moderno. Atendente homem de aparência leste-asiática, cabelo preto curto, camisa carvão e avental cinza, servindo água. Entrada, mesas e cadeiras livres. |

Não se tratou apenas de recoloração ou retorno de detalhes antigos: cada local recebeu utensílios, serviço e decoração novos coerentes com sua identidade. Figuração discreta e diversidade foram mantidas entre períodos, sem personagem nomeado ou nova mecânica. Copas internas não receberam atendente comercial; copa Torre não foi alterada.

## Revisão e áreas para recaptura

Todos os dez originais, as referências de acabamento do catálogo e as duas CGs foram abertos antes da produção/revisão. Âncoras Esquina chuvoso, Casarão dia e Torre dia foram inspecionadas antes de gerar suas variantes. Cada saída final foi vista, incluindo louça, mãos visíveis, ocupação do balcão, iluminação e passagem. A máquina do Esquina foi discretamente compactada para acesso do atendente; balcão, mesa e circulação permanecem nas posições. Há pequenas diferenças generativas em contornos/contagens de louça; não se promete correspondência pixel a pixel.

Coordenadas estimadas em pixels nativos1536×1024, não hotspots já testados:

| Local | Área da mesa livre (x,y,w,h) | Figurante ao fundo (x,y,w,h) |
| --- | --- | --- |
| Esquina | `(870,530,400,70)` | `(150,255,140,210)` |
| Casarão | `(225,588,270,55)` | `(1190,350,130,195)` |
| Torre | `(1100,510,240,40)` | `(1115,315,125,140)` |

Revisar sprites e camadas nos enquadramentos reais, principalmente clientes ao balcão da Torre e Joice na mesa da janela. Os assentos continuam pintados e exigem poses/máscaras adequadas. `bg_cobrir` recorta o 3:2; coordenadas acima não devem ser usadas diretamente como pixels do canvas1920×1080. Produtos e figurantes ambientais são estáticos, sem simular estoque, consumo ou animação de atendimento.

## J2 e J2 noturna

`game/images/cgs/j2_cafe.png` e `j2_cafe_noite.png` foram vistas e permaneceram intactas conforme instrução. Mantêm Joice, roupa, reflexo, mesa/café e evento, mas mostram vitrine e prateleiras vazias e não incluem a nova gravura/atendimento. Existe diferença visível de continuidade no fundo; recomenda-se ao coordenador decidir uma correção localizada de cenário nas CGs preservando integralmente Joice e seus objetos. Este lote não autoriza nem executa essa geração.

## Verificação final

- [x] Horários e ausência de atendente nomeado confirmados com integrador.
- [x] Dez originais preservados, referências e J2 vistas.
- [x] Dez saídas image_gen inspecionadas; âncoras aprovadas antes variantes.
- [x] Dez PNGs decodificados1536×1024 e hashes iguais aos nativos.
- [x] Manifesto final e áreas de recaptura registrados; lote estável.
- [ ] QA consolidado runtime/oclusão/crop pelo integrador.
- [ ] Decisão de continuidade J2/J2noite pelo coordenador; CGs não modificadas.

Sem SDK, runtime, HTML, áudio ou commits nesta frente. Não houve novos temporários descartáveis; originais preservados são proveniência permanente.
