# Os outros aplicativos na sexta rodada

29/12/2026. Protótipo em `prototipos/apps6.js`, registrado como `PROTO.apps6`, com 12 telas. Os caminhos de fonte partem de `game/`. O que não veio do roteiro está em "Sugestão nova".

A prévia anterior mostrava estes aplicativos como cartões brancos com a mesma cabeça colorida. Agora cada um tem formato, letra e densidade próprios e continua reconhecível em cinza.

## Tela inicial do celular

- **O que muda:** nas semanas 1 a 8 e nas três rotas, o aplicativo com novidade sobe e ganha uma linha dizendo o que mudou. O quieto fica embaixo, só com o nome. Ao lado, quem mexeu.
- **O que dá para fazer:** trocar semana e rota e abrir cada aplicativo no ponto certo da história. Papo, Contatos, Mapa, Agenda e o aplicativo da empresa aparecem parados, porque têm prévia própria.
- **Por que mudou:** é a ideia do Caio. Não há bolinha nem número vermelho.
- **Sugestão nova:** a ordem por novidade. Na semana 1 só existe Vagas.

## Copa do Aterro

- **Quem fez:** Danilo, Renato e Tomás, com ajuda de quem joga. Tem faixas de gramado, letra condensada e placar de vestiário.
- **O que muda:** semana 3 ou 4, "Garantir vaga" vira "Enviar pedido" (`story/favores/16_campeonato.rpy:100-111`). Semana 4, dois jogos no mesmo horário (`:137-147`, `:199-208`). Semana 5, primeira tabela (`:216-225`). Semana 6, a manutenção tira o campo das 14h e a rodada passa para as 16h (`:236-316`). Semanas 7 e 8, os avisos das rodadas (`:330-378`). Jogos em `logic/campeonato.rpy:56-62`, regras em `data/campeonato.rpy:11`.
- **O que dá para fazer:** no celular, ver sábado, rodadas e regras e abrir a tabela substituída. No notebook, mover o jogo na régua de horário, ver o que a mudança derruba, pedir a ligação ao Palmeiras, escolher como o aviso começa e publicar. A publicação só passa com horário livre e as quatro confirmações.
- **O que mudou desde a prévia:** a remarcação ganhou causa e consequência. A tabela antiga continua acessível e marcada como substituída (`:281`).
- **Sugestão nova:** a régua de horário, a lista do que cai e as horas do relógio do celular. Não há placar nem campeão, porque o roteiro não registra (`scripts/mechanics/campeonato.rpy:133`).

## Contas da República

- **Quem fez:** Guto. É uma planilha de verdade, com a panela desenhada nas células.
- **O que muda:** semana 4, a soma deixa o gás de fora: dá 400 e o papel dá 480. Semana 5, Rafa digita "60 reais" e a conta quebra. Semana 6, entra a aba "Leia antes" com a regra de quem falta. Fontes em `story/favores/18_conta_sopa.rpy:12-41, 335-425, 636-700, 730-797` e semanas em `data/favores_historias.rpy:114-117`.
- **O que dá para fazer:** no celular, clicar no total e ver a fórmula. No notebook, estender a soma, corrigir o texto, travar a coluna para número e conferir com o papel.
- **O que mudou desde a prévia:** o erro agora pode ser encontrado por quem joga.
- **Sugestão nova:** a coluna Observação e a frase "Quem pode mexer: quem come a sopa".

## Portal do Aluno

- **Quem fez:** a secretaria da universidade. Página institucional, com menu lateral, letra de sistema e pouco enfeite.
- **O que muda:** semana 4, aulas e aviso da prova com consulta (`story/favores/02_prova.rpy:14-60`). Semana 5, o cartaz falso com um "i" a mais (`story/momentos_curtos.rpy:345-420`). Semana 7, o aviso do roubo de senhas de 42 pessoas e a troca de senha (`story/interiores/rede.rpy:20-130`).
- **O que dá para fazer:** comparar o endereço letra por letra, abrir avisos, ver aulas e cadastro, trocar a senha e criar chave de acesso (`logic/rede.rpy:35, 70`).
- **O que mudou desde a prévia:** há aulas de verdade, endereço visível e o antes e depois do golpe.
- **Sugestão nova:** o endereço oficial `portal.universidade` (o roteiro só escreve o falso), dias e horas das aulas, datas dos avisos, CPF só no balcão, chave também para quem joga e a lista de acessos.

## Desenhos da Joice

- **Quem fez:** Joice escolheu, fotografou e escreveu. Quem joga ajudou com a página. O tampo de mesa mostra os desenhos dela presos com fita, em tamanhos diferentes.
- **O que muda:** semana 3, três desenhos a lápis. Semana 4, entram os coloridos. Semana 6, encomendas. Semana 8, tulipas prontas para o Bento, por R$ 180. Fontes em `story/favores/21_pagina_joice.rpy:124-150, 225, 395-418`, `data/pagina_joice.rpy:15-34, 109-110, 223, 411-430` e `data/favores_historias.rpy:106-113`.
- **O que dá para fazer:** abrir cada obra, copiar o link, ler a permissão com a pergunta junto da resposta e fazer uma pergunta ao robô. A cor escolhida no ateliê aparece na faixa do título.
- **O que mudou desde a prévia:** a grade igual virou mesa. A arte é a do jogo, em cópias pequenas só para a prévia.
- **Sugestão nova:** a arrumação em mesa, as perguntas "Quanto custa uma cópia?" e "Dá para virar tatuagem?" e o atalho "Perguntar no Papo".

## Tocador

- **Quem fez:** é o aplicativo do celular. Fundo escuro, tingido pela capa da música.
- **O que muda:** entram só músicas que já tocaram, e a de quem acompanha você muda com a rota. Fontes em `data/music_player.rpy:1-110` e `logic/music_player.rpy:162-183`.
- **O que dá para fazer:** abrir uma música, escolher calma, média ou agitada, passar para outra, ver a capa e voltar à trilha da história. A barra continua visível.
- **O que mudou desde a prévia:** três linhas repetidas viraram uma, com os três jeitos dentro.
- **Sugestão nova:** a divisão "De quem" e "De onde", o aviso "ainda não tocou" e o lugar como capa. A prévia não toca som.

## Vagas

- **Quem fez:** cada empresa escreveu a sua. ByeByeFumo tem ficha clara, GranaGo tem cartaz torto e Vértice tem papel timbrado.
- **O que muda:** semana 1, três vagas, escolha e resposta (`scripts/mechanics/portal_vagas.rpy:29-99`, `story/act1_descoberta/scene_1_quarto.rpy:71-114`). No epílogo, o celular acende com a pergunta de outra vaga, como o jogo já faz (`story/epilogue/scene_epilogo_conquistas_final.rpy:85-107`, `scripts/mechanics/epilogo_vivo.rpy:45-52, 189-193`).
- **O que dá para fazer:** ler, se candidatar, reler depois e abrir o mural no epílogo, com "Você está aqui" na vaga vivida.
- **Decisão:** a prévia abre com a ideia do Caio, em que o portal vira link nas Notas depois da semana 1. O ícone aprovado continua pronto, num botão da tela inicial e da tela das Notas.
- **Sugestão nova:** o link nas Notas, o mural no epílogo e tocar no aviso para abri-lo.

## Wiki da central, no Corporativo

- **Quem fez:** a equipe. Página de texto com links, autoria e pendências.
- **O que muda:** semana 1, Kauã acrescenta o passo que faltava (`story/intermissoes/corporativo/s01.rpy:66-85`). Semana 2, a regra das 72 horas (`story/rota_corporativo/co_04_preparacao.rpy:127-161`). Semana 3, Rosângela decide e Ingrid registra (`co_11_inspecao.rpy:95-143`). A partir da semana 4, a página de seis perguntas, a hora do Norte e o mapa (`story/intermissoes/corporativo/mentoria.rpy:100-255`). Semana 5, o causo da Tia Neide (`s05.rpy:172-176`). Semana 8, 12 visualizações (`co_18_implantacao_avaliacao.rpy:321-335`).
- **Atenção:** as mentorias podem acontecer em semanas diferentes. A prévia fixa a página e a hora do Norte na semana 4 e o mapa na 8. O jogo precisa ler quando cada uma aconteceu.
- **O que dá para fazer:** abrir páginas e histórico, preencher a data que falta, perguntar quem decide sobre a hora do Norte e ver o chamado fechado pela rotina.
- **O que mudou desde a prévia:** aparecem quem contou, quem editou por último, para que vale e o que falta.
- **Sugestão nova:** os comentários da Ingrid sobre a data, a pergunta à Rosângela, "Páginas que citam esta" e parte dos passos de instalação. As outras falas foram adaptadas do roteiro.

## Dúvidas para o dono

1. Vagas vira link guardado depois da semana 1 ou mantém o ícone que você aprovou (C09)?
2. A wiki fica só no notebook, como aprovado? Na semana 2 a Valéria a abre no celular (`co_04_preparacao.rpy:127-161`).
3. Na Contas, o celular só consulta? O roteiro tem um valor "Lançado pelo celular" (`18_conta_sopa.rpy:22, 685`).
4. O tocador continua sem pausa? O jogo não tem de propósito, e a prévia seguiu isso.
5. O endereço oficial do Portal pode ser `portal.universidade`?
6. A Saúde também tem uma wiki (`story/intermissoes/saude/s01.rpy:30`). Ela deve ganhar tela própria? Não desenhei.

## Defeito encontrado no jogo

`data/music_player.rpy:59` e `:84` ainda usam "Trocado", o nome antigo da GranaGo, no título e na descrição de uma música. Não alterei `game/`.

## Verificação

- 2.133 estados percorridos por script, com até dois cliques a partir de cada tela: sem texto cortado, sem letra abaixo de 22 px no palco de 1920 e sem contraste abaixo de AA nos fundos de cor lisa. Texto sobre foto ou degradê foi conferido só no olho.
- Foco visível em todos os botões percorridos com Tab nas 12 telas. Nenhuma animação roda com movimento reduzido.
- Em 390 px, o palco fica em metade do tamanho e rola de lado, começando no aparelho. As telas de notebook pedem rolagem.
- Falta testar com leitor de tela, em celular físico e dentro do `index.html`.
