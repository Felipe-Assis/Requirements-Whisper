# Revisão dos refinamentos da abertura de Joice

Revisão independente de 9 de novembro de 2026. Foram lidos a abertura de `game/story/joice.rpy`, a tela `joice_mensagem_abertura`, a alteração do objeto de cores em `interiores_exploracao.rpy`, a fixture `abertura_joice` e o novo ramo do autopiloto para a prévia compartilhada. Não foi executado o SDK nem alterado runtime nesta revisão.

## Fluxo e preservação

O cartão de mensagem é mostrado apenas na escolha de ouvir e ocultado depois das falas e da resposta. O ramo de adiar não o mostra. O contato é apresentado antes dos dois ramos, coerente com a amiga já conhecida descrita pelo texto; adiar o áudio não apaga essa relação. A guarda `joice_intro_vista` continua impedindo repetição da apresentação. Não há operação de oficina, recompensa, alteração de relógio ou publicação nesse acréscimo.

A tela usa retrato e caderno já presentes no jogo. É um acompanhamento visual sem controles, zorder 8, acima do cenário e separado do diálogo na região inferior. A fixture nova cobre ouvir/adiar e verifica a ausência do cartão ao retornar. A asserção de iluminação do quarto compara o fundo escolhido nos três horários. Sua execução e a composição em fonte normal/maior pertencem à rodada serial do coordenador; a leitura do fonte não substitui essas evidências.

## Privacidade e objeto de tecido

O cartão não carrega foto original, endereço pessoal, dados de participante ou texto livre do projeto. A residência continua sendo um espaço ficcional. O acesso à exploração da casa exige convite, Joice conhecida e presença na ocasião correta; a troca da imagem do objeto não muda essas condições.

O arquivo dedicado `game/images/evolucao/joice/amostras_tecido.png` substitui o recorte anterior de outra ilustração. Tem 1024×1536 pixels em RGBA, 782.628 pixels totalmente transparentes e SHA-256 coincidente com o manifesto individual. O recorte declarado `(170, 120, 675, 1290)` fica dentro dos limites da imagem. A inspeção do arquivo mostra três tecidos nas cores descritas, sem figura humana ou texto. Essa conferência não certifica tamanho, contraste ou encaixe sobre a mesa na cena; as capturas do motor continuam necessárias.

## Autopiloto da prévia

O ramo reconhece a tela aberta e lê seu `recorte`. No modo de última escolha, retorna cancelamento; nos outros modos, usa o helper real de confirmação e devolve seu resultado. Não inicializa uma bancada nem fabrica uma cópia quando ela está ausente. O comentário seguinte continua sendo calculado pelo fluxo real de Joice.

Esse ramo serve para o percurso automatizado. Ele chama o helper e encerra a interação, portanto não demonstra, sozinho, clique no botão, foco de teclado ou a ação visual de confirmar. A suíte específica da prévia mantém essa responsabilidade separada. O handler está na pasta de testes, excluída do build conforme a classificação existente.

## Verificação

### Refinamento da folha de capacidade

Foi lida também a nova apresentação de `universidade_folha_capacidade`, sem executar o motor. Os custos continuam vindo de `UNIVERSIDADE_CARTOES`: 45, 30 e 30 minutos. A escala é de nove pixels por minuto; 90 minutos correspondem à marca em 810px e os 105 minutos completos chegam a 945px, dentro do `fixed` de 960px. A soma e as operações continuam nos helpers existentes. Os três cartões conservam IDs e ações, com título, custo, estado escrito e `alt`; a informação não depende somente das cores.

O prazo do exemplo é de 90 minutos e não muda o custo de 60 minutos da aula na intermissão. Não foi encontrado erro confirmado de cálculo ou limite horizontal no fonte. Quebra de texto, rolagem, foco e encaixe na tela ainda exigem captura e interação no motor. O atlas identifica a nova composição como pendente e explica que a captura anterior de capacidade não valida esse refinamento. A contagem específica anterior de seis casos e 21 asserções foi conservada.

O cartão de tecidos foi classificado como objeto no gerador do atlas, separado dos fundos e dos sprites. A fixture isolada impede que ele seja associado a Joice como roupa ou personagem. Os 13 testes isolados do gerador passaram. O HTML foi exercitado em 390×844: texto português íntegro, objeto disponível, estado pendente explícito, nenhuma imagem carregada quebrada ou overflow da página. Essa inspeção continua sendo do atlas, sem validar a tela Ren’Py.

`python -B -m unittest tools.test_joice tools.test_joice_previa tools.test_joice_arte tools.test_interiores_exploracao`: **47 testes aprovados** no checkout atual.

Não foi encontrado defeito funcional reproduzível nos refinamentos inspecionados. Permanecem para o coordenador o SDK da nova fixture de abertura, save/load com o cartão visível, composição do objeto na casa e regressão integrada. Não se afirma validação humana ou aprovação de todo o jogo a partir dessa revisão.

## Atualização com capturas publicadas

O coordenador executou a suíte de abertura no ciclo15, com cinco casos e nove asserções aprovados, e publicou o cartão após a transição. A captura foi aberta nesta revisão: notificação, anexo e diálogo ocupam regiões separadas. A imagem intermediária do ciclo14 não entrou no atlas. O ciclo14 também publicou a folha de capacidade com 105/90 minutos e a indicação escrita de 15 excedentes, além dos objetos na casa de dia/noite e das referências selecionadas na chuva. Foram abertos nesta revisão a capacidade de 105 minutos, a casa à noite e o detalhe na chuva; a seleção completa foi inspecionada pelo coordenador. A leitura adicional da agente de agenda permanece separada desta revisão.

As suítes específicas informadas passaram com seis casos/21 asserções em universidade e seis/seis na casa. As capturas esclarecem a composição; não transformam essa revisão em teste humano, confirmação de todos os saves ou aprovação da regressão global ciclo15, que continua em andamento.
