# O celular que se arruma e o teste animado no jogo

29/12/2026. Protótipo em `prototipos/celular7.js`, com `PROTO.celular7` (8 telas) e `PROTO.teste7` (7 telas). Os caminhos partem de `game/`. Nada foi alterado no jogo.

## Respostas

- **"A disposição vai ser sempre essa?"** Não. A pessoa muda a ordem, escolhe os quatro da barra, guarda o que não usa e troca o papel de parede.
- **"Faz sentido customizar?"** Sim, desde que ninguém precise fazer isso. Arrumar não vira tarefa, não dá ponto e não segura a história.
- **"São apenas esses apps?"** Não. Os sete que você citou são os da história. Com os do aparelho e o da empresa, são 13 na Startup e na Saúde e 14 no Corporativo.
- **"O teste animado vai entrar no jogo? Ter o animado além do usuário interagir sozinho?"** Sim, os dois. Alguém da equipe mostra e depois a pessoa faz. Proponho dois por rota.

## O que vive no celular

As semanas são as da prévia. No jogo, os favores só trazem o app se a pessoa participa.

| App | Rotas | Desde | Quem traz | Fonte |
|---|---|---|---|---|
| Papo, Mapa, Agenda, Fotos, Notas | todas | 1 | já vêm no aparelho | decisão C01 |
| Contatos | Startup, Saúde | 1 | já vem | C01 |
| Ligações | Corporativo | 1 | ocupa o lugar de Contatos | C01 |
| GranaGo | Startup | 1 | Davi pede para instalar o beta | `story/rota_startup/st_01_chegada.rpy:170` |
| ByeByeFumo | Saúde | 1 | **sugestão:** página do projeto. Na 6, cópia com ficha fictícia, só para ver | C01 aprova o ícone; o roteiro não mostra uso no celular |
| Compasso | Corporativo | 1 | protótipo do Kauã. Na 8, Edson reabre pelo celular | `co_01_chegada.rpy:153-168`, `co_18_implantacao_avaliacao.rpy:234` |
| Vagas | todas | 1 | o portal da primeira manhã | `scripts/mechanics/portal_vagas.rpy:29-99` |
| Wiki | Corporativo | 2 | Valéria abre no celular. Só leitura | `co_04_preparacao.rpy:155-161` |
| Copa | todas | 3 ou 4 | combinar a copa no Aterro | `data/favores_historias.rpy:35` |
| Joice | todas | 3 | a página dos desenhos | `story/favores/21_pagina_joice.rpy:124` |
| Contas | todas | 4 | a planilha do Guto. Só lança valor | `story/favores/18_conta_sopa.rpy:12-41` |
| Portal do Aluno | todas | 4 | prova; na 7, troca de senha | `story/favores/02_prova.rpy:14`, `story/interiores/rede.rpy:20` |
| Tocador | todas | ao fim do primeiro favor | hoje sai da mochila como "Recompensa disponível" | `logic/music_player.rpy:27`, `scripts/mechanics/inventory_screen.rpy:122` |

**Ajuste no Tocador.** A palavra "Recompensa" contraria a regra de não avisar prêmio (C04). Ele deve chegar como os outros: "Tocador, novo no celular".

### Sugestões separadas

Nenhuma pede ícone novo.

| Ideia | Onde ficaria | Cena que justifica |
|---|---|---|
| Chamadas recentes | dentro de Contatos | Joice liga (`story/joice_celular.rpy:53, 122`) |
| Tempo de hoje | uma linha embaixo da hora | Joice cita a previsão (`story/joice.rpy:339`) |
| Câmera | botão em Fotos | fotos do campus (`story/favores/08_campus_avesso.rpy:138`) |

Ficaram fora: banco (quem usa é o Rafa, no celular dele, `story/momentos_curtos.rpy:117`), Adeus Cigarro (é dos pacientes), rede social (C12) e assistente de IA.

## Regras da arrumação

| Situação | Regra | Por quê |
|---|---|---|
| App com novidade | O aviso sobe, o app fica. A linha aparece no alto e o ícone ganha a palavra "aviso" | Substitui "o app com novidade sobe", que tiraria do lugar o que a pessoa arrumou |
| Mover | Escolher o app e depois o lugar, ou arrastar. Em lugar ocupado, os dois trocam | Funciona com teclado, controle e toque. Só dois apps mudam |
| Espaços vazios | Podem ficar onde estão | A pessoa pode querer ver o papel de parede |
| App novo | Entra no primeiro lugar vazio da tela, nunca na barra, com a palavra "novo" até abrir | Ninguém sai do lugar |
| Guardar | Vai para a pasta Guardados. Nada é apagado | Não há como perder um app |
| Guardado com novidade | A pasta mostra a contagem e a linha no alto abre direto. O app não volta sozinho | Quem guardou decide |
| A história precisa do app | O botão está na cena e abre o app certo, guardado ou não | Ninguém procura ícone para continuar |
| Voltar ao original | Um botão, com Desfazer | Não precisa de pergunta de confirmação |
| Texto maior | A mesma opção das Preferências. Três ícones por linha, em duas páginas, na mesma ordem | Uma opção só, sem app escondido |
| Outra rota | O app da empresa usa a vaga da anterior; Ligações usa a de Contatos | A mão já conhece o lugar |
| Partida nova | Lugares, barra e Guardados continuam. Quais apps existem e o papel de parede recomeçam | A arrumação é da pessoa. A foto mostra gente que ainda não se conhece naquela manhã |
| App que volta em outra partida | Vai para o lugar antigo, se estiver vazio | Vale até para a barra |

**Toque humano.** O papel de parede só oferece cenas e desenhos já vistos naquela partida, e o desenho de cerejas da Joice é um deles. Quando o celular acende numa cena, a imagem escolhida aparece. No epílogo, é ela que está na tela quando chega o aviso de Vagas. Ninguém comenta.

**Vagas.**
- No meio do jogo: a vaga vivida, a candidatura, o convite do mesmo dia e os outros dois anúncios. Sem botão de candidatura.
- No epílogo: abre pelo aviso que o jogo já mostra (`story/epilogue/scene_epilogo_conquistas_final.rpy:88`). Cada vaga traz a pergunta dela. Recomeçar continua no menu da cena.
- O jogo não tem resposta escrita na candidatura. "O que você respondeu" virou a vaga escolhida e o convite recebido.

## Onde o teste animado entra

Ordem: palpite, alguém mostra, a pessoa faz, a equipe decide. O palpite não é corrigido; aparece ao lado do resultado.

| Cena | Quem está | O que ensina | O que se decide | O que muda |
|---|---|---|---|---|
| Startup, semana 4, segunda: `st_13_arquitetura.rpy:63` | Davi, Otávio | Reenviar sem identificar o pedido duplica o gasto | Como evitar o duplicado | A bancada já existe. Ganha palpite, repetir e velocidade. Não desenhei |
| **Startup, semana 6, terça: `st_16_codificacao.rpy:108`** | Davi, Otávio | Cancelar também precisa de teste | Candidata A ou B, usada no plantão (J01) | A fala em que o Davi conta o defeito passa para depois do palpite. O Otávio, que hoje sai antes, fica |
| Saúde, semana 6, terça: `act5_implementacao/evolucao_saude.rpy:4` | César, Joseph | Uma recusa não pode deixar ficha gravada | A ordem dos passos | O César já pergunta antes. Falta a animação. Não desenhei |
| **Saúde, semana 7: `act5_implementacao/scene_19_testes_seguranca.rpy:30`** | César, Daiana, Mateus | Guardar aos poucos e dizer o que falta | Se volta como rascunho ou como ficha salva | **Trecho novo, de manhã, na mesa da equipe.** O teste passa. À tarde vem a cena do consultório ([historia.md](historia.md)), em que a Dra. Nathalia encontra o que a mesa não mostrou: a última resposta volta cortada |
| **Corporativo, semana 6, segunda: `co_16_codificacao.rpy:120`** | Kauã, Jorge | Três espaços não são descrição, e "ok" ainda passa | Regra só na tela, no servidor ou em todos os chamados | O Jorge fica mais duas falas. As opções são as da bancada (`logic/oficina_farol.rpy`) |
| Corporativo, semana 8, segunda: `co_18_implantacao_avaliacao.rpy:234` | Edson, Rosângela | Reabrir com motivo guarda a solução anterior | Nada, só mostrar | Repete o que o Edson fez no sábado. Não desenhei |

As falas dos protótipos são novas, no tom das fichas, e precisam de revisão junto com a cena.

**Controles:** Parar e Continuar, Próximo toque, Repetir, Pular para o resultado, Fazer você, três velocidades e Movimento na tela. No fim ele para e espera. Com o movimento desligado, cada toque vira um quadro parado com o resultado escrito, e os quadros seguintes não adiantam a resposta.

**Onde não usar:**
- biscoito no túnel, semana 1: a pessoa já toca no aplicativo;
- consultório, semana 3 (`story/intermissoes/saude/s03.rpy:77`): há um paciente na sala;
- plantão com a Bia, semana 8: quem descobre o defeito é quem joga;
- incidente da senha e golpe no Rafa: a decisão é no meio da conversa;
- entrevistas;
- bancada reaberta: vai direto para as mãos, com "Ver o teste outra vez".

## O que salvar e onde entra no plano

Nomes sugeridos. Quem fecha é a 0A.

| Dado | Vive em | Frente e arquivo |
|---|---|---|
| Lugar de cada app, barra e Guardados | `persistent.celular_lugares` | contrato na 0A, `data/apps_dispositivos.rpy`; tela na 2A, `celular_home.rpy` |
| Quais apps já chegaram | partida, calculado da história | 0A, `data/apps_dispositivos.rpy` |
| Avisos já abertos | partida, `default` | 0A; a 2A lê |
| Papel de parede | partida, `default`; opções vêm de `cg_vistas` | 2A, `celular_home.rpy` |
| Tamanho dos ícones | nada novo; usa `persistent.texto_maior` | 1B e 2A |
| Vaga escolhida | nada novo; já é a rota | 2E, `portal_vagas.rpy`; epílogo na 3D |
| Vagas vividas em outras partidas | rotas concluídas, já previstas | 3D |
| Tocador sem "Recompensa" | nada novo | 2E, `music_player.rpy`; 2A, `inventory_screen.rpy` |
| Peça do teste (quadros, velocidade, movimento) | velocidade em `persistent` | **falta no plano:** sugiro a 1D, em arquivo próprio |
| Palpite | partida, só para a tela. Sem nota | bancada de cada rota |
| Candidata A ou B | partida, já previsto | 0A, `fases_startup.rpy` e `estado_startup.rpy` |
| Cenas | | 3A, 3B e 3C |

**Mudança no plano.** A 3D diz que só o coração na foto e as rotas concluídas atravessam partidas. A arrumação seria o terceiro dado, também com teste de zerar. Voltar uma fala não desfaz a arrumação.

## O que testei

Dentro do estilo da página, em 1500 e 390 px de largura, sem texto cortado nem rolagem lateral nas 15 telas. Repeti a conferência trocando rota nas oito telas, as oito semanas na tela inicial e todos os quadros e decisões do teste. Em 390, os botões do quadro têm pelo menos 44 px na tela inicial de cada uma das 15.

Por script:
- trocar, mover, guardar, desfazer, restaurar, arrastar com mouse, escolher com Enter e largar com Esc;
- passar da semana 2 à 8 nas três rotas: nenhum app saiu do lugar;
- abrir app guardado pela cena e devolver à tela;
- rodar, parar, repetir, pular, ir toque a toque e desligar o movimento.

## O que não testei

- Nada foi feito em Ren'Py. Foco, controle e arrastar no jogo ainda precisam de prova.
- Não usei leitor de tela, celular de verdade nem outro navegador além do Chromium.
- Arrastar funciona com mouse e caneta. No toque, a prévia usa escolher e depois o lugar, para não prender a rolagem da página.
- Não testei com a preferência de movimento reduzido do sistema ligada, só com o botão da tela.
- Nenhuma pessoa nem persona avaliou as telas.
- A Copa, o Portal e os outros abrem só um cartão aqui. Por dentro, estão em `apps6`.

## Dúvidas para o dono

1. O papel de parede recomeça a cada partida, como proponho, ou também continua?
2. O ByeByeFumo no celular pode ser a página do projeto desde a semana 1, ou o ícone só aparece na 6?
3. Quer alguma das três sugestões?
