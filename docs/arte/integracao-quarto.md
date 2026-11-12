# Piloto de arte do quarto

Data: 09/11/2026. Produção autorizada no lote de integração do original. Esta ficha distingue arquivos produzidos de integração e revisão no motor, que cabem ao coordenador.

## Acompanhamento

TodoWrite não está disponível nas ferramentas desta sessão. Registro equivalente:

- [completed] Inspecionar quarto, cinco itens originais e quarto/objetos do doador; ler os dois planos.
- [completed] Produzir e inspecionar uma base de manhã com os apoios vazios.
- [completed] Selecionar ou produzir laptop e celular com transparência e perspectiva compatível.
- [completed] Registrar dimensões, posições, prompts, fontes e limites da revisão; entregar ao coordenador.
- [completed] Derivar e conferir a variante noturna da base aprovada, na quarta chamada autorizada pelo coordenador.

## Decisão e limites

Preservar cama à esquerda, janela central, criado-mudo à esquerda da cama e escrivaninha à direita. O quarto do doador serve apenas de referência de acabamento. Nenhum original será sobrescrito. Teto inicial deste lote: três chamadas integradas (uma base e até dois objetos), ampliado pelo coordenador para quatro com a variante noturna da mesma base; nenhuma CLI ou chamada de API. A ferramenta não informa preço monetário por chamada.

Referências inspecionadas com `view_image`: `game/images/_deprecated/bg/quarto_manha.png`, `game/images/items/{notebook_fechado,celular,garrafinha,caneta,bloco_de_notas}.png`, `DOADOR/images/bg/quarto_dia.png` e `DOADOR/images/objects/{laptop,phone}.png`. DOADOR = `X:/dev-tmp/Requirements-Whisper/campanha-completa/worktree`.

Os cinco itens originais são ícones frontais; não têm perspectiva adequada para pousar sobre uma mesa. O laptop do doador é aberto e o telefone está em um suporte vertical. Depois de inspecionar a base, decidiu-se gerar os dois props deitados e compatíveis com os tampos.

## Objetos e colocação

Arquivos produzidos pelo `image_gen` integrado, chamadas 2/3 e 3/3:

| Arquivo em `game/images/evolucao/quarto/` | Dimensões | Modo | Origem integrada |
|---|---|---|---|
| `notebook_fechado_manha.png` | 2172×724 | RGBA | `C:/Users/Felipe/.codex/generated_images/01a1c0fc-89f3-71c2-9ccb-9da75e8d98da/exec-ba6334fa-e548-4528-a423-3b2b1941aecc.png` |
| `celular_manha.png` | 2172×724 | RGBA | `C:/Users/Felipe/.codex/generated_images/01a1c0fc-89f3-71c2-9ccb-9da75e8d98da/exec-8297eeaa-7204-4c39-9956-2c922783d5ff.png` |

A base aprovada para o lote foi a referência de ambos os props. Os originais e os arquivos em `generated_images` permanecem preservados. A variante noturna consta na seção própria; não se gerou figurino.

## Variante noturna

O coordenador autorizou uma quarta chamada após inspecionar a base de manhã. Arquivo: `game/images/evolucao/quarto/quarto_noite_base.png`, RGB, **1672×941**, mesmas dimensões da manhã. Referência única: a nova `quarto_manha_base.png` deste lote. Origem preservada: `C:/Users/Felipe/.codex/generated_images/01a1c0fc-89f3-71c2-9ccb-9da75e8d98da/exec-761e3190-0c6b-4832-b6c5-a020bfe5c67a.png`. SHA-256: `54c0bc3a77ccbe3f9accbdd2f174319a4ef097a177cd7c831856445ceca1c595`.

Inspeção visual: céu azul-escuro, sem sol nem manchas de luz diurna; iluminação interior quente indireta, sem luminária nova. Móveis, janela, cortina, tapete e apoios conservam visualmente a geometria da base, inclusive posição da cadeira. Nenhum objeto interativo foi acrescentado. Arquivo aberto e verificado por Pillow; não foi executado o motor nesta frente. Props noturnos não foram gerados: os dois props entregues destinam-se à introdução de manhã.

Contagem final: **4 chamadas integradas e 4 PNGs novos**, sem CLI/API ou alterações por script.

Prompt enviado:

```text
Use case: lighting-weather. Asset type: NIGHT VARIANT of the exact provided 1672x941 2D visual-novel bedroom background.
Edit the input image in place: change ONLY the time of day and illumination to night. Preserve EXACTLY all geometry, framing, camera, perspective, proportions and pixel positions of the bed, pillow, sheets, blue cover, bedside table, central window and blue curtain, writing desk, chair, floorboards, blue rug, walls and baseboards. Same room and all furniture, same 16:9 image dimensions. Do not redraw, reshape, move or add anything.
Lighting change only: through the central window show a calm deep navy nighttime sky, no sun or bright white daytime clouds. Remove the daytime golden sunbeams and window-grid sunlight patches from the walls, bed and floor. Replace them with soft dim cool blue night ambient light near the window and gentle warm diffuse interior illumination coming from an existing offscreen source beyond the camera; no new visible lamp or fixture. The room remains clearly readable for gameplay with warm muted wood, cream walls and cool blue fabric, quieter and darker than morning. No bright moon disk needed. Preserve subtle hand-painted texture, thin contours and original illustration medium.
Keep both desk and bedside table completely EMPTY. No phone, laptop, bottle, stationery or other props. No people, no text, no UI, no visible new light, no new objects, no architecture edits, no rearranging the chair, no crop, no zoom. Single night background, same exact composition as the reference.
```


Inspeção: ambos os objetos estão deitados e sem texto ou estado funcional pintado. Material azul-escuro, contorno sutil e luz quente combinam com o quarto. O computador está fechado, como na abertura original. O celular está desligado; notificações e contatos ficam no motor. Os dois têm alfa real de 0 a 255 e margem transparente. Há pixels de alfa muito baixo fora do objeto; recomenda-se recortar a margem ao exibir, sem modificar o arquivo-fonte.

Coordenadas propostas para exibição da base em **1920×1080**, pendentes da composição no motor:

| Objeto | Recorte do PNG (x, y, largura, altura) | Tamanho exibido | Posição do canto superior esquerdo |
|---|---|---|---|
| Notebook | (80, 190, 2010, 374) | 210×39 | (1574, 558) |
| Celular | (84, 216, 2012, 386) | 95×18 | (225, 652) |

O notebook ocupa o trecho livre à direita da cadeira, sobre a mesa; o celular fica no tampo do criado-mudo. O computador pode exigir ajuste de poucos pixels na captura para casar a borda da mesa. Não ampliar verticalmente para facilitar o clique: fornecer alvo acessível e opção equivalente em lista/teclado. Não confundir essas caixas de colocação com coordenadas do PNG sem recorte. A região com alfa >127 é (85,194)–(2082,557) no notebook e (90,223)–(2083,589) no celular.

### Prompts enviados

#### Notebook fechado

```text
Use case: compositing. Asset type: single transparent PNG prop for a 2D visual novel, to be composited on the empty RIGHT side of the writing desktop in the provided room reference. The room reference is context only. Do NOT render the room or any desk.
Primary request: ONE CLOSED laptop computer, dark muted blue charcoal metal, blank unmarked lid, thin rounded corners, seen from the front and very slightly from its right side, looking downward at the lid at a LOW 12-degree elevation angle. Not top-down: the lid is a very shallow perspective trapezoid, image silhouette about 4.5 times wider than tall. Front long edge nearly horizontal, slightly descending to the right, back edge almost parallel. Show a thin front edge and a little right side. The closed lid is fully shut.
Style: exactly match the room's refined hand-painted 2D materials, fine subtle brown contour, soft gradients with quiet paperlike texture, no photorealism, no 3D render. Warm soft morning light from upper left, slight cool blue ambient shade.
Composition: object alone centered, isolated and entirely visible, wide horizontal canvas, minimal transparent margins. Actual transparent background with clean alpha. No tabletop or cast shadow beyond the object's immediate tiny contact shadow. Blank lid: no logo, no UFRJ emblem, no text, no stickers, no light glow. No open screen, no keyboard, no cables, no other objects, no UI. Render one consistent prop, not a sheet or collage.
```

#### Celular deitado

```text
Use case: compositing. Asset type: single transparent PNG prop for a 2D visual novel. Match the provided bedroom's LEFT bedside tabletop perspective. The room reference is context only, never render its room or table.
Primary request: ONE modest modern smartphone lying completely FLAT face-up on a horizontal surface, its long dimension running left-to-right horizontally across the image. Dark muted charcoal blue casing, screen OFF, blank dark reflective glass. View from a LOW 15-degree downward elevation angle, very strongly foreshortened, so the complete silhouette is about 4 times wider than tall, a thin shallow rounded quadrilateral with visible front thickness. The phone must NOT stand upright, no kickstand. Front long edge nearly horizontal and just slightly descending to the right; right side a little visible. Back edge slightly shorter due to perspective.
Style: refined hand-painted 2D visual novel illustration, subtle thin brown contour, softly shaded materials and quiet paperlike texture exactly matching the room reference. Clearly illustration, not photography, not 3D. Warm morning light gently from upper left, blue cool ambient shadow.
Composition: one object isolated and fully visible, wide horizontal canvas, minimal transparent margin. Genuinely transparent alpha background. Only a tiny contact shadow immediately underneath phone. No table, no room, no hands, no UI, no text, no icons, no branding, no illuminated content, no other objects. Do not draw the glass as a black upright portrait rectangle: this phone lies flat and is seen at the same shallow angle as the bedside table.
```

## Verificação e estado de entrega

Verificados por leitura de PNG/Pillow: dimensões, canais, alfa, integridade de abertura e hashes SHA-256. As quatro imagens também foram inspecionadas visualmente. Não houve alteração de pixels por script, CLI de geração, SDK Ren'Py ou execução de partida nesta frente.

| Arquivo | SHA-256 |
|---|---|
| `quarto_manha_base.png` | `e5f5e9b51328a7660f6e07616e6394235eab5209cc6a34887f7747cd5685a24f` |
| `notebook_fechado_manha.png` | `b6425154e7ba41f71a9899fcdecf4dd9d778085967ff8e9ab20c61bf225712a9` |
| `celular_manha.png` | `85ec9b2f14e02a76af346f2bf2e44e949d0e116dd954076543bab14cb9947bfc` |

**Estado:** quatro assets reais entregues ao coordenador para composição e revisão. Isto ainda não declara integração no jogo, qualidade de hotspots, coleta, save/load, navegação por teclado ou revisão da caixa de fala. Esses pontos dependem do runtime. Os ícones antigos dos demais itens continuam disponíveis para inventário; não foram recriados como props neste lote. Não foram criadas folhas de contato nem temporários grandes nesta frente; as cópias no projeto são entregáveis e as fontes integradas permanecem no destino padrão da ferramenta.


## Base de manhã

Arquivo: `game/images/evolucao/quarto/quarto_manha_base.png`, 1672×941. Usar as dimensões reais no escalonamento; não aplicar recorte padrão 1536×1024. Produzido pelo `image_gen` integrado, chamada 1/3. Origem preservada: `C:/Users/Felipe/.codex/generated_images/01a1c0fc-89f3-71c2-9ccb-9da75e8d98da/exec-c2d17d33-4e1c-44e0-a7de-1330c825f36d.png`.

Revisão do PNG: cama, janela, cortina, criado-mudo, mesa e piso conservam identidade e posições. Melhorou-se o acabamento de madeira, tecido e reboco. Nenhum objeto interativo ficou pintado no fundo. A cadeira ainda cobre o meio da mesa; os objetos precisam ocupar a faixa livre à sua direita. Não há revisão no motor neste registro.

Prompt enviado (inglês):

```text
Use case: precise-object-edit. Asset type: 16:9 visual novel illustrated bedroom background, final composition to display at 1920x1080.
Input images: image 1 is the EDIT TARGET, original bedroom; image 2 is only a reference for refined hand-painted materials and lighting, NOT its layout.
Primary request: carefully modernize the finish of the ORIGINAL bedroom in image 1. Preserve its room identity, furniture layout, camera height and perspective: single wooden bed on the left, small wooden bedside table at the far left, large wooden-framed window centered in the rear wall with blue curtain on its left, simple wooden writing desk and chair on the right. Reframe naturally to wide 16:9 with all of the bed, bedside tabletop and desktop visible. Keep the same walls, wood floor, blue rug, blue bedding. Do not copy the donor's architecture or furniture layout.
Style: polished 2D narrative game background with thin subtle brown contours, soft hand-painted shaded materials, textured plaster and warm natural wood; gently detailed cloth folds and wood grain. Clearly illustration, not photography, not 3D render.
Lighting: calm morning, warm sunlight through the central window from upper right, soft warm reflections and cool blue daylight in the sky. Balanced readable midtones.
Composition: bed across left-to-middle, writing desk against rear wall at right. Keep the chair but tuck it slightly under the desk so the entire desktop is accessible and visible. Reserve an empty clear desktop region on the right for a separately composited closed laptop. Keep the bedside tabletop empty for a separately composited phone. Keep furniture at similar scale to original; lower 20 percent remains quiet for dialogue overlays.
Constraints: do not add or paint any interactive objects: no laptop, phone, bottle, pen, notebooks, papers, backpack. No people, text, labels, logos, HUD, borders, doors, new windows or new openings. No plants or shelves. Return one clean empty-room image, wide 16:9.
```
