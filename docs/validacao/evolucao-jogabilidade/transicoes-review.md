# Revisão independente — fundos de transporte

Escopo: commit `258aefec2b95ef8363f405bb65e7cee530bd508a`, base `4fef5dc`, no worktree de arte. Examinei a folha, os quatro PNGs individuais, os manifestos, a direção consolidada e referências originais de ônibus e metrô. Não houve alteração do checkout nem ensaio no motor.

## Veredictos

- **SPEC: aprovado.** Há duas cenas distintas para cada meio, com dia e noite, e os quatro arquivos atendem às dimensões e à opacidade pedidas.
- **QUALIDADE: aprovado.** A linguagem ilustrada e o detalhamento combinam com as referências examinadas, com composições e iluminação distintas. A legibilidade efetiva da HUD permanece sujeita à integração.

## Achados

- **Critical:** nenhum.
- **Important:** nenhum.
- **Minor — `docs/arte/jogabilidade-20261114/direcao-inventario.md`:** a consolidação corrige o estado antigo de emotes e notebooks, mas ainda não aponta para a nova família de transporte ou seu manifesto. Os arquivos e a proveniência existem; acrescentar uma referência ao inventário facilitaria a descoberta.
- **Minor — `game/images/evolucao/jogabilidade/transicoes/onibus_dia_azul.png`:** no quarto inferior há sombras e faixas de calçada, ao contrário da plataforma mais uniforme; o espaço é relativamente livre, mas o contraste do texto e do cartão sobre ele deve ser conferido no motor. Não se pode afirmar que a HUD real está legível sem essa composição.

## Evidências

- `transicoes-manifesto.json` registra ferramenta, modelo não informado, prompts, referências, processamento, formato, dimensões e SHA-256 por arquivo. Os oito caminhos de referência declarados existem. Conferi os quatro hashes com os arquivos e todos coincidem; os quatro PNGs abrem como RGB 1920×1080, portanto sem canal alpha e opacos. O HEAD do checkout corresponde ao commit pedido e `git diff --check 4fef5dc 258aefe` não produziu erros.
- A folha e os originais individuais mostram ônibus azul de lado no ponto durante o dia, ônibus vermelho visto por trás à noite, plataforma aberta de metrô de dia e interior de vagão à noite. Não são variações meramente cromáticas: câmera, meio, cenário e composição mudam. A luz natural diurna e a combinação de ambiente escuro com iluminação artificial noturna são plausíveis.
- Os ambientes e contornos guardam relação visual com as referências `game/images/bg/transicao_onibus_dia.png` e `game/images/bg/transicao_metro.png`, mantendo novos enquadramentos. Não há texto legível, logo ou protagonista identificado nas quatro imagens. As regiões inferiores são predominantemente pavimento, via, plataforma ou piso do vagão, sem elementos narrativos essenciais.
- A direção consolidada deixa explícitas as limitações de revisão e validação no motor da frente anterior; não altera assets ou runtime. Os arquivos não rastreados preexistentes `0` e `n` foram preservados.

## Etapa seguinte

Terra ainda precisa integrar o runtime e verificar, em cada cena e resolução aplicável, o posicionamento da imagem e a legibilidade da HUD real, inclusive contraste sobre a calçada diurna e a via noturna. A seleção e aprovação visual humana continuam pendentes. Esta revisão não executou o jogo nem fez afirmação de teste no motor.
