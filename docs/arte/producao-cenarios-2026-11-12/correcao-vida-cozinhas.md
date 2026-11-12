# Correção de vida nas cozinhas

Feedback autorizado de 12/11/2026: acrescentar uso cotidiano, mantendo circulação e objetos de quest em camadas. Seis PNGs foram editados por image_gen, vistos individualmente e conferidos por hash contra os nativos, todos 1536×1024. Originais imediatamente anteriores estão em `correcao-vida-cozinhas-originais/`; prompts, referências, QA e hashes completos em `correcao-vida-cozinhas.json`.

## Alterações

- `game/images/favores/bg/republica_cozinha_tarde.png` e `republica_cozinha_noite.png`: estante com pratos, canecas variadas, tigelas de reserva, copos, pote, recipientes fechados, jarra e panelas guardadas. Utensílios/limpeza à direita da pia, pano de prato e café com xícara no apoio à esquerda do fogão. Mesa, corredor, fogão e apoio à esquerda da pia continuam livres.
- `game/images/bg/cozinha_noite.png`: mesmos objetos visíveis na câmera fechada para continuidade; estante continua fora de quadro, pendente original preservado. O pano ocupa puxador adjacente ao da câmera ampla; não se afirma registro geométrico pixel a pixel entre câmeras.
- `game/images/bg/empresa_cafe_manha.png`, `empresa_cafe_tarde.png`, `empresa_cafe_noite.png`: removido micro-ondas da bancada, mantido apenas o suspenso. Escorredor com pratos/copos e talheres no lugar liberado; café, duas xícaras e açucareiro em bandeja, pano e marcas discretas de uso. Avisos legíveis: “LAVE SUA XÍCARA” e “APAGUE A LUZ AO SAIR”, com ícones simples, sem rabiscos.

A galeria do catálogo foi inspecionada como referência de materiais; não houve cópia de sua arquitetura. As âncoras diurnas foram vistas e aceitas antes de derivar manhã/noite. Noites preservam iluminação local e exterior escuro, sem filtro azul.

## Apoios e recaptura

O integrador forneceu em `msg_757bddda370b`, canvas 1920×1080: panela com âncora inferior `(610,502)` e tamanho160×115; tigela/bilhete `(800,501)` e tamanho155×105. Em `bg_cobrir` padrão isso corresponde aproximadamente a apoios nativos `(488,482)` e `(640,481)`. Estas regiões do fogão e bancada esquerda da pia permanecem vazias nas duas imagens amplas. O café ambiental fica lateralmente, aproximadamente x335..413/y440..514 nativos, fora desses apoios; utensílios estão após x830.

Polo: bandeja ocupa aproximadamente x425..603/y470..560, escorredor x830..1015/y410..535; trecho central disponível aproximado x620..765/y535..560. A área livre é menor do que no manifesto anterior `polo-refinos`: revisar qualquer prop que usasse a bancada inteira. As coordenadas são estimativas visuais, não substituem captura no motor.

Louça/café ambientais estáticos agora são escolha explícita do usuário; não representam inventário ou refeição de quest. Panela ativa, bilhete, tigela narrativa e celular permanecem camadas. Os avisos estão legíveis no PNG nativo; tradução/acessibilidade futura pode exigir camada de texto.

- [x] Seis originais preservados e referências vistas.
- [x] Seis gerações e inspeções finais; hashes das cópias iguais aos nativos.
- [x] Apoios de quest considerados e integrador comunicado.
- [ ] Recaptura runtime com props/interface: integrador.

Sem SDK, runtime, HTML, áudio, cinema ou commits. Fila adicional recebida em `msg_526fde93e16f`: cafés públicos, registrada separadamente; não substitui esta entrega.
