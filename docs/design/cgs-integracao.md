# Integração das CGs da onda 1

Como as 17 imagens de [`cgs-producao-onda1.md`](cgs-producao-onda1.md) entram no jogo, seguindo [`cgs-decisoes-producao.md`](cgs-decisoes-producao.md). O roteiro (textos, escolhas, gates, tempos, amizade, resultados) não mudou: cada gancho só acrescenta uma ou duas linhas `$ cg_mostrar(...)` / `$ cg_retirar()`. A capa não é CG, e ver uma CG não concede conquista, amizade nem registro.

## Peças

| Arquivo | Papel |
| --- | --- |
| `game/data/cgs.rpy` | Dados das 17 CGs (`CGS`), uma `image cg_<id>` por arquivo, `cg_cobrir` (fit cover) e a composição de C1. |
| `game/scripts/mechanics/cgs.rpy` | Camada `cg`, `cg_mostrar(id)`, `cg_retirar()`, `cg_transicao()`, estado salvo (`cg_ativa`, `cg_telas_ocultas`, `cg_vistas`). |
| `game/tests/cgs.rpy` | Suítes `cgs` (helper), `cgs_ganchos` (alcance nas rotas) e `cgs_capturas` (opt-in). |
| `tools/test_cgs.py` | Dados, pares mostrar/retirar, janelas de 2–4 falas e validação dos PNGs. `RW_CGS_FINAL=1` exige os 17. |

Arquivos em `game/images/cgs/<id>.png` (ids: `t1 s1 s4 s6 u1 u2 u5 c1 c2 c3 j1_seco j1_chuva j2_orla j2_cafe j3 j5_casa j5_campus`), bytes nativos do gerador, 16:9. O motor encaixa na tela com `fit="cover"`; nada é redimensionado em disco.

## Comportamento do helper

- **Camada própria** (`renpy.add_layer("cg", above="master")`): fica acima do fundo e dos sprites do chamador e abaixo das telas, então a caixa de fala, o HUD e o histórico continuam por cima e a zona inferior da imagem fica coberta só pela caixa. O fundo e os sprites não são tocados; ao retirar, a cena volta como estava.
- **Telas interativas** listadas em `ocultar` (hoje só `quarto_ambiente`, em T1) são escondidas ao entrar e reexibidas ao sair.
- **Sem `pause` automático.** O jogador avança falas no próprio ritmo; o `pause 0.8` dentro da janela de T1 já existia no roteiro.
- **Transição:** `Dissolve(0.4)` na entrada e na saída. Sem dissolve com "Transições: desligadas" ou com "Movimento dos personagens: não".
- **Noite:** as CGs ao ar livre ou de casa/campus (`j1_*`, `j2_orla`, `j5_*`) escurecem com o mesmo tom dos fundos noturnos dos favores quando `time_period() == "noite"`. Não há arte própria de noite.
- **Save, load e rollback:** a CG é uma imagem nomeada numa camada e as variáveis ficam no store, então tudo isso volta junto. Ao carregar um save com a CG aberta, ela continua lá e a tela escondida continua escondida.
- **Skip e avanço rápido:** o helper não toca áudio nem espera nada, então nada é duplicado. As trocas de sprite que devem aparecer na saída são feitas *antes* do `cg_retirar()` (S4, U2), para o dissolve ir direto ao estado final.
- **Arte ausente:** `cg_mostrar` devolve `False`, registra no log e a cena segue sem CG. O teste de entrega (`RW_CGS_FINAL=1`) reprova qualquer arquivo ausente, então isso não chega à versão final.
- **Áudio:** nada novo. Trilha e ambiente do contexto continuam como estão e nenhum canal é sobrescrito. Um mapa de cues só entra aqui quando a sessão de áudio entregar registro confirmado com caminho existente.

## Onde cada CG entra

Todas as janelas têm de 1 a 4 falas e saem antes de qualquer menu, `call screen` ou troca de cena. Onde o gancho difere da ficha de produção, está marcado.

| CG | Label | Entra | Sai | Falas |
| --- | --- | --- | --- | ---: |
| T1 | `scene_1_quarto` | depois de `play music` (junto com o despertador) | depois de "Ainda sonolento…" | 2 |
| S1 | `scene_2_escritorio` | antes de "Hoje vou te apresentar à equipe…" | antes de `show developer_test` | 2 |
| S4 | `scene_15_aniversario_surpresa` | depois de "todos surgem juntos" | depois da fala de Coding, com Mateus já em `base_positive` | 4 |
| S6 | `scene_21_avaliacao_final` | antes de "Chegamos!…" | depois de "Os stakeholders acompanham atentos", antes do painel | 2 |
| U1 | `st_01_chegada` | depois do `scene` do coworking | antes de `show st_mentora` | 2 |
| U2 | `st_05_entrevista` | com Bia contando o ônibus | depois de `show st_estudante thinking` | 3 |
| U5 | `st_18_lancamento` | depois de Bia entrar | antes de `window hide` e do painel | 4 |
| C1 | `co_01_chegada` | no lugar do `show … co_sgc_legado` | depois de "…o que ela faz?" | 4 |
| C2 | `co_14_comemoracao` | depois do `scene` da festa | depois de "Mas o que é isso?…" | 2 |
| C3 | `co_18_implantacao_avaliacao` | depois do `scene` da noite | depois de "Boa noite, gente…" | 3 |
| J1 | `favor_jardim_joice_cena` (etapa `conhecer`) | antes de "Pode vir comigo…" | antes do menu | 2 |
| J2 | `favor_historia_foto_joice_cena` (`preparar`) | na narração da escolha de cadeira/banco | depois de "Pode começar…" | 2–4 |
| J3 | `favor_historia_concurso_joice_cena` (`evento`) | antes de "Passei a semana…" | antes da ramificação por modalidade | 2 |
| J5 | `joice_semana_8` | antes de "Eu gosto de ter você por perto…" | antes do `return` | 2 |

Diferenças em relação às fichas, todas para caber em 2–4 falas e deixar a imagem acompanhar o texto que a descreve:

- **T1, S1, U1, C2, C3:** a janela começa uma linha antes do que a ficha indicava (a narração que descreve a cena já aparece sobre a CG) e, em C2 e C3, vai até a primeira fala dos personagens da imagem.
- **S1:** a janela termina antes de César ser apresentado. A CG mostra os colegas só como figuras sem rosto.
- **C1:** a CG substitui o artefato do SGC só enquanto Valéria mostra o chamado. O artefato original (1536×1024, 3:2) é desenhado dentro do retângulo medido pelo produtor na imagem nativa 1671×941, `960,175 540×360` (também 3:2, então o `fit "contain"` não deforma; a área interna do monitor, com as faixas cinza, é `895,174 670×362`). A base usa `fit "cover"` e o retângulo passa pela mesma conta (escala uniforme `max(1920/1671, 1080/941)`, corte centralizado), o que dá `1103,200 620×414` em 1920×1080, igual ao cálculo do produtor. As duas últimas falas ficam sem a tela. Se o retângulo faltar, `cg_mostrar("c1")` devolve `False` e o roteiro mostra o artefato como antes.
- **C2:** uma única base coletiva, sem as três camadas de bolo, caneca e cartão (decisão de produção). A escolha da contribuição e seus efeitos de amizade seguem no roteiro.
- **J1:** só a visita `conhecer`; `seco` ou `chuva` pela mesma regra do fundo (`favor_bg_jardim()`). A CG não mostra Joice, só o gato e o jardim; as visitas "tigela" e "retorno" ficam sem CG.
- **J2:** `cafe` se `local == "cafe"`, senão `orla`; a saída curta usa a orla. Na etapa `preparar` Joice usa o vestido de passeio do começo ao fim (as CGs J2 mostram esse vestido em qualquer semana): `passeio_neutral` na entrada, `passeio_thinking` em "duas mãos completamente desempregadas" (orla) e na prévia, e `passeio_positive` já na saída da CG, para o positivo ficar visível. As etapas `retorno` e `continuidade` seguem a roupa da rotina.
- **J5:** `casa` se `im_local == "joice_casa"`, senão `campus`.
- **S6, C2, C3:** os `with dissolve` das entradas de sprites que ficavam sob a CG foram retirados (a transição não aparecia e só gastava tempo); a CG sai direto para o estado final.
- **S4:** a CG cobre as quatro falas do grupo; a fala de Mateus ("Nossa, gente…") já vem sem ela.

## Alcance

O alcance de cada gancho é provado por percursos reais, sem refazer as 24 campanhas de favores:

- `cgs_ganchos/alcance_nas_rotas`: autopiloto até o epílogo nas 3 rotas; T1 e os ganchos da rota têm de ser chamados exatamente uma vez. S1 é alcançado pelo `label start` real (o `jump scene_2_escritorio` de `scene_1_quarto` volta ao `start`; só a rota da saúde passa pelo corpo de S1).
- `alcance_j5`: `rw_joice_oito_semanas` nas 3 rotas, casa e campus.
- `alcance_favores`, `alcance_j2_cafe_e_curta`, `alcance_j1_seco_e_chuva`: percurso real das etapas de `foto_joice` e `concurso_joice` e do jardim em semanas 3 e 5.
- Com a arte pronta e `RW_CGS_FINAL=1`, `percurso_com_arte` repete as rotas mostrando as imagens de verdade.

## Como rodar

```
python -I tools/test_cgs.py                      # estático; RW_CGS_FINAL=1 exige os 17 PNG
& "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test cgs --savedir "<pasta>"
... test cgs_ganchos ...
... test cgs_capturas ...                        # capturas em X:/dev-tmp/requirements-whisper/cgs-onda1
... lint
```

## Estado em 11/11/2026 (resultados visuais provisórios)

Verificado com o SDK 8.5.3 e a arte atual: lint limpo; `test cgs` 10/10 (inclui o salto de label com a CG aberta); `test cgs_ganchos` 25/25 (17 anteriores mais as 8 combinações novas de J2, semanas 4 a 7 × orla e café), com a guarda de label sem nenhum disparo; `test cgs_final` 3/3 (as três rotas com as 17 CGs reais); `test cgs_capturas` 38/38, capturas com e sem "Texto maior" em `X:/dev-tmp/requirements-whisper/cgs-onda1`; `python -I tools/test_cgs.py`, com e sem `RW_CGS_FINAL=1`, verde. As 17 imagens e os manifestos do produtor estão no repositório e C1 tem o retângulo do monitor.

O que isso prova: alcance dos ganchos, limpeza na saída, save/load/rollback, preferências de transição e movimento, e, em J2, que Joice fica de passeio e o gesto positivo nunca fica sob a CG. **Não é a aprovação visual das imagens**, que é do QA do coordenador, e fica provisório até a revisão dos fundos (BG) fechar: se algum fundo mudar sob uma CG, só repetir a QA visual das CGs afetadas, sem refazer a lógica.

Versões finais da arte (12 primeiros caracteres do SHA-256; `s6`, `j3` e `j5_campus` são as entregas finais de 11/11 às 18:30; as imagens não mudaram durante as rodadas):

| CG | SHA-256 |
| --- | --- |
| `c1` | `74629f5ded3e` |
| `c2` | `17485e3ac6a5` |
| `c3` | `42125d91fcf1` |
| `j1_chuva` | `373c7958fd82` |
| `j1_seco` | `68f6e747f51b` |
| `j2_cafe` | `642331c63b9f` |
| `j2_orla` | `a379317ff645` |
| `j3` | `2603fd618950` |
| `j5_campus` | `28bdaa6fb32e` |
| `j5_casa` | `b0ed4dac23d8` |
| `s1` | `a09123d105b4` |
| `s4` | `9019b07d0463` |
| `s6` | `2cdf1d42867c` |
| `t1` | `7ecde768916a` |
| `u1` | `493632fcee7b` |
| `u2` | `cf615d5144c0` |
| `u5` | `dc32b494f4c7` |

## Capturas de `favores_historias`: comparação e limites

Seis capturas do `favores_historias` não bateram com as bases em `X:/dev-tmp/requirements-whisper/integracao-rotas/capturas/atual/` (geradas às 08:12; nenhuma base foi atualizada). Reproduzi só esse suíte numa pasta separada (`RW_INSPECAO_FASE=cgs_comparacao3`, em `.../capturas/cgs_comparacao3/`, com lado a lado e máscara de diferença em `_comparacao/`). Pixels diferentes = diferença de luminância > 8, em 2880×1620.

| Caso | 1ª rodada (CG vazando) | Depois de fechar a CG | O que resta, por região |
| --- | ---: | ---: | --- |
| `folha_selecao_revisao_e_teclado` (normal) → `favores_folha` | 4,72% | 1,45% | aviso de conquista, relógio, frase nova da folha |
| `folha_selecao_revisao_e_teclado` (texto maior) → `favores_folha_maior` | 4,97% | 1,69% | idem |
| `previa_real_da_rota_nao_opera_projeto` (saúde) → `favores_previa_saude` | 4,14% | 0,87% | aviso de conquista, relógio |
| idem (startup) → `favores_previa_startup` | 4,14% | 0,87% | idem |
| idem (corporativo) → `favores_previa_corporativo` | 3,90% | 0,64% | idem |
| `pose_sentada_de_malu_tem_assento` → `favores_malu_sentado` | 94,26% | 2,60% | aviso de conquista, relógio |

**Regressão minha, corrigida.** O primeiro `say` do jogo é o T1, com a CG do quarto aberta. As fixtures dão `Start`, esperam esse `say` e montam a cena de teste por cima, então a CG ficava cobrindo tudo. No Malu a captura era a própria `t1.png` (diferença média de cor ≈ 1 contra o arquivo), e nas folhas o fundo escurecido vinha da CG. Correções: (1) `cg_guarda_de_label` em `scripts/mechanics/cgs.rpy`, que fecha uma CG que sobrou de um salto para outro label (cobriu folha e prévia, que dão `Jump`); (2) uma linha `run Function(cg_retirar)` no `before testcase` de `favores_historias` e de `favores_historias_fluxo` (cobriu o Malu, que não dá `Jump`). A guarda nunca age numa jogada normal: os testes `alcance_nas_rotas`, `foto_joice_passeio_em_todas_as_semanas` e `cgs_final` exigem `cg_guarda_disparos == []`.

**Diferenças esperadas, de outras frentes, sem relação com CG.** As três regiões que sobram, por agrupamento de pixels:

- Aviso "Conquista · Marco / Metade do caminho à vista" no canto superior esquerdo (`9,141 a 699,320`): vem de `marco_semana_3` em `game/scripts/mechanics/hud_faixa.rpy:264`, mexido às 12:03, depois das bases; a fixture usa `im_semana_atual = 3`.
- Relógio do canto superior direito, agora num quadro escuro (`2589,0 a 2871,166`): `clock_screen.rpy` (09:22) e `hud_faixa.rpy` (12:03).
- Só nas folhas, a frase "Ao carregar um save, selecione novamente." (`1637,612 a 2580,720`; no texto maior `1638,715 a 2448,838`): `game/story/favores/00_comum.rpy:103`, mexido às 10:07.

Nada do painel, das opções, das pessoas ou dos fundos muda além disso. Esses seis casos só devem ser dados como resolvidos pelo dono das bases depois de olhar as imagens lado a lado e decidir atualizar as bases; não atualizei nenhuma. Outra base paralela (`integracao-favores-orca/astra/capturas/folhas/`, 08:14) é igual à base atual nas prévias e no Malu.

**Limites.** (a) Só `favores_historias` foi comparado. Outras suítes com captura que dão `Start`, esperam o primeiro `say` e montam a cena sem `Jump` podem mostrar a CG de T1 atrás; o remédio é a mesma linha `run Function(cg_retirar)`. (b) As capturas do positivo de J2 usam o fundo do quarto de teste: provam o gesto e a ausência da CG, não o fundo do passeio. (c) Resultados visuais continuam provisórios até a revisão dos fundos (BG).

### Positivo de Joice em J2, visível depois da CG

`cgs_capturas/j2_positivo_visivel_depois_da_cg`, semana 5 (rotina de chuva), orla e café, texto normal e maior: no menu seguinte a "Pode começar", `cg_ativa` é `None`, a camada `cg` está vazia e o gesto lido da tela é `passeio_positive`. Capturas: `X:/dev-tmp/requirements-whisper/cgs-onda1/j2_positivo_{orla,cafe}[_maior].png`. Joice aparece de vestido de passeio, rindo, sem CG e sem outro quadro por cima (só o relógio do HUD).

## Integração dos 4 BG aprovados (11/11/2026)

O root aprovou os comparativos dos quatro fundos; os bytes nativos aprovados passaram a ser os fundos ativos, sem mudar tamanho (1672×941), `bg_cobrir`, aliases nem pontos de interação.

| Fundo ativo | Original preservado em `docs/arte/interiores-piloto/originais/` | Antes → depois (SHA-256, 12 caracteres) |
| --- | --- | --- |
| `game/images/evolucao/interiores/saude_consultorio_dia.png` (`bg escritorio_medica`) | `saude_consultorio_dia.png` | `5122078eea34` → `6b7ad2081c28` |
| `game/images/evolucao/interiores/saude_consultorio_noite.png` (`bg saude_consultorio_noite`) | `saude_consultorio_noite.png` | `23b675e7a0c6` → `226457c86d1d` |
| `game/images/evolucao/quarto/quarto_manha_base.png` (`bg quarto_manha`) | `quarto_manha_base.png` | `e5f5e9b51328` → `c5f976784a97` |
| `game/images/evolucao/quarto/quarto_noite_base.png` (`bg quarto_noite`) | `quarto_noite_base.png` | `54c0bc3a77cc` → `f6af891b1d8a` |

Origem, destino, hashes completos, QA do root e QA do SDK estão em `docs/arte/interiores-piloto/integracao-manifesto.json`; os manifestos do produtor (`manifesto.json`, `quarto-manifesto.json`) não foram alterados. `tools/test_interiores_integracao.py` confere a cópia exata, os originais, a geometria e os aliases. O contrato do catálogo recebeu as quatro revisões de arte pelo responsável do catálogo (`tools/check_catalog_preservation.py`: 515 verificações, 0 falhas).

Outras mudanças desta integração:

- `03_concurso_joice.rpy`, etapa `evento`: "um fio na própria manga" virou "um fio na lateral do vestido", porque o vestido de passeio da CG J3 não tem mangas. Mesma ação, ritmo e estado.
- **T1 com o quarto novo:** mesmo quarto (colcha azul, móveis de madeira, cortina azul), sem regenerar a CG (`X:/dev-tmp/requirements-whisper/interiores-integracao/t1_bg_novo_vs_cg.png`).
- **S6 final:** alinhada ao consultório novo (paredes azul claro, estantes cinza, mesa laminada).
- **Guarda de label:** ao fechar uma CG que sobrou de um salto, ela não reabre mais as telas escondidas (`cg_retirar(restaurar=False)`). A primeira versão reabria `quarto_ambiente` e quebrou 3 casos de `interiores_integracao` e a captura `joice_casa_pedido_agua_real` do `interiores_exploracao`, que dão `Start` e depois `Jump`; isso nada tinha a ver com os BG. Caso novo `salto_de_label_nao_deixa_cg_para_tras`.

Resultados no motor com os fundos novos e as 17 CGs finais: lint limpo; `quarto_interativo` 3/3; `interiores_exploracao` 13/13; `interiores_integracao` 36/36; `objetos_uso` 12/12; `favores_historias` 13/13; `cgs` 10/10; `cgs_ganchos` 25/25; `cgs_final` 3/3; `cgs_capturas` 38/38 (normal e maior); `ponta_a_ponta` 8/8. Limites: a captura `joice_casa_pedido_agua_real` difere da base em 7,76% dos pixels, só no HUD e nos avisos do topo (a casa de Joice não é um dos quatro fundos); nenhuma base foi atualizada; as capturas dos fundos novos cobrem só o que os testes montam, e a QA visual com personagens é do coordenador.

### Capturas dos 4 fundos no motor

`game/tests/interiores_piloto_capturas.rpy` (opt-in, `RW_INSPECAO_FASE=bg_integracao`) captura os fundos novos com as camadas reais, em 30 imagens (texto normal e maior onde há painel): consultório dia/noite com a fonte da observação e a médica da cena real (`doutora_1`), a nota aberta, e bloco e garrafa pela tela "Objetos desta sala"; quarto de manhã no fluxo real de abertura (pegar notebook, pegar celular, depois de pegar) e bloco/garrafa de manhã e de noite; e as recompensas dos favores à vista no quarto, antes e depois, de manhã e de noite. São fixtures de horário preparado (14h, 19h, 8h), não cenas canônicas inéditas; nada do runtime mudou. Todas conferem que nenhuma CG ficou na camada `cg`. Nas recompensas o HUD fica sem os avisos de "favor aceito" e "na mochila" (só durante a preparação, restaurado em seguida); a miniatura emoldurada na parede é o item `varal_impressao`. Os hashes dos PNGs estão em `docs/arte/interiores-piloto/integracao-manifesto.json`.

## Pendências

- Registro de áudio confirmado, se a sessão de áudio quiser cues por CG.
- Depois da revisão dos fundos: repetir `cgs_capturas` e a QA visual só das CGs cujo fundo mudou.
