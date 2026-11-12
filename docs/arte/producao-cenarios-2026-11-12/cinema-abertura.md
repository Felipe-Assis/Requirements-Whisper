# Maré de Estrelas — produção e QA

Entrega de 12/11/2026, tarefa task_2089d1c6ea8f. O nome histórico deste manifesto foi mantido; a utilização aprovada passou a ser uma sessão alternativa na revisita ao cinema, não uma abertura anexada à missão.

Foram produzidos três quadros planos com image_gen built-in, referências inspecionadas com view_image e âncora aprovada visualmente antes das continuações. Prompts integrais, fontes preservadas, referências e SHA-256 constam em cinema-abertura.json. As cópias no jogo têm o mesmo hash das saídas originais. Nenhum arquivo anterior de Portão/Quando a rua acorda foi substituído.

| Arquivo em game/images/favores/cinema/ | Conteúdo e revisão |
| --- | --- |
| mare_estrelas_01_nave.png | Nave científica artesanal sobre oceano bioluminescente; casco cerâmico, sensores de cobre, flutuadores assimétricos e iluminação localizada. |
| mare_estrelas_02_observatorio.png | Tripulante adulto com capa meteorológica em observatório de basalto; continuidade de oceano, cúpula, cerâmica e cobre. |
| mare_estrelas_03_aurora.png | Carta celeste material em primeiro plano, aurora abrindo horizonte e observatório reconhecível. |

Todos os PNG foram decodificados e medidos: 1672 × 941, aproximadamente 16:9. O pedido de 1920 × 1080 não foi atendido nativamente pelo gerador; os arquivos foram preservados sem reamostragem ou filtro. Não há texto, marca, interface ou personagem de franquia identificável na inspeção. A avaliação é visual, não pesquisa exaustiva de similaridade.

São três cenas ilustradas estáticas, não vídeo nem longa de 18 minutos. A narrativa da missão, incluindo o portão, a toalha, frutas, ônibus e a divergência de duração, permanece independente. Legendas, transição, saída antecipada e seleção de sessão pertencem ao integrador.

## Encaixe no telão

A referência final inspecionada foi game/images/favores/bg/cine_sala_projecao.png, 1536 × 1024. Cantos internos estimados visualmente: (448,184), (1256,177), (1256,525), (448,518). Existe leve inclinação; são medidas de composição, não uma máscara calibrada pixel a pixel.

O integrador informou a área lógica (x=560, y=122, largura=1010, altura=435) em 1920 × 1080 usando bg_cobrir central. Ela corresponde à escala 1,25 e ao corte vertical de 100 pixels. Como o telão é mais largo que o filme, usar contain com barras laterais, centralizado, evitando esticar os quadros. Validar bordas/máscara na captura de runtime; um encaixe retangular pode exigir pequeno recuo por causa da inclinação.

Não executei SDK nem alterei runtime, HTML, áudio ou CGs desta missão. QA de exibição, salvamento e rollback é responsabilidade do integrador. Nenhum temporário novo foi criado em C:; as saídas originais do gerador foram preservadas no local padrão registrado no manifesto.
