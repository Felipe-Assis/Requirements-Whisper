# Cozinha e cinema — bases refinadas

12/11/2026 · tarefa `task_d94c38498f10` · base canônica Renpy Projects/Requirements-Whisper.

**Entrega de arte: seis PNGs gerados com image_gen built-in e inspecionados visualmente.** Quatro caminhos existentes refinados; dois novos estados. Integração e composição não foram executadas nesta frente. Não houve edição de runtime, HTML, áudio ou CG, nem SDK, helpers ou commit.

O [manifesto](manifesto-cozinha-cinema.json) registra prompts integrais, referências, saídas nativas, hashes e dimensões. Os quatro originais estão preservados em [originais-cozinha-cinema](_deprecated/originais-cozinha-cinema/). As cópias finais mantêm os bytes do gerador, sem filtro ou redimensionamento local. As âncoras de cozinha ampla e cinema aceso foram aceitas visualmente antes de derivar os demais estados.

## Rastreio antes da produção

- `game/data/favores_mundo.rpy:28` usa `republica_cozinha_tarde.png`; o alias noturno na linha 71 usava o mesmo arquivo com matriz azul/escurecimento. O favor jantar permite almoço (`game_hour < 15`), fim de tarde e revisitas. Por isso a nova base diurna usa luz de dia, sem pôr do sol fixo, e há noite própria.
- `game/logic/favores_mundo.rpy:317` posiciona a panela em `(900,600)`, tamanho `(210,150)`; bilhete/tigela em `(1130,610)`, tamanho `(190,130)`, com condições de posse/conclusão. Esses props não foram pintados no BG. Pote privado, alimentos, receita e mesa extensível continuam dependentes do estado da história.
- `scene_4_retorno_casa:57` e `rota_startup/st_03_casa_sem1:59` usam `bg/cozinha_noite.png`. Conforme orientação posterior da coordenação, essa câmera foi incluída: representa a mesma República, não uma cozinha por rota.
- Cinema: aliases acesa/escura nas linhas 11–12, variantes noturnas por matriz nas linhas 56–57. O seletor `FAVORES_BG` apontava sala e cabine para escura. Isso não prova uma câmera de cabine; a imagem continua sendo o auditório.
- `game/story/favores/06_cineclube.rpy` distingue preparação, curta, comentada autorizada e roda. O título textual é **Quando a rua acorda**; portão é o primeiro quadro. A cópia curta tem portão → toalha → frutas → ônibus, escurecimento/créditos. O trecho da parada só pode entrar separado após autorização. Não há cópia longa recebida.
- O retorno ao foyer/cabine usa atalhos, não uma porta física que deva ser acrescentada ao fundo da sala. Não foi inventada porta nova.

## Arquivos e aceite visual

| Arquivo | Resultado |
| --- | --- |
| `game/images/favores/bg/republica_cozinha_tarde.png` | Âncora ampla refinada: fogão/coifa e pia em inox, geladeira de esmalte claro, armários verde-cinza, laminado bege e cerâmica distintos. Pequeno reparo na porta do armário, desgaste de puxadores/geladeira e louça de reserva na prateleira alta comunicam uso econômico. Corredor e tampos livres; janela, eletrodomésticos, estante e mesa mantêm posições. |
| `game/images/favores/bg/republica_cozinha_noite.png` | Novo arquivo: janela com exterior escuro, reflexos das luminárias, iluminação local no teto/coifa e ausência de sombras solares. Mesma geometria da âncora, sem filtro azul. |
| `game/images/bg/cozinha_noite.png` | Câmera fechada preservada, com materiais/reparo/eletrodomésticos coerentes com a ampla. Canecas do tampo removidas; celular da planilha e refeição devem ser props. A posição do pendente foi conservada nesta câmera. |
| `game/images/favores/bg/cine_sala_acesa.png` | Âncora refinada para acolhimento e conversa: teto/arandelas acesos, balizamento, tecido vinho com textura, madeira de brilho contido e tela fosca sem emissão. Os cinco figurantes fixos foram removidos para não impor presença em todos os estados. Fileiras, moldura e corredor preservados. |
| `game/images/favores/bg/cine_sala_escura.png` | Blackout/fim/intervalo: plafons e arandelas apagados; apenas balizamento quente e leve preenchimento mantêm leitura das cadeiras. Tela escura sem emissão. Não serve de estado de conversa iluminada nem de filme em curso por si só. |
| `game/images/favores/bg/cine_sala_projecao.png` | Nova base de luz para projeção: teto/arandelas apagados, luz neutra da tela nas bordas superiores das cadeiras, moldura e teto próximo; queda de intensidade em direção à câmera. Tela sem conteúdo, destinada à camada contextual existente. **Não mostrar sozinha como o filme.** |

As variantes conservam posições principais por inspeção comparativa. Não é garantia pixel a pixel: detalhes de textura e pequenos contornos podem variar. As duas câmeras da cozinha são vistas diferentes; não compartilham coordenadas de props. A ampla conserva luminárias embutidas, a fechada conserva seu pendente; essa diferença preexistente não foi convertida numa reforma da planta. A continuidade entregue é de móveis, acabamentos e sequência fogão/pia/geladeira.

## Contrato para o integrador

1. Remapear o alias noturno da cozinha ampla para `republica_cozinha_noite.png`, retirando a matriz anterior. O arquivo de dia deve continuar servindo ao almoço/fim de tarde conforme o relógio. Não aplicar outra camada azul sobre a noite produzida.
2. Cinema sem janela não precisa de uma segunda coloração para a noite externa. Selecionar por estado da sessão: **acesa antes/depois**, **projecao durante quadros**, **escura em blackout/fim/intervalo**. Isso ainda depende de implementação no consumidor.
3. Compor os assets existentes `cine_quadro_portao`, `cine_quadro_toalha`, `cine_quadro_frutas` e `cine_quadro_onibus` na tela; preservar ordem e fim da curta. Texto essencial/créditos ficam em UI. `cine_quadro_conversa_parada`/foto autorizada dependem do ramo comentada e da autorização, nunca uma continuação automática do filme.
4. A tela do PNG 1536×1024 ocupa aproximadamente os cantos `(448,184)`, `(1256,177)`, `(1256,525)`, `(448,518)`. Confirmar medidas no arquivo final e a transformação `fit="cover"`: no canvas 1920×1080, o 3:2 pode sofrer corte vertical. Não usar essas coordenadas nativas diretamente como hotspots de 1920×1080. A área é quase frontal, mas tem leve inclinação; testar encaixe e letterbox do conteúdo, sem esticar personagens do quadro.
5. A luz de projeção é uma aproximação neutra estática, não responde automaticamente à cor de cada quadro. Ao apagar a tela, mudar para escura; ao iniciar conversa, mudar para acesa. Manter artefato legível em inspeção quando necessário, sem ler texto minúsculo no raster.
6. **Roda de relatos não cabe nas fileiras fixas.** Usar composição própria/relato ou UI coerente; não afirmar que este PNG mostra cadeiras em círculo. Não pintar longa assistida, público permanente ou foto de grupo antes de consentimento.
7. Panela e bilhete/tigela continuam condicionais. Conferir apoio dos sprites nas coordenadas existentes após o `fit="cover"`; a geometria foi preservada para não deslocar os apoios, mas esta frente não validou o resultado no motor. Mesa extensível deve permanecer recolhida quando a passagem precisa estar livre. Louça de reserva no alto não é inventário nem alimento compartilhado automaticamente autorizado.

## CGs e limites

Não foi encontrada chamada de CG nos dois trechos de cozinha citados nem em `06_cineclube.rpy`. `j5_casa` está ligado a `joice_semana_8`, não foi tratado como cozinha da República. Assim, nenhuma CG foi regenerada por inferência de nome ou tema. Se a integração encontrar outra imagem que efetivamente compartilhe estes enquadramentos, comparar materiais e luz antes de mudar a CG.

A aprovação visual aqui cobre as bases: materiais, fontes luminosas, continuidade e ausência de props mutáveis fixos. Não cobre filme composto, plateia contextual, poses sentadas, HUD/caixa ampliada, interação, save/load ou gatilhos de troca de estado. **O filme e a cena de jantar não estão declarados completos por esta entrega de fundos.**

Nenhum temporário local foi necessário, nenhum Docker foi usado. Originais do gerador permanecem preservados com cópias finais no projeto. TodoWrite não está exposto neste terminal; o rastreio foi documentado aqui, sem simular uso da ferramenta. Manifesto e dependências encaminhados ao integrador `ctx_025ed6959295` e à coordenação.
