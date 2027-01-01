# Frente 3B · o que se joga na Saúde

Modelo: Claude Opus 5.6, esforço high (configurados; sem troca de modelo). Branch `evo/3b`.

## O que mudou

| Código | O que a pessoa joga | Onde |
|---|---|---|
| H15 | O telefone da recepção toca na primeira tarde. A pessoa escolhe o que perguntar e aponta na foto da tela onde o cadastro sumiu. Na reunião, Emily pergunta em que hora aquilo podia ter sido evitado; as três respostas servem | `scene_2_telefone.rpy`, `scene_3_reuniao_inicial.rpy`, `saude_balcao.rpy` |
| J02 | Sexta da semana 2, 16h, no lugar da Sônia, com o sistema antigo. Copia o cartão do Seu Ivo com um toque, esbarra no CPF e escolhe o que fazer. Depois mostra a Emily o que atrapalhou e escreve o requisito. Quem só observa fica com a cena de antes | `intermissoes/saude/balcao.rpy`, `s02.rpy` |
| J02, voltas | Semana 3 (Nathalia e Robert), segundo encontro da mentoria (Seu Ivo reconhece a pessoa), casos de uso e bancada da semana 6 citam o que aconteceu. Quem não sentou lê o texto de antes | `s03.rpy`, `mentoria_encontros.rpy`, `scene_10_criacao_casos_uso.rpy`, `oficina_saude.rpy` |
| H11 | Semana 7, de tarde: César faz o paciente, Nathalia digita e a pessoa escolhe quando tirar o cabo. Volta tudo, menos o fim da última resposta. Uma folha diz o que o rascunho guarda e o que não guarda | `saude_ficha.rpy`, `scene_19_ficha_volta.rpy` |
| C07 | O teste animado aparece duas vezes: a ficha recusada nas duas ordens (semana 6, caso novo `sa_recusa`) e o rascunho com a rede caindo, de manhã (semana 7, caso `sa_ficha`) | `saude_recusa.rpy`, `evolucao_saude.rpy`, `scene_18*`, `scene_19` |
| P11 | O combinado da semana 5 decide quem puxa a conversa na crise da 8: César, Daiana ou Robert. Sem escolha gravada, fica a cena de antes | `scene_20_deploy_final.rpy` |
| P11, relatórios | Saíram os resumos com contagem, os elogios repetidos e a moral no fim. O selo da crise aparece depois da publicação, sem cortar a cena | `scene_18*`, `scene_19`, `scene_20`, `scene_21` |
| J05 | Nove perguntas da rota deixaram de entregar a resposta certa. Quem erra recebe um caso curto para ler, com resposta própria para cada engano, e tenta de novo. O acerto do caso não registra nada | `scene_6`, `scene_7`, `scene_12`, `scene_17b` |
| Quem fala | Cada assunto ficou com quem entende dele, como na divisão aprovada. Detalhes em "Quem fala na Saúde" | cenas 2, 3, 6, 12 e 20, `17_versoes_joice.rpy` |
| J14 | Às 17h20 do último dia, quatro avisos possíveis e dois lugares no papel. A ordem conta | `bilhete_da_mesa.rpy` |
| Pedido de 31/12 | O reencontro com o Seu Ivo e o da Dona Célia acontecem na recepção. A fala dizia corredor, ou sala de espera, com o consultório no fundo | `retornos_pessoas.rpy` |
| Encaixe da 2D | O ByeByeFumo entra no celular e no notebook na primeira tarde. O evento `chegada_saude` não era chamado por nenhuma cena | `scene_2_escritorio.rpy` |

`ta_aparelho` recebeu só as duas linhas autorizadas, em commit separado (`bd8c7715`).

## Quem fala na Saúde

Segue a versão recomendada em `relatorios/debate-falas-saude.md`. Da primeira troca (`0d92ffed`) ficaram a pergunta sobre o Salvar, o fecho de Daiana, os testes de César e o enquadramento com duas pessoas.

- **Telefonema:** Emily passa a ligação e pede a foto. Heitor abre, pede para apontar e investiga.
- **Entrevista:** à pergunta que rende pouco, quem responde é a médica. Emily cochicha o exemplo enquanto elas voltam às fichas.
- **Especificação:** César e Lucas voltam do almoço e sentam. César desenha as duas telas da HAD e testa as faixas; Lucas acha a substância fora do formulário; Daiana chega na medição. Emily abre cada requisito e escreve o que ficou decidido.
- **Crise da semana 8:** sem reunião nem documento combinados, Robert separa o que já se viu do que falta descobrir.
- **"Final, agora vai":** quem joga lembra de duas mensagens do Heitor.

Nada foi cortado. Falas e palavras por cena, antes e depois:

| Cena | Falas | Palavras faladas | Narrações | Palavras narradas | Palavras, no total |
|---|---|---|---|---|---|
| Telefonema, semana 1 | 16 → 17 | 181 → 184 | 1 → 2 | 4 → 15 | 185 → 199 |
| Primeira reunião | 39 → 39 | 721 → 745 | 8 → 8 | 88 → 88 | 809 → 833 |
| Entrevista | 56 → 56 | 1065 → 1083 | 22 → 27 | 309 → 385 | 1374 → 1468 |
| Especificação | 62 → 65 | 1000 → 1095 | 12 → 16 | 206 → 251 | 1206 → 1346 |
| Crise da semana 8 | 43 → 43 | 643 → 666 | 33 → 33 | 397 → 399 | 1040 → 1065 |
| "Final, agora vai" | 39 → 41 | 596 → 641 | 32 → 32 | 682 → 683 | 1278 → 1324 |

A conta "depois" vai até `1e601d4e` e já inclui as falas mais naturais que vieram da `evo/junta` e as 15 trocas de `saude-final.json`.

Três cenas tinham ficado mais curtas para quem joga. Pela conta de `palavras_por_cena.py`, contra a `main`:

| Cena | Antes | Tinha caído para | Agora |
|---|---|---|---|
| `scene_17b_hoje` | 123 | 101 | 129 |
| `scene_17b_requisito` | 126 | 110 | 129 |
| `scene_19_testes_seguranca` | 608 | 600 | 623 |

Voltaram duas informações: Nathalia não cola mais nada em chat até alguém dizer onde pode, e foi com a anotação ao lado do resumo que se achou o erro do adesivo. Nenhuma cena própria da Saúde está menor que na `main`.

Conta por `presenca.py`, história principal:

| Pessoa | Antes (`de1ee5d0`) | Depois |
|---|---|---|
| Emily | 200 (28%) | 157 (21%) |
| César | 92 (13%) | 107 (15%) |
| Joseph | 94 (13%) | 95 (13%) |
| Daiana | 73 (10%) | 84 (11%) |
| Lucas | 57 (8%) | 68 (9%) |
| Dra. Nathalia | 60 (8%) | 64 (9%) |
| Mateus | 38 (5%) | 38 (5%) |
| Robert | 35 (5%) | 37 (5%) |
| Dra. Michelle | 33 (5%) | 34 (5%) |
| Heitor | 22 (3%) | 26 (4%), mais 2 em favores |
| Recepção e Sônia | 10 (1%) | 11 (2%) |
| Total | 724 | 731 |

Emily fica com 157, e não com as 151 do debate: cinco falas do J19 vêm de outra frente. A outra é o fecho do caso da HAD, que manteve com ela o nome "informação ausente".

**Lote de voz:** as quatro respostas das médicas já estavam em `docs/vozes/lotes/entrevista-doutoras-espera.json`. Atualizei ali as quatro falas da Emily que as trocas mudaram: `55a7dacd`, `5ef1f3d7`, `21f845b6` e `be2a1d28`. Falta gravar.

### Opções que entregavam a resposta

- Em três perguntas, só a certa quebrava em duas linhas: `ambiguidade`, `desempenho` da cena 7 (no caso) e `requisito` (no Texto maior).
- No RF06, a certa ficava sozinha em uma linha no Texto maior. As três opções foram reescritas depois da revisão.
- No Texto maior, a folha das faixas encostava nas opções. Os números testados foram para o título.

### Revisão de 31/12 à tarde

Parecer em `X:/dev-tmp/requirements-whisper/evolucao/relatorios/rev-3b-c.md`, sobre `1e601d4e`. Os cinco achados e as quatro linhas de gosto foram aceitos.

| Achado | O que mudou |
|---|---|
| DR01 aceitava duas respostas | A folha voltou a dizer "pelo menos 95%" e "ao mesmo tempo". A opção errada passou a ser o máximo de pessoas, que está escrito. No caso, Daiana quer conferir no limite, com cem pessoas juntas |
| Joseph recusava um pedido testável | Ele diz primeiro para que serve: a doutora precisa conferir o resumo na anotação |
| Lucas afirmava o que não dava para saber | Agora ele pergunta como saber se as catorze cópias sumiram. Só a confirmação de quem guardou responde; a ferramenta nova e a tela vazia não provam nada |
| RF06 e HAD entregavam a resposta pelo jeito de escrever | As três opções têm a mesma forma nos dois menus. As telas da HAD se chamam A e B |
| Fagerström dizia que os testes já tinham rodado | A folha fala em plano, e César percebe que o 5 ficou de fora |

Mudei a redação sugerida em cinco pontos, porque soava escrita em voz alta. O que se aprende é o mesmo:

- **Lucas:** "A troca confirma a exclusão" e as outras duas viraram "Pela ferramenta nova que ela usa.", "Pela confirmação de quem guardou." e "Pela conversa, que sumiu da tela."
- **Joseph:** a pergunta sugerida dizia "cada frase", que é como começa a opção certa.
- **RF06:** "remete ao formulário" virou "Ele manda ver o formulário."
- **DR01:** ficou "Dá pra aprovar?", porque as respostas são "aprovado", "reprovado" e "em aberto".
- **Daiana, na chegada:** "Posso ver com vocês?", porque logo depois ela já diz "Deixa eu dar uma olhada!".

Também mudou:

- **Emily na entrevista:** ela saía pela direita nas duas perguntas, não só no caso da abertura. Agora aparece inteira.
- **Teste de salvar:** salva depois do primeiro engano do caso, e a lista volta igual ao carregar.
- **Voz:** na linha 13 do lote de espera, `contemplation` no lugar de `fear`.

Nenhuma cena encolheu. Palavras no arquivo, contra `cbaed6dc`: cena 6, 1757 → 1763; cena 12, 1880 → 1901; cena 17b, 1252 → 1291.

## Diferenças para os esboços

- **Balcão:** a tela é a do sistema antigo, não a do ByeByeFumo. A fila é contada na fala, sem número na tela. A conversa com Emily é na sala de espera.
- **Ficha:** a resposta cortada tem a palavra "cortada" junto da cor. A folha avisa que a última resposta pode voltar cortada, porque o esboço dizia "tudo". César usa a cadeira azul: falta a arte dele na cadeira de madeira.
- **Bastão:** mesma tela do esboço, com os avisos da Saúde.
- **C07 da semana 6:** sem palpite e sem prática próprios. O menu da cena já pede a previsão, e a bancada é a prática.

Capturas ao lado dos esboços: `capturas/`.

## Decisões

- Na semana 1 quem liga não diz o nome. Na semana 2, Sônia reconhece a voz de quem atendeu.
- As três saídas do balcão terminam com o papel no monitor, porque a sessão expira do mesmo jeito.
- `npc_encontro_registrar("saude_npc_ivo")` continua só na mentoria. O balcão não adianta o reencontro da semana 4.
- O selo da crise já está no inventário na hora da escolha; só a frase mudou de lugar.

## Revisão da primeira parte

Parecer em `X:/dev-tmp/requirements-whisper/evolucao/relatorios/rev-3b-a.md`, sobre `33c76e49`. Os oito achados foram aceitos.

| Achado | O que mudou |
|---|---|
| J14 perdia o aviso marcado ao carregar | O que está marcado fica no estado salvo (`sa_bastao_escolhidos`). O bilhete só é guardado ao colar |
| C07 da semana 6 sem prática | O palpite dado na comparação de fichas aparece na cópia que tem a ordem da pessoa. Depois da animação, dá para ir à bancada ou seguir. A primeira tentativa não muda |
| Nome do Seu Ivo no caderno e na equipe | O nome fica só na conversa do balcão |
| Sônia sabia o que não viu | A pessoa se apresenta antes de ela reconhecer a voz, e conta o que quase fez com o CPF |
| Decisão da semana 7 ignorada | Daiana responde a cada uma das três decisões. O teste da tarde continua |
| Ficha com horário no futuro | O relógio chega a 14h59 antes de a ficha mostrar esse horário |
| Campos em posições diferentes | O balcão usa a ordem do sistema antigo no notebook: nome e mãe, nascimento e CPF |
| Dois IDs perdidos | IDs de volta, com os dois blocos em `tl/english` atualizados |

Entraram também as duas provas que faltavam: voltar uma fala na crise da semana 8 e jogar as cenas novas com o movimento desligado.

## Para outras frentes

- **3D, epílogo:** o bilhete da mesa já fica guardado, mas ninguém o usa ainda. Quem monta a conversa da Emily precisa de três coisas:
  - **o primeiro aviso:** `rw_bastao_ler()` devolve os dois IDs na ordem (`sem_cpf`, `rascunho`, `mil`, `plantao`), ou `()` para quem não chegou a colar. O efeito é `SA_BASTAO[ids[0]]["efeito"]`, já escrito na voz dela;
  - **o que fez falta:** `sa_bastao_faltou()` devolve um ID ou `None`; a fala é `SA_BASTAO[id]["falta"]`;
  - **o resumo do final:** `sa_bastao_frase()` devolve uma frase pronta, sem nota, ou vazio.
- **Coordenação:** há uma tela de bilhete por rota (`sa_bastao_bilhete`, `co_bastao_bilhete` e a da Startup). Depois da junção, elas podem virar uma.
- **"Onde eu parei":** as frases das oito semanas estão em [onde-eu-parei.md](onde-eu-parei.md), com os cuidados para ligar em `game/logic/retomada.rpy`.
- **2D:** o comentário de `app_byebyefumo.rpy` que diz que a equipe só descobre a falha na semana 2 ficou velho com o H15.
- **Arte:** César sentado na cadeira de madeira do consultório.
- **Vozes:** gravar o lote de espera da entrevista.
- **Tradução:** o bloco `91f141e1` (Daiana, cena 12) ainda tem o inglês da fala antiga.

## Encaixes que fecham

- "3A, 3B, 3C e 3D: as rotas fornecem os IDs dos avisos", na parte da Saúde.
- "3A, 3B e 3C: chamar `teste_animado` nas cenas e criar o segundo caso", na parte da Saúde.
- "2D para onda 3: chamar `chegada_*`", na parte da Saúde.

## Guia visual

Telefone da recepção, tarde no balcão, ficha recusada, ficha que volta, folha do rascunho e bilhete da mesa.

## Fala clínica

Nada novo. As respostas do paciente de teste (cigarros por dia, tentativas, motivo da volta, pior hora) vêm do esboço aprovado e são fictícias.

## Tradução

[Textos novos e mudados](textos-para-traducao.tsv). Saíram do inglês 13 blocos de falas cortadas; todos eram cópia do português.

São 262 textos da primeira parte e mais 207 do [J05 e da divisão das falas](textos-para-traducao-j05.tsv). O inglês não foi gerado. A segunda lista saía sem as opções certas, porque o extrator pulava opções com orientação; agora elas estão lá.

## Provas

Depois da revisão, com a `evo/junta` em `15773d4d`:

| Verificação | Resultado |
|---|---|
| Lint | limpo |
| `evo_saude` | 109 de 109 |
| `mainquest_documentos` | 14 de 14 |
| `temas_restantes` | 44 de 44 |
| `documentos` | 61 de 61. A primeira rodada teve duas falhas pelo limite de 5 s, em telas que não mudei, com a máquina cheia; a segunda passou inteira, sem mexer no teste |
| Testes Python | 75 módulos passam; 7 falham por `FileNotFoundError`, listados abaixo; `test_fusoes` falha por uma cena da Startup |

`test_fusoes` acusa Lorena dobrada em `st_16_codificacao.rpy:295`. A pasta da Startup está igual à da `evo/junta`, então o acerto é da outra frente.

Rodei o `test_full_catalog` por engano, num lote com todos os testes. Conferi depois: a configuração, os branches e o histórico do repositório não mudaram.

Na entrega anterior (`bdb9d52f`, com a `evo/junta` em `85079db1`):

| Verificação | Resultado |
|---|---|
| Lint | limpo |
| `evo_saude` | 109 de 109 |
| Testes Python | 76 módulos passam; 7 falham por `FileNotFoundError`, listados abaixo |

Antes disso, em `cb0012f8`, com a divisão das falas pronta: `direcao_cena` 14 de 14, `teste_animado` 16 de 16 e `versoes_joice` 26 de 26. Não repeti na ponta, porque a coordenação pediu só lint, Python e a suíte do que mudou.

A `evo_saude` teve 6 falhas em `cb0012f8` e 2 em `55185f89`, todas do tamanho das opções ou da folha. As correções estão em "Opções que entregavam a resposta". O ajudante do teste também mostrava Joseph fora do lugar; no jogo ele estava certo.

Na ponta da revisão da primeira parte, com a main que traz a ladeira, a abertura e a leitura (`aa1522bd`):

| Suíte | Resultado |
|---|---|
| Lint | limpo |
| `evo_saude` (nova) | 64 de 64 |
| `teste_animado` | 16 de 16 |
| `direcao_cena` | 14 de 14 |

Com as mesmas correções, mas numa cópia de teste sem `leitura.rpy` e com a tela de escolha anterior à da 3A: `rotas` 8, `retornos_continuidade` 61, `evolucao_saude` 26, `oficina_saude` 10 e `mentoria_saude_sonia` 5, todas passam. A diferença era da minha cópia, não da branch. Como essas suítes agora são da coordenação, não repeti.

Antes da revisão:

| Suíte | Resultado |
|---|---|
| Vizinhas | todas passam: `evo_corporativo` 46, `evo_bastao` 2, `evo_publicacao` 11, `evo_defeitos` 11, `evo_revisao` 30, `evo_telas` 8, `evo_emotes` 52, `cidade_viva` 33, `gestos_figurinos` 32, `ultima_imagem` 43, `cronologia_semanal` 19, `convivencia` 34, `portal_vagas` 18, `seis_pontos_espaciais` 18, `figurinos` 31, `audio_local` 11, `fachadas_transporte` 144, `inspecao` 27, `narracao_continuidade` 6, `audio_direction` 11, `temas_ataque` 13, `temas_restantes` 44, `paletas_interface` 10 |
| Autopiloto da Saúde | primeira, última e sorteio com semente 1: chega ao epílogo, 8 de 8 registros, nenhum erro |

`evo_saude` cobre H15, J02, H11 e J14 com salvar no meio, carregar, voltar a fala, teclado, Texto maior e "Só o texto". P11 tem salvar, carregar, voltar a fala e "Só o texto"; a crise usa o menu comum. As cenas novas também passam com o movimento desligado. Todas as capturas foram olhadas. Na leitura em voz, o teste confere que nenhum botão das telas novas fica mudo; ninguém escutou o resultado.

### Suítes largas para a coordenação rodar

| Suíte | Por quê |
|---|---|
| `rotas` | a semana 6 tem um menu novo depois da ficha recusada |
| `evolucao_saude` | a bancada depois da comparação virou uma label própria (`sa_bancada_outra_vez`) |
| `oficina_saude` | mudou o texto que cita o balcão |
| `sa_cadastro_demonstracao` | passa pela mesma cena da semana 6 |
| `retornos_continuidade` | falas da Sônia, da Emily e da Daiana mudaram |
| `mentoria_saude_sonia` | o balcão mudou, e o segundo encontro cita o balcão |
| `cena_olhar` e `documentos_estudos` | atravessam as cenas mudadas |
| `pausas_conversa` e `revisao_aprendizagem` | procuram opções e falas que mudaram; ajustei os textos, mas não rodei |
| `direcao_cena`, `teste_animado` e `versoes_joice` | passaram antes das últimas trocas e da junção |
| Autopiloto da Saúde, três modos | não rodou depois do menu novo da semana 6 nem das perguntas do J05 |

### Testes antigos mudados

Seis esperavam falas que mudaram de lugar ou não conheciam as telas novas. As conferências deles continuam as mesmas.

| Teste | Antes | Depois |
|---|---|---|
| `cena_olhar` | 4 de 6 | 6 de 6 |
| `direcao_cena` | 13 de 14 | 14 de 14 |
| `documentos_estudos` | 10 de 17 | 17 de 17 |
| `sa_cadastro_demonstracao` | 4 de 5 | 5 de 5 |
| `autopiloto` | errava nas telas novas | conhece as cinco telas |
| `test_encaixe.py` e `test_desfecho_saude.py` | pediam aprovação de pose e uma fala cortada | passam |

`autopiloto.rpy` e as outras suítes ficam fora da reserva da 3B. Na junção com o Corporativo, `_teste_animado` ficou com o texto da main, e os ramos `co_arquivo_fontes` e `co_bastao_bilhete` foram mantidos.

### O que não passa e não vem daqui

- `preservacao_integracao.save_original_defaults_e_continuidade` pede um save externo que não existe nesta cópia. O teste vem desligado e só roda por pedido.
- `temas_restantes` acusa 13 diferenças de captura quando roda sem `--overwrite-screenshots`: vários casos gravam imagens com o mesmo nome. Com a opção, 44 de 44.
- Sete testes Python falham só por `FileNotFoundError` em `docs/arte`, `docs/catalogo` ou `docs/validacao`: `test_catalog_preservation`, `test_catalogo_extras_manifest`, `test_harmonizacao`, `test_interiores_integracao`, `test_localizacao`, `test_revisao_rayane_italo` e `test_varal_serie`. Os outros 76 módulos passam; `test_full_catalog` não rodou, como pedido.

### Um desvio meu

Às 06:03 rodei `renpy.py game test --help` para ver uma opção. O comando abriu o jogo na pasta do repositório e fora da fila, o que o pedido proíbe. Ele gerou 69 arquivos ignorados pelo Git em `game/` (compilados, cache, log e um `persistent` novo), já removidos. Os saves do jogador não mudaram.

### Não verificado

- `planos_saude_base` e `planos_saude_carregado`: dependem de um save feito em uma versão antiga.
- Leitor de tela de verdade e a versão web.

## Commits

`e6dc0f71` H15 · `8318f821` J02 · `4c7fee1b` H11 · `bd8c7715` `ta_aparelho` · `5dc61e8f` C07 · `8befe36c` P11 e relatórios · `113ab2a9` J14 · `7b485bb4` e `df44c0ec` testes antigos · `33c76e49` teclado e voz · `9ca6590e` ByeByeFumo na chegada · `7dd90a2b` reencontro na recepção

Revisão: `908863de` bilhete · `55a54b3f` balcão, nome e campos · `5105cc29` palpite e bancada · `943619a8` relógio · `43e1a7a1` decisão na mesa e IDs · `a468edcd` testes

J05: `bd2e5bbc`, `20e92ad4` e `de1ee5d0`

Quem fala: `38bbf5f9` divisão · `d72596ab` o que tinha encurtado · `cb0012f8` passagem da bancada · `b8038824` falas naturais e tamanho das cenas · `5a718ef4` poses e ajudante · `af94f04c` lote de voz · `bdb9d52f` Texto maior
