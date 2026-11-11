# Matriz dos 14 favores: acesso, etapas, persistência e evidências

Auditoria de 11/11/2026, frente navegação/favores (dispatch `ctx_4655f60a8611`). Os favores são **integração em andamento**: os arquivos centrais (`game/data/favores_historias.rpy`, `game/data/favores_mundo.rpy`, `game/logic/favores_mundo.rpy`, `game/scripts/mechanics/favores_interacao.rpy`, `game/story/favores/`) ainda não têm commit. Esta matriz separa o que foi **comprovado no motor** do que só existe no código.

## Como ler as evidências

| Sigla | O que comprova | O que **não** comprova |
| --- | --- | --- |
| **C** código | A etapa, a escolha ou o item estão escritos nos dados ou no roteiro. | Que o jogador chegue lá. |
| **I** cena isolada | `favores_historias_fluxo` chama o label da história direto, com semana, minutos e energia preparados, nas 3 rotas × 3 variantes de escolha. | Acesso pelo mapa, custo real, calendário ou ordem da campanha. |
| **M** mecânica no motor | `favores_integracao` / `favores` testam no motor o mapa, o custo, a recusa, a interrupção, o rollback, o save/load, a mochila, as portas e os objetos para os favores citados. | A história inteira dentro de uma campanha. |
| **V** varredura de convites | Minha suíte temporária (cópia isolada): para cada rota e semana, que etapas o mapa oferece com estado limpo. | Etapas posteriores, que dependem de aceite e ordem. |
| **P** campanha real | `favores_campanha`: Start → vaga → mapa → favor → retorno, com save/load e rollback. | Outros favores além dos que o teste joga. |

Nada aqui conta como **playthrough humano**. Um teste isolado aprovado não prova que a etapa seja alcançável na campanha.

## Matriz

Semanas = janela da etapa (`_FAVOR_ETAPAS_HISTORIAS`, `game/data/favores_historias.rpy:35`). Sala = `FAVORES_ETAPA_POI` (`game/data/favores_mundo.rpy`). "Conclui em" = etapa que marca o favor como concluído. Itens = `FAVORES_ITEM_FAVOR`.

| Favor | Convite e acesso | Etapas (semanas · sala · custo) | Conclui em | Escolhas gravadas | Itens e retornos | Evidência |
| --- | --- | --- | --- | --- | --- | --- |
| `mostra` Mostra dos três minutos | Mapa, sem. 3, sala de estudo (`campus_sala`, Prédio da equipe) | preparar 3 · campus · 30 min; evento 4 · oficina da Aceleradora · 60 min −1; retorno 5–8 · campus · 15; continuidade 6–8 · oficina · 20 | evento | formato, ordem, papel, crédito, pergunta, retorno_pergunta | cartões (3 cores), passe da edição; continuidade exige acesso | C, I, M (mapa/custo), V, **P (3 rotas, rodadas 1 e 3)** |
| `prova` Prova de consulta | Mapa, sem. 3, campus | preparar 3; evento 4–7 · 60 −1; retorno 5–8; continuidade 6–8 (tudo em `campus_sala`) | retorno | estudo, respostas, nota original/revisada, revisão, entregue | folha corrigida (documento) | C, I, M, V, **P (3 rotas, rodadas 3 e 4)** |
| `concurso_joice` Bonita quando se move | Aceite em cena com Joice (sem. 3) + mapa: preparar 4–5 no ateliê do Mercado; exige Joice conhecida | preparar 4–5 · ateliê · 45 −1; confirmar 6 · campus · 15 (exige conversa com Joice na sem. 6); evento 7 · salão · 60 −1 **ou** relato 8; retorno 8 · campus; continuidade 8 · ateliê | retorno | observação, modalidade, imagem, presença, resultado | amostra de tecido; acesso ao ateliê | C, I, M (aceite em cena, rollback, save/load), V, **P (3 rotas, rodadas 1 e 3)** |
| `feira` Feira das coisas que ainda servem | Mapa, sem. 7, Praça das Palmeiras | preparar 7 · praça · 60; retorno 8 · praça · 15 | preparar | escolha (luminária, desenho, receita), luminária devolvida | luminária **emprestada** até a sem. 8; caixa, porta-retrato, desenho, receita | C, I, M (objetos da praça), V, **P (3 rotas; luminária emprestada e devolvida)** |
| `jantar` Jantar para sete | Mapa, sem. 3–4, cozinha da República | preparar 3–4 · 60 −1; retorno 4–8 · 15; continuidade 5–8 · 15 | preparar | cardápio, tarefa, panela | receita (documento); panela **emprestada**/devolvida | C, I, M, V, **P (3 rotas: teste fixo + rodada 1, com continuidade)** |
| `cineclube` O filme que termina antes da hora | Mapa, sem. 5–6, foyer do Cineclube | preparar 5–6 · foyer · 45; evento 6–7 · sala · 60; retorno 7–8 · foyer; continuidade 7–8 · sala | evento | formato, foto, longa, relato, trecho | cartão + programa | C, I, M (objetos do foyer), V, **P (3 rotas, rodadas 1 e 3)** |
| `varal_chuva` O varal depois da chuva | Mapa, sem. 5–6, abrigo do Aterro | preparar 5–6 · 45 −1; retorno 6–8; continuidade 7–8 | preparar | composição, ajuda parcial, destino (mochila/quarto), etapa posterior | impressão (pode ir ao quarto) | C, I, M (quarto), V, **P (3 rotas, rodadas 3 e 4)** |
| `campus_avesso` Campus pelo avesso | Mapa, sem. 4–5, campus; exige Joice conhecida | preparar 4–5 · 30; evento 6 · 30; selecionar 6 · 15 (mesma ocasião); retorno 7–8; continuidade 8 | selecionar | quadros, ordem, destino, exposta, oficina, terceiro | suporte de 3 imagens; câmera **emprestada** | C, I, V, **P (3 rotas, rodada 4: 5/5)** |
| `foto_joice` Uma foto só minha | Mapa, sem. 4–7, Orla (ou Café da esquina se chover); exige Joice conhecida e 2 encontros com ela | preparar 4–7 · 45 (ou 30); retorno 5–8 · campus; continuidade 6–8; jardim de Joice (3 visitas) | preparar | versão, cópia, destino do presente, nome do gato | moldura, bilhete, tigela (transferência) | C, I, M (quarto), V, **P (3 rotas, rodada 4: 3 variantes + jardim completo)** |
| `portfolio` Uma vitrine, duas histórias | Mapa, sem. 3–7, corredor da Galeria | preparar 3–7 · 45 −1; retorno 4–8; continuidade 5–8 (corredor) | preparar | abertura, amostra, legenda, observação, oficina | zine de Nara | C, I, M (presente, rollback, save/load, portas), V, **P (3 rotas, com continuidade)** |
| `catalogo` O catálogo que ficou grande demais | Mapa, sem. 3–7, balcão da Galeria | preparar 3–7 · 45 −1; retorno 4–8 · balcão; continuidade 5–8 · **bancada reservada** | retorno | formato, risco, manutenção, bancada | catálogo anotado (documento) | C, I, M (objetos do balcão), V, **P (3 rotas, rodadas 3 e 4)** |
| `academia` Tem lugar para mim nessa aula? | Mapa, sem. 3–7, recepção da Academia | preparar 3–7 · 45 −1; retorno 4–8; continuidade 5–8 · **estúdio reservado** | preparar | formato, orientação, visita, carimbo | cartão do grupo (com/sem carimbo) | C, I, M (sala reservada só na janela), V, **P (3 rotas, rodadas 1 e 3)** |
| `voluntariado` Sábado não tem gente infinita | Mapa, sem. 4–7, sala comunitária do Pontes | preparar 4–7 · 45 −1; retorno 5–8 · 30; continuidade 6–8 · **sala de fazer** · 45 −1 | retorno | plano, mesa, tarde, calendário, caderno | chave **emprestada**; caderno | C, I, V, **P (3 rotas; chave emprestada e devolvida)** |
| `animais` Conhecer antes de levar | Mapa, sem. 4–7, sala comunitária do Pontes | preparar 4–7 · 45 −1; retorno 5–8 · 15; continuidade 6–8 · entrada · 20 −1 | retorno | formato, legenda, passeio, Pingo | caderno de campo | C, I, M (objeto tigela), V, **P (3 rotas, rodadas 3 e 4)** |

## Achados

### Bug encontrado e corrigido pelo núcleo: favores fechados nos blocos das 18h

- **Reprodução (cópia isolada, snapshot 12:49 UTC):** na Startup, semana 6, e no Corporativo, semana 8, o tempo livre começa às 18:00. `favor_etapa_bloqueio` devolvia `"noite"` para todas as 54 etapas. Com isso, Campus pelo avesso não concluía na Startup (`selecionar` só existe na semana 6), o concurso de Joice travava depois de preparar (`confirmar` só na semana 6), e no Corporativo o concurso não concluía (`retorno` só na semana 8).
- **Correção do núcleo (antes do snapshot 2, 12:58 UTC):** os favores não fecham mais por relógio, só pelo bloco e pela janela. À noite, os fundos dos favores usam uma variante escurecida.
- **Reteste (snapshot 2, 12:58 UTC):** confirmado. As mesmas etapas agora devolvem `ordem`, `joice` ou `conclusao`, nunca `noite`, e a Startup s6 passa a oferecer os mesmos 7 convites das outras rotas. Ver [Reteste depois da correção](#reteste-depois-da-correção).

### Convites oferecidos por rota e semana (V, estado limpo; snapshot 2, depois da correção)

Com estado limpo (nenhum aceite), as etapas iniciais oferecidas pelo mapa são iguais nas três rotas. Hora de início do bloco principal por rota: Saúde 16:00/16:00/15:00/11:30/16:00/16:00/15:30/09:30; Startup 15:00/15:00/15:00/14:30/16:00/18:00/11:30/13:30; Corporativo 15:00/16:30/15:00/13:00/15:00/15:00/14:00/18:00 (semanas 1 a 8).

| Semana | Convites oferecidos (iguais nas 3 rotas) |
| --- | --- |
| 1–2 | nenhum (janela) |
| 3 | mostra, prova, jantar, portfolio, catalogo, academia |
| 4 | concurso_joice, jantar, campus_avesso, portfolio, catalogo, academia, voluntariado, animais |
| 5 | concurso_joice, cineclube, varal_chuva, campus_avesso, portfolio, catalogo, academia, voluntariado, animais |
| 6 | cineclube, varal_chuva, portfolio, catalogo, academia, voluntariado, animais — antes da correção, a Startup não oferecia nenhum (bug das 18h) |
| 7 | feira, portfolio, catalogo, academia, voluntariado, animais |
| 8 | nenhuma etapa inicial (só retornos); antes da correção, o Corporativo fechava também os retornos |

`foto_joice:preparar` fica bloqueado por "encontros" até haver dois encontros com Joice. O jardim fica bloqueado por "presença" sem o convite para a casa de Joice. Os dois bloqueios são intencionais.

### Lacunas que continuam

1. **Campanha automática completa:** todas as etapas dos 14 favores e do jardim, nas 3 rotas (rodada 4, ver [Cobertura de campanha](#cobertura-de-campanha-do-núcleo)). Continua faltando partida humana.
2. **Arte das folhas:** na auditoria, 13 chamadas `favor_folha(..., imagem=favor_historia_asset(...))` pediam um arquivo composto inexistente, e a folha aparecia só com texto. **Depois do aviso, o núcleo ligou as peças reais** em `FAVORES_ASSET_COMPOSTOS` (`game/data/favores_mundo.rpy:271`), conferido no código. Não verifiquei a tela de cada folha no motor.
3. **Itens sem arte:** `campus_camera`, `jardim_tigela` e `pontes_caderno_amarelo` aparecem só como texto na mochila e no quarto. Atualização: os três sprites foram gerados e aprovados pelo coordenador e estão em `game/images/favores/objetos/<id>.png` (10:37–10:38). O código já pede exatamente esses caminhos (`FAVORES_HISTORIAS_ITENS`, `game/data/favores_historias.rpy:122–130`), então o arquivo passa a ser encontrado. Estado: **gerado e aprovado, aguardando confirmação de uso**. Não verifiquei a mochila nem o quarto no motor com eles.
4. **Pessoas por agenda:** os balões do mapa mostram as 6 pessoas com sprite só enquanto houver uma etapa aberta (relato do núcleo). Nair, Lia, Guto e outros falam sem aparecer.

## Persistência (save, load, rollback)

| Caso | Teste | Favores cobertos |
| --- | --- | --- |
| Aceite volta com rollback e persiste em save/load | `favores.aceite_volta_com_rollback`, `aceite_persiste_em_save_e_load` | concurso_joice |
| Presente só uma vez, com rollback | `favores_integracao.presente_so_uma_vez_com_rollback` | portfolio |
| Presente e conclusão persistem em save/load | `favores_integracao.presente_e_conclusao_persistem_em_save_e_load` | portfolio |
| Folha exige nova confirmação depois de load | `favores_historias.folha_save_load_exige_nova_confirmacao` | folha de teste no formato do voluntariado (tela, não estado do favor) |
| Save/load e rollback no meio da campanha | `favores_campanha.jantar_da_campanha_ao_retorno` | jantar, 3 rotas |
| Save/load a cada etapa concluída, rollback na primeira | `favores_campanha.matriz_campanha` (núcleo) | os 14, por conjunto: ver cobertura |

## Arte: caminhos usados versus arquivos

Leitura feita só por script (`X:/dev-tmp/requirements-whisper/auditoria-final/scripts/arte.py`, `manifesto.py`). Um arquivo existir não significa que ele esteja integrado: só conta como integrado quando o código o pede e ele aparece numa tela testada.

| Situação | Itens |
| --- | --- |
| **Pedido pelo código, arquivo composto ausente, peças existem**: na auditoria, a folha aparecia só com texto. **Ligado depois pelo núcleo via `FAVORES_ASSET_COMPOSTOS`** (conferido no código, sem conferir a tela) | `nara_obras` ← `nara_obra_*`; `sergio_cartoes` ← `sergio_cartao_*`; `cine_cartaz` ← `cine_cartaz_*`; `cine_quadros_filme` ← `cine_quadro_*`; `ficha_regulamento` ← `concurso_ficha`, `concurso_regulamento`; `foto_joice_versoes` ← `foto_joice_*`; `jujuba_fotos` ← `jujuba_foto_*`; `bento_folhetos` ← `bento_folheto_*`; `campus_fotos_serie` ← `campus_foto_*`; `academia_folha_mural` ← `academia_folha_mural_aberta/confirmacao`; `pontes_cartoes_disponibilidade` ← `pontes_disponibilidade_*`; `varal_impressoes` ← `varal_impressao_*`; `folha_prova` (folha devolvida) ← `folha_prova_*` |
| **Pedido pelo código, sem arquivo nenhum** na auditoria (arte realmente necessária) | `campus_camera`, `jardim_tigela`, `pontes_caderno_amarelo`: depois gerados e aprovados, aguardando confirmação de uso em tela |
| **Resolvido por exceção no código** | `cartoes_mostra` (3 cores), `peca_cadeira` → `peca_cadeira_original`, `academia_cartao` (com/sem carimbos), `folha_prova`, `cine_cartao_programa`, `varal_impressao`, `pontes_chave` (`FAVORES_ITEM_ARTE`) |
| **No manifesto, ausente e sem uso no código** (não bloqueia nada hoje) | 31 entradas P1–P3, por exemplo `bg_cine_cabine`, `bg_biblioteca_mesa`, `nara_placas`, `sergio_expositor`, `joice_praia_*` |

Resumo do manifesto `docs/arte/favores-producao.json`: 156 recursos; o próprio arquivo marca `integrado: 0`. Pelo cruzamento com o código, 99 caminhos esperados existem e são referenciados; 24 existem sem referência; 23 faltam e são referenciados (parte deles são falsos positivos de nome, como os retratos `portrait.png` das pessoas novas, que o código atual não pede: os balões usam `neutral.png`).

### Reconciliação do inventário de produção (gerador)

`tools/build_favores_producao.py` gerava `docs/arte/favores-producao.json` e o bloco embutido em `docs/catalogo/sidequests.js` com 22 grupos "parciais" (P1 "a gerar": 20) e 106 arquivos recebidos, embora a arte existisse. **Causa:** o inventário inicial propunha um arquivo único `<id>.png` (por exemplo `nara_obras.png`), e os produtores entregaram variantes nomeadas (`nara_obra_ave/janela/casa.png`). O arquivo único nunca aparecia, e o grupo ficava parcial para sempre.

**Mudança (pequena, no gerador):**
1. Quando o destino é só o `<id>.png` genérico, ele não existe e há variantes entregues no manifest, essas variantes passam a ser o esperado. O destino antigo fica em `destino_original`.
2. Cada entrega ganha `uso_runtime`: quais arquivos o código do jogo realmente carrega e quais não carrega. A varredura cobre `game/**/*.rpy` (sem testes e sem `tl/`) e reconhece caminhos literais, `favor_historia_asset`, `asset`/`pasta`, `FAVORES_OBJETOS`, `FAVORES_ITEM_ARTE`, `FAVORES_ASSET_COMPOSTOS`, `favor_historia_pessoa` e os sprites de lugar do mapa.
3. `uso_runtime` **não muda status nem fase**. "Integrado" continua exigindo `integrado: true` no manifest do produtor ou do núcleo. Um arquivo carregado mas não aprovado aparece como "carregado pelo runtime, aguardando QA/aprovação".

**Resultado (11/11, 14:19 UTC):** 156 recursos; parciais 22 → 0; P1 "a gerar" 20 → 0; arquivos recebidos 106 → 169; carregados pelo runtime 123; integrados 0 (nenhum manifest declara). Uso por recurso com entrega: 80 consumidos, 11 parcialmente, 17 não consumidos. Os 22 recursos que mudaram passaram de `a_gerar/parcial` para `em_revisao/gerado`, sem mudar a aprovação registrada pelos produtores. Cópias de antes: `X:/dev-tmp/requirements-whisper/auditoria-final/favores-producao.antes.json` e `sidequests.antes.js`. Fora do bloco gerado, `sidequests.js` ficou byte a byte igual. A página `sidequests.html#producao` abriu no navegador com 156 linhas e sem erro de console.

**Entregues e não carregados pelo código (28 arquivos, propostas ainda não consumidas):** expressões `thinking`/`positive` e `retorno_thinking`/`retorno_positive` das 6 pessoas novas (o jogo usa só `neutral` e `retorno_neutral`); Pingo deitado, sentado e com guia; gato deitado; `folha_prova_em_branco` e `_respostas`; `concurso_convite_mostra_aberta`; `feira_bolsa`; `feira_camera`; `jantar_mesa_recolhida` e `_aberta`; `cine_quadro_conversa_parada` (versão longa); `varal_linha`; `sergio_expositor_catalogo` e `_vitrine`; `pontes_faixa_dobrada` e `_estendida`; `pontes_arranjo_oficina_menor` e `_dois_turnos`; `pontes_gancho_vazio`; `bento_cartaz_rotina` e `_encontro`. Cabe ao coordenador decidir se o jogo deve usá-los; não são faltantes de arte.

## Reteste depois da correção

Cópia isolada recopiada às 12:58 UTC (hashes em `snapshot2.txt`). Mudaram, em relação ao primeiro snapshot: `data/favores_mundo.rpy`, `logic/favores_mundo.rpy`, `scripts/mechanics/favores_interacao.rpy` e testes do núcleo e da HUD.

| Suíte (SDK 8.5.3, cópia) | Resultado |
| --- | --- |
| `zz_auditoria_navegacao` (temporária, 8 casos) | 8/8 passaram; o reprodutor das 18h confirma a correção |
| `zz_auditoria_varredura` (temporária) | passou; gera `varredura_favores.json` e `dados_salas.json` |
| `favores_integracao` | 28/28 passaram (capturas na minha pasta) |
| `mundo_rotina` / `interiores_integracao` | 20/20 e 36/36 passaram |
| `favores` | Na minha cópia (snapshot 2): 5 passaram e 2 falharam em `aceitar_na_cena_real_com_aviso_e_fonte_maior`, que espera o aviso na fila da HUD. Depois, a HUD ajustou o teste e relata 7/7 no checkout (não rerodei, por instrução do coordenador) |

Os fundos noturnos dos favores agora usam `bg favor_*_noite` (mesmo arquivo com `TintMatrix` + `BrightnessMatrix`). A varredura mostra `favor_galeria_corredor_noite` às 19h. As salas das rotas continuam sem variante noturna para café/copa, refeitório, reuniões e arquivo.

### Cobertura de campanha do núcleo

**Rodada 4 (vigente, final):** 24 campanhas completas (Start → epílogo), rota × conjunto A–H, mapa guiado pelo piloto automático. Houve salvar → apagar → carregar → estado idêntico e invariantes em até 6 pausas, e rollback com refazer na primeira. Conferi os 24 JSONs com meu script (`scripts/cobertura3.py`): todos com `motivo: ok` e nenhum erro. Fonte: `X:/dev-tmp/requirements-whisper/integracao-favores-orca/sol/cobertura-rodada4/`. Os conjuntos F (Campus pelo avesso e jardim sozinhos), G (foto de Joice no café, se chover) e H (foto em saída curta) fecharam as lacunas da rodada 3.

| Favor | Saúde | Startup | Corporativo |
| --- | --- | --- | --- |
| mostra | 4/4 etapas, concluído | 4/4 | 4/4 |
| prova | 4/4 | 4/4 | 4/4 |
| concurso_joice | 6/6 (evento e relato em campanhas diferentes) | 6/6 | 6/6 |
| feira | 2/2 | 2/2 | 2/2 |
| jantar | 3/3 | 3/3 | 3/3 |
| cineclube | 4/4 | 4/4 | 4/4 |
| varal_chuva | 3/3 | 3/3 | 3/3 |
| campus_avesso | 5/5 | 5/5 | 5/5 |
| foto_joice | 3/3; variantes orla, café e saída curta | 3/3; as 3 variantes | 3/3; as 3 variantes |
| jardim de Joice | conhecer, tigela, retorno | conhecer, tigela, retorno | conhecer, tigela, retorno |
| portfolio | 3/3 | 3/3 | 3/3 |
| catalogo | 3/3 | 3/3 | 3/3 |
| academia | 3/3 | 3/3 | 3/3 |
| voluntariado | 3/3 | 3/3 | 3/3 |
| animais | 3/3 | 3/3 | 3/3 |

**Todas as etapas definidas dos 14 favores, mais o jardim, foram jogadas pelo piloto em campanha completa nas 3 rotas.** O piloto segue regra fixa e escolhe a primeira opção ou o alvo guiado. As outras alternativas de cada menu estão cobertas por `favores_historias_fluxo` (3 variantes por história, em cena isolada), não por campanha.

Mudança de regra durante as rodadas, informada pelo núcleo: a continuidade do varal e da foto passou a ser uma conversa de acompanhamento, sem reserva de sala (`FAVORES_CONTINUIDADE_CONVERSA`). É nela que o presente vai para o quarto ou a mochila.

**Rodada 3 (histórico):** 15 campanhas, A–E. Faltavam a continuidade de Campus pelo avesso, o retorno dele no Corporativo e o retorno do jardim.

**Rodada 1 (histórico):** com o piloto revezando opções, só 9 favores foram aceitos; prova, catálogo, varal, animais e foto ficaram adiados. A pasta `cobertura-rodada1/` serve de evidência do adiamento ou recusa sem custo, não de cobertura.

## Máquina versus pessoa jogando

| Tipo de evidência | Quem executou | O que cobre | O que não cobre |
| --- | --- | --- | --- |
| Testes de cena (`favores_historias_fluxo`, 126 percursos) | SDK, núcleo | Texto, escolhas e estado de cada história, 3 rotas × 3 variantes | Chegar à cena pelo mapa |
| Testes de mecânica (`favores_integracao` 29, `favores` 7) | SDK, núcleo/HUD | Mapa, custo, recusa, interrupção, posse, save/load, rollback, portas, objetos e aviso na HUD | História inteira |
| Suíte temporária de navegação (8 casos) e varredura de convites | SDK, esta auditoria (cópia isolada) | Telas reais de sala, porta, inspeção e Esc; convites por rota e semana | Campanha |
| Campanhas do piloto automático (rodadas 1, 3 e 4; a 4 é a vigente) | SDK, núcleo | Start → epílogo, mapa, calendário, custo, save/load e rollback em pausas | Julgamento humano, legibilidade, ritmo, tempo de leitura |
| Partida humana | **ninguém** | — | Clareza das escolhas, tempo real, descoberta sem guia, leitura em tela pequena, acessibilidade real |

O piloto automático escolhe sempre por regra (primeira opção, alvos guiados). Ele não mede se o jogador entende o convite, se acha a porta ou se a semana 8 cabe na prática. **Nenhuma linha desta matriz substitui uma partida humana.**

## Bugs e limites, separados

**Bugs encontrados e já corrigidos pelo núcleo (reteste conferido):**
1. Favores fechados nos blocos que começam às 18h (Startup s6, Corporativo s8): reproduzido no motor, corrigido e retestado.
2. As 13 folhas pediam arquivos compostos inexistentes: ligadas às peças reais (`FAVORES_ASSET_COMPOSTOS`), conferido no código.
3. O resumo do tempo livre registrava ganho de amizade com a pessoa já em 10: corrigido (ver `docs/design/revisao-amizade.md`).

**Problemas abertos de navegação (não são bugs de estado):** objetos só na tela de inspeção; prédios das rotas sem portas; lista de salas cobrindo o cenário e cortada na Torre; salas das rotas sem fundo noturno (café, refeitório, reuniões, arquivo) e terraço noturno de dia; salas futuras invisíveis dentro do prédio; cafés duplicados na Torre; pessoas só no painel; troca seca de fundo nos prédios sem meio interno. Detalhes em `docs/design/revisao-navegacao-interna.md`.

**Limites desta matriz:** a arte foi conferida por caminho, não tela a tela; os 3 sprites novos aguardam captura em uso real; nenhuma partida humana foi jogada; os testes temporários usam estado preparado.

## Hash final e o que mudou depois dos testes da auditoria

`X:/dev-tmp/requirements-whisper/auditoria-final/snapshot_final.txt` (2026-11-11T14:37:51Z, base `4470029` + árvore de trabalho). Comparado com o snapshot 2 (12:58 UTC), em que rodei a suíte de navegação e a varredura:

| Grupo | Arquivos | Efeito nesta auditoria |
| --- | --- | --- |
| Capa nova (coordenador) | `game/gui.rpy`, `game/options.rpy` | Só menu principal e título; não toca navegação nem favores |
| Favores (núcleo) | `data/favores_historias.rpy`, `data/favores_mundo.rpy`, `logic/favores_mundo.rpy`, `story/favores/00_comum.rpy`, `story/joice.rpy` | Folhas compostas, continuidade em conversa, correção de Joice. Coberto pelas campanhas da rodada 4 do núcleo, não por uma reexecução minha |
| Amizade no tempo livre | `logic/intermissao.rpy` | Só `im_amizade` (registra o ganho real); conferido por diff |
| HUD | `scripts/mechanics/hud_faixa.rpy`, `logic/energia.rpy`, `logic/friendship.rpy`, `scripts/mechanics/contacts_screen.rpy` | Avisos e ouvintes; a regra de pontos não mudou |
| Testes | `tests/autopiloto.rpy`, `tests/favores_campanha.rpy`, `tests/favores_integracao.rpy`, `tests/hud_faixa.rpy` | — |

**Não mudaram desde o snapshot 2** os arquivos da navegação que testei: `scripts/mechanics/mundo_rotina.rpy` (`im_interior`), `scripts/mechanics/mapa_screen.rpy`, `scripts/mechanics/intermissao_fluxo.rpy`, `scripts/mechanics/interiores_*.rpy`, `scripts/mechanics/favores_interacao.rpy`, `data/mapa_cidade.rpy` e `data/intermissoes_*.rpy`. Os resultados da suíte de navegação continuam valendo. A minha varredura de convites foi feita antes da regra nova da continuidade e não cobre essa mudança; a rodada 4 cobre.

**Inventário de arte, na UI:** o coordenador separou, na parte manual de `sidequests.js`, o uso pelo runtime (consumido/parcial/não) do parecer do produtor e da homologação. Os 123 arquivos "carregados" são referências estáticas do código, não execução de todas as variantes em tela.

## Limites

- Snapshot inicial da cópia: 2026-11-11T12:49:37Z, base `4470029`, com hashes em `X:/dev-tmp/requirements-whisper/auditoria-final/snapshot.txt`. As conclusões valem para os arquivos com o mesmo hash.
- Nenhum playthrough humano. A suíte temporária e a varredura usam estado preparado.
- A arte foi auditada só por caminho e nome, sem revisão visual de cada peça.
- **Incidente registrado:** a rodada das suítes do repositório na cópia (snapshot 1) foi feita sem `RW_INSPECAO_DIR`. O helper `rw_insp.cap` gravou 37 arquivos (capturas, `.new.png` e `.diff.png`) na pasta compartilhada do núcleo `X:/dev-tmp/requirements-whisper/integracao-rotas/capturas/atual`, entre 09:50 e 09:58 (horário local). A lista com hora e nome está em `X:/dev-tmp/requirements-whisper/auditoria-final/capturas_compartilhadas_tocadas.txt`. A tentativa de remover os `.new`/`.diff` foi bloqueada pela política do ambiente; nada foi apagado nem tentado por outro meio. O núcleo foi avisado e decide o que manter. As rodadas seguintes usam `RW_INSPECAO_DIR=X:/dev-tmp/requirements-whisper/auditoria-final/capturas-suites`.
