# Preparação visual das cenas dos favores (antes das CGs)

**Status em 11/11/2026 (Sol).** Rodada curta de runtime: só o que aparece na tela, com arte que já existe. Não muda ID, agenda, custo, escolha, recompensa nem retorno. Nenhuma CG, áudio ou conquista foi acrescentada, e nenhuma arte foi gerada. Plano: [`../plans/2026-11-11-preparacao-visual-cgs.md`](../plans/2026-11-11-preparacao-visual-cgs.md).

## O que mudou

| Cena | Antes | Agora |
|---|---|---|
| Jardim de Joice (`favor_jardim_joice`) | fundo e gato genéricos | fundo `jardim_joice` + `gato_deitado`; some o gato na etapa da tigela; gato pequeno (zoom 0,13, cerca de 190 px) no piso à frente do banco, sem cobrir a bancada |
| Jardim, semana 5 | mesmo fundo seco | variante de chuva **derivada** do fundo seco por `matrixcolor` (não é arte nova) |
| Jardim à noite | fundo claro | variante noturna derivada já existente (`favor_jardim_joice_noite`) |
| Roupa de Joice nos favores | `campus_*` fixo | segue a rotina real (`JOICE_ROTINA`): casa, chuva, passeio ou celebração; fora de casa volta para `campus` |
| Concurso, etapa `evento` (semana 7) | roupa de campus | `passeio_neutral`, a roupa da rotina da semana 7. A fala "vim vestida de sobra" não prova que seja a peça projetada: a cena não mostra resultado, prêmio nem peça nova |
| Campus, segundo passeio | sala de estudo | praça (`favor_praca_<manhã/tarde/noite>`), ao ar livre, na luz do horário |
| Joice, passeio da semana 7 | fachada do Instituto | praça (`favor_praca_tarde`; o fundo troca por período) |
| Pingo (`14_animais`) | uma pose, grande | `pingo_deitado` no plantão e no retorno, `pingo_sentado` ao chegar na visita, `pingo_guia` só se o passeio aconteceu (caminhar ou trecho curto); em "conversar no banco" volta a `pingo_deitado` |

**Escala e chão (calibrados nas capturas).** Cada pose tem escala própria, porque os PNG têm o animal em proporções diferentes no mesmo canvas: gato 0,13; Pingo no plantão (sala) deitado 0,20, pés em y 700. Na entrada do Centro Pontes ele fica no patamar diante da porta, à esquerda da rampa (x 790, pés em y 688, acima da caixa de diálogo nas duas fontes), menor por estar mais longe: sentado 0,12, com guia 0,15, deitado 0,13. Nunca sobre o gradil, o portão ou a mureta (o primeiro posicionamento, no portão, foi reprovado na revisão). O chão é físico e fixo, igual com texto normal e maior: pés do gato em y 735; o diálogo pode cobrir parte do corpo, como num cenário real. Nenhuma arte nova.

Expressões só entram quando a fala combina e a imagem existe (`favor_joice_imagem` cai para `neutral` e depois para `campus_neutral`).

## Limpeza e retorno ao cenário do chamador

Cada história com sprite virou um envelope `favor_historia_X(etapa)` que guarda a tela antes (`favor_cena_guardar`), chama o corpo `favor_historia_X_cena(etapa)` e, em qualquer saída (recusa, adiamento, folha cancelada, fim normal), chama `favor_cena_restaurar`. A restauração esconde **só** as tags que a história trouxe (`favor_pessoa`, `favor_banco`, `favor_animal`, `joice`, `npc_roommate`) e devolve o fundo de antes; um sprite que já estava na tela fica. As histórias usam `show expression ... as bg`, nunca `scene`, para não apagar a cena do chamador. O despachante (`favor_op_fechar`) também esconde a lista `FAVORES_TAGS_CENA`, incluindo `favor_animal`.

Ajudantes novos (`game/logic/favores_mundo.rpy`): `favor_cena_guardar/restaurar/limpar`, `favor_joice_roupa/imagem`, `favor_bg_externo`, `favor_bg_jardim`, e `FAVORES_DIAG` (último sprite/fundo escolhido, só para os testes; fora do save). Imagens novas em `game/data/favores_mundo.rpy`: `favor_animal` (gato, três poses de Pingo), `bg favor_jardim_joice_chuva`, transform `favor_chao`.

## Verificação

- `game/tests/preparacao_visual_cgs.rpy` (SDK 8.5.3, 36 casos): entradas, recusas, adiamento e retornos com limpeza; jardim por semana (seca, chuva, noite), fonte normal e maior, movimento reduzido; gato visível em conhecer/retorno e ausente na tigela, com largura e chão conferidos por `get_image_bounds` nas duas fontes; Pingo por ação, com o banco sem `pingo_guia`; concurso preparar/evento; campus em três horários; praça da semana 7 em três horários; história que devolve o cenário original (sentinela + fundo) e não contamina a cena seguinte; salvar e carregar no meio do jardim.
- Os testes do passeio chamam o envelope (`favor_historia_animais`), tiram a captura na fala depois da escolha e conferem que o cão some ao fim; o caso do banco confere o mesmo pelo envelope. Chamar só o corpo `_cena` mantém o cão na tela por desenho (sem a limpeza do envelope).
- Faixa de local: ela lê `im_local`, que o mapa define ao chegar a um lugar (`intermissao.rpy`). As primeiras capturas de Pingo mostravam "Casa de Joice" sobre o Centro Pontes por setup do teste (só trocava o fundo); não é bug do jogo. O teste agora define `im_local` junto com o fundo e confere o nome do local da faixa (Centro Pontes · entrada / sala comunitária, Passeio com Joice · Praça das Palmeiras). Limite: o teste simula a chegada, não percorre o mapa; o caminho real pelo mapa é coberto por `favores_integracao`.
- Os testes limpam a camada `cg` antes de cada caso, para a CG de abertura de outro trabalho não cobrir as cenas.
- `tools/test_favores_integracao.py`: confere que as cinco histórias mantêm o envelope e não usam `scene`.
- Capturas (fora do repositório): `X:/dev-tmp/requirements-whisper/preparacao-visual-cgs/atual/`.
- As 24 campanhas não foram repetidas.

## Limites

- Chuva e noite do jardim são derivadas por cor; arte própria de chuva continua pendente.
- O quarto e a camada de objetos seguem como na lacuna anterior (objetos acima dos sprites).
- O produtor de CGs usa estas cenas como base; as CGs e seus ganchos entram em outra rodada, dentro de `favor_historia_X_cena`.
