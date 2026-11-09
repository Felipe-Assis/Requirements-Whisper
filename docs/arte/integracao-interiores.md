# Interiores adicionais das três rotas

Data: 09/11/2026. Lote inicial de seis chamadas integradas, três bases diurnas e uma variante noturna de cada base revisada; ampliado com três objetos separados. Novos arquivos em `game/images/evolucao/interiores/`; sem alterações de runtime nesta frente.

## Acompanhamento

TodoWrite não está disponível nas ferramentas desta sessão. Registro equivalente:

- [completed] Inspecionar cenários originais, fachada do casarão, fachada do Instituto e referências doadoras; conferir POIs, andares e aliases.
- [completed] Produzir e revisar a sala de entrevista da Trocado e sua variante de noite.
- [completed] Produzir e revisar a central Farol do terceiro andar e sua variante de noite.
- [completed] Produzir e revisar o consultório Saúde e sua variante de noite.
- [completed] Verificar PNGs, registrar fontes/prompts e indicar aliases e áreas livres ao coordenador.
- [completed] Produzir três props separados nos apoios das bases aprovadas, conforme ampliação autorizada (mais três chamadas).

## Decisões de localização e composição

Trocado: subambiente `sala_vidro` no segundo andar do `casarao`. A sala de reuniões original é compartilhada com outros endereços e tem janela retangular genérica. A base nova usa o coworking original e o pin do casarão como autoridade arquitetônica: pé-direito alto, alvenaria clara, janelas arqueadas com venezianas verdes e divisória interna de vidro. O doador é somente referência de acabamento. Não substituir globalmente `sala_reunioes_tarde`.

Farol: atualizar a central inteira conservando baias, corredor central, janelas com persianas à direita e vista elevada. A central fica no terceiro andar da torre Vértice. O doador de suporte não autoriza transformar a central em recepção de rua ou sala de reparos.

Saúde: atualizar o consultório/ambulatório original conservando mesas de madeira, estantes, janela ao fundo à direita e linguagem do local. Remover papéis espalhados e deixar as mesas livres para futura ficha/prancheta separada. Não gerar laboratório, microscópio ou novo equipamento clínico sem referência.

As três bases são ilustração 2D, com contorno fino, materiais suavemente pintados e textura compatível com o quarto aprovado. Pessoas e documentos funcionais não ficam pintados. Displays de fundo ficam desligados/sem conteúdo; documentos e texto real vêm do motor. Variantes mudam somente luz e céu; não mudam móveis ou apoios. A ampliação com props separados está registrada abaixo.

Referências inspecionadas: originais `startup_coworking_manha`, `sala_reunioes_tarde`, pin `casarao`, `central_atendimento_manha`, `escritorio_medica`, `fachada_instituto_tarde`, novo `quarto_manha_base`; doador `startup_manha` e `suporte_manha`. Não há consultório doador próprio entre os fundos listados.

## Fundos produzidos e revisão

Todos os seis fundos são **1672×941 RGB**, proporção 16:9, com dimensões reais verificadas por Pillow. As fontes integradas permanecem em `C:/Users/Felipe/.codex/generated_images/01a1c0fc-89f3-71c2-9ccb-9da75e8d98da/`; os finais estão em `game/images/evolucao/interiores/`. A variante de cada local foi gerada somente após inspeção visual da base diurna.

Trocado: divisória à esquerda, dois arcos com venezianas verdes à direita, quatro cadeiras e mesa clara livre. Vista de segundo andar, com vegetação e bairro. A noite usa os pendentes existentes. Central: baias/corredor/persianas/vista elevada conservados, pessoas e gráficos removidos; ambos os tampos frontais ficaram livres. Noite usa as luminárias existentes. Saúde: preservadas duas mesas, cadeiras, estantes e janela; papéis removidos, quadros decorativos agora botânicos sem texto. Noite usa luz interior indireta sem acrescentar luminária. A inspeção visual dos pares não identificou mudança de posição dos móveis; isto não substitui composição/revisão no motor.

### Aliases propostos ao coordenador

| Local | Uso sugerido | Restrição |
|---|---|---|
| Trocado sala_vidro | Novos `startup_sala_vidro_dia` e `startup_sala_vidro_noite` | POI `sala_vidro`, casarão segundo andar; não alterar globalmente `sala_reunioes_tarde`, compartilhado por Saúde/CAB |
| Central Farol | `central_atendimento_manha/tarde` usam dia; novo `central_atendimento_noite` | Central do terceiro andar, sem afetar a baia do 12º |
| Consultório Saúde | `escritorio_medica` usa dia; novo `saude_consultorio_noite` | Ambulatório do Instituto; não alterar mesa da equipe ou escritório geral |

Usar `bg_cobrir(..., largura=1672, altura=941)` ou equivalente com dimensões reais. A hora deve vir do relógio existente; ter uma imagem noturna não autoriza abrir local fora de sua agenda. Nada disso foi ligado ao runtime nesta frente.

## Proveniência e prompts dos fundos

### trocado_entrevista_dia.png

Origem: `exec-4f2fc6e6-9beb-4907-adeb-f4ab72a2109b.png`. SHA-256: `adbd5e6d5e7e6a93f9b7e8c63a608fbdf2ab31794834ade2baa1a1989349914c`.

```text
Use case: stylized-concept. Asset type: clean 16:9 2D visual-novel background for the Trocado interview room, a glass-partition meeting room on the SECOND FLOOR of the original yellow historic townhouse in Botafogo, Rio de Janeiro.
Input image 1 = original coworking in THIS BUILDING, primary architectural authority. Input image 2 = exterior icon of THIS SAME HOUSE, preserve correspondence. Input image 3 = generic original meeting room, only its meeting-table function. Input image 4 = approved bedroom, illustration finish reference only.
Create a plausible adjacent SMALL INTERVIEW ROOM seen from inside, separated from the coworking by a dark teal slim-framed glass partition on the LEFT. Preserve the building vocabulary from image1: tall ceiling with simple traditional moldings, pale painted brick/plaster, warm herringbone wood floor, two tall ARCHED windows with cream arch surrounds and open dark GREEN WOODEN SHUTTERS on the RIGHT wall. View through windows at second-floor height: tree canopies and a quiet suggestion of the Rio neighborhood, not street-level exit or glass tower. Do not introduce modern floor-to-ceiling exterior glazing.
Composition: eye-level wide interior, one modest rectangular light-wood interview table running diagonally from lower left toward center-right, four empty dark teal chairs tucked so the central/right tabletop is fully visible. Table entirely CLEAR and empty, reserved for separately composited receipt and notebook later. Glass partition at left shows a quiet unoccupied hint of the original coworking, no people. A modest potted plant in rear corner. Keep clear standing space near center and right for character sprites; lower20percent visually quiet for dialogue.
Style: polished hand-painted 2D narrative-game illustration, subtle thin brown contours, soft warm materials, fine cloth/wood texture like image4, not photorealism or a 3D render. Calm bright daytime with natural warm light from the right arched windows.
Constraints: no people, computers, phones, stationery, notebooks, papers, receipts, pranchetas, corkboard notes or documents painted into the scene. No readable text, microtext, logos, signage, graphs, user interface or watermark. Do not draw a whole new modern office building. Return one wide16:9 scene.
```

### trocado_entrevista_noite.png

Origem: `exec-c2c3b80d-4175-4f56-8f84-3ab5605a7dc2.png`. SHA-256: `506801a9642d6231f5140e82fa84bec3da2495b92762005bef33eb88a748fce8`.

```text
Use case: lighting-weather. Asset type: NIGHT VARIANT of the exact provided 1672x941 visual-novel interview room.
Change ONLY illumination and time of day. Preserve EXACT camera, geometry and pixel positions: two arched windows with green shutters, glass partition at left, molding, pale brick, three framed pictures, table and four chairs, plant, pendant lamp, herringbone floor. No zoom/crop/reframe, no furniture movement or added objects. Keep the tabletop completely EMPTY.
Outside both windows and through background glass show calm deep navy night sky, dim tree silhouettes, subtle distant warm city windows at the same second-floor view. Remove golden daylight beams and bright sunlight-grid patches entirely. Illuminate the room gently with the existing warm pendant lamp and subtle cool night ambience at windows; warm readable tabletop, darker edges, soft plausible shadows, no new lamps. Through partition coworking uses existing warm pendants. Same hand-painted2D contours/materials and exact same composition. No people, text, new documents, props, logos, UI or watermark. Return same 1672x941 wide16:9 night background.
```

### farol_central_dia.png

Origem: `exec-1dfd17eb-dce3-42db-8959-0e9eb6ae4aad.png`. SHA-256: `2a6c9a67b0b4e94eda4d3089a028a3788d6bcc9b21bd5891422106c0c73dde1e`.

```text
Use case: precise-object-edit. Asset type: clean wide16:9 visual-novel background, CENTRAL FAROL in the THIRD FLOOR of the Grupo Vértice office tower.
Image1 = ORIGINAL CENTRAL, EDIT TARGET and architectural authority. Image2 = donor support room, only material/detail reference, do NOT copy layout or doorway. Image3 = approved illustrated bedroom, subtle material finish reference.
Preserve this original central's essential architecture and spatial layout: rows of low gray-blue cubicle partitions on both sides of a central corridor leading to a pale blue-gray rear wall; wood desk surfaces, dark blue task chairs, rectangular suspended ceiling grid with inset lights, wide windows with horizontal blinds on the RIGHT wall, binder shelf on LEFT, low closed cabinets on rear wall. Preserve an elevated THIRD-FLOOR view outside: tree canopy below window level and neighboring city-building facades at similar height. No street-level door, waiting reception, workshop or server-room conversion.
Update the craftsmanship, soft painted materials and lighting. REMOVE ALL PEOPLE. Remove all painted graphics, dashboards, charts, notes, tiny text and visual data from monitors/boards: wall monitor becomes a dark blank subdued screen, corkboard completely bare. Keep the two nearest workstations' DESKS EMPTY with open clear light-wood surfaces, especially the near-left desk, reserved for separately composited tablet terminal later. Remove the closest left workstation's monitors, keyboard and headset; retain its cubicle and chair. Right workstation and distant workstations may retain simple turned-off blank monitors and clean peripherals as static furniture. No readable screen content anywhere. Main left desktop unobstructed above the chair.
Style: softly detailed hand-painted2D game background, thin subtle contours, plausible cloth/plastic/wood, not photo/3D. Bright calm daytime light through RIGHT blinds, natural readable midtones, blue-gray architecture with warm wood. Preserve wide view with enough lower quiet space for dialogue and central/right standing space for sprites. No extra clutter or decorative props.
No people, documents, papers, clipboard, receipts, phones or tablet painted into scene. No text, microtext, logos, signage, UI or watermark. One clean wide16:9 image.
```

### farol_central_noite.png

Origem: `exec-72ff1165-56b3-4a44-b962-4a28e972c43e.png`. SHA-256: `12e4d7964efb3a15aec096dde2b377790c3b951af42f881ef0a36c1417f49f3b`.

```text
Use case: lighting-weather. Asset type: NIGHT VARIANT of the exact provided 1672x941 illustrated central call-center, third floor of the Grupo Vértice tower.
Change ONLY time of day, sky and lighting. EXACT same camera, crop, cubicle walls, table positions, chairs, corridor, ceiling-grid, blinds, left shelf, plant, binders, bare corkboard, blank wall monitor and background workstations. Keep every tabletop clear and all screens off/blank. Do not add staff or objects.
Through RIGHT windows show deep navy night sky, same neighboring buildings with a few warm lit windows, same tree canopy below third-floor window level. NO ground-floor exit, no door. Remove golden daytime beams and window-shaped sunlight patches from rear wall, cubicles and floor. Keep existing inset ceiling lights providing soft neutral-warm working illumination, subtle cool blue window ambience. Office is quieter and visibly nighttime, but tables, aisle and furniture remain readable. No new fixtures, no change of architecture, no zoom. Preserve exact hand-painted2D style and texture. No text, microtext, dashboards, papers, tablet, phone, clipboard, people, UI or watermark. Same exact 1672x941 dimensions and composition.
```

### saude_consultorio_dia.png

Origem: `exec-b9a31984-5eb1-4c17-baf1-a3b437c5aa85.png`. SHA-256: `5122078eea349398d2f56c13db37a306d7290d32ab8b800181fc616432bc9c5b`.

```text
Use case: precise-object-edit. Asset type: clean wide16:9 visual-novel background, original Instituto outpatient consultation room, Saúde route.
Input image1 is ORIGINAL CONSULTATION OFFICE, edit target and layout authority. Image2 is the exterior of its Instituto, context only. Image3 is approved bedroom, hand-painted illustration material finish reference.
Carefully improve the original consultation room while preserving its identity and layout: tall warm-wood bookcase at LEFT, two simple light-wood tables with wooden chairs running from foreground left toward rear center, rear RIGHT large wood-framed rectangular window with cream curtains and view of leafy campus canopy and blue sky; narrow bookcase beside window; small wood drawer cabinets and modest potted plants. Pale plaster walls, wood ceiling trim and high wooden transom detail. Retain these original architectural relationships, camera angle and furniture placement; natural wider16:9 framing so surfaces remain visible.
REMOVE every loose paper, form, notebook, pen and book resting on either table or floor; both tables and entire floor now completely CLEAR, reserved for separate interactive patient-form clipboard later. Books stay only on shelves, spines blank, no readable text. Replace the original framed medical symbols with two simple quiet abstract botanical prints without labels; avoid invented medical diagrams. Keep actual room a modest outpatient consultation/administration office, NOT a laboratory or hospital ward. No microscope, exam machine, new clinical equipment or examination bed.
Style: polished softly detailed2D narrative-game illustration, thin subtle brown contours, warm painted wood, cream plaster, gentle fabric texture, same family as image3. Calm bright DAYTIME natural light from the right rear window, readable midtones and softly painted shadows. Not photography, not3D render. Leave central/right standing space for character sprites, lower20percent quiet for dialogue.
No people, papers/documents/forms, clipboard, phone, tablet, laptop, loose stationery, microtext, text, logos, signage, UI or watermark. One clean wide16:9 background.
```

### saude_consultorio_noite.png

Origem: `exec-845ab652-8bd5-4650-8cf3-1a7f7771f7e6.png`. SHA-256: `23b675e7a0c694a2b1843d3f647e73645a8a5378922efce5105b31d24d2b24b6`.

```text
Use case: lighting-weather. Asset type: NIGHT VARIANT of the exact provided 1672x941 illustrated outpatient consultation office.
Change ONLY time of day and lighting. Preserve EXACT camera, crop, geometry and positions of tall left bookcase, two clear wood tables and their chairs, wooden transom detail, narrow rear bookcase, right rectangular window/curtains, cabinets/plants, botanical wall prints, floorboards and rug. No architecture/furniture edits. Both tables and floor remain completely EMPTY, no added papers or props.
Outside the same window show calm deep navy nighttime sky and dark leafy campus silhouettes, no sun, no bright daytime clouds. Remove ALL golden sunbeams and window-grid sunlight patches from tables/walls/floor. Use gentle warm diffuse indoor illumination from an offscreen existing room-light source, with subtle cool night window ambience; no new visible lamps or fixtures. Keep warm wood and cream walls readable but clearly nighttime, calm quiet outpatient office after dusk.
Same hand-painted2D contours and texture, exact same composition and same 1672x941 size. No people, documents, loose paper, clipboard, terminal, phones, text/microtext, logos, UI or watermark.
```

## Objetos separados

Ampliação autorizada: três chamadas adicionais, uma para cada local, usando sua própria base diurna como referência de materiais/perspectiva. Papéis completamente em branco; tela do terminal desligada. Texto, campos e documentos reais devem ser renderizados pelo motor. Não há microtexto ou evidência funcional inventada na arte.

| Arquivo final | Dimensões / modo | Recorte sugerido (x,y,l,a) | Exibição em 1920×1080 | Canto superior esquerdo |
|---|---|---|---|---|
| `saude_prancheta.png` | 2172×724 RGBA | (140,55,1885,625) | 260×86 | (490,746) |
| `trocado_pasta_recibo.png` | 2172×724 RGBA | (105,133,1940,505) | 240×63 | (460,680) |
| `farol_terminal.png` | 1536×1024 RGBA | (178,169,1145,712) | 160×100 | (80,695) |

Coordenadas para a base exibida em 1920×1080, pendentes de captura no motor. Prancheta na mesa frontal esquerda da Saúde; pasta/recibo na metade esquerda livre da mesa de entrevista; terminal na extremidade esquerda da baia frontal Farol, à esquerda da cadeira. Recortar apenas ao exibir, preservando os PNGs-fonte. Evitar esticar a altura para ampliar clique; usar máscara/foco e acesso equivalente em teclado/lista. Os apoios continuam presentes nas variantes noturnas. A luz dos props é suave e neutra/quente; nenhuma variante noturna própria foi produzida, e a combinação precisa ser conferida em captura.

Inspecionar usará ações observar já existentes, sem nova recompensa ou custo; o coordenador escolhe o label fiel ao contexto. Estes assets por si só não implementam a interação nem autorizam nova ação de agenda.

Alfa real verificado: Saúde/Trocado de 0 a 255; Farol de 0 a 254. Caixas com alfa >127: Saúde (151,65,2011,661), Trocado (116,144,2033,622), Farol (188,180,1312,870). Há margem com alfa baixo; as caixas de recorte evitam alvo desnecessariamente grande. Integridade/dimensões/hashes conferidos por Pillow. Nenhuma edição de pixels por script.

### saude_prancheta.png

Origem na pasta integrada registrada acima: `exec-1e4f7229-5867-43b7-8e85-2c2c7d7354ef.png`. SHA-256: `0ace0ddaaceefd9e02ea432bfc418756d0256f7b66db24e2a64793caba6364a2`.

```text
Use case: compositing. Asset type: ONE separate transparent prop for the provided 2D visual novel outpatient-office background, to lie FLAT on the FRONT LEFT wooden table. Room image is only perspective/material context; DO NOT render table or room.
Subject: one modest warm-brown clipboard holding ONE perfectly blank ivory sheet, small plain silver clip centered on its far edge. Clipboard long dimension runs left-to-right across the image, landscape orientation, seen looking down at a shallow25-degree angle. Its silhouette is a foreshortened shallow quadrilateral roughly3times wider than tall; left long edge toward camera, right side recedes slightly, matching foreground table's perspective. Fully visible complete clipboard and clip, no detached papers.
Style: soft hand-painted2D narrative-game object matching the room's thin subtle brown contour, gently painted wood/cardboard/metal texture and restrained detail. Soft neutral indoor light with warm daylight from upper right, no harsh shine or glow, so it can also sit under warm room illumination. Tiny contact shadow hugging underside only.
Genuine transparent alpha cutout, centered on a wide canvas with minimal transparent padding. NO desk, table, room, hands, floor, cast-shadow platform, background, checkerboard, border, text, letters, numbers, microtext, form lines, patient data, logo, UI, watermark, multiple views or sheet. Paper MUST be completely BLANK; all functional patient form will be rendered in game. ONE isolated clipboard only.
```

### trocado_pasta_recibo.png

Origem na pasta integrada registrada acima: `exec-22005308-b647-4763-9eb0-cabbdf657c30.png`. SHA-256: `efcdd86d2900c874f7814f234923af6ad7fb26ecaf07782e049ba30257e81fc7`.

```text
Use case: compositing. Asset type: ONE isolated transparent interactive evidence prop for the provided 2D visual-novel Trocado interview-room background. Room only supplies perspective and material context, do NOT render room or table.
Subject: a small plain muted teal-blue paper interview folder lying FLAT on a horizontal tabletop, with ONE short blank ivory thermal receipt resting neatly on top, its near short edge subtly serrated. Folder remains closed; receipt is a separate visible paper surface but part of this single prop composition. No extra paper pile. Folder long dimension runs left-to-right horizontally, viewed down at a shallow20-degree angle, strongly foreshortened quadrilateral about3times wider than tall, front long edge nearly horizontal, right side receding slightly, matching the interview tabletop. Show thin paper/card thickness and tiny contact shadow immediately underneath only.
Style: softly painted2D narrative-game illustration matching the room's fine subtle brown contours and warm natural wood-room illumination, subdued teal cardboard, ivory paper, quiet material texture. Soft neutral warm light from upper right, no shine or glow.
Genuine transparent alpha, complete object centered on wide horizontal canvas, minimal padding. No table/room/floor/hands/background/checkerboard/shadow platform. Absolutely NO text, letters, numbers, price, date, microtext, barcode, logo, stamp, handwriting, form lines, ruled lines, UI, watermark or multiple views. Both folder cover and receipt completely BLANK: functional receipt evidence is supplied by the game engine. One folder-plus-receipt prop only.
```

### farol_terminal.png

Origem na pasta integrada registrada acima: `exec-3a225d10-2501-4409-944f-ca72dca71897.png`. SHA-256: `7cdbd211847dd22ca2524068a6c0feb8686615d97ebad132db83dabf17f5ce61`.

```text
Use case: compositing. Asset type: ONE isolated transparent tablet terminal prop for the provided 2D visual-novel Farol call-center background, to sit on the FRONT LEFT cubicle's empty wood desk. Room image is ONLY perspective/style context: do NOT render room or desk.
Subject: a modest dark charcoal-blue tablet in LANDSCAPE orientation on its small integrated folding stand, screen nearly upright tilted backward15degrees. See front and a little right edge, eye-level viewpoint slightly above the tabletop, matching the foreground workstation. The landscape screen is completely OFF, plain dark slate glass with very subtle neutral reflection, no display content. One small clean support/base under it, with tiny contact shadow hugging base. Simple sturdy office tablet, no cables/peripherals. Silhouette about1.5times wider than tall including stand.
Style: softly hand-painted2D narrative game prop with thin subtle brown contours and soft metal/plastic shading matching the room. Soft neutral indoor light, muted highlights, calm subdued blue-gray colors, not a photo or3D render. Full tablet and base in view.
Genuinely transparent alpha cutout, centered with minimal transparent padding. NO room/table/floor/hands/background/glow/checkerboard/platform. No text, letters, numbers, tinytext, logos, icons, chart, UI, brand, watermark, multiple views or sheet. Screen remains BLANK/OFF; real ticket interface is rendered by the engine after interaction. One tablet terminal only.
```

## Estado de entrega

**Nove PNGs reais entregues: seis fundos e três props; nove chamadas integradas nesta frente.** Somadas às três poses thinking e à correção de Lorena autorizadas em paralelo por sequência, a ampliação usou treze chamadas. Nenhuma CLI/API, variante extra oculta, mudança de runtime, alias ou commit nesta frente. Nenhum original sobrescrito entre os interiores.

Fundos/props foram inspecionados nas saídas da ferramenta e verificados como PNG. Composição, horários, acessibilidade, texto funcional, observação/retorno, save/load e revisão de fala precisam da validação de runtime pelo coordenador. Não se afirma integração apenas por existir imagem. Não foram geradas folhas de contato ou temporários grandes nesta frente; finais ficam no projeto e fontes integradas preservadas no destino padrão.
