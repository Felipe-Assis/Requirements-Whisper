# Elenco vocal — identidade, interjeições e poucas palavras

11/11/2026. Complementa a [direção geral](audio-direcao.md) e o [inventário de áudio](audio-inventario.md). Foram gerados 118 candidatos A/B para as 59 pessoas destas fichas. O autor escolheu seis referências, registradas em [audio-casting-escolhas.json](audio-casting-escolhas.json); com elas foram produzidas 96 palavras/interjeições e 24 risadas/suspiros. As demais identidades continuam como propostas para audição. Isso não aprova automaticamente as reações nem integra o elenco ao jogo.

## Fontes e estado

A campanha completa deste checkout é a referência principal: [nomes](../../game/data/character_names.rpy), [personagens](../../game/data/characters.rpy), [Joice](../../game/data/joice.rpy), [intermissões](../design/sidequests-navegacao.md) e [14 roteiros de favores](../roteiros/favores/README.md). Há também declarações novas em `game/data/favores_historias.rpy` e narrativas em `game/story/favores/`, em trabalho nesta revisão. A presença dessas fontes não comprova que todos os encontros, viagens, retornos e sons já estão ligados ao fluxo jogável.

Não confundir esses nomes com Sabrina/Carlos/Júlio do checkout curto. Eles estão contemplados ao final como outro elenco, sem substituir Emily, Joice ou os colegas das três rotas. Lia do jantar não é automaticamente a estudante Lia do checkout curto; Davi citado no voluntariado não é automaticamente o desenvolvedor Davi.

## Como ler as fichas

**V** = Qwen3-TTS 1.7B VoiceDesign para criar a referência → **B** = Qwen3-TTS 1.7B Base para palavras/interjeições → **C** = Chatterbox Turbo para vocalizações não verbais. `V → B/C` em cada ficha significa usar a mesma referência individual nos dois motores, com revisão de continuidade. V e B já foram baixados; CustomVoice serve apenas ao protótipo com vozes predefinidas.

Direção recebida após o primeiro lote: português brasileiro do Rio de Janeiro, com sotaque carioca natural e discreto, evitando a cadência de português europeu percebida em algumas amostras. Preservar os candidatos atuais e aplicar o ajuste às próximas gerações. Reforçar contraste de timbre, ritmo e ressonância entre pessoas; um pedido no prompt exige confirmação por escuta. Joice usa o candidato originalmente chamado `st_mentora/B`; Tainá usa `st_mentora/A`, portanto são referências diferentes.

O banco comum está na direção geral. As fichas indicam o que priorizar e como interpretar; não obrigam a gerar todos os sons para todos. Não compartilhar a mesma referência entre personagens nomeados. Não tentar separar o elenco apenas com pitch ou velocidade.

Prefixo para os briefings de VoiceDesign: “Voz de personagem de uma visual novel brasileira contemporânea. Português brasileiro conversacional, próximo e natural, gravação limpa e seca, sem música ou reverberação de sala, sem locução publicitária.” Acrescentar a direção individual da tabela. Isso é um pedido de produção, não garantia de sotaque ou timbre.

Para comparar candidatos, usar primeiro a mesma frase neutra: “Ah, certo. Vou conferir isso com você e depois a gente combina como continuar.” Depois comparar, em clipes separados, “Hum...”, “Uhum.”, “Sim.” e uma risada discreta. A transcrição guardada deve corresponder exatamente à referência realmente gerada.

## Saúde / ByeByeFumo

| ID estável / pessoa | Direção de timbre e ritmo | Interpretação e reações prioritárias | Ferramentas |
| --- | --- | --- | --- |
| `developer_requirements` / Emily | Médio-aguda, clara, macia, ressonância frontal; pausas que convidam a outra pessoa a continuar | “Uhum” atento, “hum” curioso, “ah” de compreensão; aprovação sem tom de professora premiando resposta | V → B/C |
| `developer_test` / César | Médio, seco e articulado, ataques curtos, ritmo ágil; sorriso discreto na voz | “Hum” investigativo, “certo” preciso, pequena risada; evitar soar sarcástico em dúvida de iniciante | V → B/C |
| `developer_coding` / Joseph | Médio-grave arredondado, conversa fluida e leve, finais um pouco ascendentes | “Ah, tá”, “aham” informal e alívio contido; diferente da secura de César | V → B/C |
| `developer_management` / Robert | Grave aberto e sustentado, cadência regular, pequenas pausas antes de confirmar | “Certo”, “sim” ponderado, suspiro curto de reorganização; não voz autoritária automática | V → B/C |
| `developer_ai` / Lucas | Médio-agudo luminoso, leve ar na emissão e ritmo rápido com pequenas mudanças de entonação | “Ah!” de descoberta, “hum” exploratório e risada rápida; energia sem volume excessivo | V → B/C |
| `developer_quality` / Daiana | Médio, foco frontal limpo, firmeza suave e terminações estáveis | “Uhum” seguro, “não” respeitoso, “certo” de conferência; sem rigidez robótica | V → B/C |
| `developer_project` / Heitor | Médio-grave cheio, vogais um pouco mais longas, ritmo calmo e encadeado | “Aham”, “certo” de alinhamento, suspiro de alívio; distinguir de Robert pela proximidade coloquial | V → B/C |
| `developer_security` / Mateus | Grave escuro de menor projeção, articulação precisa e silêncio entre pensamentos | “Hum” atento, “não” breve, “sim” discreto; cuidado não equivale a ameaça | V → B/C |
| `doutora_1` / Dra. Michelle | Médio-grave, centrado e acolhedor, pausas nítidas, emissão sem pressa | “Uhum” de escuta, “sim” calmo, “ah” de reconhecimento; sem dramatizar consulta | V → B/C |
| `doutora_2` / Dra. Nathalia | Médio-agudo claro e mais móvel, fraseado ligeiramente mais rápido que Michelle | “Ah”, “certo” objetivo, risada discreta; preservar o contraste sem caricatura | V → B/C |
| `saude_npc_recepcao` / Sônia | Médio quente, firme e cheio, ritmo prático com acolhimento na saída das frases | “Aham”, “um momento” se o texto pedir, “obrigada”; evitar locução de atendimento telefônico | V → B/C |
| `saude_npc_ivo` / Seu Ivo | Voz madura, grave redondo e macio, ritmo pausado com articulação natural | “Ah...”, “sim” tranquilo e riso curto; não acrescentar tremor, doença ou dificuldade de fala como efeito de idade | V → B/C |
| `saude_npc_celia` / Dona Célia | Voz madura, médio claro e sonoro, presença direta e final de frase firme | “Hum” avaliativo, “pois é”, “não” decidido e risada franca curta; diferente da suavidade de Ivo | V → B/C |

## Startup / GranaGo

| ID / pessoa | Direção de timbre e ritmo | Interpretação e reações prioritárias | Ferramentas |
| --- | --- | --- | --- |
| `st_mentora` / Tainá | Médio levemente granulado, quente, fala ágil e expressiva | “Aham” encorajador, “ah!” de ideia, risada solta breve; mais impulsão que Emily, sem virar animadora | V → B/C |
| `st_techlead` / Otávio | Médio-grave seco e econômico, pausas curtas, pouca variação de volume | “Hum”, “certo”, expiração de esforço; objetividade sem impaciência presumida | V → B/C |
| `st_mobile` / Davi | Médio-agudo com ressonância frontal leve, ritmo saltado e pequenas acelerações | “Ah, tá”, “uhum”, risada curta de descoberta; não a mesma voz de Lucas | V → B/C |
| `st_qualidade` / Lorena | Médio brilhante, consoantes definidas, cadência rápida e limpa | “Hum?” de checagem, “sim” assertivo, alívio curto; menos ar que Tainá | V → B/C |
| `st_ceo` / Vinícius | Médio projetado, cheio, fala fluida com energia e aterrissagem firme | “Certo”, “ah” interessado, pausa de reconsideração; não vender toda frase como propaganda | V → B/C |
| `st_estudante` / Bia | Médio-agudo macio, pouco ar, coloquial, pausas irregulares de pensamento | “Hum...”, “aham”, “não” hesitante quando o texto justificar, surpresa leve | V → B/C |
| `st_npc_joana` / Joana | Médio-grave limpo e aveludado, ritmo estável e escuta presente | “Uhum” sustentado, “ah” de entendimento, risada baixa; não deduzir sotaque pela aparência | V → B/C |
| `st_npc_rayane` / Rayane | Médio cheio, textura levemente áspera, fraseado direto com finais móveis | “Ah!”, “pois é”, “sim” curto e risada marcada mas breve; evitar exagero cômico | V → B/C |
| `st_npc_italo` / Ítalo | Médio leve, ressonância um pouco nasal, ritmo contido e articulado | “Hum” reflexivo, “aham” curto, sorriso audível discreto; não infantilizar | V → B/C |

## Corporativo / Compasso

| ID / pessoa | Direção de timbre e ritmo | Interpretação e reações prioritárias | Ferramentas |
| --- | --- | --- | --- |
| `co_mentora` / Valéria | Médio-grave firme, granulação leve, pausas deliberadas e calor contido | “Certo”, “hum” de ponderação, “sim” seguro; firmeza não deve soar como bronca | V → B/C |
| `co_legado` / Jorge | Grave maduro e seco, pouca projeção, cadência tranquila com pequenas pausas | “Pois é”, “hum”, risada de canto e alívio discreto; evitar o estereótipo do colega sempre cansado | V → B/C |
| `co_dev` / Kauã | Médio claro e frontal, ritmo vivo, finais abertos | “Ah!”, “uhum” rápido, “certo” de tentativa; mais leve e menos grave que Jorge | V → B/C |
| `co_qualidade` / Ingrid | Médio-agudo fino e limpo, ritmo regular e precisão nas terminações | “Hum?” atento, “sim” compacto, expiração de alívio; distinguir da Lorena pela cadência mais espaçada | V → B/C |
| `co_supervisora` / Rosângela | Médio-grave cheio e sonoro, cadência estável, projeção firme sem gritar | “Não” objetivo, “certo” de decisão e “ah” de reconsideração; neutralidade sem hostilidade | V → B/C |
| `co_solicitante` / Edson | Médio levemente rouco e frontal, ritmo coloquial direto | “Ah, tá”, “hum” de dúvida, “sim” de confirmação; frustração localizada, não voz irritada permanente | V → B/C |

## República, Joice e favores

| ID / pessoa | Estado narrativo nesta revisão | Direção de timbre e ritmo | Reações prioritárias / ferramentas |
| --- | --- | --- | --- |
| `npc_roommate` / Colega de República | Personagem declarado na campanha | Médio-grave leve e próximo, pequena ressonância nasal, conversa solta e ritmo médio | “Aham”, “ah, tá”, risada cúmplice e suspiro de sono contextual; V → B/C |
| `joice` / Joice | Personagem e encontros declarados; expansões dos favores têm condições próprias | Médio quente com ar suave, ritmo flexível e pequenas pausas de observação; íntima sem sussurro constante | “Hum” criativo, “ah!” de percepção, “uhum”, riso curto e alívio. Mesma voz no campus, em casa, na chuva, na foto e no concurso; V → B/C |
| `favor_helena` / Helena Duarte | Declaração nova e roteiros 01/02; integração completa não atestada | Voz madura, médio-grave macio, dicção clara e cadência espaçada; autoridade acolhedora | “Hum” ponderado, “sim” sereno, “certo” de orientação, riso discreto; V → B/C |
| `favor_nara` / Nara | Declaração nova e roteiro 10; integração completa não atestada | Médio luminoso, textura seca delicada, fraseado ágil que desacelera para observar um trabalho | “Ah”, “hum”, “certo”, risada curta; não voz de vendedora oferecendo produto; V → B/C |
| `favor_sergio` / Sérgio | Declaração nova e roteiro 11; integração completa não atestada | Médio-grave granulado, ressonância frontal e ritmo conversado, pausas de busca | “Pois é”, “aham”, “hum” avaliativo e expiração breve; distinguir de Jorge por maior projeção; V → B/C |
| `favor_malu` / Malu | Homem, instrutor da Passo Livre; declaração nova e roteiro 12 | Voz masculina adulta, médio claro e arredondado, respiração tranquila e cadência acolhedora; sem grito de treinador | “Sim”, “certo”, “uhum” atento e riso discreto; não esforço físico decorativo em conversa sobre acesso; V → B/C |
| `favor_aline` / Aline | Declaração nova e roteiro 13; integração completa não atestada | Médio de textura firme, ritmo vivo que abre pausas quando reconsidera um compromisso | “Ah”, “hum...”, “certo”, alívio e pequena risada; entusiasmo sem fanfarra de heroísmo; V → B/C |
| `favor_bento` / Bento | Declaração nova e roteiro 14; integração completa não atestada | Médio-grave redondo e suave, humor seco discreto e pausas confortáveis | “Aham”, “hum”, riso curto e suspiro calmo; não voz infantil para falar com animais; V → B/C |
| `favor_nina` / Nina | Participação do concurso, em fontes novas/roteiro 03 | Médio-agudo claro, pouca aspereza, cadência atenta com finais leves | “Ah”, “sim”, “hum” de observação; pequeno banco, V → B/C |
| `favor_nair` / Dona Nair | Feira, em fontes novas/roteiro 04 | Voz madura, médio-grave ressonante, fraseado solto e memória contada com pausas | “Pois é”, “aham”, risada curta; não imitar Dona Célia; V → B/C |
| `favor_lia` / Lia do jantar | Participação do roteiro 05, em fontes novas | Médio luminoso, ataques suaves e ritmo direto, um pouco mais rápido que o colega de República | “Ah”, “certo”, “uhum”; não reutilizar por homonímia a voz da Lia de outro checkout; V → B/C |
| `favor_guto` / Guto | Participação do jantar, em fontes novas/roteiro 05 | Médio-grave com ar discreto, ritmo relaxado, pequenas inflexões bem-humoradas | “Aham”, “certo”, risada baixa; V → B/C |
| `favor_celina` / Celina | Cineclube, em fontes novas/roteiro 06 | Médio claro e seco, articulação ágil e presença organizada | “Hum”, “ah”, “certo” e expiração de reconsideração; não confundir com Célia; V → B/C |
| `favor_ademar` / Seu Ademar | Cineclube, em fontes novas/roteiro 06 | Voz madura, grave macio com leve grão, cadência lenta e firme | “Sim”, “pois é”, “hum” e riso breve; V → B/C |
| `favor_dora` / Dora | Varal, em fontes novas/roteiro 07 | Médio-grave frontal, textura franca, ritmo prático e ataques claros | “Certo”, “ah”, suspiro de esforço ligado à chuva, risada breve; V → B/C |
| `favor_iara` / Iara | Varal, em fontes novas/roteiro 07 | Médio-agudo aveludado, fraseado sinuoso e pausas de composição | “Hum”, “ah” de descoberta, “uhum”; mais ar que Dora; V → B/C |

## Participações, mensagens, jogador e narrador

| Pessoa/ID de produção proposto | Fonte / decisão de voz | Direção e ferramenta |
| --- | --- | --- |
| `neusa` / Neusa | Intermissão corporativa s07; participação nomeada, banco próprio reduzido | Médio claro e próximo, ritmo objetivo, “ah/aham/certo”; V → B/C |
| `supervisor_noite` / Supervisor da noite | Intermissão corporativa s08; não reutilizar automaticamente Edson ou Robert | Médio-grave seco, cadência econômica, “hum/sim/certo”; V → B/C |
| `paciente_ambulatorio` / Paciente | Intermissão Saúde s02; pessoa da cena, não o coro do ambiente | Médio suave, pausa de pensamento, “hum/aham”; V → B, C só se o roteiro pedir; não acrescentar tosse/doença |
| `atendente_casarao` / Atendente | Intermissão Startup s01 | Médio frontal e leve, cadência curta, “sim/certo”; V → B |
| `pessoa_mostra` / Pessoa no fundo | Mostra; conferir se é a mesma pessoa em cada fala antes de compartilhar referência | Médio opaco e curto, “ah/hum”; V → B, presença de primeiro plano sem virar multidão |
| `visitante_mostra` / Visitante | Mostra, sem identidade nominal confirmada | Médio-agudo leve e ágil, “ah/aham”; V → B; não duplicar a pessoa anterior sem confirmação |
| `colega_optativa` / Colega da optativa | Prova; não substituir por colega de uma rota sem evidência da cena | Médio firme, ritmo calmo, “hum/certo”; V → B |
| `pessoa_corredor` / Pessoa no corredor | Campus pelo avesso | Médio-grave limpo, resposta breve, “sim/não”; V → B |
| `rosa_voluntariado` / Rosa | No roteiro 13, sua contribuição chega por mensagem | Sem interjeição automática no chat: usar `message_new`. Referência própria só se uma cena presencial futura for escrita. Não tratá-la como presente na oficina somente por ter respondido. |
| `davi_voluntariado` / Davi da mensagem | No roteiro 13, confirmação de horário por mensagem; identidade com `st_mobile` não comprovada | Mesmo tratamento de mensagem. Não criar fala/voz presencial nem atribuir o timbre do desenvolvedor por coincidência de nome. |
| `player` / Jogador | Nome e identidade personalizados | Sem voz fixa por padrão. Planejar pacotes opcionais somente após escolha do autor/jogador; não deduzir voz pelo gênero informado. Texto e reações dos NPCs já sustentam a cena. |
| `narrador` | Texto descritivo, pensamento e indicação de passagem de tempo | Sem voz gravada nesta proposta. A leitura em voz alta do sistema permanece independente. Não transformar cada pensamento em um “hum” do jogador. |

Outras aparições genéricas de visitantes ou colegas nos roteiros não criam automaticamente mais atores. Se uma nova pessoa tiver uma fala própria em primeiro plano, registrar um ID e referência antes de produzir. Vozes indistintas de refeitório, feira, metrô e campus são ambientes Small-SFX, sem palavras entendíveis ou identidade de NPC.

## Animais: emissão contextual, não voz humana

| Identidade | Material / ferramenta | Condição de uso |
| --- | --- | --- |
| Gato preto do jardim de Joice, com apelido escolhido | Small-SFX: miado curto discreto, movimento de patas e água; edição no Audacity | Uma assinatura de gato em todo o jardim. Não pronunciar o apelido livre com outra voz nem miar a cada clique; silêncio também é uma reação possível. |
| Pingo | Small-SFX: patas, coleira, água e latido curto opcional | É o cão já acolhido por Bento. Não tocar comemoração de adoção nem usar seu som na foto de Jujuba. |
| Jujuba | Small-SFX: vocalização própria apenas se houver encontro/registro sonoro na cena | Foto, texto e contato não emitem latido por si. Não produzir ou tocar adoção concluída sem esse acontecimento no roteiro. |

## Elenco do checkout curto e continuação separada

O checkout `GitHub/Requirements-Whisper` e a branch `campanha-completa` desse histórico têm um elenco diferente. Estas fichas atendem à solicitação de considerar os dois elencos; não são nomes alternativos das pessoas da campanha completa de `Renpy Projects`. Não inserir as duas famílias no mesmo encontro sem roteiro aprovado.

| ID / pessoa | Direção vocal proposta | Estado / ferramentas |
| --- | --- | --- |
| `sabrina` / Sabrina | Médio quente, dicção macia, ritmo estável e curiosidade serena; “uhum/hum/ah/certo” | Mentora do checkout curto; V → B/C |
| `carlos` / Carlos | Médio-grave frontal, grão discreto, ritmo direto; “aham/pois é/hum” e alívio contido | Usuário do checkout curto; V → B/C |
| `julio` / Júlio | Médio limpo e mais leve que Carlos, ritmo metódico, pausas curtas; “hum/certo/sim” | Desenvolvimento no checkout curto; V → B/C |
| `tecnica_laboratorio` / Técnica | Médio-grave claro e pragmático, respostas econômicas; “sim/isso/uhum” | Fala como Técnica no laboratório curto; V → B/C |
| `exp_lia` / Lia estudante | Médio-agudo macio, leve ar, fraseado coloquial e reflexão audível; “hum/ah/aham” | Continuação no worktree separado; V → B/C |
| `ticket_rodrigo` / Rodrigo | Médio-grave seco, ritmo objetivo, entonação acessível; “certo/aham/hum” | Continuação de chamados no worktree separado; V → B/C |
| `ana_solicitante` / Ana | Médio claro, finais firmes e pequenos intervalos de dúvida; “hum/sim/ah” | Participação literal na continuação; V → B |

## Produção e aceite do elenco

Primeiro lote: Joice, Emily, Tainá, Valéria e um par de vozes com risco de semelhança, por exemplo Jorge/Seu Ivo. Depois ampliar por rota e favor. Cobrir todo o elenco no plano não significa baixar referências para todos e gerar centenas de tomadas antes de aprovar uma direção.

Guardar uma pasta por ID, não por nome exibido: `referencias/vozes/<id>/base_neutra.wav`, transcrição e briefing; masters em `masters/voice/<id>/`; entregas futuras em `game/audio/voice/<id>/<gesto>_<variante>.wav`. O mesmo ID persiste em roupas, retratos e retornos. Não renomear IDs do runtime ou variáveis salvas para acomodar os arquivos.

Aceite de cada identidade: reconhecer a pessoa em “hum/uhum/ah” sem olhar o retrato; diferenciar os pares próximos com volume equivalente; manter timbre entre palavra, risada e suspiro; PT-BR compreensível; ausência de música, ruído, cortes e silêncio inicial excessivo; interpretação compatível com a fala escrita. Se uma risada entre motores não combinar, ela não passa. Testar depois em cena, com música/ambiente, avanço rápido, histórico, skip, save/load e voz desligada.

Os arquivos estão em `X:\audio-local\producao\requirements-whisper-20261111`, com índice `AUDICAO.md`. As 59 referências definidas têm cópias idênticas em `referencias/vozes/<id>/base_neutra.wav`; suas reações ficam em `entrega/voice/<id>`. `CONTRASTE-VOZES.md` destaca pares para escuta lado a lado, usando comparação auxiliar em CPU, sem aprovação automática. As amostras genéricas em `X:\audio-local\amostras` continuam como testes das ferramentas.

## Casting delegado concluído em 11/11/2026

O autor delegou a escolha dos 53 restantes. As 59 identidades estão definidas; seis escolhas diretas foram preservadas, 50 referências vieram de A/B e três foram refeitas. O banco contém 16 palavras/interjeições e 10 vocalizações por pessoa, incluindo risadinhas, risos contidos e abertos. Consulte [as decisões individuais](audio-casting-direcao-final.md) e [o índice de takes indicados](audio-vozes-banco.json). Não é necessário aguardar nova escolha A/B do autor para produzir esses bancos. A integração e o teste dos gatilhos no jogo continuam separados.
