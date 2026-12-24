# Auditoria de momentos para CGs: três rotas, 14 favores, Joice, universidade e vida cotidiana

Auditoria de 11/11/2026, só de leitura, sobre o roteiro real (`game/`, base `4470029` + árvore de trabalho). Ela amplia o plano curto de [`cgs-cenas-importantes.md`](cgs-cenas-importantes.md), que o coordenador integra depois. Nenhum arquivo do jogo, de arte ou de áudio foi alterado, nenhuma imagem foi gerada e nada foi jogado por uma pessoa. Fiz quatro varreduras paralelas (Saúde com abertura e epílogo; Startup; Corporativo; favores, Joice, universidade e vida cotidiana) e conferi por amostra as falas e condições que sustentam as prioridades. Os números de linha vêm dessas varreduras: os marcados com ✓ foram conferidos; os demais servem para localizar e devem ser revistos antes da produção, porque os arquivos ainda mudam.

**Legenda.** *Existente* = a cena está escrita e roda hoje; a CG só ilustra. *Ideia nova* = exige roteiro ou label que não existe. P1 = momento-chave da rota ou do arco; P2 = forte, mas com substituto aceitável (sprite + fundo); P3 = só com folga de produção.

## Regras que valem para todas as CGs

1. **Protagonista sem rosto.** Não há sprite do jogador, e `player_gender` é escolhido em `scene_1_quarto` (Feminino, Masculino, Outro). Qualquer CG com o jogador usa ponto de vista em primeira pessoa (mãos, mochila, tela, o que se vê) ou costas sem traços. Assim não são precisas três variantes.
2. **Não ilustrar um encontro de Joice e Emily sem roteiro.** Não foi localizada uma cena escrita com as duas. A abertura chama a apresentação de Joice por mensagem; isso não é um encontro presencial com Emily. Os encontros semanais de Joice são transversais às rotas. Emily (`developer_requirements`) não aparece em `story/joice.rpy` nem em `story/favores/`. Um encontro entre elas seria *ideia nova* e precisa de roteiro antes da arte.
3. **Joice não participa dos projetos privados.** Nas três rotas, ela só *ouve* sobre o projeto (`joice_compartilhar_projeto`, `story/joice.rpy`, uma fala por rota). Nenhuma CG deve mostrá-la na empresa, em reunião ou com o produto.
4. **Variantes só quando a imagem muda de verdade.** Escolhas que mudam só o diálogo não pedem variante. Quando o desfecho difere (aprovação, convite, homenagem), a CG fica no instante **anterior** à decisão, ou a variante só é desbloqueada pelo ramo jogado.
5. **Galeria sem spoiler.** Ainda não existe sistema de galeria (as ocorrências de "galeria" no código são do lugar dos favores). Ao criar uma, a regra é: miniatura bloqueada e sem título até a cena ser vista; momentos opcionais aparecem como "momento não encontrado", sem revelar quem ou o quê.
6. **Cadência.** No máximo uma CG a cada 2–3 cenas de rota e uma por arco de favor. Conversas comuns continuam com sprite.
7. **Estilo C e enquadramento do elenco.** Reaproveitar fundos 1536×1024 e sprites existentes como referência (ver `docs/arte/README.md`), sem redesenhar pessoas aprovadas.

## Lista priorizada

### Transversal (abertura, trajeto, quarto)

| ID | Onde (label) | Momento | Por que CG | Quem / local / hora | Gates e variantes | Arte a reaproveitar | Prior. | Tipo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | `scene_1_quarto` (início, `:6–17`) | Despertador ("BIP BIP BIP…"), kit do dia, mochila; antes da escolha da vaga | Primeira imagem do jogo; hoje é um fundo com close-ups de itens | Só o jogador, em primeira pessoa; quarto, manhã | Nenhum. Precisa servir às três rotas (a vaga vem depois) | `images/bg/quarto_manha.png`, `images/evolucao/quarto/quarto_manha_base.png`, `images/evolucao/objetos/*`, `images/items/mochila.png` | **P1** | Existente |
| T2 | `scene_4_retorno_casa` e trajetos semelhantes (`scene_9`, `scene_13`, `scene_18`, `scene_21`; `st_01_chegada`; ônibus das intermissões) | Janela do ônibus com a cidade passando | Um momento de respiro repetido; uma única CG serve a muitas cenas | Jogador em primeira pessoa; noite (e uma variante de manhã) | Variante de período só se o uso diurno for aprovado | `images/bg/transito_noite.png`, `transito_manha.png`, `images/bg/transicao_onibus.png` | P2 | Existente |
| T3 | `scene_epilogo_conquistas_final` (reflexão no quarto à noite) | Fechamento espelhando T1 | Dá forma ao fim comum das rotas | Quarto, noite; sem pessoas | Opcional: presentes dos favores no quarto (`favor_quarto_desenho`), só os realmente recebidos | `images/evolucao/quarto/quarto_noite_base.png`; objetos `images/favores/objetos/*` | P3 | Existente |

A mensagem de abertura de Joice (`joice_apresentacao`, chamada em `scene_1_quarto`) **não** precisa de CG: ela já tem tela própria com o caderno (`images/evolucao/joice/caderno_colecao.png`).

### Rota Saúde (ByeByeFumo)

| ID | Onde (label) | Momento | Por que CG | Quem / local / hora | Gates e variantes | Arte | Prior. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | `scene_2_escritorio` | Chegada e Emily apresentando a sala "com computadores, quadros brancos e post-its" | Primeira impressão da rota; hoje são 8 sprites em sequência | Emily e a equipe; prédio → sala, à tarde | Nenhum | `images/bg/empresa_exterior_manha.png`, `escritorio_interior_tarde.png` | **P1** |
| S2 | `scene_6_entrevista_stakeholders` | As doutoras chegam "com uma pilha de fichas"; primeira entrevista | Núcleo pedagógico da rota (levantamento) | Emily, Dra. Michelle, Dra. Nathalia; consultório, tarde | Flags só mudam o diálogo | `images/bg/escritorio_medica.png`, `images/evolucao/interiores/saude_consultorio_dia.png`, sprites `doutora_1/`, `doutora_2/` | **P1** |
| S3 | `scene_14_discussao_arquitetura` | Michelle no telão pedindo a integração "já nesta primeira entrega"; "Os olhares se voltam para você." | Conflito central; videochamada no telão não funciona com sprites | Michelle na tela, Joseph, equipe; tarde | `s14_acordo_escopo`: CG antes da decisão, sem variante | `images/bg/escritorio_interior_tarde.png`, `doutora_1/` | **P1** |
| S4 | `scene_15_aniversario_surpresa` (✓ `:80`) | "Pessoal, por que está tudo tão quieto por aqui...?" e todos aparecem | Momento afetivo em grupo | Mateus e equipe; escritório em festa | Contribuição em `inventario` (bolo/docinhos/cartão): CG composta com bolo, balões e cartões, como diz o texto | `images/bg/escritorio_interior_festa.png`; Mateus sorrindo em `images/evolucao/figurinos/developer_security_base_positive.png` (falta `positive` em `characters/developer_security/`) | **P1** (spoiler alto: bloquear) |
| S5 | `scene_20_deploy_final` | Bug com mais de 1000 pacientes → "Deploy realizado com sucesso!" | Clímax técnico em equipe | Joseph, Robert, Daiana, César, Lucas; tarde | Badges mudam texto; CG do sucesso compartilhado, sem variante | `escritorio_interior_tarde.png` | P2 |
| S6 | `scene_21_avaliacao_final` | "Você apresenta o sistema… Os stakeholders acompanham atentos." | Apresentação final da rota | Emily, doutoras, parte da equipe; Instituto, tarde | O desfecho varia (`projeto_avaliar`, `s14_acordo_escopo`, `amizade_total >= 50`): só o instante de apresentar, sem mostrar aprovação | `images/bg/fachada_instituto_tarde.png`, `escritorio_medica.png` | **P1** |
| S7 | `scene_11_almoco_equipe` | O texto já compõe a mesa (César e Lucas, Joseph e Heitor, Daiana ouvindo Mateus, Emily no notebook) | Composição pronta no roteiro | 8 colegas; refeitório, tarde | Assento e amizade só mudam fala | `images/bg/refeitorio_tarde.png` | P2 |
| S8 | `im_saude_s8_conversar_developer_requirements` | Emily empurra o caderno verde: "Anota do jeito que a pessoa falou." | Despedida delicada; close de mãos e caderno | Emily; escritório, manhã | Opcional (tempo livre) | sem arte do caderno verde | P2 (spoiler médio) |
| S9 | `im_saude_s2_observar_ambulatorio` | Sônia com bilhetes "cadastrar depois" em volta do monitor | Imagem forte da pista `saude_p_cpf` | Sônia (sprite `saude_npc_recepcao`), paciente idosa sem nome; sala de espera | Opcional | sala de espera ainda sem fundo | P3 |
| S10 | `scene_18_codificacao_implementacao` (ramo "Continuar em casa e terminar de madrugada") | "Passa das três da manhã quando o último teste fica verde." | Custo do esforço extra | Jogador em primeira pessoa; quarto, madrugada | Só com `not finalizou_no_escritorio` | `quarto_noite_base.png` | P3 |

`scene_3_reuniao_inicial` repete S1 e não pede CG.

### Rota Startup (GranaGo)

| ID | Onde (label) | Momento | Por que CG | Quem / local / hora | Gates e variantes | Arte | Prior. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| U1 | `st_01_chegada` | Casarão amarelo, escada que range, parede de vidro com post-its, Tainá na porta | Define o visual da rota | Tainá; coworking, manhã | Nenhum | `images/bg/startup_coworking_manha.png`, `characters/st_mentora/` | **P1** |
| U2 | `st_05_entrevista` | Bia chega da aula de Cálculo e conta o almoço de R$ 20 no ônibus; "medalha não paga almoço." | História central da rota, que volta no demo day | Tainá, Bia, Vinícius; "aquário", tarde | `st_d05_*` só mudam fala | `images/bg/sala_reunioes_tarde.png`, `characters/st_estudante/` | **P1** |
| U3 | `st_13_arquitetura` → `st_13_negociacao` | Vinícius pede importação bancária "na 1.0" | Conflito de escopo | Vinícius, Davi, Tainá; tarde | `st_acordo_opcao`: CG antes da escolha | `images/artifacts/st_quadro_kanban.png`, `st_diagrama_arquitetura.png` | P2 |
| U4 | `st_14_comemoracao` | Terraço com luzinhas amarelas, Pão de Açúcar escuro, pizza, discussão da playlist | Celebração com fundo forte | Equipe; terraço, noite | Nenhum | `images/bg/startup_terraco_noite.png` | **P1** |
| U5 | `st_18_lancamento`, demo day (✓ `:240`) | "Oi. Eu sou a Bia…" no palco da Aceleradora | Clímax da rota | Bia no palco; auditório, 15h | Pista e acordo mudam fala; CG de Bia falando, sem variante | `images/bg/demo_day_auditorio.png`, `st_estudante/` | **P1** (spoiler alto) |
| U6 | `st_18_lancamento`, fim no corredor | Despedida; convite "tem vaga aqui" só com `st_conq_equipe` | Recompensa social, sem afetar a avaliação | Tainá, Davi, Otávio | Base neutra (P3) + variante do convite desbloqueada só pela conquista | coworking | P2 |
| U7 | `st_10_almoco` | Marmita coletiva, bolo de cenoura sem dono | Cotidiano da equipe | Equipe; refeitório | Nenhum | `refeitorio_tarde.png` | P3 |
| U8 | `st_17_testes_seguranca` | "Lancei o bandejão, R$ 4,50, em modo avião…" | Bug achado em teste | Lorena; tarde (ramo sozinho à noite) | O ramo "sozinho" seria uma CG à parte; recomendo só a descoberta | coworking | P3 |
| U9 | `st_14_comemoracao` (fim) | Otávio no parapeito: "Startup cansa…" | Momento íntimo de mentoria | Otávio; terraço | Pode ser recorte de U4 | U4 | P3 |

O nome do app "Trocado" não aparece em nenhum `.rpy`; o roteiro diz "GranaGo" ou "o app". A CG não deve escrever outro nome na tela.

### Rota Corporativo (Grupo Vértice)

| ID | Onde (label) | Momento | Por que CG | Quem / local / hora | Gates e variantes | Arte | Prior. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | `co_01_chegada` | Valéria abre o SGC: "Estado: Resolvido. Campo Solução: vazio." (chamado 48213) | Imagem-símbolo da rota, que volta até o co_18 | Valéria e o jogador por cima do ombro; escritório, manhã | Nenhum | `images/artifacts/co_sgc_legado.png`, `images/bg/escritorio_interior_manha.png` | **P1** |
| C2 | `co_14_comemoracao` (✓ `:54`, `:64`) | Festa dos 25 anos de Jorge e "Eu me aposento em março." | Pico emocional; cena de grupo | Jorge, Ingrid, Valéria, Kauã e o andar; 17h30 | `co_contribuicao_festa` muda o objeto (bolo do SGC, caneca, cartão): base sem objeto + sobreposições opcionais. Homenagem (`co_homenagem_jorge`): wiki ou brinde como variantes desbloqueadas | `images/bg/escritorio_interior_festa.png` | **P1** (spoiler alto) |
| C3 | `co_18_implantacao_avaliacao` (sala de guerra) | 23h30, "pizza fria, dois monitores grandes"; às 2h10, "Não deu zero." | Clímax da janela de mudança | Valéria, Ingrid, Kauã, Jorge; noite | `co_ok_risco` e `co_ok_janela`: CG da tensão antes da decisão | `images/bg/escritorio_interior_noite.png` | **P1** |
| C4 | `co_18_implantacao_avaliacao` (saída da torre) | "A equipe sai junta pela porta giratória…" | Fecha a rota e espelha C5 | Equipe; fachada, noite | Base + variante "caneca de 2008" (`co_conq_memoria`) + variante do convite (`co_amizade_total >= 28`), cada uma pelo próprio ramo | `images/bg/empresa_exterior_noite.png` | **P1** (base) / P2 (variantes) |
| C5 | `co_01_chegada` (início) | Torre de vidro, catracas apitando, crachá | Plano de estabelecimento | Jogador em primeira pessoa; manhã | Nenhum | `images/bg/empresa_exterior_manha.png` | P2 |
| C6 | `co_18` (0h05) e `co_02_ciclo_legado` | Jorge e o rack bege da "Tia Neide"; "Backup sem restauração testada é só esperança." | Paga a apresentação do co_02 | Jorge; sala de servidores | Nenhum | `images/bg/sala_servidores.png` | P2 |
| C7 | `co_04_preparacao` | Neusa troca de aba quatro vezes por ligação | Custo humano; Neusa não tem sprite | Neusa, Valéria; central, 11h | Nenhum | `images/bg/central_atendimento_manha.png` | P2 |
| C8 | `co_18` (central, segunda) | Edson: "Ninguém ligou para ninguém. Pela primeira vez." | Resolve C7 | Rosângela, Valéria, Edson; tarde | Status muda fala; CG neutra | `images/artifacts/co_farol_consulta.png` | P3 |
| C9 | `co_12_casa_sem3` | Foto de 2008 do lançamento do SGC no grupo ("É a Valéria") | Foto dentro do mundo, sem spoiler | Foto antiga | Nenhum | — | P3 |

O CAB (`co_15_gestao`) acontece fora de cena e não pede CG.

### Joice: três arcos, com destaque, sem romance obrigatório

**Onde Joice aparece (condições conferidas).** Ela é apresentada por mensagem antes da vaga (`joice_apresentacao`, `scene_1_quarto`). Depois, só no tempo livre: a ação "conversar" leva a `joice_encontro` (`logic/intermissao.rpy:828`), que chama `joice_semana_1…8` (`story/joice.rpy`). É uma vez por semana e só no bloco principal. O lugar segue `JOICE_ROTINA` (✓ `data/joice.rpy:9–18`): s1 campus · s2 café · s3 casa · s4 campus · s5 casa com chuva · s6 casa · s7 passeio · s8 casa (celebração). Sem `joice_convite_casa`, as semanas da casa voltam ao campus. As três rotas têm o mesmo arco; muda só a fala `joice_compartilhar_projeto`.

**Os três arcos.**
1. **Encontros semanais** (`story/joice.rpy`): moda, pausas, rever sem apagar o começo, comemoração.
2. **Bonita quando se move** (`concurso_joice`): aceite na semana 3 ou pelo convite; confirmação exige o encontro da semana 6; evento na semana 7 com `modalidade` acabada, protótipo ou aberta.
3. **Uma foto só minha + jardim** (`foto_joice`): exige dois encontros; variantes orla, café ou saída curta; o jardim exige o convite e Joice em casa (semanas 3, 5, 6 ou 8). Campus pelo avesso (`campus_avesso`) também exige conhecê-la, mas é um passeio de fotografia do campus, não um arco dela.

**Personagem.** Estuda moda e design, quer roupa "bonita em movimento", não aceita ser reduzida ao que produz, decide e assina o próprio trabalho ("quem assina sou eu"), pergunta antes de abraçar. As CGs mostram trabalho, apoio e escolha dela; nada de enquadramento romântico que o texto não escreve.

| ID | Onde (label) | Momento | Por que CG | Local / hora / look | Gates e variantes | Arte | Prior. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J1 | `favor_jardim_joice` (✓ `09_foto_joice.rpy:107–113`) | "Um gato preto gira uma orelha, ainda deitado." No banco, à distância | O fundo do jardim e o gato existem e **não são usados**: hoje a cena roda sobre o interior da casa | Jardim, tarde (chuva na s5) | O label força `passeio_neutral` (✓ `:110`), diferente da roupa da semana. O nome do gato fica fora da arte. Visitas "tigela" e "retorno" podem reaproveitar a mesma base | `images/favores/bg/jardim_joice.png` (definido em `data/favores_mundo.rpy:16`, sem uso), `images/favores/animais/gato_deitado.png` (sem uso), `objetos/jardim_tigela.png` | **P1** |
| J2 | `favor_historia_foto_joice` (preparar; ✓ `:17`) | "Vocês escolhem um banco. Ela apoia o cotovelo no encosto e então recolhe o braço." | O instante de fotografar, não a foto | Orla (tarde/manhã) ou café com reflexo no vidro | Variantes `local` orla/café; a saída curta usa a orla. Nunca mostrar outras pessoas | `favores/bg/orla_tarde.png`, `orla_manha.png`, `images/bg/empresa_cafe_tarde.png`; as fotos já existem em `favores/artefatos/foto_joice_*` | **P1** |
| J3 | `favor_historia_concurso_joice` (evento; ✓ `03:49`) | "Passei a semana tirando excesso e vim vestida de sobra." | Apresentação dela, moda em movimento | Salão do Mercado; semana 7 | `modalidade` muda o desfecho: CG antes do resultado. O label mostra `campus_thinking`, o que contradiz a fala "vim vestida" (falta roupa própria) | `favores/bg/mercado_salao.png`, `objetos/manequim_peca.png`, `peca_cadeira_simplificada.png` | **P1** |
| J4 | `joice_semana_5` (✓ `story/joice.rpy:217`) | "A chuva bate na janela… deixa o guarda-chuva fechado perto da porta." | Pausa combinada, cuidado mútuo | Casa com chuva (ou mesa do campus à noite); roupa de chuva | Casa ou campus (`joice_convite_casa`) | `images/evolucao/joice/casa_chuva.png`, `evolucao/campus/campus_noite_mesa.png`, `characters/joice/chuva_*` | **P1** |
| J5 | `joice_semana_8` (✓ `:312`) | "Vocês brindam com o que tem na mesa." | Fecha o arco semanal | Casa (ou campus); roupa de celebração | Casa ou campus | `evolucao/joice/casa_*`, `characters/joice/celebracao_*` | **P1** |
| J6 | `joice_semana_3` (✓ `:154`) | Canto de criação: "tecidos dobrados, desenhos presos no mural e uma fita métrica enrolada num copo" | Mostra a moda como trabalho | Casa, tarde | Só com convite | `evolucao/joice/casa_tarde.png`, `caderno_colecao.png` | P2 |
| J7 | `joice_semana_7` (✓ `:267–269`) | Palmeiras; "a luz atravessar as folhas"; "Parece uma estampa" | Momento leve de passeio | Praça (ou janela do campus) | Passeio ou janela | `favores/bg/praca_tarde.png` (melhor que o fundo atual do Instituto) | P2 |
| J8 | `favor_historia_concurso_joice` (preparar) | Nina veste a peça: "puxa quando levanto o braço" | Observação de uso real; Nina não tem sprite | Ateliê do Mercado | `observacao` repetir/relato; enquadrar movimento e prancheta, nunca o corpo | `favores/bg/mercado_atelie_tarde.png` | P2 |
| J9 | `favor_historia_campus_avesso` (evento) | Segundo passeio: "Uma folha caiu sobre o banco." | A etapa é ao ar livre, mas roda sobre a sala de estudo | Praça do campus | `direcao` muda as fotos; CG só do banco | `favores/bg/praca_manha.png`, `artefatos/campus_foto_*` | P2 |

### Favores sem Joice e pequenos cotidianos

| ID | Onde (label) | Momento | Por que CG | Local | Gates e variantes | Arte | Prior. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F1 | `favor_historia_animais` (continuidade; ✓ `14_animais.rpy:67`) | "Pingo vê a guia na mão de Bento…" | O sprite do passeio com guia existe e **não é usado** | Rua do Centro Pontes | `acesso` verdadeiro; `passeio` banco = sem caminhada | `favores/bg/pontes_exterior.png`, `animais/pingo_guia.png` (sem uso), `characters/bento/` | **P1** |
| F2 | `favor_historia_animais` (preparar; ✓ `:5`) | "Pingo, seu cão caramelo, dorme fora da passagem." | Cotidiano do plantão | Sala comunitária, tarde | Nenhum | `pontes_sala_tarde.png`, `animais/pingo_deitado.png` (sem uso), `objetos/bento_tigela.png` | P2 |
| F3 | `favor_historia_cineclube` (evento) | Sessão; roda de cadeiras | Celina e Ademar não têm sprite | Sala de projeção | `formato` comentada/roda/12 min: CG da plateia antes do formato, ou variante por formato | `cine_sala_acesa.png`, `cine_sala_escura.png`, `artefatos/cine_quadro_*` | P2 |
| F4 | `favor_historia_jantar` (preparar) | "[Lia] se senta. Por alguns segundos, só se ouvem os talheres." | Quem cozinha também se senta: o tema da história | Cozinha da República | `tarefa`, `panela`; mostrar só o que foi combinado | `republica_cozinha_tarde.png`, `objetos/jantar_mesa_aberta.png`; Lia e Guto sem sprite | P2 |
| F5 | `favor_historia_varal_chuva` (preparar) | Montagem no abrigo depois da chuva | Dora e Iara sem sprite; composição visual | Abrigo do Aterro | `composicao`: CG da passagem livre antes da escolha | `aterro_abrigo.png`, `artefatos/varal_impressao_*` | P2 |
| F6 | `favor_historia_mostra` (evento) | Três minutos de apresentação | Helena tem sprite; o formato varia muito | Oficina da Aceleradora | `formato` mesa/seta/dupla | `cartoes_mostra_*`, sprite `helena/` | P3 |
| F7 | `favor_historia_feira` (preparar) | Mesa de Dona Nair | Nair sem sprite; objetos já existem | Praça em dia de feira | `escolha` | `praca_feira.png`, `objetos/feira_*` | P3 |

**Universidade:** `campus_aula` e `campus_grupo` são fichas sobre a mesa do campus (`campus_mesa.png`) e não pedem CG. **Transporte:** as telas `images/bg/transicao_*.png` já cobrem os meios; basta T2.

## Comparação com o plano atual (`cgs-cenas-importantes.md`)

| Item do plano | Situação nesta auditoria |
| --- | --- |
| Primeira chegada à universidade | No roteiro, a primeira impressão comum é o **quarto** (T1); a chegada é à empresa de cada rota (S1, U1, C5). Não há cena escrita de chegada à universidade: seria *ideia nova* |
| Primeira peça testada por Joice | Corresponde a J8 (observação com Nina, P2) ou J3 (apresentação, P1) |
| Apresentação do projeto | S6, U5, C3/C4, um por rota, com a regra de não mostrar o veredito |
| Jantar da República | F4 (P2) |
| Encontro com o gato | J1 (P1), com arte já existente sem uso |
| Última conversa da campanha | S6 (fim), U6, C4 por rota; T3 transversal |

## Resumo por quantidade

| Grupo | P1 | P2 | P3 | Total |
| --- | --- | --- | --- | --- |
| Transversal | 1 | 1 | 1 | 3 |
| Saúde | 5 | 3 | 2 | 10 |
| Startup | 4 | 2 | 3 | 9 |
| Corporativo | 4 | 3 | 2 | 9 |
| Joice | 5 | 4 | 0 | 9 |
| Favores e cotidiano | 1 | 4 | 2 | 7 |
| **Total** | **20** | **17** | **10** | **47** |

**Capacidade realista: duas ondas.**
- **Onda 1 (14 CGs):** T1; S1, S4, S6; U1, U2, U5; C1, C2, C3; J1, J2, J3, J5. Cada rota recebe 3, uma partida inteira vê de 4 a 9 (rota + Joice e favores jogados), e Joice fica em destaque (4) sem ocupar tudo.
- **Onda 2:** os outros P1 (S2, S3, U4, C4, J4, F1), depois os P2 conforme o playtest.

**Variantes materiais na onda 1:** C2 (homenagem wiki/brinde, desbloqueada pelo ramo), J2 (orla/café), J3 (no máximo uma, porque a CG fica antes do resultado), J5 (casa/campus). As demais são uma imagem só.

## Achados para o coordenador (não são bugs de estado)

1. **Arte pronta e sem uso:** `images/favores/bg/jardim_joice.png` (o jardim roda sobre a casa), `images/favores/animais/gato_deitado.png`, `pingo_deitado.png`, `pingo_guia.png`, `pingo_sentado.png`. Antes de fazer CGs de J1, F1 e F2, vale ligar esses fundos e sprites nas cenas: isso pode bastar para P2/P3.
2. **Roupa de Joice:** o jardim força `passeio_neutral`, e o evento do concurso mostra `campus_thinking`, enquanto ela diz "vim vestida de sobra". Uma roupa de apresentação resolveria J3 sem CG.
3. **Fundos trocados:** o segundo passeio de Campus pelo avesso roda sobre a sala de estudo; o passeio da semana 7 usa a fachada do Instituto, quando já existe `praca_tarde.png`.
4. **Pequena lacuna de sprite:** `characters/developer_security/` tem só `portrait`, `serious` e `thinking`; o sorriso de Mateus no aniversário depende de `images/evolucao/figurinos/developer_security_base_positive.png`. (Conferido: `bg creditos` existe e usa `tela_conquistas.png`.)
5. **Pessoas sem sprite que pedem CG:** Neusa (central), Nina (ateliê), Lia e Guto (jantar), Celina e Ademar (cineclube), Dora e Iara (varal), Nair (feira). Uma CG pode mostrá-las sem obrigar sprites completos.

## Limites desta auditoria

- Só leitura; nenhuma partida humana. Momentos opcionais podem ser raros na prática, e a recomendação de prioridade não mede quantas pessoas chegam a eles.
- As linhas sem ✓ vêm das varreduras e devem ser conferidas antes da produção; os labels são estáveis.
- Não revisei o texto de cada intermissão: só os destaques encontrados.
- Não existe sistema de galeria; as regras de spoiler são propostas.
- Nenhum prompt de arte foi escrito; isso fica para a fase de produção, com as referências de `docs/arte/README.md`.
