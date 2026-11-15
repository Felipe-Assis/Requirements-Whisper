# Revisão independente — mapa e materiais (15/11)

Escopo: `68117a0..c45d8d2` na branch `Felipe-Assis/jogabilidade-terra` (bb53b70, 080b2d0, 72bc9e3 e c45d8d2), com comparação de interface à main `6fdf214`. Revisão somente leitura; nenhum merge, execução adicional de testes, edição ou limpeza do checkout.

## Veredictos

- **SPEC: aprovado para o lote**, com limites de validação e compatibilidade descritos abaixo. Não implica fechamento de E1/E2 global.
- **QUALIDADE: aprovado para o lote**, sujeito à validação integrada posterior com a main e aos pontos de outros responsáveis.

## Achados

- **Critical:** nenhum identificado.
- **Important:** nenhum identificado na interface estática analisada. Não há prova de funcionamento integrado até a integração e testes correspondentes.
- **Minor — `game/logic/correspondencia.rpy`, `anotacoes_disponiveis`:** saves antigos entre a primeira visualização das notas e o marco posterior não têm flag histórica que comprove a leitura e podem não oferecer imediatamente a reabertura. O fallback por marco evita antecipar conteúdo e libera após o marco; limitação relatada pelo autor, não perda demonstrada de estado existente.
- **Minor — `game/scripts/mechanics/mapa_screen.rpy`, `_im_balao_livre`:** a colisão usa estimativas de largura dos nomes e altura das linhas, e retorna à posição original se não houver área candidata. Os testes e capturas são úteis, mas não comprovam ausência de sobreposição em todas as combinações de pessoas, textos maiores e idiomas. Manter essa verificação na integração, sem tratar geometria como 18 playthroughs.

## Evidências e limites

- O diff de mapa posiciona marcador por local, trata as exceções de Orla, Mercado e Galeria, desloca rótulos de Casarão/Instituto conforme posição do jogador e desloca balões; ao separar um balão expandido, acrescenta o nome do local. Capturas finais fornecidas incluem Mercado e Subestação separados: examinei `subestacao/subestacao_topo_maior.jpg` e `rotulos-ajustados2/rotulo_bandejao_maior.jpg`, com marcador e nomes legíveis nesses estados. A captura `mapa-real3/mapa_real_startup_favor_mercado_atelie.jpg` é anterior aos últimos ajustes e não substitui a evidência final do Mercado. Não inspecionei visualmente os 36 arquivos individuais nesta revisão.
- `im_mapa` intercepta Tab e Shift+Tab por foco; o relatório registra regressão com ausência de foco inicial, fonte normal/maior e verificação de que skip não ativa. A preferência de movimento condiciona salto, brilho, oscilação, marcador e zoom; o autor comparou duas capturas estáticas de trajeto. Não interpreto a comparação como audição nem como teste de todo o jogo.
- Materiais de Saúde, Startup e Corporativo agora usam documentos de consulta; disponibilização é registrada no ponto da cena, com fallback por marcos posteriores, sem adicionar acertos por abrir. As capturas `documentos-entrega/material_sa_doc_revisao_dr01_maior.png` e `material_st_doc_riscos_maior.png` mostram texto e ação visíveis na condição fotografada. O relatório registra 61 casos/132 asserções para documentos, incluindo Esc, save/load, rollback e não antecipação; o save legado é sintético e foi feito com uma cena antiga isolada, não build histórica integral.
- Narração: alterações selecionadas explicitam IDs e envolvem ações com itálico, preservando falas e listas na amostra de diff; examinei `capturas/narracao-comparada.jpg`, com seis casos antes e seis depois, normal/maior. Os trechos Startup e Corporativo comparados já eram em itálico. O relatório registra testes de localização para IDs órfãos e troca de idioma; não é aprovação global de idiomas. As traduções locais/ignoradas reconciliadas devem ser preservadas, sem limpeza nesta revisão.
- Registros do autor: 33 intermissões/182 asserções, 83 fachadas/358, 58 retornos/179, 36 inspeções de âncora para 18 lugares em dois tamanhos e 22 testes Python passaram; lint final sem diagnósticos. A inspeção forçada das âncoras e estimativa geométrica não equivalem a playthrough de cada lugar. A fixture `game/tests/retornos_continuidade.rpy` fecha o documento com Esc e mantém a asserção do relógio e os demais testes de chegada; não mascara o tempo. Não repeti suítes sem lacuna identificada.
- Interface com main `6fdf214`: `git merge-tree 68117a0 6fdf214 c45d8d2` não apresentou marcadores de conflito textual. Sol alterou menus, `questao`, orientação e `decisao_adequada` em trechos adjacentes aos documentos de Terra; essas alterações devem permanecer na integração, que ainda precisa de teste semântico. Examinei as referências de áudio nas cenas tocadas: as falas de voz/transição relevantes permanecem; os callbacks removem tags de formatação antes da comparação exata. As duas correspondências com aspas escapadas exigem consideração da representação Ren'Py, não evidenciam conflito novo. Também devem ser preservados os cues de Opus, sem afirmar audição.

## Pendências fora do fechamento deste lote

Integrar com main preservando as duas frentes e rodar os testes das cenas combinadas, incluindo dicas/questão/adequação e cues por texto; conferir visualmente cenários reais de mapa, nomes, balões e fontes/idiomas em combinações representativas. S17, S19 e S21 continuam abertos com outro responsável; E1 global não está concluído. Não houve escuta humana, teste global de idiomas nem playthrough completo independente nesta revisão. Preservar `game/tl` reconciliado, evidências e arquivos/saves existentes para o coordenador.
