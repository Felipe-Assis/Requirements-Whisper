# O que aparece atrás da peça da frente quando a câmera anda

Frente evo/tras, 01/01/2027. Pedido: claude-opus-5-6, esforço high. Execução: Claude Opus 5.6, sem subagentes.

## O que mudou

| Commit | O que faz |
|---|---|
| a8b32140d | Pinta o parque inteiro atrás da árvore da frente do Aterro, nas três luzes. |
| 38c7d5f95 | Tira os pontos cinza do miolo da segunda árvore à tarde e a emenda reta da grama. |
| 2099a94c8 | Pinta o que fica atrás do móvel em cinco lugares: copa do casarão, sala de vidro (dia e noite), sala do quadro, balcão da galeria (dia e noite) e consultório à noite. |
| 824114db9 | O teste da borda do Aterro conta só o contorno que fica, e não o bando que passa. |
| 87f1e248a | Mesa da copa do Aterro no sol baixo das 17h30 às 19h, no plano aberto e no fechado. |

A lista da busca, com os movimentos de câmera de cada cena, está em `lista.md`.

O fundo pintado dos cinco lugares só entra com a câmera 2.5D. Parado, o jogo usa o mesmo fundo de antes.

## Prova

- **Canto do Aterro** (câmera à direita, x 30–65, y 0–55): o bloco marrom e cinza some de dia e à tarde. Foto em `provas/canto_aterro_antes-depois.jpg`.
- **Antes e depois**: uma folha por lugar e luz em `provas/`, olhadas uma a uma.
- **Teste da borda.** Contar só o ponto escuro em todos os instantes, no lugar exato, não serve: o contorno antigo balança com o vento, e a medida caía de 8 para menos de 1, abaixo do limite. O teste deixaria passar o defeito. Agora ele aceita uma linha escura a até 6 pontos dali nos três instantes, em 2 segundos. O limite continua 3.

| Arte | Um instante só | Regra nova | Resultado |
|---|---|---|---|
| Antiga com contorno, dia e tarde | 8,3 e 7,0 | 8,0 e 6,8 | reprova |
| Atual, com o pior bando de pássaros posto na área | 3,1 e 3,5 (pico de 5,7) | 0,0 e 0,0 | passa |
| Atual, noite | 0,0 | 0,0 | passa |

- **Sobra atrás do móvel**: `tools/test_atras_moveis.py` compara o fundo pintado com o móvel que saiu. Ele não acusa a arte antiga da sala do quadro nem a do consultório; nesses dois a prova é a foto.

## Câmera parada, ponto a ponto

Fotos de 2880 × 1620 (4.665.600 pontos).

| Lugar | Pontos que mudam mais de 2 níveis | Onde |
|---|---|---|
| Galeria, dia e noite; consultório | 0 | — |
| Sala de vidro, dia e noite | 4.498 e 4.038 (0,1%) | ao lado da perna direita da mesa |
| Copa do casarão | 8.634 (0,2%) | contorno do móvel |
| Sala do quadro | 4.646 (0,1%) | contorno do móvel |

No Aterro mudam mais de 8 níveis 0,25% dos pontos de dia, 0,40% à tarde e 0,19% à noite. À tarde isso inclui a limpeza dos pontos cinza pedida. Não é igualdade absoluta nesses lugares; olhando as fotos lado a lado, não se nota diferença.

## Copa às 18h

Imagens novas pela `tools/cenarios/poente.py`. Rodada inteira, ela repetiu os outros poentes sem mudar nenhum arquivo. Foto de 15h e 18h em `provas/copa_18h_antes-depois.jpg`. O plano fechado da mesa também ganhou o sol baixo: sem ele, a conversa das 18h cortava de volta para o céu do meio-dia. O abrigo de chuva não mudou.

Encaixe: o nome novo entrou em `movimento_ambientes.rpy`, `luz_planos.rpy`, `sombra_planos.rpy` e `luz.tsv`, que são de outras frentes. São só acréscimos à lista dos `_poente`.

## Testes, depois de juntar a evo/junta (b7fe643fb)

Passaram: `conferir_fundos`, `evo_abertos` (144 verificações), `camera25d` (119), `cenario_frente` (9), `evo_movimento` (9), `vida_lugares` inteira (1.020), `evo_luz` (11), `planos_g2` (99), `fundo_seco_copa` (292), `mapa_vivo::troca_de_luz` (9) e `evo_fotos::lugar_do_fundo_por_expressao`. Lint sem aviso.

Testes Python: 83 dos 89 módulos passaram, sem rodar `test_full_catalog`. Os outros seis param em arquivo que não existe nesta cópia, em `docs/arte` e `docs/catalogo`: `test_catalog_preservation`, `test_catalogo_extras_manifest`, `test_harmonizacao`, `test_interiores_integracao`, `test_revisao_rayane_italo` e `test_varal_serie`. Os 44 erros são todos `FileNotFoundError`.

`compatibilidade_g2` não foi usada: ela pede um save feito na versão 26e1753e. Salvar e carregar nos planos externos passa em `planos_g2`.

Testes alterados: `test_campeonato`, `fundo_seco_copa`, `planos_g2`, `mapa_vivo` e `evo_abertos` passaram a cobrir as 18h da mesa da Copa.

## Observações

- As artes de trás vieram de nove gerações com `tools/arte/gerar_codex.py` (três do Aterro e seis dos interiores), a ferramenta de pintura indicada no pedido.
- Na sala do quadro, o encosto da cadeira ainda faz um degrau de uns 8 pontos na borda da mesa quando a câmera anda. Já era assim: o recorte antigo do móvel leva uma tira da cadeira. Consertar mudaria a arte parada.
- Não há texto novo para traduzir, nem mudança de label, `from` ou variável salva.
- Auditório do Demo Day e copa do café da empresa só mostram sobra em posição de câmera que nenhuma cena usa.
- Apagados no fim: a cópia de teste `projeto/` e `saves/`. Ficam `provas/`, `saidas/`, `fotos/` e os rascunhos de pintura até a junção ser aceita; depois podem sair.
