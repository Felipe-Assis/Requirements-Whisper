# Revisão independente: CGs, ganchos, gestos e looks de Joice

**Data:** 11/11/2026. **Revisora:** Sol (leitura apenas; nenhum arquivo do jogo foi alterado). **Não é aprovação de manifestos nem de arte.**

## Escopo e método

Lido: `game/data/cgs.rpy`, `game/scripts/mechanics/cgs.rpy`, `game/data/joice.rpy`, `game/logic/joice.rpy`, os ganchos nos 14 arquivos de roteiro (`scene_1_quarto`, `scene_2_escritorio`, `scene_15`, `scene_21`, `st_01/05/18`, `co_01/14/18`, `joice.rpy` semana 8, `03_concurso_joice`, `09_foto_joice`) e os testes novos `game/tests/cgs.rpy` e `game/tests/gestos_figurinos.rpy` (estrutura e asserts, não a execução).

Executado: `python -m unittest tools.test_cgs tools.test_joice tools.test_joice_arte tools.test_figurinos tools.test_figurinos_expressoes` (35 casos, OK, 1 pulado por exigir `RW_CGS_FINAL=1`). **O SDK não foi usado** (reserva Joice→CG). Conferência visual feita fora do motor: contato dos 7 PNGs de CG de Joice, dos 6 PNGs dos looks novos, e uma composição offline da C1 com a mesma conta de `cg_composta` (saídas em `X:/dev-tmp/requirements-whisper/preparacao-visual-cgs/rev_*.png`).

Nota: não existe gancho de CG em `14_animais.rpy`; as mudanças ali são só de posição do Pingo (outra frente).

## Resumo

Nenhum defeito de save/load, rollback, restauração de telas, movimento reduzido ou do retângulo da C1 foi encontrado por leitura. Há **1 achado de coerência de figurino (média)**, e vários de baixa gravidade e de higiene de teste. Nada aqui bloqueia a entrega técnica.

## Achados

### 1. Média: CG J2 mostra Joice de vestido mostarda, mas o sprite antes e depois da CG segue a rotina da semana

- **Onde:** `game/data/cgs.rpy:30-31` (`j2_orla`, `j2_cafe`) e `game/story/favores/09_foto_joice.rpy:14` (`show expression favor_joice_imagem("neutral")`, CG em 25/29, retirada em 35). A janela do favor vem de `game/data/favores_historias.rpy:74` (foto, etapa `preparar`, semanas 4 a 7). Rotina em `game/data/joice.rpy:12-17`: semana 4 = campus, 5 = chuva, 6 = casa (cai para campus fora de casa), 7 = passeio.
- **Evidência:** os dois PNGs J2 mostram o vestido mostarda de alça (look `passeio`). Nas semanas 4, 5 e 6 o jogador vê Joice de campus/chuva, a CG entra com o vestido mostarda e o sprite volta com outra roupa. Só na semana 7 as roupas coincidem.
- **Origem:** o código original tinha `show joice passeio_neutral` fixo nesse label; a troca para a roupa da rotina veio da preparação visual (Sol, mesma semana). A CG J3 não tem o problema: a etapa `evento` só existe na semana 7 (`favores_historias.rpy:48`), de passeio.
- **Correção mínima sugerida:** na etapa `preparar` da foto usar `joice passeio_*` (como antes) e deixar a roupa da rotina só nas etapas `retorno` e `continuidade`. Fica a decisão de quem mantém 09 (o integrador); não alterei.

### 2. Baixa: C1 mostra o artefato do SGC menor e some duas falas mais cedo

- **Onde:** `game/data/cgs.rpy:24-25`, `game/ui/styles/artefato_transforms.rpy:11-16`, `game/story/rota_corporativo/co_01_chegada.rpy:67-74`.
- **Evidência:** a conta de `cg_composta` dá um retângulo de 620x414 px na tela de 1920x1080; o transform antigo desenhava o mesmo artefato em até 930x620. O artefato original some em `cg_retirar` (linha 74), duas falas antes do `hide tela_sgc` que antes o removia (a fala "Liga para a central" e "Exato. A central trata…" agora ficam sem tela). O texto essencial (chamado 48213, Estado Resolvido, Solução vazia) está também em fala narrada (linha 72), então não se perde informação.
- **Geometria da C1 conferida:** o retângulo 540x360 (960,175 em 1671x941) é 3:2 como o artefato e está centrado na área interna do monitor medida pelo produtor (895,174 670x362); a composição offline encaixa sem deformar e sem cortar a moldura. A conta de corte (`escala = max(1920/1671, 1080/941)`) bate com `fit="cover"`.
- **Sugestão (opcional):** se o texto pequeno incomodar no teste humano, ampliar a CG não é possível sem refazer o PNG; considerar manter o artefato original em tela cheia depois de `cg_retirar` até o `hide tela_sgc`.

### 3. Baixa: `with dissolve` com a CG na tela gasta ~0,5 s sem efeito visível

- **Onde:** `scene_21_avaliacao_final.rpy:59` (entrada das doutoras sob `s6`), `co_14_comemoracao.rpy:57`, `co_18_implantacao_avaliacao.rpy:23`.
- **Evidência:** o `with dissolve` troca só a camada `master`, coberta pela CG; o jogador espera a transição e vê nada mudar. Com "Transições: desligadas" some. A regra do próprio `cgs.rpy` ("faça antes qualquer troca de sprite") já cobre o resultado final, então basta trocar `with dissolve` por nada nesses três pontos.

### 4. Baixa: J3 mostra a peça pronta para qualquer modalidade

- **Onde:** `game/data/cgs.rpy:32`, `03_concurso_joice.rpy:64-67`.
- **Evidência:** o vestido do manequim na CG é o de `images/favores/objetos/manequim_peca.png` (confere por inspeção), o que está certo para `imagem = peca_manequim`. Mas a modalidade `prototipo` diz "acabamento ainda em estudo" logo depois da CG, e a CG mostra a peça lisa e acabada. A roupa de Joice na CG (mostarda) é de outra modelagem da peça, então não há dedução de que ela use a peça; a cor semelhante pode sugerir isso. Sem mudança necessária; só um cuidado de leitura no teste humano.

### 5. Baixa (latente): `cg_retirar` reabre telas sem argumentos nem camada

- **Onde:** `game/scripts/mechanics/cgs.rpy:46-49` e `67-68`.
- **Evidência:** `renpy.show_screen(tela)` reabre `quarto_ambiente` sem argumentos, mas `quarto_objetos.rpy:33` mostra `quarto_ambiente(alvo)`. Hoje só a T1 usa `ocultar`, e `scene_1_quarto.rpy:7` mostra a tela sem argumentos, então o resultado é igual. Passa a importar se outra CG ocultar o quarto durante o fluxo de pegar objetos.

### 6. Baixa (latente): trocar de CG sem `cg_retirar` faz duas transições

- **Onde:** `cgs.rpy:41-42`. `cg_mostrar` de uma CG diferente chama `cg_retirar` (dissolve + reabre telas) e depois abre a nova (outro dissolve). Nenhum gancho atual encadeia duas CGs; só vale se isso passar a existir.

### 7. Baixa: higiene dos testes

- `game/tests/cgs.rpy:219` liga `_preferences.skip_unseen = True` e o `after testcase` (113-117) não restaura; vaza para os casos seguintes.
- `game/tests/cgs.rpy:184-191` e `213-214`: `CGS[...]["arquivo"]` e `unlink_save` são desfeitos só se o caso chegar ao fim; uma falha no meio deixa o estado sujo para os casos seguintes.
- `cgs_ganchos` troca `cg_mostrar` por um gravador que devolve `False`, então por padrão a C1 roda o caminho de reserva (`co_01_chegada.rpy:67-70`). A composição real só abre em `arte_real_abre` (mostra `cg_c1` uma vez, sem asserção de retângulo ou captura) e nas suítes opt-in `cgs_final` e `cgs_capturas`.

### 8. Informativo: looks novos

- **Casual preto (semana 2, café) e praia (semana 7, praça).** Arquivos de 1024x1536 RGBA, mesmo enquadramento dos looks existentes, rosto e cabelo consistentes; `JOICE_LOOKS_ATIVOS` só liga o look com os 3 gestos carregáveis, e as falas do roteiro usam só `neutral`, `positive` e `thinking` (`joice_sprite`: 13, 14 e 10 usos), todos cobertos.
- `casual_preto` não tem `thinking`; `JOICE_ESTADO_NO_LOOK` usa `chiclete`. Ocorre numa única fala da semana 2 (`story/joice.rpy:127`, "Você ri. Ela deixa o celular virado para baixo."), onde o gesto casual funciona.
- Leitura de coerência a confirmar com a produção: o look "praia" (camisa listrada, short, chinelo) aparece na **Praça das Palmeiras**, que é a praça do campus, e na mesma semana 7 a Joice usa o vestido mostarda na J3. São dias diferentes e plausíveis, mas o nome do look não combina com o lugar.
- `game/data/joice.rpy:90`: o look depende de `(semana, im_local)`, que não mudam dentro do encontro; `joice_sprite` é a única função que monta o nome, então não há outro caminho com roupa fora do conjunto.

## O que foi conferido e está correto

- Camada `cg` entre `master` e `screens` (`cgs.rpy:10`; teste `camada_fica_entre_cena_e_telas`), `menu_clear=True`, `sticky=False`; save, load e rollback com a CG aberta cobertos em `cgs.rpy` (testes, linhas 193-214): `cg_ativa` e `cg_telas_ocultas` são `default` e `cg_vistas` é lista revertível.
- Movimento reduzido: `cg_transicao()` devolve `None` com "Transições: desligadas" **ou** "Movimento dos personagens: não"; `persistent.vida_movimento` tem `default` em `screens.rpy:15`, então um perfil novo não perde a transição por engano.
- Restauração: os ganchos que trocam sprites sob a CG (`s4`, `u2`) fazem a troca antes de `cg_retirar`; as janelas dos 16 pontos têm retirada no mesmo bloco, sem `return` no meio (J2: o único `return False` vem antes da CG).
- Arquivos das 17 CGs: opacos (RGB), 1671 ou 1672 x 941, ~2 a 3 MB cada (~43 MB no total; só relevante para o download progressivo da versão web).
- Coerência J1 (só gato, sem Joice), J2 café (chuva na janela, como na fala "quando a chuva apertou"), J3 (peça = manequim aprovado) e J5 (vestido de celebração igual ao sprite `celebracao`, em casa e no campus).

## Limites

Sem SDK: não foram vistos o render real, o tempo da transição nem o recorte com texto maior (a zona livre inferior das CGs vem de `cgs_capturas`, opt-in). Não foram avaliados manifestos, hashes do produtor nem o papel do auditor dos 75 pares. Nenhum commit.
