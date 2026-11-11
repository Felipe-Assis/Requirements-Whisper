# Direção de áudio — campanha, cidade e favores

Documento de produção para a futura regeneração de áudio. Não é uma declaração de que as faixas descritas já existem. O inventário atual está em `game/data/audio_library.rpy` e `game/audio/`; as chamadas por roteiro estão no [mapa de cues](audio-cenas.csv), extraído das fontes. Essa extração registra comandos, não atesta mixagem ou escuta integral.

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

Aceitação: início/fim de loop sem clique; transições sem salto brusco de volume; mute respeitado; leitura confortável; mensagens/favores sem duplicação em consulta/save/load; todo feedback compreensível sem som; nenhum evento sonoro sugere sucesso que o estado não registrou. Testar em cena, não apenas arquivo isolado. O primeiro pacote deve ter sessão de escuta com jogadores.
