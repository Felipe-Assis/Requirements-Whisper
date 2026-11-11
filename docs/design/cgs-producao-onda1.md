# CGs da onda 1: fichas de produção

Direção documental de 11/11/2026 para as 14 bases escolhidas em [`cgs-cenas-importantes.md`](cgs-cenas-importantes.md), a partir da [auditoria dos 47 momentos](cgs-momentos-auditoria.md) e do plano [`2026-11-11-preparacao-visual-cgs.md`](../plans/2026-11-11-preparacao-visual-cgs.md). **Nenhuma imagem foi gerada e nada do jogo mudou.** Cada linha citada abaixo foi aberta no roteiro nesta data (`game/`, base `4470029` + árvore de trabalho), inclusive as que não tinham ✓ na auditoria. Os hashes são os 12 primeiros caracteres do SHA-256 do arquivo de referência.

A frente de runtime está trocando, ao mesmo tempo, o fundo do jardim, o gato, Pingo, fundos de praça/campus e roupas de Joice por ocasião. As fichas J1 e J3 dependem do resultado dela (ver [Pendências](#pendências-de-roteiro-e-decisão)).

## Regras comuns a todas as fichas

- **Formato:** 1920×1080 (16:9), PNG opaco, mesma área útil dos fundos (`bg_cobrir`/`Transform(..., fit="cover")`). Gerar em resolução maior e reduzir para 1920×1080 é aceitável; não gerar 3:2 e cortar sem prever o corte.
- **Zona livre de diálogo:** o terço inferior (y > 760 em 1920×1080) não pode conter rosto, mão em ação, objeto-chave nem texto pintado. A caixa de fala cobre essa faixa. Os rostos ficam entre y 180 e y 640.
- **Protagonista:** nunca aparece de frente. Ponto de vista em primeira pessoa, com no máximo mãos, mangas neutras ou a borda de um objeto, sem pele, gênero ou roupa característica. Mãos: tom de pele fora de quadro ou coberto (manga longa neutra, luva não), ou cortadas pela borda.
- **Estilo C do elenco** (texto base em `tools/arte/estilo_padrao.py`; referências `docs/arte/referencias/estilo-c-emily.png` `75f8d9cec017`, `estilo-c-rostos.png` `a6a419e6abcd`, `estilo-c-escritorio.png` `f6e5e83ccd4d`). Contorno escuro com leve textura de lápis, cores suaves e levemente dessaturadas, sombra de um tom, pessoas com ~7,5 cabeças, rosto no traço da Emily.
- **Papéis das referências no gerador:** (1) fundo = layout, perspectiva e luz, sem copiar texto; (2) cada sprite = identidade, corpo, rosto, cabelo e roupa daquela pessoa, sem mudar idade ou proporção; (3) estilo C = traço e paleta.
- **Negativo comum:** sem texto legível, letreiros, números, logotipos, marcas d'água; sem pessoas extras com rosto definido; sem rosto do protagonista; sem mudar etnia, idade, cabelo ou roupa das referências; sem efeito 3D, foto-realismo, anime brilhante ou chibi; sem moldura; sem objeto-chave no terço inferior.
- **Critério de aprovação comum:** comparar lado a lado com os sprites citados (rosto, cabelo, roupa, proporção) e com o fundo (layout reconhecível); conferir a zona livre com a caixa de fala real; ler em tela de 1280×720; checar que a imagem não revela decisão, nota, resultado ou presente não obtido.
- **Ritmo e acessibilidade:** a CG fica enquanto durarem as falas do gancho, e o jogador avança no próprio ritmo (sem `pause` automático e sem tempo mínimo); 2 a 4 falas por CG. Com "Transições: desligadas" ou movimento reduzido, ela entra e sai sem dissolve, sem zoom e sem panorâmica. Com fonte maior, a zona livre inferior continua valendo.
- **Som:** cada ficha traz um brief com a trilha e os efeitos **que já existem** (`data/audio_library.rpy`, `audio/effects/`). O som final é decisão da frente de áudio; nenhuma ficha cria nome de arquivo novo. Entradas e saídas de música usam os `fadein`/`fadeout` já usados no roteiro (1–1,5 s).
- **Conquistas:** ver uma CG não concede nada. As conquistas continuam presas aos eventos reais (por exemplo, `co_conq_memoria` no menu da homenagem, `co_14_comemoracao.rpy:88`, que fica depois da CG C2).
- **Inserção (só documental):** a CG entra com `dissolve` curto (ou sem transição, com "Transições: desligadas") no gancho indicado e sai antes da linha indicada, voltando ao fundo e sprites que o roteiro já mostra. Galeria futura: desbloqueia só depois do gancho de saída, e a miniatura fica bloqueada até lá.

## Fichas

### T1 · Despertar e organizar o dia (transversal)

- **Onde:** `scene_1_quarto`, `game/story/act1_descoberta/scene_1_quarto.rpy:6–13` ✓: `scene bg quarto_manha` (:6), `show screen quarto_ambiente` (:7), despertador `alarm_clock.ogg` (:12). O kit (`notebook_aberto`) aparece em :26.
- **Momento:** o primeiro minuto do jogo, antes de escolher a vaga. A mesma imagem serve às três rotas.
- **Enquadramento:** primeira pessoa sentada na cama, olhando para a escrivaninha com a luz da manhã. A mochila aberta na cadeira e os objetos do kit (notebook fechado, celular com a tela acesa sem conteúdo, bloco, caneta, garrafinha) ficam na metade superior da mesa. Mãos podem aparecer só na borda inferior esquerda, desligando o despertador, cortadas antes do pulso.
- **Pessoas:** nenhuma.
- **Referências:** `images/evolucao/quarto/quarto_manha_base.png` `e5f5e9b51328` (fundo usado por `bg quarto_manha`); `images/items/mochila.png` `767feb209a76`; `images/evolucao/objetos/notebook.png` `05f0beec4709`, `celular.png` `00d339383b26`, `bloco_de_notas.png` `7c5c8d37febc`, `caneta.png` `806c09da464f`, `garrafinha.png` `548d4c357977`.
- **Hora/clima:** manhã clara.
- **Invariantes:** móveis e janela do quarto como no fundo; objetos com a forma e as cores dos itens do jogo (são os mesmos que entram na mochila).
- **Variantes:** nenhuma.
- **Prompt:** "Ilustração de visual novel no estilo C, 16:9. Quarto de estudante da primeira imagem, manhã cedo, vista em primeira pessoa de quem acabou de sentar na cama. Na escrivaninha, na metade superior do quadro: notebook fechado, celular com tela acesa sem conteúdo, bloco de notas, caneta e garrafinha iguais às referências; mochila aberta apoiada na cadeira. Luz suave entrando pela janela. Ponta dos dedos de uma mão desligando um despertador na borda inferior esquerda, cortada antes do pulso. Terço inferior com chão e lençol, sem objetos importantes."
- **Negativo extra:** sem pessoa visível, sem reflexo do rosto em espelho ou tela, sem roupa ou pele que defina gênero.
- **Aprovação:** os 6 objetos reconhecíveis; quarto reconhecível pelo fundo; nada que defina o protagonista.
- **Som (brief para a frente de áudio):** manter o que já toca: `alarm_clock.ogg` (:12) e `music_home_dreamy` com `fadein 1.5` (:13). A CG entra junto com o despertador; nenhuma trilha nova. Saída sem corte de música.
- **Gancho:** entrar logo após `with fade` (:8), junto com o despertador (:12); sair antes de o kit ser examinado (:26). `quarto_ambiente` é uma tela interativa e precisa ficar oculta ou abaixo da CG enquanto ela estiver visível.

### S1 · Emily conduz até a sala da equipe (Saúde)

- **Onde:** `scene_2_escritorio`, `scene_2_escritorio.rpy:15–30` ✓: `scene bg escritorio_interior_tarde` (:15); Emily na recepção "segurando uma prancheta digital" (:18), sprite `developer_requirements enthusiastic` (:20); "uma sala de trabalho ampla e iluminada, com computadores, quadros brancos e post-its por toda parte" (:30). Depois disso cada colega é apresentado um a um (:34–99).
- **Momento:** a entrada na sala (:30), antes das apresentações individuais.
- **Enquadramento:** primeira pessoa dois passos atrás de Emily. Ela, à esquerda, se vira meio de lado com a prancheta e aponta para a sala. Ao fundo, mesas com monitores, quadros brancos e post-its. Os colegas aparecem só como figuras pequenas de costas ou de perfil nas mesas, sem rosto definido, porque ainda não foram apresentados.
- **Pessoas:** Emily (`characters/developer_requirements/enthusiastic.png` `59568f0f1bd0`; neutral `70b239b9d3a7` como apoio de rosto).
- **Fundo:** `images/bg/escritorio_interior_tarde.png` `fcbec3927ff2`.
- **Hora/clima:** tarde (o fundo usado é o de tarde).
- **Invariantes:** rosto, cabelo e roupa de Emily como no sprite; a prancheta é digital (tablet).
- **Variantes:** nenhuma.
- **Prompt:** "Estilo C, 16:9. Escritório da primeira imagem à tarde, visto da porta em primeira pessoa. Emily (segunda imagem: mesma pessoa, roupa, cabelo e proporção) em primeiro plano à esquerda, meio de lado, sorrindo, segurando uma prancheta digital e indicando a sala com a outra mão. Ao fundo, mesas com monitores, quadros brancos e muitos post-its sem texto legível; três ou quatro colegas pequenos, de costas ou de perfil, sem rosto definido. Luz clara de tarde. Terço inferior com piso e portal, sem rostos."
- **Negativo extra:** sem os outros sete desenvolvedores com rosto; sem Joice; sem logotipo do projeto.
- **Aprovação:** Emily idêntica ao sprite; sala reconhecível; nenhum colega identificável.
- **Som:** `music_office_motivated` já está tocando desde :10 (`fadein 1.5`); a CG não muda a trilha. Ambiente de escritório opcional com `ambiente_reuniao.ogg` em volume baixo, decisão da frente de áudio.
- **Gancho:** entrar após :30 e sair antes de `show developer_test` (:34).

### S4 · A surpresa de Mateus (Saúde)

- **Onde:** `scene_15_aniversario_surpresa`, `scene_15_aniversario_surpresa.rpy:73–100` ✓: `scene bg escritorio_interior_festa` (:73); "bolo, balões, música e cartões tomam conta do ambiente" (:75); Mateus entra (`developer_security serious`, :79) com "Pessoal, por que está tudo tão quieto por aqui...?" (:80); "De repente, todos surgem juntos" (:82); depois `developer_ai positive`, `developer_test enthusiastic`, `developer_quality positive`, `developer_coding positive` (:84–87) e `developer_security base_positive` (:98).
- **Momento:** o instante logo depois de :82, quando todos aparecem e Mateus ainda está surpreso.
- **Enquadramento:** primeira pessoa no grupo, um passo atrás. Mateus no centro, na porta, surpreso, começando a sorrir. Lucas, César, Daiana e Joseph à volta, de meio corpo. Na mesa, bolo, balões e alguns cartões. Nada indica quem trouxe o quê.
- **Pessoas e refs:** Mateus `images/evolucao/figurinos/developer_security_base_positive.png` `b75092dee7c7` (expressão positiva; o sprite `serious` `91fca18b9d4f` serve de apoio de rosto); Lucas `developer_ai/positive.png` `650e695c9736`; César `developer_test/enthusiastic.png` `74147a4ab4c2`; Daiana `developer_quality/positive.png` `a8dca212b4c1`; Joseph: não existe expressão positiva (`developer_coding positive` aponta para `neutral.png`), então usar `characters/developer_coding/neutral.png` e pedir só um leve sorriso.
- **Fundo:** `images/bg/escritorio_interior_festa.png` `8a59463d05ba`.
- **Hora/clima:** tarde, luz interna de festa.
- **Invariantes:** só as cinco pessoas citadas aparecem com rosto. Emily e Heitor estiveram na preparação (:60–68), mas o roteiro não os mostra na entrada; se o coordenador quiser incluí-los, isso é decisão, não fato do roteiro.
- **Variantes:** nenhuma. A contribuição do jogador (`inventario`: bolo, docinhos/salgadinhos ou cartão) não é destacada; a mesa mostra os itens que o texto lista para todos.
- **Prompt:** "Estilo C, 16:9. Escritório decorado da primeira imagem: balões e bandeirinhas. Mateus (segunda imagem) entra pela porta no centro, surpreso e começando a sorrir. À volta, de meio corpo: Lucas, César, Daiana e Joseph (imagens 3 a 6, mesmas pessoas e roupas), sorrindo e batendo palmas. Sobre a mesa à direita, um bolo simples, balões e alguns cartões fechados sem texto legível. Vista em primeira pessoa, um passo atrás do grupo. Rostos na faixa central; terço inferior com a mesa e o chão."
- **Negativo extra:** sem nome ou "parabéns" escrito; sem pessoas além das cinco; sem Joice.
- **Aprovação:** cinco rostos fiéis aos sprites; decoração coerente com o fundo; contribuição do jogador não destacada.
- **Som:** a sala é montada sob `ambiente_reuniao.ogg` (:72); `aplausos.ogg` (:81) marca o surgimento. A CG entra junto com os aplausos e sai antes de `feedback_positive.ogg` (:100). Trilha de fundo `music_office_relaxed` (:5) sem mudança.
- **Gancho:** entrar após :82 e sair antes de `show developer_security base_positive` (:98). Spoiler alto: miniatura bloqueada até a cena.

### S6 · Apresentação no Instituto (Saúde)

- **Onde:** `scene_21_avaliacao_final`, `scene_21_avaliacao_final.rpy:50–60` ✓: `scene bg escritorio_medica` (:50); Emily `enthusiastic` (:53), Dra. Michelle `doutora_1 positive` (:56), Dra. Nathalia `doutora_2 neutral` (:57); "Você apresenta o sistema, mostrando as principais funcionalidades, relatórios, telas e os diferenciais do projeto. Os stakeholders acompanham atentos." (:60). O veredito vem depois, e varia.
- **Momento:** a apresentação em curso (:60), antes de qualquer veredito.
- **Enquadramento:** primeira pessoa de quem apresenta. A tela do notebook ou do projetor mostra a interface como blocos e formas, sem texto. Michelle e Nathalia sentadas, atentas; Emily de pé ao lado, apoiando. Expressões neutras e interessadas, não de aprovação.
- **Pessoas e refs:** Emily `developer_requirements/enthusiastic.png` `59568f0f1bd0`; Michelle `doutora_1/positive.png` `d9c3d004a038`; Nathalia `doutora_2/neutral.png` `8846b1f40893`.
- **Fundo:** `images/evolucao/interiores/saude_consultorio_dia.png` `5122078eea34` (usado por `bg escritorio_medica`).
- **Hora/clima:** tarde (`set_time(14, 0)` em :39).
- **Invariantes:** a interface não mostra nome, logotipo ou dado de paciente; nada de aplausos.
- **Variantes:** nenhuma.
- **Prompt:** "Estilo C, 16:9. Consultório da primeira imagem à tarde. Vista em primeira pessoa de quem apresenta: à esquerda, a tela de um notebook com uma interface de sistema desenhada só com blocos e linhas. Do outro lado da mesa, sentadas e atentas, a Dra. Michelle e a Dra. Nathalia (imagens 2 e 3, mesmas pessoas e roupas); Emily (imagem 4) de pé ao lado, olhando a tela. Expressões concentradas e neutras. Rostos na faixa central; terço inferior com a mesa."
- **Negativo extra:** sem aplausos, sorrisos de aprovação ou documentos assinados; sem dados de paciente.
- **Aprovação:** três rostos fiéis; nenhuma pista do resultado.
- **Som:** a cena vem com `music_home_reflecting` (:6), `bus.ogg` (:40) e `passos.ogg` (:46). Durante a CG, manter a trilha sem efeito; sugerir silêncio relativo (sem SFX) para a concentração da apresentação. Nada de aplauso aqui.
- **Gancho:** entrar em :60 e sair antes da reação dos stakeholders. Spoiler médio.

### U1 · Chegada ao casarão da GranaGo (Startup)

- **Onde:** `st_01_chegada`, `st_01_chegada.rpy:4–22` ✓: 9h (:4); "fachada antiga, janelas em arco" (:12); `scene bg startup_coworking_manha` (:16); "A escada de madeira range… pé-direito alto, uma mesa comprida cheia de notebooks e uma parede de vidro coberta de post-its" (:19); Tainá `st_mentora neutral` (:22).
- **Momento:** a chegada ao segundo andar (:19), com Tainá vindo receber.
- **Enquadramento:** primeira pessoa no topo da escada. Pé-direito alto, mesa comprida com notebooks, parede de vidro com post-its coloridos. Tainá vindo na direção do jogador, ainda a alguns metros, com o caderno laranja citado pela auditoria só se o roteiro o mostrar (não confirmado nesta conferência: deixar sem caderno).
- **Pessoas e refs:** Tainá `characters/st_mentora/neutral.png` `65c7ca030833`.
- **Fundo:** `images/bg/startup_coworking_manha.png` `b9e78ca2d315`.
- **Hora/clima:** manhã.
- **Invariantes:** casarão antigo com piso de madeira; nenhum letreiro ou nome de app.
- **Variantes:** nenhuma.
- **Prompt:** "Estilo C, 16:9. Coworking da primeira imagem pela manhã, visto em primeira pessoa do topo de uma escada de madeira antiga, com corrimão na borda esquerda. Pé-direito alto, mesa comprida com notebooks, parede de vidro coberta de post-its coloridos sem texto legível. Tainá (segunda imagem, mesma pessoa e roupa) caminha na direção do observador, sorrindo, a alguns metros. Luz de manhã pelas janelas em arco. Terço inferior com degraus e piso."
- **Negativo extra:** sem logo ou nome "GranaGo" ou "Trocado"; sem outras pessoas com rosto.
- **Aprovação:** Tainá fiel ao sprite; ambiente coerente com o fundo; nenhum texto.
- **Som:** `music_office_motivated` (:6) e `steps.ogg` (:13) já existem; a CG pode entrar sobre os passos na escada. Sem trilha nova.
- **Gancho:** entrar após :19 e sair em :22, antes da primeira fala de Tainá.

### U2 · Bia conta o almoço de R$ 20 (Startup)

- **Onde:** `st_05_entrevista`, `st_05_entrevista.rpy:6–121` ✓: 14h (:6); `scene bg sala_reunioes_tarde` (:9); Tainá (:14); Bia entra "ainda de mochila, com uma garrafa d'água presa na lateral e um chaveiro de boto-cor-de-rosa" (:22); Vinícius `st_ceo neutral` (:28); a história do ônibus (:67–69); "E medalha não paga almoço." (:121).
- **Momento:** Bia contando o episódio do ônibus (:67), com Tainá ouvindo e Vinícius ainda calado.
- **Enquadramento:** primeira pessoa do outro lado da mesa. Bia ao centro, mochila no colo ou ao lado da cadeira, celular na mão mostrando a tela sem conteúdo legível, gesto de quem lembra. Tainá à esquerda, ouvindo com atenção; Vinícius à direita, de braços cruzados ou mexendo no celular. Nada de glamourizar ou dramatizar a dificuldade financeira: tom de conversa honesta.
- **Pessoas e refs:** Bia `characters/st_estudante/neutral.png` `1357477391d1` e `thinking.png` `6e24f2f1c7a0`; Tainá `st_mentora/neutral.png` `65c7ca030833`; Vinícius `st_ceo/neutral.png` `7bc2d586d773`.
- **Fundo:** `images/bg/sala_reunioes_tarde.png` `2f39a2006228`.
- **Hora/clima:** tarde, sol de tarde.
- **Invariantes:** chaveiro de boto-cor-de-rosa e garrafa d'água na mochila de Bia; valores não aparecem pintados.
- **Variantes:** nenhuma (os flags `st_d05_*` só mudam o diálogo).
- **Prompt:** "Estilo C, 16:9. Sala de reunião envidraçada da primeira imagem, tarde. Vista em primeira pessoa do outro lado da mesa. Bia (imagens 2 e 3, mesma pessoa e roupa) ao centro, mochila ao lado com garrafa d'água e um chaveiro de boto-cor-de-rosa, segura um celular de tela apagada e conta algo com expressão sincera. Tainá (imagem 4) à esquerda, ouvindo com atenção; Vinícius (imagem 5) à direita, braços cruzados, um pouco impaciente. Rostos na faixa central; terço inferior com o tampo da mesa."
- **Negativo extra:** sem cifras, sem medalhas desenhadas, sem caricatura de pobreza ou de riqueza.
- **Aprovação:** três rostos fiéis; chaveiro e garrafa presentes; tom respeitoso.
- **Som:** `music_office_relaxed` (:8) e `abrindo_porta.ogg` (:19) já marcam a chegada de Bia; durante a CG, só a trilha baixa. Sem SFX dramático.
- **Gancho:** entrar em :66 (`show st_estudante neutral`) e sair após :69, antes de `show st_estudante thinking` (:70).

### U5 · Bia no palco do demo day (Startup)

- **Onde:** `st_18_lancamento`, `st_18_lancamento.rpy:145–243` ✓: `scene bg demo_day_auditorio` (:145), 15h (:147); "O auditório é pequeno e está cheio. No telão, a logo da aceleradora. Na primeira fila, gente de fundo de investimento com caderno no colo." (:149); Vinícius sai e Bia entra (`hide st_ceo`, `show st_estudante neutral at center_zoom`, :234–236); "Oi. Eu sou a Bia…" (:239); `call screen projeto_painel` depois de :243.
- **Momento:** Bia ao microfone (:239), antes do painel do projeto.
- **Enquadramento:** da plateia, em primeira pessoa, poucas fileiras atrás. Bia no palco com microfone, um pouco nervosa e firme. O telão atrás dela mostra uma forma abstrata da aceleradora, não a GranaGo. Na primeira fila, nucas de investidores com cadernos.
- **Pessoas e refs:** Bia `characters/st_estudante/neutral.png` `1357477391d1`.
- **Fundo:** `images/bg/demo_day_auditorio.png` `d612e9ab8bc2`.
- **Hora/clima:** tarde, luz de palco.
- **Invariantes:** a fala de Bia é a mesma em todos os ramos; nada da proposta de Vinícius aparece na tela.
- **Variantes:** nenhuma. A fala anterior de Vinícius varia com `st_acordo_opcao` (:228–231), mas a CG começa depois dela.
- **Prompt:** "Estilo C, 16:9. Auditório pequeno e cheio da primeira imagem, tarde, luz de palco. Vista em primeira pessoa da plateia, algumas fileiras atrás. Bia (segunda imagem, mesma pessoa e roupa) no palco, segurando um microfone, respirando fundo e começando a falar, nervosa e firme. Atrás dela, um telão com um símbolo abstrato de aceleradora, sem letras. Na primeira fila, nucas de pessoas com cadernos no colo, sem rostos. Terço inferior com encostos de poltronas."
- **Negativo extra:** sem logotipo do app, sem gráficos com números, sem Vinícius no palco.
- **Aprovação:** Bia fiel; telão sem texto; nenhuma reação de investidores visível.
- **Som:** o trecho do demo day usa a trilha de :93 (`music_office_concentrated_2`). Para a CG, a frente de áudio decide se baixa a trilha (fade ~1 s) para deixar a voz de Bia em primeiro plano; não há som de microfone ou plateia no projeto, e esta ficha não pede um novo.
- **Gancho:** entrar em :236 (troca para Bia) e sair antes de `call screen projeto_painel` (:243). Spoiler alto: miniatura bloqueada.

### C1 · O chamado 48213 (Corporativo)

- **Onde:** `co_01_chegada`, `co_01_chegada.rpy:32–70` ✓: `scene bg escritorio_interior_manha` (:32); "[Valéria] puxa uma cadeira para você ao lado da mesa dela e abre o SGC no monitor." (:65); `show expression "images/artifacts/co_sgc_legado.png" … at artefato_tela` (:66); "Olha o chamado 48213." (:69); "Estado: Resolvido. Campo Solução: vazio." (:70).
- **Momento:** Valéria mostrando o chamado (:69).
- **Enquadramento:** primeira pessoa sentada ao lado de Valéria. Ela de perfil, apontando para o monitor. O monitor ocupa a área da direita com **conteúdo em branco** (só a moldura da janela), porque o jogo já sobrepõe `co_sgc_legado.png` com o texto real. Isso mantém um único conteúdo de tela no projeto.
- **Pessoas e refs:** Valéria `characters/co_mentora/neutral.png` `9ae5e7fb5f16`.
- **Fundo e artefato:** `images/bg/escritorio_interior_manha.png` `f6e5e83ccd4d`; `images/artifacts/co_sgc_legado.png` `382cb5f278fa` (para combinar a janela, sem copiar o texto).
- **Hora/clima:** manhã de segunda-feira.
- **Invariantes:** o texto do chamado não é pintado; o motor continua mostrando o artefato por cima, ajustado à área do monitor.
- **Variantes:** nenhuma.
- **Prompt:** "Estilo C, 16:9. Escritório da primeira imagem pela manhã. Vista em primeira pessoa de quem está sentado ao lado de uma mesa: Valéria (segunda imagem, mesma pessoa e roupa) de perfil à esquerda, apontando para um monitor grande à direita. A tela do monitor fica vazia, só a moldura de uma janela de sistema antigo em tons de cinza e azul, sem texto, como na terceira imagem. Caneca e papéis na mesa. Rostos e monitor na faixa central; terço inferior com o tampo da mesa e o teclado."
- **Negativo extra:** sem texto na tela; sem número do chamado pintado; sem outras pessoas com rosto.
- **Aprovação:** Valéria fiel; área do monitor livre e alinhável com o artefato.
- **Som:** `music_office_motivated` desde :9; efeito opcional existente `computer_typing.ogg` ou `teclado.ogg` quando o SGC abre. Sem trilha nova.
- **Gancho:** entrar em :66, no lugar do `show … co_sgc_legado` (o artefato passa a ser sobreposto dentro do monitor da CG), e sair após :71. Exige um ajuste de posição do artefato; sem esse ajuste, manter o artefato atual e não usar a CG.

### C2 · Os 25 anos de Jorge e o anúncio (Corporativo)

- **Onde:** `co_14_comemoracao`, `co_14_comemoracao.rpy:27–64` ✓: menu da contribuição (:27–43) com `co_contribuicao_festa = "bolo"` (bolo com a tela do SGC em papel de arroz e "Resolvido" em glacê, :33), `"vaquinha"` (caneca nova branca com faixa azul, :38) ou `"cartao"` (cartão com 83 assinaturas e a Tia Neide de chapéu, :43); 17h30 e `scene bg escritorio_interior_festa` (:50–51); "Bandeirinhas no teto, luz apagada, todo mundo escondido atrás das divisórias. Quando [Jorge] abre a porta, o andar inteiro grita parabéns." (:54); "Eu me aposento em março." (:64).
- **Momento:** a porta se abre e o andar grita parabéns (:54), antes do anúncio.
- **Enquadramento:** primeira pessoa saindo de trás de uma divisória. Jorge na porta, surpreso, óculos de leitura na mão. Valéria, Kauã e Ingrid em primeiro plano, de meio corpo; o resto do andar como figuras pequenas atrás das divisórias, sem rosto definido. Bandeirinhas no teto.
- **Pessoas e refs:** Jorge `characters/co_legado/thinking.png` `42df9ea73418` (e `serious.png` `a0d8a6bed655` como apoio); Valéria `co_mentora/neutral.png` `9ae5e7fb5f16`; Kauã `co_dev/neutral.png` `37fcb470d3f7`; Ingrid `co_qualidade/thinking.png` `9037aefd9212`.
- **Fundo:** `images/bg/escritorio_interior_festa.png` `8a59463d05ba` (o mesmo de S4: variar o enquadramento para as duas CGs não parecerem a mesma sala).
- **Hora/clima:** fim de tarde, luz apagada e iluminação de festa.
- **Variantes materiais:** base sem objeto da contribuição + **3 camadas transparentes** posicionadas na mesa: bolo do SGC (só com `"bolo"`), caneca nova branca com faixa azul (só com `"vaquinha"`), cartão aberto com muitas assinaturas ilegíveis e um servidor bege de chapéu de festa (só com `"cartao"`). A homenagem (`co_homenagem_jorge`) acontece depois (:78) e não entra nesta CG.
- **Invariantes:** nenhuma camada aparece fora do seu ramo; o número 48213 e a palavra "Resolvido" no bolo ficam ilegíveis ou ausentes (o texto está no diálogo).
- **Prompt (base):** "Estilo C, 16:9. Escritório decorado da primeira imagem, fim de tarde, luz principal apagada e bandeirinhas no teto. Vista em primeira pessoa de trás de uma divisória baixa. Jorge (imagens 2 e 3, mesma pessoa, roupa e idade) na porta, surpreso, segurando os óculos de leitura. Em primeiro plano, de meio corpo e comemorando: Valéria, Kauã e Ingrid (imagens 4 a 6). Ao fundo, colegas pequenos atrás de divisórias, sem rosto definido. Mesa lateral à direita, livre, para receber um objeto depois. Rostos na faixa central; terço inferior com a divisória."
- **Prompt (camadas):** "Mesmo estilo, objeto isolado com fundo transparente, na escala e perspectiva da mesa da base: (a) bolo retangular com a imagem simplificada de uma tela de sistema antigo, sem texto legível; (b) caneca branca com faixa azul, nova; (c) cartão grande aberto com dezenas de assinaturas ilegíveis e o desenho de um servidor bege com chapéu de festa."
- **Negativo extra:** sem texto de "parabéns", "25 anos" ou "Resolvido" legível; nenhum objeto da contribuição na base.
- **Aprovação:** quatro rostos fiéis; camadas encaixam na mesa sem sombra errada; base sem pista de ramo.
- **Som:** `music_office_relaxed` (:10) segue; `cell_vibration.ogg` (:58) vem depois, com o áudio da central. Para a entrada da CG, `aplausos.ogg` existente pode marcar o "parabéns" (decisão da frente de áudio). O anúncio da aposentadoria (:64) já fica fora da CG; sugerir que a trilha baixe ali, com fade, sem música nova.
- **Gancho:** entrar após :54 e sair antes de `show co_legado thinking` (:55). Spoiler alto: miniatura bloqueada.

### C3 · Sala de guerra, 23h30 (Corporativo)

- **Onde:** `co_18_implantacao_avaliacao`, `co_18_implantacao_avaliacao.rpy:11–21` ✓: 23h30 (:11); `scene bg escritorio_interior_noite` (:14); "A sala do andar virou sala de guerra: pizza fria, dois monitores grandes e o roteiro aprovado pelo CAB impresso sobre a mesa." (:18); Valéria (:20) e Ingrid (:21). A falha de validação ("Não deu zero.", :71) vem depois, às 2h10.
- **Momento:** o começo da janela de mudança (:18), antes de qualquer resultado.
- **Enquadramento:** primeira pessoa à mesa. Dois monitores grandes com barras de progresso e janelas sem texto, caixas de pizza abertas, o roteiro impresso com marcações. Valéria em pé conferindo o roteiro; Ingrid sentada diante de um monitor. Cansaço contido e foco.
- **Pessoas e refs:** Valéria `co_mentora/neutral.png` `9ae5e7fb5f16`; Ingrid `co_qualidade/serious.png` `0ea1d7dab4ab`.
- **Fundo:** `images/bg/escritorio_interior_noite.png` `3871134fcc9a`.
- **Hora/clima:** noite, luz dos monitores e de uma luminária.
- **Invariantes:** só Valéria e Ingrid (Kauã e Jorge entram depois); nenhum número ou porcentagem legível (`co_ok_risco` muda o valor no diálogo).
- **Variantes:** nenhuma.
- **Prompt:** "Estilo C, 16:9. Escritório da primeira imagem à noite, transformado em sala de guerra. Vista em primeira pessoa sentada à mesa: dois monitores grandes com barras de progresso e janelas sem texto; caixas de pizza abertas e frias; um roteiro impresso com marcações de caneta. Valéria (segunda imagem) de pé, conferindo o roteiro; Ingrid (terceira imagem) sentada diante de um monitor, séria e concentrada. Luz fria dos monitores e uma luminária quente. Rostos e monitores na faixa central; terço inferior com o tampo da mesa."
- **Negativo extra:** sem números, porcentagens ou mensagens de erro legíveis; sem Kauã e Jorge.
- **Aprovação:** dois rostos fiéis; nenhuma pista de sucesso ou falha.
- **Som:** `music_office_concentrated_2` com `fadein 1.0` (:13); ambiente opcional `teclado.ogg` em volume baixo. Sem alarme ou som de erro (o resultado vem depois).
- **Gancho:** entrar após :18 e sair antes de `show co_mentora` (:20). Spoiler médio.

### J1 · O gato no jardim de Joice

- **Onde:** `favor_jardim_joice`, `game/story/favores/09_foto_joice.rpy:107–126` ✓: `show joice passeio_neutral at right_zoom` (:110); "Pode vir comigo para a área comum. Olha quem está à sombra do vaso. O pessoal do prédio cuida dele." (:112); "Um gato preto gira uma orelha, ainda deitado. Vocês reduzem o passo." (:113); menu observar/perguntar/seguir (:114–123).
- **Momento:** a chegada ao jardim (:113), antes do menu. Serve também à saída "Seguir o caminho".
- **Enquadramento:** primeira pessoa no caminho do jardim. Joice um passo à frente, à direita, olhando o gato com cuidado. O gato preto deitado à sombra de um vaso grande de cerâmica, a uma distância respeitosa. Banco vazio à esquerda. Sem tigela (a tigela é etapa posterior).
- **Pessoas e refs:** Joice: hoje a cena força `characters/joice/passeio_neutral.png` `cec746013b10`. **Pendente:** a frente de runtime está revendo a roupa por ocasião (ver Pendências); usar o sprite que ela definir. Gato: `images/favores/animais/gato_deitado.png` `5474b785648b`.
- **Fundo:** `images/favores/bg/jardim_joice.png` `01d2c24456d6` (hoje definido em `data/favores_mundo.rpy` e ainda não exibido; a frente de runtime está ligando-o).
- **Hora/clima:** tarde seca; variante de chuva para a semana 5.
- **Invariantes:** cabelo preto e rosto de Joice como no sprite; gato preto com olhos âmbar, sem coleira; nenhum nome de gato escrito.
- **Variantes materiais:** **2** (tarde seca; chuva da semana 5, com o banco molhado e o gato sob o beiral). A noite (blocos que acabam depois das 18h) pode usar a mesma base com o escurecimento já usado pelos fundos dos favores (`TintMatrix` + `BrightnessMatrix`); não exige arte.
- **Prompt (seco):** "Estilo C, 16:9. Jardim do prédio de Joice (primeira imagem), tarde. Vista em primeira pessoa no caminho de pedras. Joice (segunda imagem: mesmo rosto, cabelo preto, corpo e roupa) um passo à frente à direita, olhando com carinho para um gato preto deitado à sombra de um vaso grande de cerâmica (terceira imagem), uma orelha virada. Banco de madeira vazio à esquerda. Distância respeitosa do gato. Luz filtrada pelas plantas. Rostos e gato na faixa central; terço inferior com o caminho."
- **Prompt (chuva):** "Mesma composição, logo depois de uma chuva leve: pedras molhadas, banco úmido, o gato deitado sob o beiral; Joice com a mesma roupa da referência."
- **Negativo extra:** sem tigela; sem outras pessoas; sem nome escrito; sem o gato no colo de alguém.
- **Aprovação:** Joice fiel; gato igual ao sprite; nenhuma relação ou nome antecipados.
- **Som:** a cena roda no tempo livre, sob a trilha do mapa da rota (`music_office_relaxed`, `data/intermissoes_*.rpy`). Brief: baixar a trilha com fade de ~1 s e deixar silêncio ou ambiente leve de jardim. Não existe hoje um efeito de jardim ou de gato no projeto, e esta ficha não cria um nome de arquivo: fica a cargo da frente de áudio.
- **Gancho:** entrar após :112 e sair antes do menu (:114). Base reaproveitável nas visitas "tigela" e "retorno" sem CG nova.

### J2 · O instante de fotografar Joice

- **Onde:** `favor_historia_foto_joice` (etapa `preparar`), `09_foto_joice.rpy:3–21` ✓: `show joice passeio_neutral` (:3); café: "Vocês escolhem cadeira e reflexo no vidro, sem clientes identificáveis ao fundo." (:14); orla: "Vocês escolhem um banco. Ela apoia o cotovelo no encosto e então recolhe o braço." (:17) e "Esse braço parecia emprestado. Prefiro assim." (:18); saída curta: "fica neste mesmo lugar" (:20); "Pode começar. Depois a gente olha junto." (:21).
- **Momento:** o instante antes do clique (:21). Não é a foto: as fotos autorizadas já existem como artefatos e só aparecem depois, conforme a escolha dela.
- **Enquadramento:** primeira pessoa segurando o celular na horizontal, com a borda do aparelho e os polegares no canto inferior direito, fora da faixa central. Joice, à vontade, decide a própria pose: orla, sentada no banco com o braço recolhido; café, sentada perto do vidro com o reflexo da rua.
- **Pessoas e refs:** Joice `characters/joice/passeio_neutral.png` `cec746013b10`, `passeio_positive.png` `78fd54a80bc1`.
- **Fundos:** orla `images/favores/bg/orla_tarde.png` `c6edbf003ab0` (alternativa de manhã `orla_manha.png` `ac70e2a84a30`); café `images/bg/empresa_cafe_tarde.png` `57e6a14c4fba`.
- **Hora/clima:** orla de tarde; café num dia de chuva forte do lado de fora.
- **Invariantes:** nenhuma outra pessoa identificável; a tela do celular não mostra a imagem capturada; Joice escolhe a pose.
- **Variantes materiais:** **2** (orla; café). A saída curta usa a orla. A manhã na orla é opcional (P2) e só se o bloco começar de manhã.
- **Prompt (orla):** "Estilo C, 16:9. Calçadão da orla da primeira imagem, tarde. Vista em primeira pessoa de quem segura um celular na horizontal: a borda do aparelho e as pontas dos polegares no canto inferior direito, sem mostrar a tela. Joice (segunda imagem, mesma pessoa, cabelo preto e roupa) sentada num banco de madeira com os braços recolhidos no colo, sorriso tranquilo, escolhendo a própria pose. Mar e morro ao fundo, ninguém por perto. Rosto na faixa central."
- **Prompt (café):** "Mesmo enquadramento no café da terceira imagem, dia de chuva lá fora: Joice sentada perto do vidro, o reflexo da rua molhada ao lado dela, sem clientes identificáveis."
- **Negativo extra:** sem tela de câmera mostrando a foto; sem pessoas ao fundo com rosto; sem pose sensual ou romântica.
- **Aprovação:** Joice fiel; ninguém além dela; o enquadramento não se confunde com as fotos de `images/favores/artefatos/foto_joice_*`.
- **Som:** trilha do tempo livre (`music_office_relaxed`). Café: `xicara_cafe.ogg` existente pode acompanhar a entrada. Orla: sem SFX existente adequado; manter a trilha baixa. Sem som de obturador inventado.
- **Gancho:** entrar após :17 (orla) ou :14 (café) e sair após :21, antes do menu.

### J3 · A apresentação de Joice no Mercado

- **Onde:** `favor_historia_concurso_joice` (etapa `evento`), `game/story/favores/03_concurso_joice.rpy:3` e `:48–50` ✓: a label mostra `joice campus_thinking` (:3); "Passei a semana tirando excesso e vim vestida de sobra." (:49); "Ela encontra um fio na própria manga, tira e respira quando chamam seu nome." (:50). O resultado depende de `modalidade` (acabada, protótipo ou aberta, :51–68). Na etapa `confirmar` (:44–47) ficou decidido que a peça é mostrada no manequim (`imagem = "peca_manequim"`).
- **Momento:** o instante em que chamam o nome dela (:50), antes de qualquer comentário do júri ou dos visitantes.
- **Enquadramento:** primeira pessoa na lateral do salão. Joice ao lado do manequim com a peça, tirando um fio da manga e respirando fundo; foco no gesto e no movimento da roupa. Praticável baixo e painéis ao fundo; o júri só como cadeiras ou figuras de costas.
- **Pessoas e refs:** Joice: o roteiro mostra a roupa de campus (`characters/joice/campus_thinking.png` `1bc143a1090c`), mas a fala diz que ela veio vestida para a ocasião. **Pendente:** definir a roupa (ver Pendências). Peça: `images/favores/objetos/manequim_peca.png` `0778a00f2010`.
- **Fundo:** `images/favores/bg/mercado_salao.png` `0820a9c75e9d`.
- **Hora/clima:** tarde, luz de mostra.
- **Invariantes:** nada de prêmio, placa de classificação ou júri reagindo; a peça é a mesma do manequim (versão simplificada), sem antecipar acabamento.
- **Variantes:** **1** (antes do resultado, válida para as três modalidades).
- **Prompt:** "Estilo C, 16:9. Salão do mercado coberto montado para uma mostra (primeira imagem), tarde. Vista em primeira pessoa da lateral. Joice (segunda imagem: mesmo rosto, cabelo preto e corpo; roupa conforme a decisão de figurino) ao lado de um manequim com a peça da terceira imagem, tirando um fio da própria manga e respirando fundo, concentrada. Praticável baixo e painéis de exposição sem texto ao fundo; cadeiras do júri vistas de lado, vazias ou com pessoas de costas. Rosto e peça na faixa central; terço inferior com o piso."
- **Negativo extra:** sem medalha, troféu, placa ou nota; sem júri com rosto; sem foto de Nina.
- **Aprovação:** Joice fiel; peça igual ao manequim; nenhuma pista de resultado.
- **Som:** trilha do tempo livre; nenhum efeito existente de anúncio. Brief: fade da trilha para quase silêncio enquanto chamam o nome dela, voltando depois do resultado. Sem aplausos antes do resultado.
- **Gancho:** entrar após :49 e sair após :50, antes da ramificação por modalidade.

### J5 · O brinde da semana 8

- **Onde:** `joice_semana_8`, `game/story/joice.rpy:291–312` ✓: em casa, "a mesa de criação está arrumada para uma pequena comemoração. Os desenhos continuam no mural; os copos ganharam espaço entre e[les]" (:293); no campus, "aparece no campus com uma roupa de comemoração e uma sacola pequena. Trouxe um lanche para dividir na mesa." (:295); `joice_sprite("positive")` (:310); "Vocês brindam com o que há na mesa." (:312).
- **Momento:** o brinde (:312).
- **Enquadramento:** primeira pessoa à mesa, a mão do jogador segurando um copo na borda inferior esquerda (cortada antes do pulso). Joice do outro lado, sorrindo e levantando o copo, roupa de celebração. Casa: mesa de criação com desenhos no mural. Campus: mesa de estudo com o lanche dividido.
- **Pessoas e refs:** Joice `characters/joice/celebracao_positive.png` `02e0b56aa917` (`celebracao_neutral.png` `960578587bec` como apoio).
- **Fundos:** casa `images/evolucao/joice/casa_tarde.png` `8a9a57990f8a` (e `casa_noite.png` `31f558b82e71`); campus `images/evolucao/campus/campus_mesa.png` `a7b67b597395` (e `campus_noite_mesa.png` `ff16b1b15e89`); caderno de referência `images/evolucao/joice/caderno_colecao.png` `0527620cb37b` (desenhos no mural).
- **Hora/clima:** depende do bloco da semana 8: Saúde 9h30, Startup 13h30, Corporativo 18h. Em casa, o jogo usa `joice_casa_tarde` e troca para `joice_casa_noite` à noite; no campus, `campus_sala_dia`/`campus_sala_noite`.
- **Invariantes:** roupa de celebração; desenhos no mural sem texto; comemoração pequena e sem romance.
- **Variantes materiais:** **2** (casa; campus). As versões de noite podem ser feitas por escurecimento da mesma base; arte própria de noite é opcional.
- **Prompt (casa):** "Estilo C, 16:9. Sala de Joice da primeira imagem, tarde. Vista em primeira pessoa à mesa de criação arrumada para uma pequena comemoração: desenhos presos no mural (como na terceira imagem, sem texto), copos entre os papéis. Joice (segunda imagem, roupa de celebração, cabelo preto) do outro lado, sorrindo e levantando um copo. Na borda inferior esquerda, a mão do observador segurando um copo, cortada antes do pulso. Rosto na faixa central."
- **Prompt (campus):** "Mesmo enquadramento na mesa de estudo do campus (quarta imagem): lanche dividido sobre a mesa, uma sacola pequena; Joice com a roupa de celebração levantando um copo."
- **Negativo extra:** sem bebida alcoólica identificável; sem enquadramento romântico (mãos dadas, rostos próximos); sem Emily.
- **Aprovação:** Joice fiel à roupa de celebração; mão do observador sem identidade; lugar coerente com o ramo.
- **Som:** trilha do tempo livre; nenhum som de brinde no projeto. Brief: manter a trilha, sem SFX novo nesta onda (o brinde é visual).
- **Gancho:** entrar em :312 e sair no `return` (:313). Desbloqueio na galeria só com o ramo jogado.

## Contagem real de imagens

| Ficha | Bases | Variantes / camadas obrigatórias | Opcionais |
| --- | ---: | --- | --- |
| T1 | 1 | — | — |
| S1 | 1 | — | — |
| S4 | 1 | — | — |
| S6 | 1 | — | — |
| U1 | 1 | — | — |
| U2 | 1 | — | — |
| U5 | 1 | — | — |
| C1 | 1 | — (usa o artefato existente por cima) | — |
| C2 | 1 | 3 camadas transparentes (bolo, caneca, cartão) | — |
| C3 | 1 | — | — |
| J1 | 1 | +1 cena completa (chuva) | noite por escurecimento |
| J2 | 1 | +1 cena completa (café) | orla de manhã |
| J3 | 1 | — | — |
| J5 | 1 | +1 cena completa (campus) | noites por escurecimento |
| **Total** | **14** | **3 cenas + 3 camadas** | **até 4** |

**A gerar na onda 1: 17 imagens completas + 3 camadas = 20 arquivos.** Mais até 4 opcionais, que podem ser resolvidas por escurecimento sem arte nova. Joice tem 4 bases e 7 imagens completas; o destaque dela se mantém, e os outros 5 momentos dela continuam na auditoria para a onda 2.

## Pendências de roteiro e decisão

1. **J3 · roupa de Joice na apresentação.** A label mostra a roupa de campus, mas a fala diz "vim vestida de sobra". Falta decidir se ela usa uma roupa de apresentação (sem antecipar o resultado) ou a de campus. A frente de runtime está revendo os figurinos por ocasião; o prompt usa o que for decidido.
2. **J1 · roupa no jardim.** A cena força `passeio_neutral`, enquanto a rotina das semanas 3/5/6/8 prevê casa, chuva, casa e celebração. A CG segue a decisão da frente de runtime. Se a roupa mudar por semana, cada roupa vira uma variante a mais (até +3), e o melhor é fixar uma roupa para o jardim.
3. **C2 · bolo e caneca em todos os ramos.** O roteiro cita "olhando para a caneca" (:60) e "Hora do bolo!" (:105) qualquer que tenha sido a contribuição. Antes das camadas, decidir se existe um bolo e uma caneca genéricos em todos os ramos (então entram na base) ou se o texto deve depender de `co_contribuicao_festa`. As camadas só valem com essa decisão.
4. **C1 · artefato dentro do monitor.** A CG pressupõe sobrepor `co_sgc_legado.png` dentro do monitor. Se o ajuste de posição não for feito, a CG não deve ser usada nesse ponto.
5. **S4 · Emily e Heitor.** O roteiro não os mostra na entrada de Mateus. Incluí-los é decisão editorial, não fato do roteiro.
6. **U1 · caderno laranja de Tainá.** Resolvido: o roteiro cita o caderno em `st_01_chegada.rpy:21` ("caderno laranja na mão") e em `st_05_entrevista.rpy:12`. A conferência original desta ficha errou ao deixá-lo de fora; o manifesto `startup-corporativo.json` registra U1 com o caderno.
7. **T1 · tela `quarto_ambiente`.** Resolvido no helper: `cg_mostrar` esconde as telas listadas em `ocultar` (hoje só `quarto_ambiente`) e as reexibe na saída (ver [integração das CGs](cgs-integracao.md)).

Nenhuma ficha encena Joice com Emily, coloca Joice num projeto das rotas ou mostra o rosto do protagonista. Nenhuma depende de personagem sem arte: quem não tem sprite (colegas ao fundo, júri, investidores, o andar da torre) aparece de costas, pequeno ou fora de quadro.

## Limites

Esta ficha foi escrita como direção só documental, sem SDK, sem imagens geradas e sem partida humana. **Estado posterior (11/11/2026):** os 17 PNGs foram gerados, com manifestos em `docs/arte/cgs-gerados/`, e os 14 ganchos estão no roteiro; nenhum está integrado (`integrado: false`) nem aprovado em tela pelo coordenador. O estado vivo fica em [integração das CGs](cgs-integracao.md) e na tabela `#cgs-producao` do atlas; as pendências 1 a 5 acima foram decididas em [decisões de produção](cgs-decisoes-producao.md) e na preparação visual. As linhas foram conferidas no estado de 11/11/2026; se a frente de runtime mudar cenas de Joice e dos favores, J1 a J3 precisam de nova conferência antes da geração. Os prompts não foram testados num gerador.
