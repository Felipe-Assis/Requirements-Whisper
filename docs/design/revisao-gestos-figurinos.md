# Revisão de gestos por personagem e roupa

Atualizado em 11/11/2026. Base: `Requirements-Whisper`. Critério do pedido: cada par (personagem, roupa) precisa de pelo menos 3 atuações distintas **que apareçam em cena** com a mesma roupa. Existir como arquivo não basta.

Dados completos e reexecutáveis: [`figurinos-gestos-inventario.json`](../arte/figurinos-gestos-inventario.json), gerado por `tools/audit_gestos_figurinos.py`.

## Resultado em três camadas

Cada par é medido em camadas separadas, porque uma não prova a outra:

1. **Arte existe:** gestos distintos confirmados por revisão visual lado a lado (hash diferente é só triagem).
2. **Atributo registrado e mostrado em label real:** o arquivo está declarado e alguma cena o mostra. Cada uso tem tipo: `direto` (a cena nomeia o atributo), `regra` (a cena pede o estado e a roupa sai de regra conhecida, como `npc_roupa_retorno` ou a semana de `joice_semana_N`), `possivel` (roupa decidida em execução, sem prova estática) e `mapa` (só o balão do mapa, que não conta como atuação).
3. **Prova do motor (SDK):** o par só vira `executado` quando o espião viu, na tela e em cena real, pelo menos 3 dos seus gestos confirmados. Fixture de teste, se um dia existir, não conta como execução.

| | Pares ativos |
|---|---:|
| Pares | 77 |
| Com 3 artes distintas ou mais | 77 |
| Com 3 atuações **mostradas em cena** ou mais (uso firme por varredura) | **77** |
| Déficit de uso (pares / atuações sem cena) | 0 / 0 |
| Prova do motor em cena real: executados / parciais / não executados | 77 / 0 / 0 |
| **Jornada natural** (campanha e mapa, sem estado preparado): executados / parciais / não | **77** / 0 / 0 |
| Déficit de arte (assets a gerar) | 0 |

**Nota sobre `joice::passeio`:** a ativação dos looks novos tirou o passeio dos encontros; o dono das CGs corrigiu `09_foto_joice.rpy` (etapa preparar mostra `passeio_neutral`, `passeio_thinking` e `passeio_positive`) e o par voltou a 3 gestos em jornada natural (seção sobre Joice).

**Três artes não são três usos.** Antes desta rodada, as pessoas dos favores tinham `positive` e `thinking` prontos sem nenhuma cena que os mostrasse (25 arquivos). Agora os 24 deles aparecem em cena (Bento incluído) e nenhum par ativo tem déficit de uso. A prova do motor é por arquivo: um par só conta como executado quando o espião viu, na tela e em cena real, pelo menos 3 dos seus gestos confirmados. Não foi inferida da varredura estática.

## Integração da arte pronta dos favores

Em `game/story/favores/01_mostra.rpy`, `02_prova.rpy`, `10_portfolio.rpy`, `11_catalogo.rpy`, `12_academia.rpy`, `13_voluntariado.rpy` e `14_animais.rpy` entraram 50 linhas, todas chamadas ao helper existente `favor_historia_pessoa(nome, expressao)`. Nenhuma fala, gate, custo ou flag mudou, e o helper não foi alterado.

- A expressão vale para **uma fala-chave** e volta à neutral logo depois; não há loop de pose nem troca por contagem. O menu seguinte aparece com a expressão neutra.
- O prefixo `retorno_` entra só nas falas das etapas `retorno`, que é onde a roupa de retorno já era usada. Malu segue sentada com o banco como âncora, com os mesmos três arquivos da roupa de retorno.
- Fora das reações: as trocas ficam em falas de abertura ou de comentário (por exemplo, a piada da caixa de Helena), nunca na reação imediata a uma escolha do jogador.

| NPC | Roupa original | Roupa de retorno |
|---|---|---|
| Helena | `positive` (mostra, prova evento), `thinking` (mostra) | `retorno_thinking` (mostra e prova), `retorno_positive` (mostra) |
| Nara | `positive`, `thinking` (portfólio, abertura) | `retorno_thinking`, `retorno_positive` (portfólio, retorno) |
| Sérgio | `positive`, `thinking` (catálogo, abertura) | `retorno_positive`, `retorno_thinking` (catálogo, retorno) |
| Malu | `positive`, `thinking` (academia, abertura) | `retorno_positive`, `retorno_thinking` (academia, retorno, sentada) |
| Aline | `positive`, `thinking` (voluntariado, abertura) | `retorno_thinking`, `retorno_positive` (voluntariado, retorno) |
| Bento | `positive`, `thinking` (animais, abertura) | `retorno_thinking`, `retorno_positive` (animais, retorno) |

Pingo (`favor_animal`) não foi movido nem alterado: o helper só troca a expressão da pessoa. As 24 expressões dos favores estão registradas em `usos` de cada par, com o label real (`favor_historia_*`).

## Prova do motor

Janelas exclusivas do SDK, cada uma com amostragem de isolamento (no máximo 1 `renpy.py`, o próprio): **k10**, **k11**, **k12**, **k13**, **k2**, **k3**, **k4**, **k5**, **k7**, **k8**, **k9**. Os testes gravam, por arquivo PNG, onde ele apareceu na tela (arquivo e linha do roteiro). `tools/audit_gestos_figurinos.py --importar-evidencia` consolida em [`figurinos-gestos-evidencia-motor.json`](../arte/figurinos-gestos-evidencia-motor.json), e o inventário calcula a prova de cada par a partir dele.

| Como o par apareceu em cena | Pares |
|---|---:|
| percurso real da rota até o epílogo (autopiloto) | 64 |
| label real do roteiro com o estado de gate preparado pelo teste | 44 |
| outro teste | 30 |
| percurso real das etapas do favor | 12 |
| oito encontros de Joice pelo mapa, convite à casa e rotina reais | 6 |

**Resultado:** 77 dos 77 pares ativos estão `executado`, todos em jornada natural: o piloto jogou a campanha como jogador (mapa, mentorias, conversas, etapas de favor) e o espião viu, na tela, pelo menos 3 gestos de cada par. Isso inclui os dois looks novos de Joice com a arte real e o passeio, que voltou ao jogo pela foto do favor.

Os testes ficam separados em três naturezas, e cada par registra quantos gestos viu em cada uma (`gestos_por_natureza`):

- **Jornada natural:** percursos avulsos do autopiloto até o epílogo e campanhas com mapa de favores. Nada é preparado por fora: o jogador só escolhe opções do mapa e dos menus.
- **Etapas reais:** etapas de favor e os oito encontros de Joice chamados por um driver, com gates reais mas ponto de partida preparado.
- **Label:** label do roteiro chamado direto, com o estado de gate preparado pelo teste (`npc_roupa_retorno` com semana e registro forçados, por exemplo). Prova que a cena mostra as três atuações, nada além.

Pares com 3 gestos ou mais em cada natureza: jornada natural 77, etapas reais 18, label 41.

### Como as 22 roupas que só tinham prova por label foram fechadas

O que impedia a jornada natural era a estratégia do piloto, não o jogo. Com a prioridade padrão do mapa (mentoria, observar, ajudar, estudar, conversar), o piloto repete sempre a primeira pessoa disponível e nunca chega aos encontros de retorno das outras. Acrescentei ao teste uma estratégia de jogador que quer conhecer a equipe: no mapa, conversa com quem menos ouviu e, em semanas pedidas, com uma pessoa específica (`RW_GF_MAPA`, `RW_GF_ALVOS`). É a mesma escolha que o jogador faz; nenhum flag, semana ou registro é ligado por fora. O autopiloto e os labels não foram alterados.

Jornadas que fecharam as 22 (todas até o epílogo, 0 erros, 0 imagens ausentes, isolamento máximo 1 `renpy.py`): saúde, startup e corporativo com a estratégia acima nos modos `primeira`, `ultima` e `aleatorio:7`; startup com conversa pedida com o CEO na semana 1 e com Lorena na semana 7; saúde com a opção "Ainda está sob controle" escolhida na reunião de gerenciamento (o `base_positive` de Lucas está nesse ramo do menu).

Cadeia de acesso do primeiro gesto de cada par, tirada da primeira vez que o arquivo apareceu na tela (semana, local, ação escolhida no mapa, energia da semana e minutos gastos naquele momento, e a pilha de labels):

| Par | Rota | Origem | Semana e local | Ação no mapa | Energia / min | Pilha de labels |
|---|---|---|---|---|---:|---|
| `co_dev::retorno` | corporativo | ação do mapa | semana 4, `refeitorio` | `conversar` com `co_dev` | 10 / 0 | `rota_corporativo` → `im_corporativo_s4` → `im_executar_acao` → `im_conteudo_acao` |
| `co_legado::arquivo` | corporativo | ação do mapa | semana 5, `arquivo` | `conversar` com `co_legado` | 8 / 50 | `co_15_gestao` → `im_corporativo_s5` → `im_executar_acao` → `im_conteudo_acao` |
| `co_mentora::retorno` | corporativo | ação do mapa | semana 4, `cafe` | `conversar` com `co_mentora` | 10 / 0 | `rota_corporativo` → `im_corporativo_s4` → `im_executar_acao` → `im_conteudo_acao` |
| `co_qualidade::retorno` | corporativo | ação do mapa | semana 4, `cafe` | `conversar` com `co_qualidade` | 10 / 30 | `rota_corporativo` → `im_corporativo_s4` → `im_executar_acao` → `im_conteudo_acao` |
| `co_solicitante::retorno` | corporativo | ação do mapa | semana 3, `central` | `conversar` com `co_solicitante` | 9 / 0 | `rota_corporativo` → `im_corporativo_s3` → `im_executar_acao` → `im_conteudo_acao` |
| `co_supervisora::retorno` | corporativo | ação do mapa | semana 4, `central` | `conversar` com `co_supervisora` | 10 / 60 | `rota_corporativo` → `im_corporativo_s4` → `im_executar_acao` → `im_conteudo_acao` |
| `developer_ai::retorno` | saúde | ação do mapa | semana 5, `cafe` | `conversar` com `developer_ai` | 10 / 70 | `im_saude_s5` → `im_executar_acao` → `im_conteudo_acao` → `im_saude_fio_ai` |
| `developer_coding::retorno` | saúde | ação do mapa | semana 4, `refeitorio` | `conversar` com `developer_coding` | 10 / 70 | `im_saude_s4` → `im_executar_acao` → `im_conteudo_acao` → `im_saude_fio_coding` |
| `developer_management::retorno` | saúde | ação do mapa | semana 4, `sala_reunioes` | `conversar` com `developer_management` | 10 / 10 | `im_saude_s4` → `im_executar_acao` → `im_conteudo_acao` → `im_saude_fio_management` |
| `developer_project::retorno` | saúde | ação do mapa | semana 4, `sala_reunioes` | `conversar` com `developer_project` | 10 / 100 | `im_saude_s4` → `im_executar_acao` → `im_conteudo_acao` → `im_saude_fio_project` |
| `developer_quality::retorno` | saúde | ação do mapa | semana 4, `cafe` | `conversar` com `developer_quality` | 10 / 40 | `im_saude_s4` → `im_executar_acao` → `im_conteudo_acao` → `im_saude_fio_quality` |
| `developer_requirements::campo` | saúde | ação do mapa | semana 5, `sala_reunioes` | `conversar` com `developer_requirements` | 10 / 10 | `im_saude_s5` → `im_executar_acao` → `im_conteudo_acao` → `im_saude_fio_req` |
| `developer_security::retorno` | saúde | ação do mapa | semana 6, `servidores` | `conversar` com `developer_security` | 10 / 30 | `im_saude_s6` → `im_executar_acao` → `im_conteudo_acao` → `im_saude_fio_security` |
| `developer_test::retorno` | saúde | ação do mapa | semana 8, `praca` | `conversar` com `developer_test` | 8 / 30 | `im_saude_s8` → `im_executar_acao` → `im_conteudo_acao` → `im_saude_fio_test` |
| `doutora_1::retorno` | saúde | ação do mapa | semana 4, `ambulatorio` | `conversar` com `doutora_1` | 10 / 0 | `scene_15_aniversario_surpresa` → `im_saude_s4` → `im_executar_acao` → `im_conteudo_acao` |
| `doutora_2::retorno` | saúde | ação do mapa | semana 8, `ambulatorio` | `conversar` com `doutora_2` | 8 / 70 | `im_saude_s8` → `im_executar_acao` → `im_conteudo_acao` → `im_saude_fio_doutora_2` |
| `st_ceo::retorno` | startup | ação do mapa | semana 4, `sala_vidro` | `conversar` com `st_ceo` | 10 / 50 | `rota_startup` → `im_startup_s4` → `im_executar_acao` → `im_conteudo_acao` |
| `st_estudante::retorno` | startup | ação do mapa | semana 4, `bandejao` | `conversar` com `st_estudante` | 10 / 110 | `rota_startup` → `im_startup_s4` → `im_executar_acao` → `im_conteudo_acao` |
| `st_mentora::retorno` | startup | ação do mapa | semana 4, `sala_vidro` | `conversar` com `st_mentora` | 10 / 20 | `rota_startup` → `im_startup_s4` → `im_executar_acao` → `im_conteudo_acao` |
| `st_mobile::retorno` | startup | ação do mapa | semana 4, `mesa` | `conversar` com `st_mobile` | 10 / 20 | `rota_startup` → `im_startup_s4` → `im_executar_acao` → `im_conteudo_acao` |
| `st_qualidade::pesquisa` | startup | ação do mapa | semana 7, `bandejao` | `conversar` com `st_qualidade` | 10 / 120 | `st_17_testes_seguranca` → `im_startup_s7` → `im_executar_acao` → `im_conteudo_acao` |
| `st_techlead::retorno` | startup | ação do mapa | semana 4, `cafe` | `conversar` com `st_techlead` | 10 / 50 | `rota_startup` → `im_startup_s4` → `im_executar_acao` → `im_conteudo_acao` |

A cadeia completa por arquivo, para todos os pares, está em `prova_motor.cadeia_de_acesso_natural` de cada par no inventário.

**O que a jornada natural ainda não prova.** Cada par apareceu em pelo menos uma jornada natural; não que apareça em qualquer partida. A evidência anterior à ativação dos looks de Joice não vale para os pares de Joice. O autopiloto não é um jogador humano: escolhe por regra, e as cenas opcionais dependem das escolhas de mapa e menu. Gates com custo real (energia, semana, convite à casa) foram atravessados pelo mapa, mas não houve um teste que varra todas as combinações.

Detalhes de uso do teste:

- `gestos_figurinos_retornos`: as 23 roupas alternativas no encontro real. Em `st_ceo` o `retorno_thinking` só aparece na segunda opção do menu; o teste escolhe essa opção.
- `gestos_figurinos_npcs`: as seis pessoas novas, 20 rodadas de primeiro encontro (roupa original) e 23 de encontro posterior (roupa de retorno).
- `gestos_figurinos_favores`: percurso real de sete favores, com as expressões novas conferidas na tela (Bento incluído).
- `gestos_figurinos_joice`: oito encontros de Joice nas três rotas e nos dois modos (aceitando e recusando o convite à casa), a arte real dos looks novos (hashes do manifesto, cópias exatas das âncoras, sem alias), os gates do mapa e a coerência das CGs.
- `gestos_figurinos_conversas`: as quatro conversas opcionais e o ramo de menu de `scene_16` onde aparece `base_positive`, que o autopiloto não alcança.
- Percursos avulsos do autopiloto nas três rotas, cada um até o epílogo, 0 erros e 0 imagens ausentes, com o espião ligado por `RW_GF_ESPIAO`: modo `primeira` com a prioridade padrão do mapa, e a estratégia de jogador descrita acima nos modos `primeira`, `ultima` e `aleatorio:7`.
- `gestos_figurinos_campanha_joice`: três campanhas pelo mapa com os favores de Joice (conjuntos E, G e H de `favores_campanha`); a H foi excluída por sobreposição de SDK.
- `gestos_figurinos_campanha_favores`: três campanhas pelo mapa, com os favores dos seis NPCs pedidos (conjuntos A, B e C de `favores_campanha`), até o epílogo.
- Suítes que já existiam, rodadas depois da mudança em `joice_roupa()`: `joice` (11 casos, 38 asserções) e `joice_percurso` (6 casos, 63 asserções), todas passaram.
- `gestos_figurinos`: capturas com fonte maior e movimento dos personagens desligado dos sete retornos duvidosos (a leitura visual está em `observacao` de cada par) e de Malu sentada com o banco.

**Incidente de concorrência (rodada anterior).** Rodei o SDK com outro `renpy.py` ativo no início de uma janela e, em outra, capturas saíram sem personagem porque a CG T1 cobria a cena. Esses resultados foram descartados (`sdk_janelas.descartadas`). Desde então o script recusa rodar com outro `renpy.py` e amostra o isolamento.

## Ativação dos looks de Joice

Aprovada pelo coordenador e **ativada com a arte real**: `casual_preto` no café da semana 2 e `praia` na praça da semana 7. A arte (3 PNGs do produtor, QA sobre branco, cinza e preto aprovada, hashes conferidos contra `docs/arte/joice-gestos-extras.json` e `errors` vazio) entrou sem alias e sem apagar nenhuma referência original.

| Look | Gestos | Arquivos |
|---|---|---|
| `casual_preto` | neutral, positive, chiclete | `joice_casual_preto_neutral.png` e `joice_casual_preto_chiclete.png` (cópias exatas das âncoras em `docs/arte/sidequests/joice/`), `joice_casual_preto_positive.png` (produtor) |
| `praia` | neutral, positive, thinking | `joice_praia_neutral.png` (cópia exata da âncora), `joice_praia_positive.png` e `joice_praia_thinking.png` (produtor) |

Tudo em `game/images/evolucao/figurinos/`. As âncoras originais continuam em `docs/arte/sidequests/joice/` e os testes conferem que existem e que as cópias têm o mesmo SHA-256.

- `game/data/joice.rpy` (bloco no fim, `init 6`): `JOICE_ROUPA_ENCONTRO` (semana, local) → look; `JOICE_LOOKS_NOVOS` (os gestos de cada look); `JOICE_ESTADO_NO_LOOK`; registro das imagens `joice <look>_<estado>` só se o PNG existir; `JOICE_LOOKS_ATIVOS`.
- `game/logic/joice.rpy`: `joice_roupa()` consulta o mapa antes da regra antiga; `joice_sprite()` traduz o estado pedido pela cena para o gesto do look. A roupa depende só de semana e local, então não muda dentro de um encontro. `favor_joice_roupa()` não foi tocado, e as CGs J2 passeio, J3 passeio e J5 celebração continuam com a roupa que já tinham. `game/story/joice.rpy` não foi alterado.
- **Decisão de cena:** a cena do café pede `thinking`. O casual preto não tem esse gesto, então nesse ponto entra o `chiclete` (`JOICE_ESTADO_NO_LOOK`), um arquivo próprio do look e não uma cópia de outro. Assim os três gestos aparecem sempre no café: neutral (abertura), chiclete (pausa) e positive (fecho). Na praça aparecem neutral, thinking e positive.

| Look | Cena real | Condição | Estados que aparecem na cena |
|---|---|---|---|
| `casual_preto` | `joice_semana_2` | im_semana_atual == 2 e im_local == 'joice_cafe' | neutral: sempre (joice_encontro abre com ele); chiclete: sempre (no lugar do thinking, depois do café); positive: sempre (fecho da cena) |
| `praia` | `joice_semana_7` | im_semana_atual == 7 e im_local == 'joice_passeio' | neutral: sempre (joice_encontro abre com ele); thinking: sempre; positive: sempre (fecho da cena) |

**Prova no motor** (suíte `gestos_figurinos_joice`: 8 casos, 54 asserções): os oito encontros de Joice nas três rotas, em dois modos, mostram os seis gestos dos looks novos; o mapa devolve o look novo só em (semana 2, café) e (semana 7, praça) e as demais semanas e locais ficam como estavam; `favor_joice_roupa` e `favor_joice_imagem` seguem em `passeio` nessas semanas; a semana 8 segue em celebração. As suítes que já existiam, `joice` (11 casos) e `joice_percurso` (6), passaram depois da mudança. Os percursos naturais das três rotas (mapa que conversa com Joice primeiro) viram os seis gestos na tela.

### O passeio de Joice depois da ativação

O café da semana 2 e a praça da semana 7 eram os únicos encontros em que Joice aparecia de passeio, e os favores chamavam só `neutral` e `thinking`; com os looks novos ali, `passeio_positive` ficou sem cena e o par caiu para `nao_executado`. A revisão independente também achou que o `09` mostrava a roupa da rotina antes da CG de passeio (descompasso nas semanas 4 a 6).

O dono das CGs corrigiu o `09` (eu não o editei): na etapa `preparar` de `favor_historia_foto_joice_cena` Joice aparece de passeio desde a entrada (`passeio_neutral`), com `passeio_thinking` e `passeio_positive` em falas adequadas; `retorno` e `continuidade` seguem a roupa da rotina. Prova no motor: três campanhas pelo mapa com favores de Joice (conjuntos E, G e H, janela `k13`). As campanhas E e G, com isolamento limpo, mostraram os três gestos do passeio na etapa `preparar` de `foto_joice`, semana 4, local `favor_orla`, por ação de mapa. A campanha H teve um segundo `renpy.py` de outra frente nos últimos segundos e foi excluída como evidência (preservada como intermediária). Com isso `joice::passeio` está `executado` em jornada natural.

Observação: `passeio_positive` entra na etapa enquanto a CG ainda cobre a cena e só fica visível depois que a CG sai; o espião registra o arquivo na camada do jogo, não o que o jogador vê sobre a CG. Não conferi captura dessa fala depois da CG.

## Pares com déficit de uso

Nenhum par ativo. O déficit de uso é a diferença entre 3 e o número de gestos confirmados que alguma cena mostra; hoje 77 pares ativos estão com 3 ou mais.

## Déficit de arte

Nenhum par ativo tem menos de 3 artes distintas. Os 3 sprites que faltavam (casual preto positive, praia positive e thinking) chegaram do produtor.

## Reforço de pose: não produzir agora

Os 3 gestos de 21 pares ativos são só expressão facial sobre um corpo (42 assets de pose se algum dia valer a pena). Com o uso integrado, o pedido de 3 atuações em cena fica atendido pelas expressões já existentes. Esses assets **não** estão previstos para esta rodada; o catálogo de propostas continua no JSON (`variacoes_novas`) para quem decidir produzir.

## Pares duvidosos

A diferença apareceu só em miniatura. A conferência no motor está no teste `gestos_figurinos`:

- `st_qualidade::base`: serious
- `co_qualidade::retorno`: retorno_positive, retorno_thinking
- `co_solicitante::retorno`: retorno_positive, retorno_thinking
- `co_supervisora::retorno`: retorno_thinking
- `developer_project::retorno`: retorno_positive, retorno_thinking
- `developer_quality::retorno`: retorno_thinking
- `developer_test::retorno`: retorno_thinking
- `st_techlead::retorno`: retorno_positive

## Histórico e referências antigas (não pontuam)

113 PNGs de harmonização, referências de 10/11, estudos de pele da Rayane e revisões anteriores. Nenhum é byte-igual a uma arte ativa. **Não usar como identidade** (as referências antigas da Rayane têm outro tom de pele, corrigido em `docs/arte/rayane-pele-clara.md`). As 17 CGs em andamento não entram aqui nem são duplicadas.

## Tabela completa dos 77 pares

"Arte" é gestos confirmados por revisão visual. "Em cena" é quantos deles algum label real mostra (direto ou por regra). "Motor" é a prova do SDK.

| Par | Rota | Arte | Em cena | Déficit de uso | Motor | Cenas reais (labels) | Condição de uso |
|---|---|---:|---:|---:|---|---|---|
| `joice::campus` | comum | 5 | 5 | 0 | executado | `joice_encontro`, `joice_semana_1` +3 | semanas 1,4 |
| `joice::casa` | comum | 3 | 3 | 0 | executado | `joice_semana_3`, `joice_semana_6` | semanas 3,6 |
| `joice::casual_preto` | comum | 3 | 3 | 0 | executado | `joice_semana_2` | — |
| `joice::celebracao` | comum | 3 | 3 | 0 | executado | `joice_semana_8` | semanas 8 |
| `joice::chuva` | comum | 3 | 3 | 0 | executado | `joice_semana_5` | semanas 5 |
| `joice::passeio` | comum | 3 | 3 | 0 | executado | `favor_historia_foto_joice_cena` | semanas 2,7 |
| `joice::praia` | comum | 3 | 3 | 0 | executado | `joice_semana_7` | — |
| `npc_roommate::base` | todas | 3 | 3 | 0 | executado | `scene_4_retorno_casa`, `favor_historia_jantar` +1 | — |
| `co_dev::base` | corporativo | 3 | 3 | 0 | executado | `im_corporativo_s1_conversar_co_dev`, `im_corporativo_s1_ajudar_co_dev` +18 | — |
| `co_legado::base` | corporativo | 3 | 3 | 0 | executado | `im_corporativo_mentoria_1`, `im_corporativo_mentoria_2` +20 | — |
| `co_mentora::base` | corporativo | 3 | 3 | 0 | executado | `im_corporativo_abertura_1`, `im_corporativo_s1_conversar_co_mentora` +25 | — |
| `co_qualidade::base` | corporativo | 3 | 3 | 0 | executado | `vn_reacao_corporativo`, `im_corporativo_s2_conversar_co_qualidade` +18 | — |
| `co_solicitante::base` | corporativo | 3 | 3 | 0 | executado | `im_corporativo_s2_conversar_co_solicitante`, `im_corporativo_s3_observar_central` +6 | — |
| `co_supervisora::base` | corporativo | 3 | 3 | 0 | executado | `im_corporativo_s1_conversar_co_supervisora`, `im_corporativo_s1_observar_central` +14 | — |
| `developer_ai::base` | saúde | 3 | 3 | 0 | executado | `scene_2_escritorio`, `scene_3_reuniao_inicial` +13 | — |
| `developer_coding::base` | saúde | 3 | 3 | 0 | executado | `scene_2_escritorio`, `scene_3_reuniao_inicial` +14 | — |
| `developer_management::base` | saúde | 3 | 3 | 0 | executado | `scene_2_escritorio`, `scene_3_reuniao_inicial` +10 | — |
| `developer_project::base` | saúde | 3 | 3 | 0 | executado | `scene_2_escritorio`, `scene_3_reuniao_inicial` +10 | — |
| `developer_quality::base` | saúde | 3 | 3 | 0 | executado | `vn_reacao_saude`, `universidade_aula_aberta` +17 | — |
| `developer_requirements::base` | saúde | 4 | 4 | 0 | executado | `sa_oficina_cadastro`, `vn_reacao_saude` +18 | — |
| `developer_security::base` | saúde | 3 | 3 | 0 | executado | `scene_2_escritorio`, `scene_3_reuniao_inicial` +10 | — |
| `developer_test::base` | saúde | 4 | 4 | 0 | executado | `scene_2_escritorio`, `scene_3_reuniao_inicial` +16 | — |
| `doutora_1::base` | saúde | 4 | 4 | 0 | executado | `scene_6_entrevista_stakeholders`, `scene_14_discussao_arquitetura` +5 | — |
| `doutora_2::base` | saúde | 4 | 4 | 0 | executado | `scene_6_entrevista_stakeholders`, `scene_21_avaliacao_final` +12 | — |
| `saude_npc_celia::base` | saúde | 3 | 3 | 0 | executado | `im_saude_mentoria_5` | mentoria ≥ 5, retorno após 1 sem. |
| `saude_npc_ivo::base` | saúde | 3 | 3 | 0 | executado | `im_saude_mentoria_2` | mentoria ≥ 2, retorno após 2 sem. |
| `saude_npc_recepcao::base` | saúde | 3 | 3 | 0 | executado | `im_saude_mentoria_3`, `im_saude_s2_observar_ambulatorio` +1 | mentoria ≥ 3, retorno após 1 sem. |
| `st_ceo::base` | startup | 3 | 3 | 0 | executado | `im_startup_s1_conversar_st_ceo`, `im_startup_s2_conversar_st_ceo` +16 | — |
| `st_estudante::base` | startup | 3 | 3 | 0 | executado | `im_startup_mentoria_1`, `im_startup_mentoria_4` +16 | — |
| `st_mentora::base` | startup | 3 | 3 | 0 | executado | `vn_reacao_startup`, `im_startup_abertura_1` +21 | — |
| `st_mobile::base` | startup | 3 | 3 | 0 | executado | `im_startup_s1_conversar_st_mobile`, `im_startup_s1_ajudar_st_mobile` +22 | — |
| `st_npc_italo::base` | startup | 3 | 3 | 0 | executado | `im_startup_mentoria_4` | mentoria ≥ 4, retorno após 1 sem. |
| `st_npc_joana::base` | startup | 3 | 3 | 0 | executado | `im_startup_mentoria_1`, `im_startup_mentoria_2` +4 | mentoria ≥ 1, retorno após 1 sem. |
| `st_npc_rayane::base` | startup | 3 | 3 | 0 | executado | `im_startup_mentoria_1`, `im_startup_mentoria_2` +6 | mentoria ≥ 1, retorno após 1 sem. |
| `st_qualidade::base` | startup | 4 | 3 | 0 | executado | `vn_reacao_startup`, `im_startup_mentoria_1` +27 | — |
| `st_techlead::base` | startup | 3 | 3 | 0 | executado | `im_startup_s1_conversar_st_techlead`, `im_startup_s2_ajudar_st_techlead` +18 | — |
| `aline::base` | comum | 3 | 3 | 0 | executado | `favor_historia_voluntariado` | favor voluntariado |
| `aline::retorno` | comum | 3 | 3 | 0 | executado | `favor_historia_voluntariado` | favor voluntariado |
| `bento::base` | comum | 3 | 3 | 0 | executado | `favor_historia_animais_cena` | favor animais |
| `bento::retorno` | comum | 3 | 3 | 0 | executado | `favor_historia_animais_cena` | favor animais |
| `helena::base` | comum | 3 | 3 | 0 | executado | `favor_historia_mostra`, `favor_historia_prova` | favor mostra/prova |
| `helena::retorno` | comum | 3 | 3 | 0 | executado | `favor_historia_mostra`, `favor_historia_prova` | favor mostra/prova |
| `malu::base` | comum | 3 | 3 | 0 | executado | `favor_historia_academia` | favor academia |
| `malu::retorno` | comum | 3 | 3 | 0 | executado | `favor_historia_academia` | favor academia |
| `nara::base` | comum | 3 | 3 | 0 | executado | `favor_historia_portfolio` | favor portfolio |
| `nara::retorno` | comum | 3 | 3 | 0 | executado | `favor_historia_portfolio` | favor portfolio |
| `sergio::base` | comum | 3 | 3 | 0 | executado | `favor_historia_catalogo` | favor catalogo |
| `sergio::retorno` | comum | 3 | 3 | 0 | executado | `favor_historia_catalogo` | favor catalogo |
| `co_dev::retorno` | corporativo | 3 | 3 | 0 | executado | `im_corporativo_s4_conversar_co_dev` | encontro `im_corporativo_s4_conversar_co_dev` |
| `co_legado::arquivo` | corporativo | 3 | 3 | 0 | executado | `im_corporativo_s5_conversar_co_legado` | encontro `im_corporativo_s5_conversar_co_legado` |
| `co_mentora::retorno` | corporativo | 3 | 3 | 0 | executado | `im_corporativo_s4_conversar_co_mentora` | encontro `im_corporativo_s4_conversar_co_mentora` |
| `co_qualidade::retorno` | corporativo | 3 | 3 | 0 | executado | `im_corporativo_s4_conversar_co_qualidade` | encontro `im_corporativo_s4_conversar_co_qualidade` |
| `co_solicitante::retorno` | corporativo | 3 | 3 | 0 | executado | `im_corporativo_s3_conversar_co_solicitante` | encontro `im_corporativo_s3_conversar_co_solicitante` |
| `co_supervisora::retorno` | corporativo | 3 | 3 | 0 | executado | `im_corporativo_s4_conversar_co_supervisora` | encontro `im_corporativo_s4_conversar_co_supervisora` |
| `developer_ai::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_fio_developer_ai_2` | encontro `im_saude_fio_developer_ai_2` |
| `developer_coding::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_fio_developer_coding_2` | encontro `im_saude_fio_developer_coding_2` |
| `developer_management::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_fio_developer_management_2` | encontro `im_saude_fio_developer_management_2` |
| `developer_project::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_fio_developer_project_2` | encontro `im_saude_fio_developer_project_2` |
| `developer_quality::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_fio_developer_quality_2` | encontro `im_saude_fio_developer_quality_2` |
| `developer_requirements::campo` | saúde | 3 | 3 | 0 | executado | `im_saude_fio_developer_requirements_2` | encontro `im_saude_fio_developer_requirements_2` |
| `developer_security::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_fio_developer_security_2` | encontro `im_saude_fio_developer_security_2` |
| `developer_test::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_fio_developer_test_3` | encontro `im_saude_fio_developer_test_3` |
| `doutora_1::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_s4_conversar_doutora_1` | encontro `im_saude_s4_conversar_doutora_1` |
| `doutora_2::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_fio_doutora_2_3` | encontro `im_saude_fio_doutora_2_3` |
| `saude_npc_celia::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_mentoria_5`, `im_saude_retorno_celia` | encontro `im_saude_retorno_celia`; mentoria ≥ 5, retorno após 1 sem. |
| `saude_npc_ivo::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_mentoria_2`, `im_saude_retorno_ivo` | encontro `im_saude_retorno_ivo`; mentoria ≥ 2, retorno após 2 sem. |
| `saude_npc_recepcao::retorno` | saúde | 3 | 3 | 0 | executado | `im_saude_mentoria_3`, `im_saude_s2_observar_ambulatorio` +1 | encontro `im_saude_s5_observar_ambulatorio`; mentoria ≥ 3, retorno após 1 sem. |
| `npc_roommate::retorno` | startup | 3 | 3 | 0 | executado | `st_03_casa_sem1` | encontro `st_03_casa_sem1` |
| `st_ceo::retorno` | startup | 3 | 3 | 0 | executado | `im_startup_s4_conversar_st_ceo` | encontro `im_startup_s4_conversar_st_ceo` |
| `st_estudante::retorno` | startup | 3 | 3 | 0 | executado | `im_startup_s4_conversar_st_estudante` | encontro `im_startup_s4_conversar_st_estudante` |
| `st_mentora::retorno` | startup | 3 | 3 | 0 | executado | `im_startup_s4_conversar_st_mentora` | encontro `im_startup_s4_conversar_st_mentora` |
| `st_mobile::retorno` | startup | 3 | 3 | 0 | executado | `im_startup_s4_conversar_st_mobile` | encontro `im_startup_s4_conversar_st_mobile` |
| `st_npc_italo::retorno` | startup | 3 | 3 | 0 | executado | `im_startup_mentoria_4`, `im_startup_retorno_italo` | encontro `im_startup_retorno_italo`; mentoria ≥ 4, retorno após 1 sem. |
| `st_npc_joana::retorno` | startup | 3 | 3 | 0 | executado | `im_startup_mentoria_1`, `im_startup_mentoria_2` +4 | encontro `im_startup_mentoria_3`; mentoria ≥ 1, retorno após 1 sem. |
| `st_npc_rayane::retorno` | startup | 3 | 3 | 0 | executado | `im_startup_mentoria_1`, `im_startup_mentoria_2` +6 | encontro `im_startup_mentoria_2`; mentoria ≥ 1, retorno após 1 sem. |
| `st_qualidade::pesquisa` | startup | 3 | 3 | 0 | executado | `im_startup_s7_conversar_st_qualidade` | encontro `im_startup_s7_conversar_st_qualidade` |
| `st_techlead::retorno` | startup | 3 | 3 | 0 | executado | `im_startup_s4_conversar_st_techlead` | encontro `im_startup_s4_conversar_st_techlead` |

## Como reexecutar

```
python tools/audit_gestos_figurinos.py --saida docs/arte/figurinos-gestos-inventario.json --metricas
python tools/audit_gestos_figurinos.py --validar docs/arte/figurinos-gestos-inventario.json
python tools/audit_gestos_figurinos.py --folhas <pasta> [--cabecas] [--so trecho,trecho]
```

O núcleo usa só a biblioteca padrão; Pillow é opcional (`--metricas`, `--folhas`). Não importa Ren'Py. A saída é determinística. O validador confere esquema, coerência dos números, labels citados e hashes. A prova do motor vem de `PROVA_SDK` no script, preenchida só com o que foi executado e conferido.

## Limites

- A contagem planeja produção e uso; não atesta qualidade profissional. Três PNGs diferentes não provam três atuações: a prova é a revisão visual mais a presença em cena.
- A varredura de uso é estática. `regra` e `possivel` dependem de semana, ordem do encontro ou escolha do jogador; só a prova do motor fecha esses casos.
- Fora da responsabilidade desta rodada e intocados: o helper `favor_historia_pessoa`, as CGs, os favores de Joice (03, 08, 09), o áudio e o HTML.
- Há trabalho em andamento de outras frentes em arquivos de `game/` sem commit. Se mudarem, rode o validador.
