# Direção de áudio — campanha, cidade e favores

Estado atual (11/11/2026): 36 trilhas produzidas, sendo 32 bases e quatro variações. A organização por prédio/lugar e situação, com oito novas variantes planejadas, está em [Trilhas por lugar e situação](audio-trilhas-lugares-situacoes.md). A execução e os problemas de aproveitamento estão na [auditoria de uso](audio-auditoria-uso.md). Os parágrafos abaixo registram a direção original e suas etapas de produção, não o estado atual do inventário.

Documento de produção para a futura regeneração de áudio. Não é uma declaração de que as faixas descritas já existem. O inventário atual está em `game/data/audio_library.rpy` e `game/audio/`; as chamadas por roteiro estão no [mapa de cues](audio-cenas.csv), extraído das fontes. Essa extração registra comandos, não atesta mixagem ou escuta integral.

Revisão de 11/11/2026: o autor aprovou as amostras locais e pediu vozes distintas por personagem, mesmo usando apenas interjeições ou poucas palavras, e cobertura de toda a campanha, sidequests, cenários, HUD, itens, mapa e travessias. A aprovação das amostras valida o caminho de produção; não aprova automaticamente o elenco vocal proposto abaixo nem significa que ele já foi gerado.

O plano agora tem três partes complementares:

- Este documento: direção, ferramentas, comportamento e ordem de produção.
- [Elenco vocal completo](audio-personagens.md): identidade de cada personagem, reações e referências que deverão ser fixadas.
- [Inventário de ambientes e eventos](audio-inventario.md): cenários, lugares, UI, quests, deslocamentos, objetos, animais e cobertura dos 14 favores, com ferramenta e gatilho.

O CSV de cenas continua sendo a extração anterior de 94 arquivos. Não é uma lista completa dos novos módulos de favores em trabalho nem um registro de sons já regenerados. Para esses conteúdos, usar os roteiros e os dois inventários acima; confirmar a ligação ao fluxo jogável antes de marcar um áudio como integrado.

## Ferramentas e estado de produção

Os sintetizadores ficam fora do projeto, em `X:\audio-local`, com um ambiente por repositório. Qwen3-TTS CustomVoice, Chatterbox Turbo, ACE-Step 1.5 2B Turbo e Stable Audio 3 Small-SFX já produziram amostras na RTX 5070 Ti. O Small-SFX está autorizado no Hugging Face. Isso comprova funcionamento técnico desses caminhos, não um pacote final de áudio do jogo.

| Material | Ferramenta principal | Uso e limite |
| --- | --- | --- |
| Criar a identidade vocal de cada pessoa | Qwen3-TTS 1.7B **VoiceDesign** | Baixado e testado; primeiro lote de 12 candidatos entregue. Não recriar uma identidade a cada interjeição. |
| “Ah”, “hum”, “aham”, “uhum”, “sim”, “não”, “certo” | Qwen3-TTS 1.7B **Base**, com a referência do personagem | Baixado e testado; 96 interjeições geradas com as seis referências escolhidas. Não oferece o controle por `instruct` do CustomVoice. Pontuação, contexto e referência exigem escuta. |
| Prototipar antes de criar o elenco | Qwen3-TTS 1.7B **CustomVoice** | Já instalado. Comparar vozes predefinidas diferentes; a amostra com Ryan não deve virar a voz de todos. Vozes predefinidas não são uma promessa de sotaque brasileiro. |
| Risada, suspiro, inspiração de surpresa, pigarro | **Chatterbox Turbo** | Usar a referência do mesmo personagem. Tags como `[chuckle]`, `[laugh]`, `[sigh]`, `[gasp]`. É voltado ao inglês; conferir continuidade de timbre entre motores e não usar para palavras PT-BR sem revisão. |
| Trilhas, motivos de lugar e pequenas resoluções musicais | **ACE-Step 1.5 2B Turbo** | Instrumental. Começar com 30–60 s e construir loops no editor; mesma identidade musical entre salas relacionadas. |
| Chuva, vento, trânsito, passos, portas, animais, objetos | **Stable Audio 3 Small-SFX** | Gravar cada camada separada, preferindo eventos isolados ou ambientes sem música/fala inteligível. Recortar e editar. |
| Cliques, foco, confirmar, erro discreto, avisos e sons de documento | **Síntese NumPy/SoundFile** | 49 sons produzidos com ataques/saídas suaves e família consistente. Small-SFX como matéria-prima tátil quando necessário. |
| Cortes, fades, volume, loops e exportação | **Editor reproduzível em Python** | Ferramentas em `tools/audio`; masters WAV preservados, entrega PCM16/OGG. Teste técnico da emenda não substitui escuta musical. |

ElevenLabs fica como alternativa para uma reação difícil depois de comparação auditiva, não como dependência da produção. O jogador recebe arquivos de áudio; nenhum sintetizador, MCP, login ou geração em tempo real é necessário para jogar. A voz de leitura/acessibilidade do Ren'Py continua sendo um recurso separado das reações de personagem.

Referências técnicas: [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS), [Chatterbox](https://github.com/resemble-ai/chatterbox), [ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5) e [Stable Audio 3](https://github.com/Stability-AI/stable-audio-3). Os briefings e gatilhos de jogo são propostas desta revisão; não são promessas de controle exato dos modelos.

### Pipeline de voz por personagem

1. Criar dois candidatos com VoiceDesign usando o briefing individual do elenco. A referência deve ter aproximadamente 8–12 s de fala limpa e transcrição exata; ela serve para fixar a voz, não para dublar a cena inteira.
2. Comparar todos com os mesmos trechos. Escolher um candidato por pessoa e guardar `referencias/vozes/<id>/base_neutra.wav` e sua transcrição. Uma nova roupa, expressão, horário ou etapa da quest não muda a voz.
3. Produzir palavras/interjeições com Base e essa referência. Se uma emissão isolada sair ruim, gerar uma frase curta com contexto e recortar. Não atribuir a Base controles de emoção que ela não oferece.
4. Gerar risadas e suspiros com Chatterbox usando a mesma referência. Se a voz parecer outra pessoa, descartar a tomada ou manter somente o motor que preservou a identidade; não aceitar a troca por ser um som bonito.
5. Manter identidade e interpretação separadas. Voz neutra fixa; dúvida, alívio, esforço e surpresa mudam ritmo/contorno, não a pessoa. Referência emocional adicional só entra após comparação com a neutra; pedir outra emoção ao VoiceDesign não garante conservar o timbre.
6. Primeiro aprovar um pequeno conjunto comparável por personagem, depois ampliar. Os briefings são propostas para audição, não biografias novas nem vozes finais aprovadas.

Banco comum proposto: `concordancia` (“uhum/aham”), `duvida` (“hum...”), `percepcao` (“ah”), `surpresa` (“ah!”), `sim`, `nao`, `certo`, `agradecimento` (“obrigado/obrigada”, conforme a pessoa), `risada_curta`, `suspiro_alivio` e `suspiro_cansaco`. Produzir somente as células que o roteiro usa; protagonista, narrador, mensagens e figurantes têm decisões específicas no elenco. Para ações frequentes, duas variações aprovadas; participações pequenas podem começar com uma.

As reações duram em geral 0,3–1,5 s, risadas até cerca de 2 s. Evitar a mesma reação em falas consecutivas, sobreposição entre pessoas e repetição ao consultar histórico. “Sim” só acompanha uma concordância real; um suspiro não deve converter silêncio respeitoso em reprovação. Texto essencial permanece escrito e o personagem continua identificado visualmente. Oferecer volume/mute de voz e uma opção de desativar reações, sem alterar a leitura em voz alta.

## Identidade sonora

Visual novel contemporânea brasileira, íntima e curiosa. Música instrumental, motivos curtos reconhecíveis, espaço para leitura. Evitar vozes cantadas sob diálogo, trilha triunfal em toda resposta e suspense de perigo em problemas cotidianos. Trabalho pode ser animado; pensar não precisa soar triste. Alternar música, ambiência e silêncio para não manter uma camada intensa durante toda a partida.

Três assinaturas discretas: ByeByeFumo usa piano elétrico e pulsação orgânica contida; GranaGo usa síntese leve, baixo arredondado e ritmo jovem; Compasso usa plucks e percussão seca regular. São cores do mesmo universo, não três jogos musicalmente desconectados. Joice tem um pequeno motivo caloroso, com violão/piano elétrico e notas espaçadas; não um tema romântico obrigatório. Centro Pontes tem vozes distantes e vida cotidiana, sem transformar a comunidade num cenário de perigo ou caricatura musical.

## Canais, arquivos e mixagem proposta

| Camada | Uso | Produção e comportamento |
| --- | --- | --- |
| Música | Humor e continuidade | Loops de 60–120 s, introdução opcional separada, sem corte na cauda; OGG, fonte master WAV 48 kHz/24 bit |
| Ambiência | Identidade do lugar | Loops de 30–90 s, sem eventos muito marcantes repetidos; estéreo moderado, compatível com mono |
| Efeito de ação | Objeto, porta, passos | One-shots curtos, sem silêncio inicial desnecessário; variações de 2–4 tomadas para ações frequentes |
| Interface | Foco, confirmar, recusar, fechar | 40–180 ms, baixo volume; foco só em mudança efetiva, não em cada frame de hover |
| Evento narrativo | Favor, mensagem, memória | 0,3–1,2 s; não interrompe leitura, não toca em cascata ao carregar save |

Alvos iniciais de entrega: música −20 LUFS integrado, ambiência −26 LUFS e efeitos de evento em torno de −20 LUFS; true peak abaixo de −1 dBTP. São pontos de partida para teste de escuta, não normalização automática de sons muito curtos. Música deve ficar aproximadamente 6–10 dB abaixo de eventual fala. Conferir fones simples, alto-falantes de notebook e mono. Não elevar tudo para competir com a música; ajustar densidade e prioridade.

Crossfades de 1–2 s entre lugares; música de mesmo motivo continua entre salas quando adequado. Não reiniciar a faixa ao abrir notebook. Trocar chuva/dia/noite com fade de 1–2 s; cortar sons pontuais ao sair do contexto. No jogo atual há canais e aliases existentes: a futura implementação deve reutilizá-los quando compatíveis, sem criar um canal por personagem. Audio de menu deve respeitar mute/volume; animação reduzida não deve obrigar a ouvir um som para entender o evento.

## Lugares e passagens

| Local/cena | Música proposta | Ambiência | Ações/variações |
| --- | --- | --- | --- |
| Menu inicial | Tema principal acolhedor, 75–90 BPM | Muito discreta, opcional | Foco suave, confirmar, voltar; sem som de erro ao cancelar |
| Quarto/manhã e candidaturas | Motivo de começo, piano elétrico/violão | Rua distante, pássaros esparsos | Despertador único, tecido/mochila, laptop, celular |
| Quarto/tarde | Motivo doméstico mais livre | Vizinhança discreta | Bloco, água, notebook |
| Quarto/noite/reflexão | Versão com menos instrumentos, 60–75 BPM | Insetos/rua baixa | Desligar laptop, apoiar objeto; pausa musical em pensamento importante |
| República/cozinha | Percussão leve de utensílios no ritmo, sem exagero | Conversas distantes e ventilação | Água, panela, louça, geladeira; não disparar todos simultaneamente |
| Ônibus | Tema de deslocamento, manter frase musical | Motor, rua filtrada | Porta e freio sutis, validação de passagem, passos |
| Metrô | Mesmo motivo com textura diferente | Trilhos, vagão, anúncio indistinto | Porta, escada; sem fala inteligível concorrendo com texto |
| Mapa da cidade | Motivo leve de exploração | Vento/rua muito baixo | Seleção de destino e confirmação de viagem; marcador NPC sem ping contínuo |
| Rua/orla | Violão e síntese arejada | Mar, vento moderado, passos | Foto, banco, bicicleta distante; noite menos aves |
| Campus/praça | Tema social curioso, 85–100 BPM | Estudantes e árvores | Mural, mochila, passos; silêncio local durante confidência |
| Sala de aula | Motivo de descoberta contido | Sala discreta | Caneta, papel, quadro; não fazer som a cada linha de texto |
| Biblioteca/estudo | Piano/plucks muito espaçados ou silêncio | Ventilação e página distante | Livro, cadeira, lápis, notebook |
| Bandejão | Social leve | Refeitório em plano de fundo | Bandeja, copos, talheres, fila distante |
| Mesa da Saúde | Motivo ByeByeFumo, focado | Escritório discreto | Teclado, cadeira, papel; sem monitor cardíaco num escritório |
| Ambulatório | Motivo clínico calmo ou silêncio | Recepção discreta | Prancheta, porta, água; sem alarmes médicos decorativos |
| Casarão GranaGo | Motivo jovem, 95–110 BPM sem pressa | Equipe distante | Teclado, copo, quadro; sala de vidro abafa o exterior |
| Terraço | Variação arejada | Vento e cidade | Passos e banco |
| Torre/central Compasso | Motivo regular, 85–100 BPM | Escritório/telefonia distante | Chamado, mouse, papel; evitar telefones tocando sem parar |
| CAB/reuniões | Arranjo mais enxuto, tensão leve | Sala fechada | Caneta, cadeira; pausa antes de uma decisão difícil |
| Servidores/subestação | Drone ambiente suave, música opcional | Ventilação elétrica contida | Porta/tecla; sem alerta dramático contínuo |
| Café/copa | Groove amistoso 80–95 BPM | Máquina e conversa baixa | Xícara, água, cadeira; barista distante |
| Casa de Joice/mesa de criação | Motivo Joice curioso e caloroso | Janela, rua, chuva se presente | Tecido, tesoura, caderno e caneca, variações táteis discretas |
| Jardim de Joice/gato | Motivo Joice muito leve ou silêncio | Folhas e cidade distante | Um miado opcional contextual; não tocar a cada clique; nome escolhido recebe confirmação discreta |
| Galeria/loja | Motivo criativo sem marca de projeto principal | Rua filtrada e pessoas esparsas | Zine, etiqueta, saco de papel, balcão |
| Academia | Pulso leve sem impor música de treino alta | Sala e movimento distante | Água, porta, tapete; volume abaixa na conversa |
| Centro Pontes/encosta residencial | Motivo de encontro e trabalho coletivo | Vizinhança, crianças distantes quando fizer sentido, árvores | Mesa, materiais e mural; pátio animal em outro horário |
| Pátio/Pingo | Música social continua | Quintal, vento | Patas, coleira, água; latido único só quando a cena pedir, não loop |
| Cineclube/auditório | Motivo de preparação; depois silêncio durante projeção | Sala e projetor suave | Cabo, cadeira, projetor; filme fictício sem trilha licenciada incorporada |
| Exposição/abrigo com chuva | Motivo de improvisação | Chuva diferenciada por abrigo | Prendedor, papel, pingos; conversa deve continuar legível |
| Feira | Social com ritmo leve | Vendedores indistintos e passos | Caixa, pano, objeto apoiado, papel; não uma caixa registradora em toda troca |
| Entrega/finais | Retorno do motivo da rota com variação pelo resultado | Local correspondente | Feedback discreto; resultado misto não recebe fanfarra de vitória absoluta |

## HUD, notebook, documentos e notificações

| Cue | Desenho e duração | Gatilho e limite |
| --- | --- | --- |
| `ui_focus` | Tick macio de 40–70 ms | Mudança real por teclado/ponteiro; volume baixo, sem repetição quando parado |
| `ui_confirm` / `ui_back` | Dois timbres parentes, 80–150 ms | Ação confirmada/retorno; cancelar não é fracasso |
| `ui_unavailable` | Grave curto discreto, 100 ms | Só tentativa explícita em ação indisponível; explicação visual obrigatória |
| `bag_open` / `notebook_open` | Tecido/fecho e capa, 150–350 ms | Abertura, uma vez; não reiniciar a cada aba |
| `document_move` | Papel ou cartão suave, 100–180 ms | Soltar/mover um elemento com sucesso; desfazer com variante curta |
| `document_check` | Clique limpo, 100 ms | Conferência solicitada; não som de troféu a cada acerto |
| `message_new` | Vibração/click, 200–400 ms | Mensagem realmente recebida; silêncio para histórico já lido |
| `favor_accept` | Dois ataques leves ascendentes, calorosos, 450–700 ms | Aceite explícito, uma vez; símbolo+título visíveis independentemente do áudio |
| `favor_update` | Uma nota curta da mesma família, 200–350 ms | Etapa efetivamente mudada, não consulta à lista |
| `favor_return` | Resolução suave de três notas, 600–900 ms | Retorno vivido, inclusive conclusão renegociada; sem sugerir aprovação técnica |
| `memory_unlocked` | Timbre distinto do aceite, 600–1000 ms | Evento já ocorrido; sem repetir ao abrir notebook ou carregar save |
| `clock_commit` | Tick muito discreto, 60 ms opcional | Atividade confirmada; não tocar a cada minuto avançado |
| `energy_low` | Sem alarme obrigatório | Priorizar indicação visual e textual; no máximo um aviso por cruzamento real de faixa |

O aviso atual de favor reutiliza temporariamente `audio/effects/feedback_positive.ogg` no canal sound. A regeneração deve entregar `favor_accept.ogg` com a assinatura acima e permitir a troca do caminho sem alterar regras narrativas. A referência enviada pelo usuário orienta o posicionamento do aviso; não copiar som ou identidade visual de outro jogo.

## Favores: momentos musicais e efeitos próprios

| Favor | Música / silêncio | Objetos e momentos-chave |
| --- | --- | --- |
| 01 Mostra dos três minutos | Preparação curiosa → silêncio de atenção → retomada | Cartões, fita, mesa; aplauso só se a apresentação ocorrer |
| 02 Prova de consulta | Fundo quase silencioso; encerramento aliviado sem fanfarra | Folha, lápis, página; sem relógio ameaçador contínuo |
| 03 Concurso de Joice | Motivo de criação; pausa para ouvir quem veste | Tecido, lápis, passos testando movimento; aplauso condicionado ao roteiro futuro |
| 04 Feira | Tema social e ambiência de rua | Caixa, objeto/pano; entregar ou devolver produz o som do objeto, não moeda |
| 05 Jantar | Groove doméstico discreto | Panelas e louça sincronizadas com ação; silêncio quando alguém fala de sobrecarga |
| 06 Cineclube | Tema de montagem → projetor; preservar trechos silenciosos | Cabo, folhas de autorização, cadeira; nenhum áudio do filme fictício precisa existir no primeiro pacote |
| 07 Varal depois da chuva | Motivo de improvisação; chuva domina transição | Prendedor, papel, tecido, água; arranjo diminui na negociação |
| 08 Campus pelo avesso | Tema de exploração | Passos, obturador com 2 variações, mural; sem foto quando não autorizada |
| 09 Uma foto só minha | Motivo Joice íntimo e leve | Roupa, câmera, revisar foto; apagar/desistir não recebe som punitivo |
| 10 Uma vitrine, duas histórias | Motivo criativo da galeria | Zine, papel e cliques do protótipo; retorno de Nara sem som de venda |
| 11 Catálogo grande demais | Motivo de organização leve | Etiquetas, páginas, balcão; aviso de disponibilidade não é confirmação de estoque |
| 12 Tem lugar para mim nessa aula? | Pulso leve abaixado na conversa | Quadro, água, porta; confirmação apenas após condição narrativa |
| 13 Sábado não tem gente infinita | Motivo coletivo com espaço para diálogo | Mural, canetas e materiais; sem aplauso por preencher escala impossível |
| 14 Conhecer antes de levar | Quintal calmo, música discreta | Água, coleira e passos de Pingo; contato sobre Jujuba não recebe som de adoção concluída |

Cada roteiro completo também tem gestos e objetos que orientam seus cues. O mapa de cenas base abaixo cobre o código atual; as 14 propostas têm esta matriz e os documentos de roteiro como referências de produção.

## Pacote de produção e aceitação

Prioridade1: favor_accept, ui_confirm/back, mensagem, mochila/notebook e loops básicos de quarto/campus/escritório/rua. Prioridade2: variações dos três projetos, Joice, chuva/noite e materiais dos dois primeiros favores. Prioridade3: demais espaços/roteiros após integração, evitando produzir horas de som sem uso.

Para cada arquivo registrar: ID, família, duração, formato, loop start/end, pico/LUFS quando aplicável, variações, cena/local/gatilho, autor/ferramenta/licença, versão e estado (proposto/gerado/conferido/integrado). Entregar masters e arquivos de jogo separados. Não remover as fontes existentes até verificar todos os usos. Presença de nome de artista no arquivo não comprova licença; inventariar a origem antes de distribuir material regenerado ou reaproveitado.

Preservar a taxa nativa dos masters: os caminhos testados produzem voz a 24 kHz, efeitos a 44,1 kHz e música a 48 kHz. Não aumentar a taxa/bit depth para alegar mais detalhe. Na entrega para Ren'Py, WAV deve ser PCM assinado de 16 bits, não float; música e ambientes podem ser OGG após teste do loop.

Aceitação: início/fim de loop sem clique; transições sem salto brusco de volume; mute respeitado; leitura confortável; mensagens/favores sem duplicação em consulta/save/load; todo feedback compreensível sem som; nenhum evento sonoro sugere sucesso que o estado não registrou. Testar em cena, não apenas arquivo isolado. O primeiro pacote deve ter sessão de escuta com jogadores.

Verificação documental inicial: 44 `Character()` declarados, oito participações com nome literal, 41 aliases `image bg`, 24 itens persistentes dos favores, 14 roteiros e seis meios de deslocamento. Durante a produção, os novos ambientes e variantes noturnas dos favores ampliaram a cobertura para 86 aliases. As ligações propostas estão em [audio-ligacoes-cenarios.json](audio-ligacoes-cenarios.json); os comandos em [tools/audio/README.md](../../tools/audio/README.md) e o estado em [audio-producao-andamento.md](audio-producao-andamento.md). Os 94 registros do CSV anterior foram preservados. Isso não substitui escuta ou teste em cena; a produção não altera o runtime automaticamente.
