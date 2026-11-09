# Piloto de figurinos adicionais

Data: 09/11/2026. Lote inicial de três chamadas, ampliado com mais três para thinking das mesmas roupas e uma correção de tatuagem. Não substitui as roupas originais e não cobre o elenco completo. Sem alterações de aliases ou runtime nesta frente.

## Acompanhamento

TodoWrite não está disponível nas ferramentas desta sessão. Registro equivalente:

- [completed] Ler a direção aprovada e inspecionar neutral e portrait de Emily, Lorena e Jorge.
- [completed] Produzir e conferir três sprites transparentes separados com identidade e pose preservadas.
- [completed] Verificar arquivos, dimensões e alfa; registrar prompts, fontes e contexto; entregar ao coordenador.
- [completed] Após o lote de interiores, derivar thinking de Emily, Lorena e Jorge com a roupa nova e as referências originais da própria identidade (três chamadas adicionais autorizadas).
- [completed] Corrigir o braço da tatuagem em Lorena thinking após os props, conforme revisão do coordenador; neutral é a referência canônica (uma chamada adicional autorizada).

## Direção e decisões

Aplicadas as skills imagegen e brainstorming. O escopo, as identidades e as peças já estão definidos no plano aprovado `docs/plans/2026-11-09-integracao-arte-mundo.md`; não há nova decisão de produto pendente. A geração usa apenas o `image_gen` integrado, sem CLI/API. Cada neutral original é o alvo de edição; o portrait da mesma pessoa é referência de identidade. Não são usadas referências de pessoas do doador.

| ID / nome | Contexto proposto | Peças novas |
|---|---|---|
| developer_requirements / Emily | Outro dia de trabalho ou visita de campo vinculada à Saúde, sem figurino clínico | Sobrecamisa verde-sálvia leve aberta, blusa lisa clara e calça de sarja castanha; tênis originais |
| st_qualidade / Lorena | Pesquisa de uso ou retorno na Startup, dia ameno | Jaqueta leve azul-petróleo aberta, blusa lisa creme e jeans; bolsa, tablet, tatuagem e tênis originais |
| co_legado / Jorge | Conversa no arquivo corporativo em dia ameno | Cardigã leve azul-marinho com mangas sobre camisa clara e calça cinza; óculos no cordão, caneca e sapatos originais |

As peças propostas seguem o plano e foram escolhidas para distinguir os conjuntos pela construção, não apenas pela cor. Dia/clima/ocasião são contexto de aplicação, não nova regra de calendário. Cada saída terá somente a pose neutral de origem; outras expressões permanecem para lote posterior. Não combinar automaticamente um corpo de roupa nova com expressão de roupa antiga.

## Arquivos e fontes

Todos os finais estão em `game/images/evolucao/figurinos/`, em **1024×1536 RGBA**, o mesmo canvas dos neutral originais. Fontes integradas preservadas em `C:/Users/Felipe/.codex/generated_images/01a1c0fc-89f3-71c2-9ccb-9da75e8d98da/`. Nenhum PNG original foi sobrescrito.

### Emily

- Final: `emily_campo_neutral.png`.
- Alvo: `game/images/characters/developer_requirements/neutral.png`.
- Identidade: `game/images/characters/developer_requirements/portrait.png`.
- Origem integrada: `exec-9d55973a-b5dd-413c-ac4e-768620ca350e.png`.
- SHA-256: `036640e32e3e4d0e49fd810d384bdafffa94f9f7cf8fbe89d4ebc755364b3a2f`.

Prompt enviado:

```text
Use case: identity-preserve / precise-object-edit.
Asset type: ONE separate transparent full-body visual-novel character sprite, alternate outfit for Emily (developer_requirements).
Input image 1 = exact full-body EDIT TARGET. Input image 2 = portrait of THE SAME PERSON, identity reference only.
Change ONLY her clothing. Preserve the original head, facial features, exact smile, eyes, eyebrows, ears, skin tone, hair strands, high dark ponytail and orange hair tie. Preserve exact body proportions, silhouette height, pose, hands and fingers: left arm extended palm-up, right hand in trouser pocket, same leg stance. Do not redesign or repaint the face. Preserve her original blue canvas sneakers.
New outfit for another workday or field visit in mild weather: lightweight sage-green cotton overshirt worn OPEN over a plain ivory T-shirt; sleeves neatly rolled to just above the elbows; distinct medium warm-brown cotton twill chinos, straight tapered legs, no turned-up denim cuffs. Right hand remains in the new trouser pocket. Real change of garments, not a recolor of the original jeans. No lab coat, no medical clothing.
Match the original hand-drawn 2D visual-novel style exactly: fine dark contour, softly shaded colors, subtle paperlike cloth texture, same lighting and detail density. Keep image1's full body framing, original 1024x1536 portrait canvas, same head and foot positions and scale. One person only, complete hair and both shoes inside canvas. Output genuine transparent alpha background; no backdrop, no checkerboard painted into image, no floor, no shadow platform, no text, labels, logo, watermark or sheet. Do not add props, jewelry, badge or accessories.
```

### Lorena

- Final: `lorena_pesquisa_neutral.png`.
- Alvo: `game/images/characters/st_qualidade/neutral.png`.
- Identidade: `game/images/characters/st_qualidade/portrait.png`.
- Origem integrada: `exec-b78f0e83-aafb-4aaa-8c4b-e959f11117a7.png`.
- SHA-256: `aa540f7193318c02704d468f721b031331a0d481b812bb9584f40963d034321a`.

Prompt enviado:

```text
Use case: identity-preserve / precise-object-edit.
Asset type: ONE separate transparent full-body 2D visual-novel sprite, alternate outfit for Lorena (st_qualidade).
Input image 1 = full-body EDIT TARGET. Input image 2 = portrait of THE SAME WOMAN, identity reference only.
Edit ONLY the clothing. Preserve her original face, gentle closed-mouth smile, eyes, eyebrows, round teal glasses, freckles, reddish curly short hair, exact skin tone, age and head proportions. Keep original body proportions, height and exact pose: her left arm holds the orange tablet to her chest, her right hand raised in thumbs-up; same leg stance. Preserve the tablet, brown crossbody satchel and its long strap, forearm plant tattoo, original mustard canvas sneakers. Do not redesign accessories, face or hands.
New outfit for mild-weather user research at a startup: lightweight muted teal-blue jacket worn OPEN over a plain cream crew-neck shirt, with sleeves rolled to just above her elbows so the tattoo stays visible; ordinary medium blue straight-leg jeans with neat ankle cuffs. Remove denim bib overalls entirely: no bib, no overall shoulder straps, no overall brass fasteners. The satchel strap remains across the new jacket. Actual distinct garments, not merely recolored original overalls.
Match image1's exact 2D linework, soft shading, material texture and original lighting. Keep original 1024x1536 portrait canvas, camera framing and head/foot positions. Entire hair, both hands, satchel and both shoes fully visible.
Output real clean transparent alpha cutout, one character only. No painted background or colored glow, no floor, no contact-shadow platform, no checkerboard, no text, logos, watermark or character sheet.
```

### Jorge

- Final: `jorge_arquivo_neutral.png`.
- Alvo: `game/images/characters/co_legado/neutral.png`.
- Identidade: `game/images/characters/co_legado/portrait.png`.
- Origem integrada: `exec-42c19930-7631-426a-af5e-7eb0d469ea2d.png`.
- SHA-256: `396775845d6df640b5413fbd09782e4da3ca4b4fb0029bb0fd5ba6c5e2353545`.

Prompt enviado:

```text
Use case: identity-preserve / precise-object-edit.
Asset type: ONE separate transparent full-body 2D visual-novel sprite, alternate outfit for Jorge (co_legado).
Input image 1 is the full-body EDIT TARGET. Image 2 is this SAME MAN's portrait, identity reference only.
Change ONLY CLOTHING. Preserve his original face exactly: receding swept-back gray hair, gray moustache, forehead lines, kind eyes, small relaxed smile, ears, exact skin color, mature age and head proportions. Preserve original body height and proportions, stance, pose and both hands holding the SAME cream mug with navy stripe. Preserve the original reading glasses hanging on the brown cord and the original brown leather shoes. No younger face, no new haircut or moustache.
New outfit for a conversation in the corporate archive on a mild day: a lightweight fine-knit NAVY CARDIGAN WITH LONG SLEEVES, worn open over a plain ivory collared button shirt. This is a sleeved cardigan, replacing the original gray sleeveless vest, with visible soft cuffs and pockets. Charcoal-gray straight-leg tailored trousers, simple brown belt. Keep his glasses and cord visible over the shirt, and the pen in the shirt breast pocket if visible. Do not add a badge absent from the reference. Distinct garments, not merely recolored original vest.
Match the original 2D fine contour, soft shading, cloth texture and neutral lighting exactly. Keep original full body 1024x1536 portrait canvas, exact head and shoe positions and original scale. One person only, entire hair and both shoes within canvas.
Clean genuinely transparent alpha background, no backdrop, no colored glow or halo, no floor, no shadow platform, no checkerboard, no captions, no logos, no watermark, no character sheet, no extra objects.
```

## Revisão e aplicação

Inspeção das prévias completas: cada sprite conserva os sinais de identidade da própria referência, a pose e os objetos pessoais. Emily mantém o rabo de cavalo com elástico laranja, sorriso e gesto de palma aberta; Lorena mantém cachos avermelhados, sardas, óculos, tatuagem, tablet e bolsa; Jorge mantém cabelo grisalho, bigode, idade aparente, óculos no cordão e caneca. Houve mudança real de peças nos três conjuntos. A edição generativa pode redesenhar pequenos contornos; não se afirma identidade de pixels do rosto, apenas continuidade visual inspecionada, ainda sujeita à revisão do coordenador.

Conferência por Pillow: PNGs íntegros, RGBA, 1024×1536 e alfa de 0 a 254. Nenhum fundo foi achatado no arquivo. O RGB de regiões transparentes pode conter cor; a composição precisa respeitar o canal alfa. Há resíduos de alfa baixo fora do corpo. Nenhuma edição de pixels ou limpeza de alfa foi feita por script.

| Sprite | Caixa com alfa >127 (x1,y1,x2,y2) | Original neutral |
|---|---|---|
| Emily | (171,24,852,1513) | (170,24,854,1514) |
| Lorena | (279,24,743,1514) | (280,24,743,1514) |
| Jorge | (272,24,744,1515) | (276,24,747,1514) |

Os canvas e a altura visível dispensam mudança arbitrária de escala em relação aos neutral originais. Revisar visualmente sobre fundo claro e escuro no motor antes de aplicar. O raw preview da ferramenta não substitui a composição com alfa e a caixa de fala real.

Estado de entrega: **3/23 identidades com uma candidata de roupa adicional produzida neste lote; somente uma pose por pessoa**. Não foram produzidos novos retratos nem demais expressões, não foram alterados aliases e não houve revisão no motor nesta frente. A roupa original continua disponível. Aplicar em um dia/ocasião explícito e manter o conjunto durante a conversa; não alternar automaticamente para poses antigas com roupa diferente. Nenhuma mudança de clima é inferida apenas da roupa.

Custo registrado por volume: três chamadas ao `image_gen` integrado, sem CLI/API; preço monetário não disponibilizado pela ferramenta. Sem variantes extras ou tentativas ocultas. Sem folhas de contato ou temporários grandes nesta frente. As fontes integradas ficam preservadas no destino padrão da ferramenta; arquivos finais são entregáveis do projeto.

## Ampliação: poses pensativas

Mais três chamadas autorizadas para completar thinking das mesmas roupas, porque os encontros selecionados usam neutral e thinking. Os três thinking originais foram inspecionados antes da geração; cada chamada recebeu seu neutral novo como roupa/identidade e seu thinking original como pose/expressão. Não foi criado serious sem uso concreto.

Finais em `game/images/evolucao/figurinos/`, **1024×1536 RGBA**, alfa de 0 a 254, integridade verificada por Pillow. Emily preserva a mão no queixo; Lorena olha/toca o tablet; Jorge toca a nuca e segura os óculos. As roupas correspondem aos neutral novos, incluindo mangas longas no cardigã. Continuidade conferida na prévia; não se afirma equivalência de pixels.

### emily_campo_thinking.png

Roupa: neutral novo do mesmo conjunto. Pose/expressão: `game/images/characters/developer_requirements/thinking.png`. Origem na mesma pasta integrada registrada acima: `exec-52d8d629-937e-467c-a602-64bf6f88393d.png`. SHA-256: `c3a1181be4bfbce1ec8ed804336c18eade8bb42be5ee88f0c991fb9f9244381f`.

```text
Use case: identity-preserve / compositing. Asset type: single transparent full-body 2D visual novel sprite, Emily in the SAME alternate field-visit outfit, THINKING pose.
Image1 = approved NEW OUTFIT and identity reference: sage-green open lightweight overshirt with rolled sleeves, ivory T-shirt, warm brown twill trousers, original blue canvas sneakers. Preserve exactly this outfit's colors, construction, buttons, pockets, hem and shoes.
Image2 = ORIGINAL THINKING sprite of THIS SAME Emily. This is the exact target for POSE, EXPRESSION, body proportions, head/feet positions and framing: one hand at her chin, other hand in trouser pocket, concerned thoughtful slightly downturned mouth, asymmetrical worried eyebrows, sideways eyes. Keep original thinking's face, hair, high black ponytail with orange tie, skin and body anatomy. Change image2's CLOTHES ONLY to the approved image1 outfit; do not carry over the old jeans or old short sleeve look. Do not keep the neutral smile or extended palm pose from image1.
Exact same delicate 2D linework, soft shade, subtle cloth texture and neutral lighting. One person, full head and both shoes visible, exact1024x1536 portrait canvas like the originals. Genuine transparent alpha cutout, no backdrop/glow/floor/shadow platform/checkerboard/text/logo/watermark/sheet. No new props or accessories.
```

### lorena_pesquisa_thinking.png

Roupa: neutral novo do mesmo conjunto. Pose/expressão: `game/images/characters/st_qualidade/thinking.png`. Origem na mesma pasta integrada registrada acima: `exec-f0555f5b-101f-4c62-9288-f5f1096538e6.png`. SHA-256: `415428ca235855b4f3347430090e232e5ce7716b47edb583e00404304ef9f31a`.

```text
Use case: identity-preserve / compositing. Asset type: one separate transparent full-body visual-novel sprite, Lorena in the SAME alternate user-research outfit, THINKING pose.
Image1 = approved NEW OUTFIT and identity: muted teal-blue lightweight open jacket with rolled sleeves, plain cream shirt, medium-blue straight jeans with neat ankle cuffs, original mustard sneakers, original brown crossbody satchel. Preserve exactly this outfit, material, colors, pockets and hem.
Image2 = ORIGINAL THINKING sprite of THIS SAME Lorena, exact authority for POSE/EXPRESSION/body proportions/framing: she looks down through her teal round glasses at her orange tablet, mouth slightly pursed, one hand supports tablet while the other index finger touches its screen. Keep that head/face, short reddish curly hair, freckles, forearm tattoo, original tablet and bag, same legs/head/shoe positions. Change image2's old CLOTHING ONLY to image1's new jacket/shirt/jeans. No denim bib, no overall straps or fasteners. Do not use thumbs-up neutral pose from image1.
Preserve original fine2D contour, soft shade, cloth texture and neutral lighting. One character only, full hair/hands/satchel/both shoes visible in1024x1536 portrait canvas. Actual transparent alpha background, clean cutout. No backdrop/glow/halo/floor/platform/checkerboard/text/logo/watermark/sheet/new props.
```

### jorge_arquivo_thinking.png

Roupa: neutral novo do mesmo conjunto. Pose/expressão: `game/images/characters/co_legado/thinking.png`. Origem na mesma pasta integrada registrada acima: `exec-ba093932-80c0-4ae9-9bf2-9e3fb03036b2.png`. SHA-256: `55e02f25ec06a03eff1b5ac337bef25f241689601343d825f174e673b96f7f94`.

```text
Use case: identity-preserve / compositing. Asset type: ONE transparent full-body visual novel character sprite, Jorge in the SAME alternate archive outfit, THINKING pose.
Image1 = approved NEW OUTFIT and identity: open navy fine-knit long-sleeved cardigan with soft ribbed cuffs and pockets, ivory collared button shirt and chest pocket with pen, charcoal straight-leg trousers, brown belt and original brown leather shoes. Preserve EXACT outfit construction/colors/material/pockets/hem.
Image2 = ORIGINAL THINKING sprite of THIS SAME Jorge, exact authority for POSE and EXPRESSION: one hand touches the back of his neck while other holds his reading glasses hanging on their brown cord, head tilted looking up to the side, raised worried eyebrows, mouth slightly open. Keep image2's exact mature face, gray swept-back hair, gray moustache, wrinkles, skin, head/body proportions, stance and head/foot positions. Change image2's OLD CLOTHES ONLY to the approved outfit from image1. Keep BOTH cardigan sleeves long with cuffs at wrists, even on bent arms. No mug in this pose; it is not present in image2. Preserve original glasses and cord. No new badge or objects.
Original fine2D contour, soft neutral shading and subtle cloth texture. One person only, full hair/hands and both shoes visible, original1024x1536 portrait canvas. Actual transparent alpha cutout: no background/glow/halo/floor/platform/checkerboard/text/logo/watermark/sheet. Do not use the neutral smiling mug-holding pose from image1.
```

## Revisão no motor informada pelo coordenador

O coordenador confirmou composição dos **três neutral** no motor: alfa correto, sem halo, rostos e contornos compatíveis com o quarto novo. Capturas informadas em `X:/dev-tmp/Requirements-Whisper/integracao-original/capturas/primeira-integracao/{emily_campo_neutral,lorena_pesquisa_neutral,jorge_arquivo_neutral}.png`. Esta frente não executou o motor. A aceitação não se estende automaticamente aos thinking, que ainda aguardam a mesma revisão.

Estado após as poses: **seis PNGs, duas poses por identidade, três identidades de 23**, produzidos em seis chamadas até esta etapa. O restante do elenco fica para lotes posteriores. Encontros propostos pelo coordenador: Emily fio 2, Lorena s7 conversar e Jorge s5 conversar. Runtime/aliases ficam com ele. Originais preservados.

## Correção da tatuagem de Lorena

A revisão do coordenador encontrou inconsistência já presente entre os originais neutral e thinking: a tatuagem mudava de braço. A referência canônica é o neutral aprovado. Uma chamada adicional integrada corrigiu apenas o thinking novo: tatuagem no **antebraço direito de Lorena, à esquerda da imagem, na mão que toca o tablet**; removida do braço esquerdo que sustenta o tablet. A inspeção da saída confirmou somente uma tatuagem e continuidade da roupa/pose/rosto.

O arquivo `lorena_pesquisa_thinking.png` foi substituído conforme autorização explícita. A versão anterior descrita acima é uma tentativa superada, preservada somente na fonte integrada, não um segundo asset de jogo. Origem final: `exec-e136d408-a477-4112-92e4-a32f5caef189.png` na mesma pasta integrada. SHA-256 final: `f4793e680ae5e1a29f8ae768f94212a7a4d615ec1d01757f3ee97720b3a4159f`. 1024×1536 RGBA, alfa de 0 a 254, integridade conferida; caixa com alfa >127 (299,22,722,1516).

```text
Use case: precise-object-edit. Asset type: correction of one transparent full-body visual-novel sprite.
Image1 is EDIT TARGET: Lorena in teal jacket, cream shirt, jeans, using tablet in THINKING pose. Image2 is the CANONICAL NEUTRAL of this SAME Lorena, reference for WHICH ARM has her tattoo and its botanical design.
Change ONLY tattoo placement. There is an error in image1: the botanical tattoo is drawn on the arm at the RIGHT side of the image (her anatomical LEFT arm, the one supporting the tablet). REMOVE it entirely from that arm, leaving plain natural skin there.
Add the SAME small fine dark botanical leaf-sprig tattoo from image2 onto Lorena's anatomical RIGHT FOREARM, which appears on the LEFT side of image1: the bare forearm belonging to the hand whose index finger taps the tablet. Position naturally on the exposed forearm between rolled jacket cuff/elbow and wrist, following the arm angle, with the same size/style as image2. There must be ONLY ONE tattoo, on that right arm. Do not mirror the entire character or move arms; just correct tattoo placement.
Preserve EVERYTHING ELSE from image1 exactly: thoughtful downturned eyes and pursed mouth, face, teal glasses, red curls, freckles, jacket with rolled sleeves, shirt, jeans/cuffs, satchel and strap, tablet, hands, fingers, shoes, pose, proportions and1024x1536 framing. Preserve genuine transparent alpha background. Do not repaint face, change outfit, add symbols, background/glow/text or alter lighting. Single corrected sprite only.
```

Contagem final desta frente: **seis sprites finais, três identidades, sete chamadas integradas**, incluindo uma correção. Nenhuma alteração por script nos pixels. O coordenador homologou visualmente os demais pares de roupa/rosto; a correção de Lorena foi enviada para sua revisão final. Não se afirma cobertura do elenco inteiro.
