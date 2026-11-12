# Ateliê e Pontes — atividade e decoração

Quatro imagens atualizadas em 12/11/2026 com `image_gen` built-in: `mercado_atelie_tarde/noite.png` e `pontes_sala_fazer.png`/`pontes_sala_fazer_noite.png`, em `game/images/favores/bg/`. Todas 1536×1024, vistas individualmente. Originais desta rodada preservados em `atelie-pontes-vida-originais/`; prompts, hashes, origens e tentativas descartadas no JSON homônimo. Esta rodada sucede o refino anterior: o manifesto anterior é histórico, não contém os hashes correntes.

## Vida e decoração fixa

Ateliê: máquina de costura apoiada no gabinete esquerdo, linhas azul/creme, tesoura, tecido estampado de estoque dobrado, molde genérico em trabalho, fita/régua e molde de vestuário exposto na parede. A cadeira central continua disponível para a peça de Joice. As ferramentas e o tecido representam uso habitual, não uma roupa pronta ou conquista do jogador.

Pontes: desenhos de flor, casa e ramo de oficinas anteriores no varal; porta-pincéis cerâmico decorado, papéis/cartolinas, cola, retalhos, régua e tesoura na bancada. Além da recuperação dos desenhos, o organizador decorado e os materiais dão identidade ao trabalho cotidiano. A bancada conserva um trecho livre à direita para a sessão atual. Não há novo balcão de atendimento ou necessidade de inventar funcionário nesses ambientes.

## Conteúdo que continua separado

- Ateliê: carretel coral condicional, peça original/simplificada de Joice, manequim com peça e retalho da atividade. Os carretéis pintados são azul/creme, não duplicam o coral interativo.
- Pontes: caderno do jogador, papel da sessão, resultado de reforçar/manter a dobra e chave retirada/devolvida. Os desenhos expostos são acervo de oficinas anteriores, não resultados do jogador.

## Apoios e continuidade

A máquina ocupa o antigo ponto do carretel coral. Integrador avisado em `msg_a267f2f72302`: apoio sugerido no extremo direito da bancada traseira, centro-base nativo `(700,439)`, a confirmar em captura após conversão por `bg_cobrir`. Não usar diretamente essa coordenada no canvas 1920×1080. Cadeira central e circulação permanecem livres. Pontes oferece faixa nativa x820–950/y488–508 para material atual.

Duas tentativas do ateliê foram rejeitadas por baixarem demais o tampo. A terceira reduziu a alteração, mas ainda há variação local aproximada de 15px e pequeno arredondamento da borda: **não é preservação pixel a pixel**. Câmera, portas, cadeira, araras e espelho permanecem visualmente alinhados. Conferir qualquer apoio na bancada traseira; originais intactos permitem revisão posterior.

As noites foram derivadas após inspeção das âncoras diurnas. Objetos, desenhos e posições se repetem entre períodos, com luz motivada pelas luminárias existentes, exterior escuro e sem sombras solares. Paleta e direção de luz foram mantidas por período; pequenas diferenças de textura e contorno são inerentes às saídas. O espelho conserva arquitetura estática, sem prometer reflexo de props ou personagens.

## QA e limites

Quatro saídas inspecionadas e dimensões/hashes conferidos. Nenhuma alteração em runtime, SDK, áudio, HTML, CG, cafés ou escritórios diurnos; festa/cinema seguem a entrega anterior. Falta QA de apoio do carretel, props da sessão, sprites e HUD no motor. Sem commit isolado.

TodoWrite indisponível nesta sessão; rastreio/contrato, produção/inspeção e documentação concluídos. Originais e tentativas preservados como proveniência; nenhum temporário descartável criado.
