# Telas acesas, rodada 7

Protótipo: `prototipos/vivo7.js`, com as cenas `saude7`, `startup7`, `central7` e `compasso7`. Nada mudou em `game/`.

## Respostas diretas

**Vai precisar redesenhar os fundos?** Não. As telas entram por cima dos aparelhos que já estão na arte. O botão "Ver a arte do jogo, sem nada por cima" mostra a comparação.

**A sala parecia diferente na rodada 6.** A arte era a mesma. O que mudava era a versão com a sala escurecida e a luz espalhada, que clareava até a parede. Agora a sala fica como é no jogo. A versão escura virou um botão com nome claro, "Só as telas acesas (a arte escurecida)", e começa desligada.

**Prova.** Comparei cada ponto da imagem com a arte decodificada, nas quatro cenas, nos quatro momentos, de dia e de noite. Fora das telas e da luz, a diferença é zero em todos os pontos. Com o botão da arte pura, é zero também dentro da área da luz. A arte do protótipo está comprimida em webp; contra o PNG da Saúde, a compressão muda em média 2 de 255.

**Mais telas e com sentido.** São 24 tipos de tela acesa, além da desligada, em quatro momentos por lugar. Cada uma segue a semana, a hora e quem senta ali.

**O brilho.** A direção mudou. A tela ilumina o teclado, a mesa, o encosto e o assento da cadeira e um pouco do chão à frente. Atrás e acima dela não chega nada. A força começa em 100%, o ponto que achei melhor, e vai de 0 a 200%.

## O que cada tela mostra

| Lugar | Momento | Telas |
|---|---|---|
| Saúde | Semana 6, dia de código | Emily no documento do cadastro; César na planilha de casos; Daiana na lista de conferência; Mateus com a tela bloqueada; Heitor no registro e na memória do servidor; Joseph e Lucas no código; Robert no cronograma; você no código e na revisão |
| Saúde | Semana 7, dia de teste | Testes em várias telas, com o caso sem CPF falhando; ficha nova do ByeByeFumo; cópia de segurança; quadro de tarefas; tempo de resposta |
| Saúde | Semana 8, o cadastro trava | A lista para em 1000 pacientes; a memória sobe; o código corrige a busca; a lista de publicação espera |
| Saúde | Depois do expediente | Quatro telas desligadas, duas bloqueadas, duas com proteção de tela (uma delas alterna com um teste) e a cópia de segurança andando |
| GranaGo | Semana 6, código e revisão | Desenho das telas; teste vermelho, código, teste verde; três celulares com o aplicativo; revisão e quadro ao fundo |
| GranaGo | Semana 7, dia de teste | O café de R$ 5 sem rede, enviando e salvo uma vez só, com cada celular em um ponto |
| GranaGo | Semana 8, quarta do lançamento | Curva de cadastros; tempo de abrir a lista sobe e volta; conversa da equipe |
| GranaGo | Fim do dia | Dois celulares na carga, um desligado, um notebook bloqueado, chamada de vídeo com uma câmera desligada |
| Central | Semana 2, troca de turno | Painel com as barras subindo; gente entrando no SGC |
| Central | Semana 4, almoço | "7 de 14 posições"; fila geral e fila de senha crescendo; posições vazias desligadas ou bloqueadas |
| Central | Semana 6, sexta da VPN | Painel vermelho, tudo VPN; chamados de VPN no SGC |
| Central | Semana 8, segunda | Filas calmas; Compasso ao lado do SGC |
| Compasso | Semana 6 | Regra da descrição e rotina das 72 horas; o teste do fuso do Norte falha; consulta do chamado 48213; SGC |
| Compasso | Semana 4 | Desenho do SGC e do Compasso lado a lado |
| Compasso | Semana 8, madrugada | Carga do histórico para em um registro quebrado; roteiro no passo quatro; SGC no ar |
| Compasso | Fim do expediente | Proteção de tela, tela bloqueada, tela desligada |

As telas mudam em ritmos diferentes. Em 60 segundos simulados, no máximo três mudaram no mesmo quadro, em cenas de três a dezessete telas. Algumas ficam paradas. Com uma escolha aberta, tudo para.

**O que é invenção minha e precisa do seu aval:**
- Os lugares da equipe na sala da Saúde. O roteiro não diz quem senta onde.
- Os números das barras da central, dos gráficos e das porcentagens.
- O item "Livros, 40" e a segunda linha de almoço na lista do GranaGo.
- Os trechos de código, os nomes das funções que o roteiro não cita e os nomes de alguns testes.

Um ganho para a história: o roteiro da central descreve as barras no painel, mas a TV está apagada na arte. Aqui ela mostra o que a fala conta.

## Como a luz foi dirigida

Marquei em cada sala o chão, as mesas, as cadeiras e a posição de cada tela em perspectiva. Cada tela virou uma luz que sai pela frente e enfraquece com a distância e com o ângulo. A mesa faz sombra no chão e o encosto da cadeira faz sombra atrás dele. A carcaça do aparelho não recebe luz. A cor e a força seguem o que está na tela: um editor escuro ilumina pouco, uma planilha branca ilumina mais.

Mudança média de cor, de 0 a 255, de noite, no primeiro momento:

| Trecho | Como na rodada 6 | Para a frente |
|---|---|---|
| Saúde, parede atrás dos monitores da esquerda | 10,0 | 0 |
| Saúde, coluna atrás dos monitores da direita | 3,7 | 0 |
| Saúde, mesa à frente do monitor | 63,5 | 56,2 |
| Central, parede ao lado da TV | 4,7 | 0 |
| Central, corredor à frente da TV | 26,7 | 9,4 |

De dia a mudança média dentro da área iluminada fica entre 0,2 e 2,5, quase imperceptível. Nos monitores das baias, só aparece luz na borda da divisória, porque a mesa deles está escondida.

O modo "Como na rodada 6" usa os mapas originais na Saúde. Nas outras três cenas eu refiz o mesmo tipo de halo, só para comparar. A cor da luz nesse modo já é a nova, tirada do conteúdo da tela.

## Medidas

| Cena | Telas | Arquivo da cena | Quadros por segundo |
|---|---|---|---|
| saude7 | 9 | 580 KB | 60 |
| startup7 | 7 | 641 KB | 60 |
| central7 | 17 | 593 KB | 60 |
| compasso7 | 3 | 555 KB | 60 |

- Medido neste computador, com a página em 1500 px e navegador sem janela. Um quadro custa menos de 0,6 ms.
- `vivo7.js` tem 50 KB e serve às quatro cenas. Cada cena tem ainda uma imagem parada de 28 a 45 KB.
- Em uma cena, a máscara e os mapas de luz novos somam de 7 a 28 KB. O resto é a arte.
- As quatro cenas abriram no estilo da página em 1500 e em 390 px, sem rolagem lateral e sem erro delas. Em 390 px, só olhei `saude7` com atenção.
- Com a tecla Tab, os controles da Saúde seguem a ordem da página e mostram o contorno de foco.
- Com movimento reduzido no sistema, a cena abre parada e não gasta quadros.

## Quantos fundos do jogo têm aparelho

Olhei 541 imagens de fundo, plano e ilustração em miniatura e ampliei 36. **53 arquivos têm uma tela virada para quem joga e poderiam receber conteúdo.** Muitos são a mesma sala em outra hora, então a marcação se repete.

**Primeiro lote, 27 arquivos, os mais usados:**
- Saúde, sala (5): `escritorio_interior_manha`, `_manha_ocupado`, `_tarde_ocupado`, `_noite`, `_noite_ocupado`.
- Saúde, planos (4): `escritorio_chegada_fundo`, `escritorio_manha_bancada`, `escritorio_tarde_bancada`, `escritorio_noite_bancada`.
- Compasso, sala (6): `compasso_escritorio_manha`, `_manha_ocupado`, `_tarde`, `_tarde_ocupado`, `_noite`, `_noite_ocupado`.
- Compasso, fileira (3): `compasso_chegada_fundo`, `compasso_telas_noite_fundo`, `compasso_telas_poente_fundo`.
- Central (6): `farol_central_dia_ocupado`, `farol_central_noite_ocupado`, `central_baia_fundo`, `central_baia_poente_fundo`, `central_baia_meio`, `central_baia_poente_meio`.
- GranaGo (3): `startup_coworking_manha`, `_tarde`, `_noite`.

**Depois, se você gostar, 26 arquivos:**
- Saúde (5): `escritorio_interior_vazio`, `escritorio_interior_festa`, `escritorio_festa_bolo`, `escritorio_manha_quadro`, `escritorio_tarde_quadro`.
- Compasso (4): `compasso_escritorio_festa`, `compasso_festa_bolo_fundo`, `compasso_quadro_manha_fundo`, `compasso_quadro_tarde_fundo`.
- GranaGo (10): `startup_chegada_fundo`, `startup_mesa_tarde_fundo`, `startup_mesa_noite_fundo`; os celulares de `startup_chegada_meio`, `startup_mesa_tarde_meio`, `startup_mesa_noite_meio`, `startup_mesa_visita_meio_noite`; os três `*_notebook_aberto`.
- Outros (7): `sala_servidores`, `servidores_neide_fundo`, `laboratorio_dia_ativo`, `laboratorio_noite_ativo`, `laboratorio_monitor`, `saude_recepcao_dia` e `saude_recepcao_noite` (a TV).

**Têm aparelho, mas não precisam:**
- Aparelho só visto de costas ou de lado, como `saude_atendimento_*`, `compasso_telas_*_meio`, `compasso_janela_*_meio`, `startup_janela_*_meio`, `cafe_torre_mesa_meio` e `copa_mesa_meio*`. No máximo, uma luz na pessoa do outro lado.
- Telões de palestra: `demo_day_auditorio`, `demoday_coxia_fundo`, `mostra_auditorio`, `mostra_palco`. O conteúdo é da apresentação.
- `sala_arquivo_tarde`: o computador antigo faz mais sentido desligado.
- Notebook da Joice (`escrivaninha*`) e a sala de cinema.
- Ilustrações com tela, como `c1`, `c3`, `s1` e `s4`: são quadros fechados. Só mexeria se você pedir.

**Atenção:** a sala da Saúde vazia de tarde e as duas da central vazias, usadas no protótipo, não são as que o jogo mostra hoje. O jogo usa quase sempre as versões com gente, que já têm algumas telas pintadas acesas. Nelas é preciso marcar também quem está na frente da tela. O notebook e os celulares do GranaGo já vêm acesos na arte, então "desligado" é uma tela escura desenhada por cima.

## Custo no Ren'Py 8.5.3

- Um efeito de placa de vídeo, registrado com `renpy.register_shader`, serve a todas as salas. Ele junta a arte, a máscara, os mapas de luz e o conteúdo.
- Por sala: marcar as telas, gerar a máscara e a luz. Isso acrescenta de 7 a 28 KB por sala, já com dia e noite. O script de geração já existe.
- O conteúdo das telas teria de virar imagens prontas, porque o jogo não tem o desenho em canvas da página. É a maior parte do trabalho. O tamanho ainda não foi medido.
- O momento viria da semana e da cena. A parada na escolha e a preferência de movimento do jogo valem também aqui.
- O efeito fica no fundo. Os personagens passam na frente e não recebem a luz da tela.
- Na abertura de uma cena com câmera ou desfoque, o efeito precisa andar junto com o fundo.

## O que não foi testado

- Nada foi testado no Ren'Py, no jogo para a web, em celular real ou em computador fraco.
- Não usei leitor de tela. Os controles são botões, lista e barra comuns, com nome.
- "Tela cheia" não foi acionada, porque o teste roda sem janela.
- Não fiz o laboratório do campus nem o notebook dos servidores, que eram opcionais.
- No lançamento do GranaGo, a arte de tarde mostra pôr do sol. A cena é perto do meio-dia, então no jogo a versão da manhã combina melhor.
