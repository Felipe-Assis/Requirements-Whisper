# J19, história · a gente da cidade

Modelo: Claude Opus 5.6, esforço high. Branch `evo/gente-historia`.

## O que mudou

| Parte | O que a pessoa vê | Onde |
|---|---|---|
| Encontros | 15 encontros novos no sistema que já existia, sem ponto nem lista. Dá para parar, acenar ou pedir opinião. Acenar não gasta a conversa | `data/gente_cidade.rpy`, `story/gente/encontros.rpy` |
| Fios | Receita, catálogo, zine, Danilo e a janela da Nara passam de uma pessoa a outra. Quem não viveu o favor não ouve falar dele | `story/gente/recados.rpy`, `logic/gente_cidade.rpy` |
| Campeonato | Tomás liga, a pessoa decide jogar, ficar na beira ou não ir, e chama até três. Sérgio conserta o placar na Galeria. No sábado, a cena do Aterro. Depois, cada um lembra do jogo uma vez | `story/gente/campeonato.rpy` |
| Padaria | Lugar novo em Laranjeiras, nas três rotas, com Seu Ademar, Dora e Rafa | `story/gente/padaria.rpy` |
| Caminho | Nove encontros no ônibus, no metrô e a pé. Um por semana, da 2 à 8, nunca em duas viagens seguidas, cinco por partida | `story/gente/caminho.rpy` |

## Decisões

- Sem placar final: Renato diz que o resultado sai na página. Nada contradiz a tabela.
- O campo não entra no mapa. A cena acontece na passagem da semana 6 e tem letreiro próprio.
- Quem recusa o pedido do Tomás não vê o sábado, e o campeonato segue como antes.
- Joice que só assiste não ocupa vaga. Encontro marcado para sábado à noite ou domingo continua de pé, e ela o cita na despedida.
- Uma conversa que continua outra vem antes do passeio antigo da mesma pessoa. Por isso, a partir da semana 5, a janela da Nara pode aparecer antes do passeio dela no Aterro.
- O caminho sai do estado do jogo, sem sorteio: carregar não muda quem aparece. A viagem obrigatória nunca tem encontro.
- São no máximo duas pessoas por tarde, como na página aprovada. Pedir opinião conta, acenar não. Ver o segundo parecer.

## Encaixes

Cumprido: roupa nova da Nina e uniformes em cena (`encaixes.md`, linha 272).

Para outras frentes:

- **Mapa (arte):** cumprido. O desenho da padaria e os dois retratos da Nina vieram de `evo/mapa-arte` (`f4cc8d46`).
- **Roupa `passeio` da Nina (arte):** cumprida (`87421587`). Vale na volta ao ateliê e em toda conversa na cidade fora do cineclube. As imagens `alternativo_*` ficam no repositório, porque o rosto e as solas da roupa nova vêm delas.
- **Agenda da 2E:** cumprida; ver a seção abaixo.
- **Catálogo (coordenação):** `category()` em `tools/build_full_catalog.py` não conhece `evolucao/gente/`, e as imagens caem em "other".
- **Guia visual (coordenação):** incluir a roupa da Nina, os uniformes, a padaria e o campo na lista de figurinos e no guia.
- **Junção com a ladeira (3H):** ela também mexe em `lugar_titulo.rpy` e `evo_lugar_titulo.rpy`. Ao juntar, o teste passa a esperar `{"ladeira", "campo"}`.
- **Falas:** revisão por outro modelo antes da junção.
- **Tradução:** [textos novos](textos-novos.md).

## Depois do parecer do Astra

| Ponto | Como ficou |
|---|---|
| Aceno | Uma chave por encontro. Acenar não gasta a conversa nem a vaga da tarde |
| Primos | Só convidam ou aparecem juntos com os dois apresentados e livres. A dupla ficou no almoço da semana 7, e só ocupa lugar aberto |
| Hora do sábado | `gente_jogo_inicio()` lê o jogo A×C na tabela publicada. Chegada, relógio, narração e despedida saem dela. Sem remarcação, 16h |
| Iara | Pancada de chuva numa caminhada de dia, depois do varal, dentro dos limites de viagem e de semana |
| Catálogo | A folha antiga não muda. A medida nova aparece na consulta da loja, com ou sem a folha. A receita perde "com lacuna anotada" depois do teste do Guto |
| Lembranças | Encontro já gasto volta como retomada curta, uma vez por pessoa |
| Falas | Trocas do parecer aplicadas, com réplica de quem joga nas cinco opiniões |
| Imagem | Nina usa uma `tag` só. A bola fica visível na escolha e anda, e o cartão vira. Tudo parado com o movimento desligado |
| Sons | Ambiente do campo e da padaria, chute, rede, apito, xícara e saco de pão, de `evo/sons` (`b1e7b702`) |

### A 2E já entrou

Veio com a `evo/junta`, e a função continuou servindo sem mudança: `copa_publicar` guarda a versão 2 com os times A e C e a hora de cada jogo. O caso `evo_gente::hora_do_jogo` agora publica de verdade, pela régua da mesa, na ordem de Tomás e com os jogos trocados.

O destaque da página e os dois avisos do celular diziam só 16h, que é o começo da rodada. Foram corrigidos depois do segundo parecer.

### Junção com a `evo/junta` (`4f8473d8`, `7c555217` e `85079db1`)

- As duas frentes criaram a chave `quando` nos encontros, com sentidos diferentes. A cozinha do Rafa volta toda semana com assunto novo; a gente da cidade conta uma história e acontece uma vez. Sem separar, Sérgio e Nara repetiriam a cena na semana seguinte. `convivencia_reabre` agora distingue os dois, e o caso novo `evo_gente::cozinha_e_gente` prova.
- `rafa_cozinha` entrou inteira no `convivencia_encontro`, sem a despedida. Como todo encontro, ela agora abre espaço para o convite do jogo e para a lembrança dele.
- Uma fala nova: “{i}Rafa está na cozinha outra vez e cumprimenta você.{/i}”, na retomada em casa.
- Rafa na cozinha passava sempre na frente da padaria. Mudou depois do segundo parecer.

### Fica como está

- Os retratos novos da Nina quase não aparecem: nas cenas em que ela usa essas roupas, o corpo já está em cena.
- No ônibus, no metrô e no trio da academia, o grupo não coube fora da coluna de escolhas.

## Depois do segundo parecer

Parecer em `relatorios/rev-gente-2.md`, com as decisões da coordenação. Conferi cada ponto no código antes de mudar.

| Ponto | Como ficou | Teste |
|---|---|---|
| Padaria | Depois da praça, a semana 6 é da primeira ida à padaria. A cozinha espera a 7 ou a 8 | `evo_gente::rafa_na_padaria`, `jogos_conversas::quem_ouve_o_que` |
| Limite da tarde | Conta pessoas, não ações. Opinião conta na hora, mesmo que a pessoa acene depois, e a história dela continua à espera. Com uma vaga só, os primos ficam desabilitados, com o motivo escrito | `opiniao_conta_na_tarde`, `dupla_ocupa_duas_vagas`, `companhia_conta` |
| Pontos | `GENTE_ENCONTROS` e `rafa_cozinha` não somam em `finais_passeios`. Os passeios antigos somam igual | `finais::gente_da_cidade_sem_ponto` |
| Copa | As quatro trocas de texto do parecer | `evo_aplicativos` espera o destaque novo |
| Respostas | O banco do Rafa e os três adiamentos | `adiar_tem_resposta` |
| Primos | A primeira cena vale até a semana 7, mesmo para quem conheceu Ítalo na 7. A mesma regra vale para toda a gente da cidade: a semana da tabela é o limite | `primos_juntos` |
| Falas | As cinco trocas do parecer. Nenhuma contraria o código. A de Joana sobre a luminária só sai depois da venda; antes, fica a fala antiga | `luminaria_vendida`, `hora_do_jogo` |

### O que precisei decidir

- **A surpresa do 720 e a volta do Léo.** Na semana 7, a conversa sobre o Léo apagava os níveis 4 e 5 da Louça. Se eles só esperassem, sumiriam. Para quem teve a semana 6 ocupada pela padaria, Rafa descobre o recorde na 7 e conta da volta do Léo na 8, em "Continuar falando do jogo". Para os demais nada muda.
- **Quem nunca jogou.** A conversa era só das semanas 4 a 6. Agora também aparece na 7 e na 8, depois da conversa de todo mundo e só se a pessoa quiser continuar. Na 8 ela tem duas falas novas, porque a louça já está lavada, e não oferece lavar de novo.
- **Quem entra na conversa dos outros.** Guto e Rayane na porta da academia, e Iara com a Nara, também falam com o jogador. Agora contam e só aparecem se couberem. Na Startup, com os dois livres, só Rayane entra na cena da academia. A fala de Guto continua nas outras rotas e quando Rayane não está.
- **Números do epílogo.** "Passeios e encontros" usa a mesma conta, então também deixa de incluir a gente da cidade.

### Testes que não eram reais

- Primos: a retomada agora vai da 7 para a 8. Antes a dupla era vista na 6, com o lugar fechado.
- Catálogo: a folha agora vem da cena da volta à loja, aceita ou recusada. Há um caso à parte de quem ainda não voltou.
- Varal: as etapas agora acontecem nas semanas 5, 6 e 7.

### Provas

Base: `evo/junta` em `410d3567`. A junta já andou (`66f600a9` ou mais nova), e eu não trouxe o que veio depois. Não criei cena nem mudei o dia de nenhuma, então não há `cena_dia` novo a marcar.

| Verificação | Resultado |
|---|---|
| Lint | limpo |
| `evo_gente` inteira | 99 de 100. O que faltou, `primos_juntos`, era do preparo do teste. Corrigido, passou sozinho |
| `campeonato`, `finais`, `jogos_conversas` | 28, 52 e 65, todos passam |
| `evo_aplicativos` inteira | 58 passam e 18 estouram o tempo ao abrir aplicativos |
| Os quatro grupos com esses 18, cada um sozinho | 29 de 29 |
| Os testes novos contra as regras antigas | falham os 7 grupos que rodei assim: padaria, opinião, dupla, primos, adiamentos, luminária depois da venda e pontuação. `companhia_conta` não rodou contra a regra antiga |
| Python, 36 módulos ligados à mudança | 31 passam |

- **`evo_aplicativos` fica para a junção conferir.** Não achei a causa dos 18 na rodada inteira. O destaque novo da Copa não está entre eles. Não rodei a suíte inteira sem a minha mudança, então não digo que já falhava.
- **`test_fusoes` falha em `rota_startup/st_16_codificacao.rpy:295`**, Lorena dobrada numa troca de plano. O arquivo veio assim da junta, e não mexi nele.
- `test_catalog_preservation`, `test_interiores_integracao`, `test_localizacao` e `test_revisao_rayane_italo` falham por falta de arquivos de `docs/` nesta worktree.
- Capturas novas em `gente-historia/capturas/atual/`: `evo_gente_companhia_*` e `copa_celular_s6*`. Resumo em `capturas/r3.jpg`.
- A perna de Rayane atrás do menu continua como estava. Era sugestão opcional.

## Provas depois do parecer

Rodadas de 31/12/2026, com a `main` até `c66454c6`, os sons e a roupa de passeio.

| Verificação | Resultado |
|---|---|
| `evo_gente` | 79 de 82 na rodada inteira. Os 3 que falharam passaram depois, um a um |
| `convivencia`, `campeonato` | 34 e 28, todos passam |
| `mapa_convites`, `mapa_presenca`, `evo_lugar_titulo` | 13, 19 e 17, todos passam |
| `agenda_semanal`, `favores`, `planos_g2`, `audio_local` | 61, 7, 34 e 13, todos passam |
| `intermissoes` | 46 de 47 na rodada inteira. O caso que falhou passou depois |
| Lint | limpo |
| Autopiloto | 1 partida por rota, até o epílogo, 0 erros. Saúde e Startup antes da `evo/junta`; o Corporativo copiou o jogo enquanto eu juntava. Não rodei outra depois |
| Python | 32 módulos ligados à mudança: 30 passam. `test_localizacao` e `test_revisao_rayane_italo` falham só por falta de `docs/validacao` e `docs/arte` nesta worktree |

- As 3 falhas da `evo_gente` eram do teste: faltava o concurso da Joice no passado da Nina, o caso esperava ver riscada uma conversa que sai do mapa quando acaba, e outro não respondia ao menu novo da Nara.
- A da `intermissoes` era a tabela de larguras do mapa, que não tinha a padaria.
- As fotos mostraram três defeitos meus, corrigidos em `3518be7f`: Tomás de cinza no lance, bola atrás da caixa depois do passe e um pedaço do braço de Danilo na borda do cartão.
- Chute e apito foram conferidos no motor com o movimento ligado e desligado (`jogo_com_movimento`). O teste confere que o som certo toca na hora certa; eu não ouvi o resultado.
- A foto da Nina na orla (`evo_gente_nina_favor_orla_*`) foi montada só para ver a roupa. Lá não há encontro marcado com ela.
- `evo_lugar_chegada`, `cidade_aberta` e as outras suítes da tabela de baixo não rodaram de novo.

### Depois da `evo/junta`

| Verificação | Base | Resultado |
|---|---|---|
| Lint | `85079db1` | limpo |
| `evo_gente` inteira | `85079db1` | 82 de 83. O que faltou, `cozinha_e_gente`, era do teste: não passava pela tela da fachada. Corrigido, passou sozinho |
| Python, 32 módulos ligados à mudança | `85079db1` | todos passam |
| `convivencia`, `favores`, `audio_local`, `campeonato` | `7c555217` | todas passam |
| `jogos_conversas` | `7c555217` | 60 passam, 1 falha e 4 não rodaram |

A falha da `jogos_conversas` não vem desta frente: em `pausa_do_trabalho`, na Startup, o descanso ganhou uma escolha (`60b58512`) e o teste espera direto a do colega. Falta responder a essa escolha em `game/tests/jogos_conversas.rpy:553`. Na `85079db1` a escolha continua na cena e o teste não mudou nesse ponto, então a falha deve continuar lá; não rodei de novo.

**Suítes largas para a junção rodar:** `convivencia`, `jogos_conversas`, `finais`, `evo_aplicativos`, `mapa_convites`, `mapa_presenca`, `evo_lugar_titulo`, `evo_lugar_chegada`, `intermissoes`, `agenda_semanal`, `cidade_aberta`, `cidade_viva`, `planos_g2`, `favores`, `campeonato`, `audio_local`, `fachadas_transporte`, `encontros_semana7`, `joice` e o autopiloto das três rotas.

## Provas da primeira entrega

Rodada final em 31/12/2026, com o código da `main` até `78fcbeb3` (depois dela só vieram anotações e uma ferramenta do catálogo):

| Verificação | Antes | Depois |
|---|---|---|
| `evo_gente` (suíte nova) | não existia | 56 de 56 |
| `convivencia` | 26 de 34 com os encontros novos | 34 de 34 |
| `mapa_convites`, `mapa_presenca`, `evo_lugar_chegada`, `cidade_aberta`, `favores` | | 13, 19, 27, 6 e 7, todos passam |
| `evo_lugar_titulo` | 16 de 17 com o campo | 17 de 17 |
| `evo_corporativo` (veio da `main`) | | 46 de 46 |
| Autopiloto do Corporativo | | 2 partidas até o epílogo, 0 erros |
| Lint | limpo | limpo |
| Python (`tools/test_*.py`) | | 70 módulos passam, 7 falham |

Rodadas na base anterior (`10a7d191`), sem repetir depois da última junção, que só trouxe o Corporativo:

- `campeonato` 28, `planos_g2` 34, `cidade_viva` 33, `fachadas_transporte` 144, `agenda_semanal` 61, `evo_emotes_encaixe` 1, `correspondencia` 20, `encontros_semana7` 44 e `joice` 11. Todos passaram.
- Autopiloto da Saúde e da Startup: 2 partidas cada, até o epílogo, 0 erros.

Sobre as falhas:

- As 8 da `convivencia` e a 1 da `evo_lugar_titulo` eram teste vencido: a agenda ganhou encontros e o campo tem letreiro sem estar no mapa. Atualizei os testes.
- `test_fusoes` apontou defeito meu, gente dobrada nas passagens do jogo. Corrigido em `05c849c7`.
- As 7 do Python são só falta de `docs/arte`, `docs/catalogo` e `docs/validacao` nesta worktree: `test_catalog_preservation`, `test_catalogo_extras_manifest`, `test_harmonizacao`, `test_interiores_integracao`, `test_localizacao`, `test_revisao_rayane_italo` e `test_varal_serie`.
- As capturas do mapa mostraram outro defeito meu: o nome da República cobria o da padaria. Mudei a padaria de lugar e rodei de novo as suítes de mapa.
- Numa das rodadas finais, um caso do jogo na `evo_gente` estourou 25 s com a máquina cheia. A cena avançava; cada foto da suíte é que levava quase 2 s. Reduzi as fotos, sem mexer no limite, e os casos caíram de uns 40 s para 10 s.
- `test_full_catalog` não rodou, como manda o pedido.

`evo_gente` cobre salvar no meio, voltar a fala, ninguém conhecido antes da hora, limite de encontros, vagas, convites, jogo com e sem o jogador em campo e partida sem o pedido.

## Um erro de processo

Entre 03:52 e 04:07 duas execuções minhas do Ren'Py podem ter rodado juntas, contra a regra de uma por vez. Cancelei as senhas extras e passei a rodar tudo em uma sequência só.

## Commits

Primeira entrega, já revista, até `b812aa73`.

Para reler, em ordem:

- `150fd677` Conte cada encontro da cidade por si e deixe o aceno de graça
- `095b690d` Convide os primos só depois de conhecer os dois e deixe a dupla para o almoço da semana 7
- `2f3a3598` Tire da tabela publicada a hora do jogo de sábado
- `b4fef1af` Ponha a pancada de chuva da Iara numa caminhada depois do varal
- `946c33a1` Mostre a medida nova na consulta da loja e guarde a folha de Sérgio como estava
- `0a9cfa5c` Deixe a pessoa retomar o assunto que ficou para depois
- `470516a3` Ponha a bola, o cartão e a Nina em cena sem repetir ninguém no jogo de sábado
- `ef07c4bf` Dê a vez a quem joga nas opiniões e corte as tiradas que sobravam
- `7968bd33` Prove pelo mapa os convites, a retomada, a hora do jogo e o encontro com Joice
- `74946633` Liste os textos que mudaram na gente da cidade
- `35a881f7` Dê som ao campo e à padaria
- `96c1e31b` Corrija a leitura da fala nos testes do jogo de sábado
- `0ae4e136` Vista a Nina com a roupa de passeio fora do concurso e do cineclube
- `3518be7f` Deixe Tomás de amarelo no lance e a bola à vista depois do passe
- `49939609` Registre a origem da roupa de passeio e atualize a lista de textos
- `d8c0fb5d` Conte a padaria no teste das larguras do mapa
- `60f59d2b` Acerte o passado da Nina e a resposta à Nara nos testes da gente
- `75ece328` Junte a evo/junta e separe a cozinha do Rafa dos encontros que contam uma história: reler só `convivencia.rpy` (lógica e história), `favores_mundo.rpy`, `gente_cidade.rpy`, `encontros.rpy` e `evo_gente.rpy`
- `607363b6` Deixe oito falas da gente da cidade mais naturais (as trocas de `cidade-final.json`, sem mudar palavra)
- `37e0b4ea` Prove que a cozinha volta e que a gente da cidade não se repete
- `8fa01268` Passe pela fachada da República no teste da cozinha
- `410d3567` a base da `evo/junta` para o segundo parecer

Segundo parecer, em ordem:

- `4a68b784` Reserve a semana 6 para a padaria do Rafa e guarde a novidade da cozinha
- `3ca75201` Deixe a gente da cidade e a cozinha do Rafa fora da pontuação
- `fdd603fd` Diga as duas horas da segunda rodada na página da Copa e no celular
- `79ada05e` Responda a quem deixa o assunto para depois e aplique as falas do segundo parecer
- `b394cc6c` Conte duas pessoas por tarde e deixe os primos só na semana 7
- o último: este relatório e a lista de textos

Junções, sem nada meu além do encaixe: `89dada6d` (`main`), `09e23ce0` (padaria e retratos), `afffab19` (sons), `0d1f2b56` (roupa da Nina), `7f8340ba` e `11b4880a` (`evo/junta`, sem conflito).

## Capturas

Ficam em `X:/dev-tmp/requirements-whisper/evolucao/gente-historia/capturas/` até a revisão. As folhas `n1` (Nina), `n2` (bola e cartão), `n3` (lembranças e convites) e `n4` (o jogo inteiro) são as mais novas. Não há esboço próprio desta frente em `referencias/`; comparei com `gente-da-cidade.html`.
