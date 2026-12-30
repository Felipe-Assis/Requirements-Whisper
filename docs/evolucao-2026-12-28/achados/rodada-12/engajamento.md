# O que daria mais vontade de continuar jogando

30/12/2026 · base `70583849` (`evo/r12`) · modelo claude-opus-5-6, esforço high (configuração informada pelo Orca)

**Como ler.** "Medi" é contagem por script. "Vi" é leitura do roteiro, com arquivo e linha. "Suponho" é opinião. Não abri o jogo nem tirei capturas: ritmo, som e enquadramento ainda precisam ser vistos na tela. Os caminhos começam em `game/story/`, salvo quando digo outro. Nada foi alterado no repositório.

## Em um minuto

O jogo já tem fios bons: o biscoito cobrado duas vezes no túnel, o chamado 48213, a aposentadoria do Jorge, os 212 telefones expostos. O que falta é tratamento.

1. **A semana termina fechando a curiosidade.** Cama, anotações, "quem está online?", tela preta, uma lição de moral e um placar com o botão "Voltar ao menu".
2. **A resposta chega contada, não vivida.** O túnel é a melhor cena da Startup na semana 1. Na semana 8, a volta dele cabe em duas linhas de narração.
3. **Parte das escolhas some.** O jogo guarda e nunca mais usa.

As seis ideias, na ordem em que eu faria:

| # | Ideia | O que muda para quem joga | Ganho | Trabalho | Risco | Onda |
|---|---|---|---|---|---|---|
| 1 | **A última imagem da semana** | A semana acaba numa pergunta, não numa moral | Muito alto | Médio | Baixo | 1C e 2A |
| 2 | **O mesmo gesto, oito semanas depois** | Você repete a ação do começo e sente a diferença | Muito alto | Médio | Médio | 3A, 3B, 3C |
| 3 | **"Não sou eu": a frase do aviso volta** | Uma frase sua protege alguém, ou quase não protege | Alto | Médio | Médio | 3A |
| 4 | **O combinado aparece na hora H** | A escolha da semana 5 decide como a equipe reage na 8 | Alto | Pequeno | Baixo | 3B |
| 5 | **A brincadeira que virou objeto** | Uma piada sua fica na parede da empresa | Médio-alto | Médio | Baixo | 3A, 3B, 3C |
| 6 | **O mesmo ônibus** | Na segunda rota, você reconhece quem está no banco ao lado | Médio, só para quem repete | Médio | Médio | 3E |

Se só couber uma, faça a 1. Se couberem duas, a 1 e a 2: são as que têm roteiro abaixo.

---

## 1. Onde a curiosidade cai

### Fim de semana sem gancho

- **Vi 25 cartões de fim de semana no roteiro** (uma partida mostra oito). Só um não traz lição: o da semana 8 da Startup. Exemplo: "Gestão de riscos e cronogramas não são só burocracia" (`act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy:161`).
- **O placar vem em seguida.** `im_parada` mostra registros, "Decisões adequadas na primeira tentativa" e "Voltar ao menu". O comentário no código diz "Ponto de parada de aula" (`game/scripts/mechanics/mapa_screen.rpy:1079-1117`). Nada fala do que vem depois.
- **O gancho pronto está escondido.** "Não vou contar. (...) Segunda, com o Davi e três celulares, eu te mostro" só aparece para quem escolhe conversar com Otávio no tempo livre (`intermissoes/startup/s03.rpy:58-80`). A resposta está no caminho de todos (`rota_startup/st_13_arquitetura.rpy:22`).
- **A mesma saída se repete.** "Quem será que ainda está online?" ou variação, e a grade de contatos: `act2_levantamento/scene_9_retorno_casa_sem2.rpy:56`, `rota_startup/st_08_casa_sem2.rpy:78`, `rota_startup/st_17_testes_seguranca.rpy:288`, `rota_corporativo/co_08_casa_sem2.rpy:85`, entre outras.

### Trechos longos sem nenhuma ação

Medi as palavras entre uma ação e outra. A lista completa está em `dados/trechos-sem-acao.json`. O script segue a ordem do arquivo; em cenas com desvios, o número é aproximado.

| Trecho | Palavras | Falas | Leitura |
|---|---:|---:|---|
| `rota_startup/st_01_chegada.rpy:7-144` | 755 | 44 | J09 já ataca |
| `act5_implementacao/scene_21_avaliacao_final.rpy:77-194` | 632 | 39 | O final da Saúde é um relatório |
| `act3_especificacao/scene_10_criacao_casos_uso.rpy:14-88` | 539 | 22 | Lista de casos de uso em voz alta |
| `rota_corporativo/co_01_chegada.rpy:12-123` | 531 | 29 | Abre bem, com o 48213; o meio pesa |
| `rota_startup/st_18_lancamento.rpy:327-450` | 487 | 25 | Vem depois do aplauso: a tensão já acabou |
| `rota_startup/st_02_reuniao_ciclo.rpy:12-97` | 475 | 28 | Logo depois dos 755 da chegada |
| `rota_corporativo/co_16b_incidente.rpy:35-122` | 426 | 28 | **Manter.** É tensão, não explicação |

### Consequência que acontece e ninguém percebe

- **O túnel.** "Lorena lança um café de R$ 5 de propósito. Aparece uma vez só." (`rota_startup/st_18_lancamento.rpy:168`). Quem viveu o problema só assiste.
- **"E meu chamado?"** Na semana 2, você senta ao lado da Neusa e ouve seis ligações iguais (`rota_corporativo/co_04_preparacao.rpy:87-99`). Na 8, o resultado é "caiu pra 11%" (`rota_corporativo/co_18_implantacao_avaliacao.rpy:228-231`).
- **O plano de risco da Saúde.** Você escolhe como lidar com imprevistos (`act4_arquitetura/scene_16_reuniao_gerenciamento.rpy:149-168`). O imprevisto chega (`act5_implementacao/scene_20_deploy_final.rpy:168`) e ninguém cita o plano.

### Escolha cuja resposta não volta

Conferi por busca em `game/`. Lista em `dados/escolhas-guardadas.json`.

- Guardadas e nunca lidas pela história: `flag_risco`, `flag_prioridade`, `joseph_recado`, `flag_festa_seguranca`.
- O brinde da festa nem é guardado. Lorena promete "Vou imprimir e colar no monitor" (`rota_startup/st_14_comemoracao.rpy:123`), e o papel nunca aparece.
- Os 212 telefones: Tainá pede para dizer às pessoas "o que ainda falta descobrir" (`rota_startup/st_16b_duas_noites.rpy:197`). A história nunca mais fala disso.
- A placa "NAO MEXER - JT 2010": Kauã manda imprimir e promete a parede (`rota_corporativo/co_08_casa_sem2.rpy:54-55`). A parede nunca mostra.
- A foto de 2008: Jorge pede segredo sobre quem está nela (`rota_corporativo/co_12_casa_sem3.rpy:57-70`). O segredo não volta.

### O que já prende, e deve servir de medida

- O túnel da semana 1 (`rota_startup/st_03_casa_sem1.rpy:149-164`).
- Jorge dizendo que se aposenta em março, com o silêncio depois (`rota_corporativo/co_14_comemoracao.rpy:75-80`).
- "Você está vendo o telefone da Bia" (`rota_startup/st_16b_duas_noites.rpy:58`) e a ligação da Nathalia sobre os resumos (`act5_implementacao/scene_17b_resumos_ia.rpy:32-40`).
- A vaga que ficou para trás, no celular do epílogo. É o melhor convite para outra rota que o jogo tem.

---

## 2. As 13 ideias e o corte

| Ideia | Destino | Motivo |
|---|---|---|
| A última imagem da semana | **Fica, 1** | Age sete vezes por partida, nas três rotas |
| O mesmo gesto, oito semanas depois | **Fica, 2** | Troca explicação por sensação |
| A frase do aviso volta | **Fica, 3** | Fecha o maior fio solto da Startup |
| O combinado na hora H | **Fica, 4** | A escolha já está salva; falta usar |
| A brincadeira que virou objeto | **Fica, 5** | O lugar muda por sua causa |
| O mesmo ônibus | **Fica, 6** | Segredo de segunda rota |
| O segredo da foto de 2008 volta | Cortada | Só quem perguntou entende; alcança pouca gente. Boa reserva |
| Renan responde conforme o recado do Joseph | Cortada | Pequena: uma linha. Pode entrar na revisão de texto |
| Um favor citado na cena de trabalho | Cortada | Os favores já voltam em cenas próprias |
| Abertura jogável nas três rotas | Cortada | J09 (Startup) e H15 (Saúde) já fazem; no Corporativo, o 48213 abre bem |
| Uma imagem para mandar a um amigo | Cortada | H05 e C14 já cobrem |
| Final mais curto depois do clímax | Virou corte | Ver "O que eu cortaria" |
| Pista do Otávio no caminho principal | Juntada à 1 | É o gancho da semana 3 |

---

## 3. As seis, em detalhe

As reações de personas são **simulação baseada apenas em documentos** (`docs/PERSONAS.md`), feita por mim. Ninguém jogou, viu telas ou aprovou.

### Ideia 1. A última imagem da semana

**Momento.** Os cartões de fim de semana (lista em `dados/ganchos-por-semana.json`) e a tela `im_parada` (`mapa_screen.rpy:1079`), chamada em `intermissao_fluxo.rpy:220-246`.

**Passo a passo**
1. Você apaga a luz. A música baixa.
2. Entra uma imagem só: um objeto, uma tela, uma mensagem. Ela deixa uma pergunta que a semana seguinte responde.
3. Sobre ela, pequeno: "Fim da Semana 3". Sem "Aprendizado".
4. "Continuar" é o botão principal. "Salvar" e "Voltar ao menu" ficam menores. O jogo já salva sozinho nesse ponto.
5. Registros, decisões e energia vão para o notebook.

**Ganchos com fios que já existem**

| Rota | Semana | Última imagem | Quem responde |
|---|---|---|---|
| Startup | 1 | Dois lanches de R$ 7, um embaixo do outro | Semanas 2 a 4 |
| Startup | 3 | A caneca do Otávio tampando uma linha | Segunda, `st_13` |
| Startup | 4 | Mil cadastros; ao lado, 22% | Semana 5, `st_15` |
| Startup | 5 | Vinícius: "Sexta eu mostro uma coisa. Não é slide." | Semana 6, "Eu programei!" |
| Startup | 6 | "Onze acessos. Nove são nossos." | Ideia 3 |
| Startup | 7 | O aplicativo na loja: "Em análise" | Semana 8 (J01) |
| Saúde | 5 | Nathalia: "Descobri um jeito de fazer os resumos em dez minutos. Segunda eu conto 🙂" | Segunda, `scene_17b` |
| Saúde | 7 | O teste da madrugada, parado às 2h59 | Erro da semana 8 |
| Corporativo | 1 | 48213. Resolvido. Solução: em branco | Semana 2, `co_04` |
| Corporativo | 4 | A caneca do Jorge na mesa vazia | Mentoria, semanas 5 a 8 |
| Corporativo | 7 | O roteiro da janela impresso, com o seu nome em cima | Sexta, 23h30, `co_18` |

**Regra:** se a semana seguinte não responde, não há gancho. Fica o cartão com o fato. São 11 ganchos para 21 semanas, e está bom assim.

**Por que dá vontade.** A pessoa para de jogar pensando "o que tem embaixo da caneca?", não "terminei a lição".

**Relação com o que foi decidido.** Reforça H10, que já troca cerca de 14 morais por fatos. O fato, porém, ainda encerra. Aqui a semana abre. T05 ajuda quem **volta**; esta ideia age em quem **sai**.

**Personas (simulação).** Ganham mais Caio, que pediu "bom lugar para parar, com o próximo gancho" na rodada 2, e Ravi. Marina pode sentir falta do resumo; ele continua no notebook.

**Trabalho:** médio. Onze imagens montadas com fundos e telas existentes, mais mudança em `im_parada`. **Risco:** baixo; conferir o salvamento automático e os testes que procuram os botões atuais.

**Sem som e sem movimento.** A imagem aparece parada, com o texto escrito. Nada depende de ouvir.

**Onda.** 1C escreve o texto; 2A mexe em `intermissao_fluxo.rpy` e `mapa_screen.rpy`; 3A completa o gancho da semana 6.

### Ideia 2. O mesmo gesto, oito semanas depois

**Momento e passo a passo**

- **Startup, `st_18_lancamento.rpy:161-168`.** O ônibus entra no túnel. Lorena olha para você. Volta a mesma tela em que você tocou "Salvar" na semana 1. Você toca. "Sem sinal." O botão continua ali: dá para esperar ou tocar de novo. A luz volta e a lista mostra **um** café. Roteiro completo abaixo.
- **Corporativo, `co_18_implantacao_avaliacao.rpy:214-231`.** Antes da reunião, você senta de novo na baia da Neusa e atende. Do outro lado: "Oi, é sobre o meu cha... Ah. Está escrito aqui. Desculpa aí." Desligam. Neusa olha o telefone. "Em vinte anos, é a primeira pessoa que me liga para dizer que não precisava ligar." Só então Rosângela traz o 18% e o 11%.
- **Saúde, `act5_implementacao/scene_21_avaliacao_final.rpy:199-227`.** A equipe está parada para a foto na recepção. A tela do balcão apaga. Ninguém se mexe. Você escolhe: ir até o balcão ou esperar a Sônia. Ela liga de novo, rola a ficha: "Está tudo aqui, até a última linha. Agora volta lá, que o celular está contando." A foto sai com alguém ainda rindo.

**Por que dá vontade.** É medo conhecido, com resultado diferente. Quem joga percebe sozinho o que mudou, sem ninguém explicar.

**Relação com o que foi decidido.** A lista de pausas da rodada 5 (`achados/rodada-5/base-historia.md:110`) já aponta o túnel como momento para luz e motor. A novidade é que **a mão é sua**. Na Saúde, fecha o "Perdi tudo de novo" do H15. Atenção:
- Davi já testa o túnel por telefone na semana 6 (H12), e Bia conta o dela no palco. **Não criar uma quinta menção:** a cena nova substitui a narração da linha 168.
- J01 tem versão A e B. O túnel mostra só lançamento repetido, que já está corrigido nas duas.
- Na Saúde, H11 trata de resposta cortada. Sônia só pode dizer "está tudo aqui" se a versão entregue de fato salvar a ficha; no caminho com pendência, ela diz qual linha falta.

**Personas (simulação).** Ganham Ivo, que prefere testar a ler, Denise, que reconhece a ligação da central, e Talita. Quem começa pela Saúde pode achar o susto parecido com o de H11.

**Trabalho:** médio. A Startup reaproveita a tela `st_onibus_salvar`; as outras duas são cenas curtas. **Risco:** médio, por causa das versões do aplicativo e do H11. Fazer primeiro a Startup.

**Sem som e sem movimento.** "Sem sinal" aparece escrito. A luz do túnel troca de uma vez, sem animação. A ligação tem texto.

**Onda.** 3A, depois 3C e 3B.

### Ideia 3. "Não sou eu": a frase do aviso volta

**Momento.** `rota_startup/st_16b_duas_noites.rpy:195-197`. Hoje Tainá pergunta "O que elas precisam saber?" e Vinícius responde por você.

**Passo a passo**
1. Vinícius trava no rascunho: "Qual é a primeira frase?" Você escolhe:
   - "Se alguém ligar falando da bolsa, não é a gente."
   - "Seu telefone ficou visível de quarta à noite até hoje à tarde."
   - "Encontramos uma instabilidade e já resolvemos."
2. As três saem. Na terceira, Tainá pergunta: "Se fosse o seu telefone, você entendia?" Você pode trocar ou manter.
3. A semana acaba na mensagem do Otávio: "Onze acessos. Nove são nossos."
4. Semana 7, depois da mensagem da Bia sobre apagar a conta (`st_17_testes_seguranca.rpy:182`). Ligaram para a Rayane, "da GranaGo, sobre a bolsa".
   - Com a primeira frase: "Ela falou 'vocês avisaram que não ligam' e desligou na cara. Tô orgulhosa."
   - Com a segunda: "Ela desconfiou, mas ficou na dúvida. Me ligou antes de responder."
   - Com a terceira: "Ela já tinha falado o nome do banco quando estranhou. Desligou a tempo."
5. Otávio fecha: "Os dois acessos vieram do mesmo lugar, na quinta de manhã. Não dá para saber quem. Dá para dizer que aconteceu." Vinícius escreve a segunda mensagem com as pessoas em mente, não o app.

**Por que dá vontade.** A escolha parece pequena e volta com nome e voz. Faz querer saber o que as outras frases provocariam.

**Relação com o que foi decidido.** Segue G15: ninguém perde dinheiro e nenhum caminho castiga. Diferente do J06, em que Bia reage ao seu requisito. Aqui a frase alcança alguém fora da equipe.

**Personas (simulação).** Ganham Nando e Hugo. Marina pode querer o procedimento legal completo; uma frase basta, com revisão de quem entende de proteção de dados.

**Trabalho:** médio. Uma escolha salva e cerca de 15 falas. **Risco:** médio: tema de golpe e LGPD pede revisor competente, e as quatro falas da semana 7 não podem atrasar a cena de testes.

**Sem som e sem movimento.** Tudo é texto. **Onda.** 3A.

### Ideia 4. O combinado aparece na hora H

**Momento.** Escolha em `act4_arquitetura/scene_16_reuniao_gerenciamento.rpy:149-168`. Volta em `act5_implementacao/scene_20_deploy_final.rpy:168-211`, quando o sistema trava com mais de mil pacientes.

**Passo a passo.** O erro aparece. O som da sala baixa. Antes do menu, a equipe usa o que você combinou:
- **Reunião rápida diária.** Lucas: "Eu falei ontem de manhã que a lista estava lenta. Achei que era a minha máquina." Heitor já sabe onde olhar.
- **Documento de riscos.** Daiana abre a lista: "Linha sete. 'Muita gente cadastrada: ninguém testou.' A letra é sua, [player_name]."
- **Resolver quando aparecer.** Ninguém tem anotação. Três pessoas começam a falar juntas. Emily: "Um de cada vez. O que a gente sabe?" Leva mais tempo e também dá certo.

Depois vem a escolha atual, sem "Você ganhou o selo" no meio.

**Por que dá vontade.** Uma decisão que parecia pergunta de aula vira o jeito como a equipe se salva.

**Relação com o que foi decidido.** Combina com M06 e com G15. Não repete J11, que compara no fim; aqui a volta acontece dentro da cena.

**Personas (simulação).** Ganham Talita e Marina. Ivo talvez nem lembre da escolha; por isso a fala precisa citar o combinado.

**Trabalho:** pequeno. As escolhas já estão salvas; faltam três aberturas de poucas falas. **Risco:** baixo. A pista do servidor que reinicia (`scene_20:198`) continua valendo. **Sem som e sem movimento:** igual. **Onda.** 3B.

É a melhor relação entre ganho e esforço da lista. Só não está no topo porque age uma vez, em uma rota.

### Ideia 5. A brincadeira que virou objeto

**Momento e passo a passo**
- **Corporativo.** Kauã já manda imprimir "Patrimônio tombado" (`co_08:54-55`). Ele passa a perguntar: "O que eu escrevo na plaquinha?" Você escolhe: "Patrimônio tombado", "Era para trocar na semana seguinte" ou "Pergunte ao Jorge antes". A moldura fica na parede da semana 3 à 8. Na saída, Jorge para diante dela: "Eu pedi placa. Não pedi que ficasse bom."
- **Startup.** O brinde que você escolheu (`st_14:102-124`) aparece impresso no monitor da Lorena nas semanas 5 a 8. Na coxia, Vinícius pode usar a sua frase para respirar antes de entrar.
- **Saúde.** A "tela verdinha" que Nathalia pede rindo (`act2_levantamento/scene_6_entrevista_stakeholders.rpy:166`) volta na entrega: a faixa do topo é verde, com o aviso escrito em palavras. Ela: "Vocês fizeram a verdinha! E ainda escreveram o aviso do lado."

**Por que dá vontade.** Você entra numa sala e vê algo que só está ali por sua causa. É também o detalhe que se mostra a um amigo.

**Relação com o que foi decidido.** A lâmpada queimada que vira enfeite na mesa (`game/scripts/mechanics/epilogo_vivo.rpy:278-287`) prova que funciona. H08 cuida dos objetos do quarto; este cuida dos lugares de trabalho.

**Personas (simulação).** Ganham Ravi, Bia e Hugo. Lúcia não verá um papel pequeno: a primeira aparição precisa de fala e descrição.

**Trabalho:** médio. Três objetos de texto sobre fundos existentes, em cada plano em que a parede aparece. **Risco:** baixo; conferir se o papel acompanha a câmera. Sem redesenhar fundos. **Sem som e sem movimento:** igual. **Onda.** 3A, 3B, 3C.

### Ideia 6. O mesmo ônibus

**Momento.** Na Saúde, a equipe vai de ônibus ao Instituto às 14h do último dia (`act5_implementacao/scene_21_avaliacao_final.rpy:37-41`). Na Startup, a equipe vai de ônibus ao evento às 14h20 (`st_18:161-168`). Os dois na semana 8.

**Passo a passo**
1. **Quem joga a Saúde primeiro** vê, no fundo do ônibus, um grupo quieto em volta de um celular. No túnel, prendem a respiração. Depois alguém ri. Nenhum nome, nenhuma marca.
2. **Quem já terminou a Startup** vê a mesma cena mais de perto. Dá para ler a tela: "Café · R$ 5,00". Uma voz: "Um. Apareceu um." A pessoa sabe exatamente o que é.
3. **No sentido contrário,** quem terminou a Saúde encontra na Startup uma mulher com um caderno verde no colo, lendo baixinho: "Anota do jeito que a pessoa falou." É Emily, e o caderno é o da última manhã da Saúde (`intermissoes/saude/s08.rpy:24-46`).
4. O jogo não avisa, não conta e não dá prêmio.

**Por que dá vontade.** É o segredo que se conta a um amigo: "joga a outra e repara no ônibus".

**Relação com o que foi decidido.** Sem personagem novo (G03). Não usa "Da outra vez, você...", que não foi aprovada: ninguém no jogo lembra da outra partida; quem lembra é você. Diferente do J04, que pede duas rotas e compara as três empresas. A rota concluída já fica guardada (`game/logic/finais.rpy:290-311`).

**Personas (simulação).** Ganham Hugo e Ravi. Caio pode nunca ver, e não perde nada da história.

**Trabalho:** médio. Falta uma montagem com pessoas ao fundo do ônibus, feita com poses existentes, na sombra. **Risco:** médio. Os dias precisam bater: a Startup é numa quinta; a cena da Saúde não diz o dia. Se a montagem ficar ruim, use só vozes e reflexo no vidro. O Corporativo fica fora da primeira versão, porque não achei um encontro natural.

**Sem som e sem movimento.** A fala tem texto e a tela do celular tem descrição. **Onda.** 3E, depois da ideia 2.

---

## 4. Dois roteiros de um minuto

Falas novas, ainda não lidas em voz alta por ninguém nem gravadas. O tempo é estimativa minha.

### Roteiro A. A caneca (ideia 1, Startup, fim da semana 3)

**Onde.** Depois da grade de contatos, em `rota_startup/st_12_casa_sem3.rpy:86`, no lugar do cartão da linha 96.
**Imagem.** `quarto_noite_mesa`. Câmera fechando devagar no celular. **Luz.** Abajur apagado; só a tela. **Som.** Interruptor (`epilogo_interruptor`), música some, uma vibração (`cell_vibration`).

> *Sexta, oito e cinquenta da noite. Você já tinha virado o celular para baixo.*
>
> **Otávio (mensagem):** Boa noite. Achei o seu lanche no servidor.
>
> *Vem uma foto da tela dele. "19h40. Lanche. R$ 7,00." A linha de baixo não dá para ler: a caneca esmaltada está em cima.*
>
> **Você escolhe:**
> - "A caneca está tampando."
>   **Otávio:** Eu sei. Fui eu que pus.
> - "Fui eu que toquei duas vezes, né?"
>   **Otávio:** Era o que eu achava até as oito e meia.
> - "E o que tem embaixo?"
>   **Otávio:** Se eu contar, você imagina. Segunda você vê.
>
> **Otávio:** Segunda, dez horas. O Davi leva três celulares.
>
> **Otávio:** E às nove eu paro. É regra minha.
>
> *Às nove em ponto, ele sai do aplicativo.*

**Fecho.** A foto fica na tela, escura em volta. Silêncio. Embaixo: "Fim da Semana 3". Botão: "Continuar".

**Segunda, em `st_13:22`.** Otávio já está com a caneca na mão (`st_13:17`). Ele a tira da frente da tela: "Pronto. Pode olhar." Depois da bancada, uma linha responde à culpa: "Seu dedo tocou duas vezes, sim. Quem tinha que perceber era o servidor."

**Cuidados.** Quem já conversou com ele no tempo livre recebe "Lembra que eu não quis contar? Continuo não querendo." no lugar da primeira mensagem. A regra das nove é a história que ele conta na semana 7 (`intermissoes/startup/s07.rpy:33-35`). A foto pode ser uma tela do próprio jogo com um círculo escuro e descrição escrita; não precisa de pintura nova. O link do Rafa previsto para a mesma noite vem antes.

### Roteiro B. O túnel (ideia 2, Startup, semana 8)

**Onde.** `rota_startup/st_18_lancamento.rpy:161-168`.
**Imagem.** Corte de `transito_tarde` para `onibus_tarde`, por dentro. Câmera parada: a tensão vem de ninguém se mexer. **Som.** Motor (`bus`).

> *Quinta, 14h20. A equipe inteira no mesmo ônibus. Davi leva o celular da demo no colo, com as duas mãos.*
>
> **Vinícius:** "Boa tarde, eu sou o Vinícius." Ou "Boa tarde, meu nome é Vinícius"? Gente, qual dos dois?
>
> **Tainá:** O que sair primeiro.
>
> **Davi:** Pô. O túnel.

**Luz.** O ônibus escurece. **Som.** O motor fica abafado e a música para. Um instante sem texto; um toque avança.

> **Lorena:** Oxe. Ninguém vai lançar nada?
>
> **Davi:** Eu tô com as mãos ocupadas.
>
> *Lorena olha para você.*
>
> **Lorena:** Primeiro: café, cinco reais. Segundo: quem caiu nisso na primeira semana foi você.

**Você faz.** Seu celular abre na mesma tela da semana 1: "Café · R$ 5,00 · Quinta, 14h31". Você toca em **Salvar**. Aparece "sem sinal". O botão continua lá.

> - **Tocar de novo.**
>   **Lorena (baixinho):** Eu também ia.
> - **Esperar.**
>   *Você vira o celular para baixo. Dá para ouvir o ônibus inteiro rangendo.*

**Luz.** A tarde volta de uma vez. **Som.** O motor abre. A lista atualiza: **Café · R$ 5,00.** Uma linha. "Total de hoje: R$ 5,00."

> **Davi:** E aí?
>
> **Lorena:** Um.
>
> *Ninguém fala por um tempo.*
>
> **Otávio:** Veja bem...
>
> **Lorena:** Não estraga.
>
> **Vinícius:** Posso voltar a ficar nervoso?
>
> **Tainá:** Agora pode.

**Fecho.** Corte para a fachada da Aceleradora, como hoje.

**Cuidados.** O texto "sem sinal" e a hora seguem a tabela de versões de J01, C06 e C08. No avanço rápido, a cena vira duas linhas narradas, como já acontece em `st_03:154-155`. O foco do teclado começa em "Salvar" e vai para as duas opções. À noite, `st_18:445-448` pode encurtar: a pessoa acabou de viver o que a narração explica.

---

## 5. O que eu cortaria

| Corte | Prova | O que fica |
|---|---|---|
| Moral no fim da semana | 24 de 25 cartões | Fato (H10) ou última imagem |
| Placar do fim da semana | `mapa_screen.rpy:1094-1115` | Tudo no notebook |
| "Escolher é deixar algo de fora: é a mesma conta da capacidade no planejamento", repetida em todo resumo | `mapa_screen.rpy:1070` | Nada |
| Nota de maturidade na Saúde: "Deu X%. Nível..." | `act5_implementacao/scene_19_testes_seguranca.rpy:182-201` | Daiana diz o que falta testar. É nota, e a regra do dono é sem nota |
| "Você ganhou o selo" no meio do erro grave | `scene_20_deploy_final.rpy:179, 188, 195, 207` | A reação da equipe |
| "Resumo da codificação: Tempo gasto: X unidades" | `act5_implementacao/scene_18_codificacao_implementacao.rpy:187-193` | O cartão andando no quadro |
| Relatório depois do aplauso da Bia | `st_18_lancamento.rpy:361-382` | Mover para antes do palco ou para o painel |
| Relatório no fim da Saúde, lido em voz alta | `scene_21_avaliacao_final.rpy:128-153` | Uma frase da Emily; o resto no painel |
| Três cartões finais da Saúde que repetem a mesma ideia | `scene_21_avaliacao_final.rpy:182, 186, 192-194` | A foto e o ônibus |
| "Quem será que ainda está online?" toda semana | Seção 1 | O celular vibra quando alguém escreveu; nas outras noites, fica disponível sem convite |

**Ordem dos cortes.** Comece por nota, selos e placar: pouco trabalho e efeito em todas as partidas. Os relatórios finais alimentam o painel do projeto; confira os testes antes de mover.

**Não cortaria:** o incidente do Corporativo, os 212 telefones, os resumos da Nathalia e os três momentos curtos de fim de semana. São longos, mas têm tensão ou graça.

## 6. O que não vale a pena

- Gancho em toda semana, mesmo sem resposta. A pessoa aprende a não acreditar.
- Personagens que lembram da partida anterior. Quebra a história e já não foi aprovado.
- Som de suspense nos ganchos. O silêncio e uma vibração bastam.
- Porcentagem de "segredos encontrados". Transforma a ideia 6 em lista de tarefas.
- Mais mensagens no celular para segurar a pessoa. O limite de três por semana (C04) está certo; a mensagem do Otávio faz parte da cena.

## 7. O que falta conferir

- Ver na tela a tela do túnel sobre `onibus_tarde` e a montagem da ideia 6.
- Ler os dois roteiros em voz alta antes da onda 4 (voz).
- Confirmar o dia da semana da entrega da Saúde.
- Um revisor de proteção de dados para a ideia 3.
- Testar a ideia 1 com gente de verdade: parar no fim da semana 3 e perguntar "o que você acha que acontece agora?". Se a pessoa tiver um palpite, funcionou.

**Verificações desta avaliação:** leitura do roteiro das três rotas, busca pelas escolhas guardadas e medição dos trechos. Não rodei lint, testes nem o jogo, porque nada mudou.

**Dados:** `dados/trechos-sem-acao.json`, `dados/escolhas-guardadas.json`, `dados/ganchos-por-semana.json`, `dados/fundos-candidatos.jpg` (fundos existentes que olhei).
