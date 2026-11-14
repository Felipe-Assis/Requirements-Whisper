# Parecer — evolução da trilha dos favores e tocador opcional

**Revisor:** Claude Fable 5.2 (`claude-fable-5-2`), identidade confirmada pela própria sessão; nenhum outro modelo participou.
**Objeto:** `docs/superpowers/plans/2026-11-14-evolucao-trilha-favores.md` (commit `9dea159`), já revisado pelo Astra.
**Método:** leitura do plano, das 15 fichas e do README de `docs/roteiros/favores`, de `docs/guia/audio.md`, `docs/guia/avaliacao-trilhas.md`, `docs/catalogo/audio.html`, e do código de áudio, mochila e recompensas. Nada foi editado, gerado ou commitado.
**Limites:** não ouvi nenhum arquivo e não executei o jogo. O que digo sobre "o que toca hoje" vem dos vínculos em `game/data/audio_local.json` e do resolvedor; precisa de confirmação em cena. Duração do override, silêncios e aquisição do tocador aparecem aqui só como propostas.

---

## 1. Achados priorizados

### Críticos — corrigir no plano antes de gerar qualquer faixa

**C1. Motivo reconhecível não sai de prompt de texto.**
O plano descreve a "célula de Joice" como algo especificável por brief (linhas 52, 67, 72, 73). O gerador de música do projeto é o ACE-Step 1.5 (`tools/audio/README.md`); cada geração por texto produz melodia nova. O único mecanismo já usado para manter parentesco entre faixas é o modo *cover* a partir de um master (`tools/audio/music_variants.py`: oito variantes derivadas com `audio_cover_strength` 0,42–0,48). Mesmo o cover preserva harmonia e contorno de forma aproximada, não nota a nota.
*Ajuste:* declarar que identidade de Joice = **um master único**; variantes só por cover desse master; e critério de aceite = teste cego de reconhecimento ("estas duas são da mesma pessoa?"), não a presença de "violino" no prompt. A primeira opção a testar é usar **o mesmo arquivo** nas três histórias, variando apenas o ganho (o resolvedor já devolve ganho por contexto).

**C2. Hoje o tema de Joice é do lugar, não da pessoa.**
Pelos vínculos, nas três histórias dela (13 etapas) `joice` só toca no ateliê:

| História | Etapa → sala | Faixa pelo vínculo |
|---|---|---|
| Concurso | preparar, continuidade → `favor_mercado_atelie` | `joice` / `joice_noite` |
| Concurso | evento → `favor_mercado_salao` | **`feira`** |
| Concurso | confirmar, relato, retorno → `campus_sala` | `estudo` |
| Campus pelo avesso | todas as 5 → `campus_sala` | `estudo` (passeios: fundo não conferido) |
| Foto | preparar → `favor_orla` ou `favor_cafe_esquina` | `orla_parque` ou `cafe` |
| Foto | retorno, continuidade → `campus_sala` | `estudo` |

Fonte: `game/data/favores_mundo.rpy:188-198` e bindings. A linha 34 do plano ("`joice`, `joice_noite` ou música do lugar") subestima isso: a apresentação dela toca a música da feira. É o melhor argumento para a prioridade alta de Joice, e mostra que a solução é de **seleção por história**, não só de composição.

**C3. A chave `feira` também serve o salão do mercado.**
`bg favor_mercado_salao*` usa `feira`. Se o samba da Feira substituir o arquivo ou a chave `feira`, a apresentação de Joice vira samba. *Ajuste (linhas 35 e 53):* a candidata da Feira entra com chave nova, ligada só a `bg favor_praca_feira*`; decidir à parte o que toca no salão.

**C4. O resolvedor não tem regra "história → música".**
Em `game/logic/audio_local.rpy` os favores só aparecem como silêncio (prova, linha 257; cineclube, 261-267) e ambiência do varal (259). Todo o resto é vínculo de fundo. A etapa 3 do plano (linha 119, "usar a direção existente") não basta: é preciso uma tabela pequena `favor_historia_<id>` (e, quando necessário, etapa) → família, dentro de `rw_audio_direction`. Precedência a registrar na linha 120: silêncio e projeção → [override manual, a decidir] → atividade (`<rota>_foco`) → momento dirigido → **tema da história** → vínculo de fundo.
Sem isso, quatro pares do plano são inseparáveis, porque dividem sala: Voluntariado/Animais (`favor_pontes_sala`), Varal/Copa (abrigo), Helena/Joice (`campus_sala`) e os dois de Helena.

**C5. `campus_sala` toca `estudo`, não `campus`.**
As linhas 32, 33 e 39 dizem "Campus". Cinco histórias e duas pessoas (Helena, Joice) passam por essa sala e recebem a mesma faixa. É a maior fonte de uniformidade do conjunto e reforça C4.

### Altos

**A1. `patio_animal` está instalada e inalcançável.** Não há binding nem referência a ela no resolvedor (nenhuma ocorrência em `game/**/*.rpy`). Isso fecha a dúvida das linhas 45 e 108. O prompt registrado ("sparse soft acoustic guitar and warm keys, 76 BPM") é quase a proposta do plano para Animais. *Ajuste:* testar `patio_animal` em Animais antes de encomendar faixa — custo zero de geração, depende só de C4.

**A2. A Copa toca duas faixas diferentes conforme o estado do mundo.** `copa_mesa` usa `favor_aterro_abrigo` (música `varal`, ambiência pós-chuva por `audio_local.rpy:259`) ou, no fundo seco, `copa_aterro_dia/noite` (`orla_parque`) — `game/logic/favores_mundo.rpy:189-200`. A linha 46 ("conforme fundo") deve registrar que hoje a Copa pode compartilhar a faixa do Varal.

**A3. Gêneros brasileiros demais no mesmo registro.** Feira (samba leve), Jantar (samba-canção/choro), Campeonato (samba contemporâneo), Academia (percussão brasileira), Voluntariado (balanço), Animais (percussão orgânica): seis das quinze. Em fundo, com ganho 0,55 e redução para 44% durante a voz (`rw_audio_volumes`), cavaquinho contra metais distingue pouco; o que sobrevive nesse volume é **compasso, andamento e registro do instrumento líder**. O teste da linha 81 já pede Feira×Campeonato e Jantar×Feira; a proposta de contraste precisa mudar antes, não só ser testada (ver seção 2).

**A4. O som da casa já é "piano elétrico + violão + plucks, 66–102 BPM".** Os prompts em `docs/guia/avaliacao-trilhas.md` mostram isso em quase todas as 44 faixas. Consequências:
- Violão nylon (Nara, Joice, Jantar, Voluntariado, Animais) não diferencia por timbre; precisa de técnica e figura rítmica próprias.
- Sintetizador (Sérgio) não contrasta com o acervo — `startup*`, `terraco`, `servidores`, `academia` e `metro` já são sintéticos. Contrasta só com Nara.
- Várias propostas repetem faixas existentes: Voluntariado ≈ `pontes` ("warm wood plucks, guitar"), Varal com harmônicos ≈ `jardim` ("sparse guitar harmonics"), Academia ≈ `academia`/`cafe`.

**A5. Violino lírico para Joice tem três riscos.** (1) É o timbre mais associado a romance, contra o "friendly not romantic" dos três prompts atuais de Joice e contra as cautelas das linhas 40 e 73. (2) Fica na região de presença da fala, contra o princípio 4. (3) Rompe a continuidade com a casa dela (`joice`, `joice_chuva`, `joice_noite`, `jardim`, todas violão + piano elétrico). Ver proposta na seção 2.

### Médios

- **M1. Duração do loop.** As faixas de lugar têm ~60 s; as variantes, ~85 s. Etapas de 45–60 min de relógio com folhas interativas (Copa, Prova, Feira) expõem várias repetições. Pedir 85–90 s para temas de história e avaliar fadiga com três voltas, não um trecho.
- **M2. Teste A/B no volume real.** Acrescentar à linha 81: ouvir com o ganho da cena e com a redução de voz ativa, porque é nesse nível que o contraste precisa existir.
- **M3. Prompts negativos.** "Inspiração espanhola" pode trazer palmas, castanholas e *jaleo* (voz). "Samba" pode trazer coro e apito. Incluir essas exclusões por candidata, além do "no vocals" geral.
- **M4. Inconsistência de ficha (fora do plano).** `07-varal-chuva.md` lista Seu Ademar no elenco, mas `07_varal.rpy` não o menciona; ele está em `06_cineclube.rpy`. O plano está certo ao pô-lo no Cineclube.

---

## 2. Propostas por história

"Hoje" = faixa pelo vínculo, a confirmar em cena.

| # | História | Hoje | Avaliação da proposta | Ajuste concreto |
|---|---|---|---|---|
| 1 | Mostra · Helena | `estudo`; oficina da aceleradora não conferida | Boa. Três frases curtas casa com três cartões/três minutos | Terminar a terceira frase sem resolver (a "pergunta que sobrou"). Piano acústico + pizzicato só se distingue de `estudo` se o pulso for outro; testar ternário. Segundo lote |
| 2 | Prova · Helena | `estudo`; evento em silêncio | Não justifica arranjo próprio | Mesmo arquivo da Mostra com ganho menor. Não gerar. Manter silêncio do evento |
| 3 | Concurso · Joice | `joice` no ateliê, `feira` no salão, `estudo` no campus | Prioridade correta; instrumentação arriscada (A5) | Master único de Joice (abaixo). Decidir o salão: tema de Joice em ganho baixo ou só ambiência; sem crescendo |
| 4 | Feira · Nair e Nina | `feira` (violão e baixo, 94 BPM) | Boa, com C3 | Chave nova. Choro/samba de pequena formação em 2/4, cavaquinho líder, pandeiro leve. Não sonorizar o rádio de Nair como música |
| 5 | Jantar · Lia | `republica` | Colide com Feira (A3) | Trocar para valsa brasileira/seresta em 3/4, violão de 7 cordas e piano. O compasso separa melhor que o instrumento |
| 6 | Cineclube · Celina e Ademar | `cineclube` só em foyer e sala acesa | Ganho pequeno; música só existe fora da sessão | Manter a faixa atual. Última prioridade |
| 7 | Varal · Iara | `varal` | Proposta duplica `jardim` | Manter `varal`. Não gerar |
| 8 | Campus pelo avesso · Joice | `estudo` | Depende de C1 | Master de Joice; uma entrada no início do passeio, sem troca por foto. Descarte não muda a música |
| 9 | Uma foto só minha · Joice | `orla_parque` ou `cafe`; `estudo` no retorno | Depende de C1 | Master de Joice em ganho menor. O jardim continua com `jardim` |
| 10 | Portfólio · Nara | `galeria` | Boa se a identidade for técnica, não rótulo | Nylon em tremolo e arpejo descendente, modo menor com cor frígia leve; sem rasgueado, palmas ou castanholas. Pode ser ligada às salas dela (`corredor`, `mesa`) |
| 11 | Catálogo · Sérgio | `galeria` | Fraca no vínculo narrativo e no contraste (A4) | Sérgio conserta objetos e usa bancada de reparos (`11_catalogo.rpy:22,74-76`). Gerar candidata B acústica: kalimba ou caixa de música com piano abafado, padrão regular que perde notas (o catálogo que encolhe). Comparar A (sintética) e B contra Nara e contra `startup`. Salas dele: `balcao`, `bancada` |
| 12 | Academia · Antônio | `academia` | Sobrepõe a faixa atual | Manter. Só revisitar se a escuta reprovar |
| 13 | Voluntariado · Aline | `pontes` | Proposta ≈ `pontes` | Reutilizar `pontes`. Não gerar |
| 14 | Animais · Bento | `pontes` | Boa, e já existe | Ligar `patio_animal` por label (mesmas salas do Voluntariado). Gerar só se reprovar |
| 15 | Campeonato | `varal` ou `orla_parque` conforme estado | Prioridade correta; samba com metais colide com Feira e tende a fanfarra | Samba-rock ou partido-alto conduzido por baixo, guitarra limpa em contratempo, tamborim esparso, ~100 BPM, sem metais. A história é sobre tabela e avisos, não jogo |

### Joice — proposta de motivo

- **Fonte:** derivar por cover do raw de `joice` (mantém o DNA violão + piano elétrico da casa dela) em vez de começar do zero. A/B contra um master novo.
- **Corda friccionada como segunda voz, não solista:** viola ou violino em registro médio-grave, arcos curtos e pizzicato; entra em resposta ao violão. Reduz a leitura romântica e libera a faixa da fala.
- **Contorno sugerido (brief, não partitura):** três notas ascendentes com a última sustentada — sentar, andar, alcançar, os três movimentos da peça em "Bonita quando se move". Serve às três histórias sem depender do resultado do concurso.
- **Uso:** um arquivo, três ganhos (concurso mais presente, campus médio, retrato mais baixo). Variante íntima só se o teste cego mostrar necessidade, e por cover do mesmo master.
- **Aceite:** ouvinte reconhece Joice entre ateliê e orla sem ver título; não confunde com Varal nem com Nara; ninguém descreve a faixa como "tema de casal".

### Piloto revisado

1. Joice — um master (duas candidatas: cover de `joice` e master novo).
2. Feira — chave nova, com a correção C3.
3. Nara × Sérgio — três candidatas (Nara; Sérgio A sintética; Sérgio B acústica).
4. Sem geração: `patio_animal` em Animais e regra de label para a Copa, que testam C4 antes de qualquer faixa nova.

Segundo lote: Campeonato, Helena, Jantar. Sem geração prevista: Prova, Cineclube, Varal, Academia, Voluntariado. Resultado provável: 5 a 7 faixas novas, não 15 — coerente com o critério de conclusão do plano.

---

## 3. Tocador opcional

A seção do plano está bem delimitada. Achados adicionais a partir do código:

**T1. Comandos legados e a intermissão passam por fora do resolvedor.** Há dezenas de `play music music_*` e `stop music` nas cenas de saúde e startup, e `im_tocar_musica`/`im_restaurar_musica` chamam `renpy.music.play/stop` direto (`game/logic/intermissao.rpy:945-955`). Com override ativo, qualquer um deles derruba a escolha manual. Invalidar o contexto ao limpar o override (o que o plano já pede) não cobre isso: `rw_audio_tick` precisa reafirmar o override a cada interação, comparando `get_loop` do canal, e não só em mudança de contexto.

**T2. `im_musica_antes` e `agenda_musica` capturam a faixa manual.** `intermissao_fluxo.rpy:28,42,79` e `agenda_semanal.rpy:148,169` guardam `get_playing()` e restauram depois. Com override, guardam a faixa escolhida e a devolvem mesmo que o jogador tenha voltado ao automático no meio. Com tocador, esses pontos devem restaurar por recálculo de contexto.

**T3. "Silêncio" hoje tem quatro implementações.** Resolvedor devolvendo `None` (prova, cineclube, projeção, `co_14` momento `silencio`); parada no fim do dia por cue de transição (`audio_local.rpy:123-127`); `stop music` literal em cenas; menu principal. A política de silêncio precisa listar as quatro, senão o override fura as que não passam pelo resolvedor.

**T4. Seleção feita dentro do menu de jogo.** A Mochila abre por `ShowMenu` (`inventory_screen.rpy:130`). Mudanças de variável feitas nesse contexto e salvas na mesma visita podem não entrar no save, que parte do início do statement corrente. Verificar no SDK; se confirmar, a seleção deve ser aplicada por uma ação que sobreviva a isso. Além disso `rw_audio_after_load` zera o contexto (linhas 364-369) e o tick seguinte toca a faixa resolvida: o override precisa ser consultado nesse caminho.

**T5. Ganho e redução de voz.** `rw_audio_music_gain` é aplicado ao canal, não ao arquivo. A faixa manual herda o ganho do contexto (0,35–0,55) e a redução durante a fala sem código novo. Vale registrar como decisão, não como efeito colateral.

**T6. Como registrar "encontrada".** Proposta simples e fiel ao requisito do plano: no tick, uma consulta do `get_playing()` do canal `music` contra o mapa inverso de `RW_AUDIO_ASSETS["music"]`, somente quando `rw_audio_allowed()` (fora de skip e rollback). Pontos a decidir: `menu` nunca entra, porque o tick retorna cedo no menu principal; os 11 MP3 legados são substituídos pelo tick e não têm chave.

**T7. Coleção por partida tem teto baixo.** Pelo menos 14 das 44 chaves são exclusivas de uma rota (`saude_*`, `startup_*`, `corporativo_*`), e o replay usa `renpy.full_restart()`. Opção a apresentar ao autor: coleção em `persistent`, acumulando entre rotas, com a seleção ativa continuando por partida. O plano propõe por partida; ambas são válidas.

**T8. Layout confirmado e alternativa.** Cinco tiles de 200 px com espaçamento 18 somam 1072 px num painel de 1180; o sexto pede 1290. Alternativa sem sexto tile: entregar o tocador por `favor_entregar` como objeto próprio; ele aparece em `favores_mochila_secao` (`favores_interacao.rpy:249`) com imagem e estado. Custos: o presente comum é recusável (`00_comum.rpy:147-150`), precisa ficar fora de `FAVORES_ITENS_TROCAVEIS`, e mandar para o quarto o tira da mochila.

### Propostas (não decisões)

**Aquisição** — ganchos que já existem no roteiro:
- Rádio de Dona Nair na feira: "Funciona, mas escolhe a estação" (`04_feira.rpy:15,22`). É o mais diegético, mas só na semana 7.
- Lista de músicas de Antônio no café (`convivencia.rpy:149-157`; agenda nas semanas 7–8).
- Joice: "Quer escolher uma música antes de ir?" (`joice.rpy:317`).

Recomendo duas oportunidades equivalentes: uma cedo e fora dos favores (os favores só abrem na semana 3 e são opcionais), e o rádio de Nair como segunda chance na semana 7. Só a feira deixaria no máximo duas semanas de uso.

**Duração do override:**
- (a) até o jogador escolher "Voltar à trilha da história";
- (b) até o fim do dia, voltando sozinho ao automático;
- (c) só no lugar atual.

Recomendo (b): preserva a escolha entre lugares no tempo livre e evita que um "liguei e esqueci" apague os temas de história que o resto do plano constrói. Com (a), mostrar na HUD que a trilha manual está ativa.

**Silêncios:**
- (i) silêncio narrativo sempre vence e a seleção é retomada ao sair (o que o plano já sugere);
- (ii) vence só em prova e projeção;
- (iii) o jogador decide.

Recomendo (i), estendida aos momentos dirigidos de tensão e celebração das cenas principais, pela mesma razão.

---

## 4. Edições sugeridas no plano

1. Diagnóstico (linha 10): acrescentar que `campus_sala` → `estudo`, `favor_mercado_salao` → `feira`, `patio_animal` sem vínculo, Copa → `varal` ou `orla_parque`.
2. Princípios: novo item — "motivo recorrente = mesmo master ou cover dele; texto não garante melodia".
3. Tabela de propostas (linhas 30-46): corrigir a coluna "situação atual" conforme a seção 2 e trocar as propostas de Jantar, Campeonato, Sérgio, Varal, Voluntariado, Academia e Animais.
4. Primeiro lote (linhas 50-57): substituir pelo piloto revisado, incluindo os dois testes sem geração.
5. Revisão de contraste (linha 81): teste cego de reconhecimento de Joice; escuta no ganho real com redução de voz; três voltas do loop.
6. Execução 2 (linhas 112-115): `task_type` cover para variantes, duração-alvo 85–90 s, negativos por gênero.
7. Execução 3 (linhas 119-120): tabela label → família e a precedência de C4; chave nova para a Feira.
8. Tocador (linhas 85-99): incluir T1–T8 e apresentar aquisição, duração e silêncios como opções com recomendação.

## 5. Fontes

- Plano: `docs/superpowers/plans/2026-11-14-evolucao-trilha-favores.md`
- Roteiros: `docs/roteiros/favores/README.md` e fichas `01`–`15`
- Áudio (docs): `docs/guia/audio.md`, `docs/guia/avaliacao-trilhas.md` (prompts e durações), `docs/catalogo/audio.html`, `tools/audio/README.md`, `tools/audio/music_variants.py`
- Áudio (código): `game/logic/audio_local.rpy`, `game/logic/audio_crossfade.rpy`, `game/data/audio_local.json`
- Mochila e recompensas: `game/scripts/mechanics/inventory_screen.rpy`, `game/scripts/mechanics/favores_interacao.rpy:249`, `game/logic/favores.rpy`, `game/logic/favores_mundo.rpy`, `game/logic/inventory.rpy`, `game/data/favores_mundo.rpy`
- Intermissão e agenda: `game/logic/intermissao.rpy:945-955`, `game/scripts/mechanics/intermissao_fluxo.rpy`, `game/scripts/mechanics/agenda_semanal.rpy`
- Roteiros citados: `game/story/favores/04_feira.rpy`, `11_catalogo.rpy`, `06_cineclube.rpy`, `07_varal.rpy`, `game/story/intermissoes/convivencia.rpy`, `game/story/joice.rpy`, `game/data/convivencia.rpy`
