# Fichas de voz

São **69 fichas**. Os **48 IDs** dos TSVs estão cobertos, com **5.572** entradas no recorte da rodada 8. O roteiro atual tem **5.672** ocorrências de fala e **583** trechos com falantes.
Há **21** fichas além dos TSVs, incluindo a Vó das ligações aprovadas. **53** têm referência e **16** precisam de uma. No fim da rodada 9, **50** pessoas têm a gravação matriz no [blueprint](../../vozes/blueprint/README.md); faltam 19 figurantes, com 49 falas.

O [JSON](fichas-de-voz.json) guarda o ID, a direção em inglês para gerar cada voz, as falas de exemplo, os dados da referência e os pares por pessoa.

## Elenco por rota

A coluna de falas conta ocorrências no roteiro atual, incluindo alternativas de menu e falas de personagem marcadas como mensagem ou enquete. A contagem do recorte da rodada 8 está no campo `numero_de_falas_tsv` do JSON. A Vó está no roteiro aprovado de ligações e tem zero falas no jogo atual.

### Saúde

| Pessoa | Papel | Idade | Falas no roteiro | Referência |
|---|---|---:|---:|---|
| César | Testes da clínica. | 27–39 (proposta) | 149 | Sim |
| Dona Célia | Paciente que precisa achar o que ficou escondido na interface. | 62 | 18 | Sim |
| Dra. Michelle | Médica que pede integração e negocia prioridades com a equipe. | 48–54 (estimativa) | 79 | Sim |
| Dra. Nathalia | Médica que ouve Seu Ivo e acompanha a rotina da recepção. | 32–44 (proposta) | 139 | Sim |
| Emily | Requisitos da equipe de saúde. | 29–39 (proposta) | 206 | Sim |
| Heitor | Modelagem e banco de dados. | 32–45 (proposta) | 50 | Sim |
| Joseph | Programação da clínica. | 28–40 (proposta) | 157 | Sim |
| Lucas | Trabalha com IA e procura parceria para experimentar ideias. | 24–34 (proposta) | 80 | Sim |
| Mateus | Segurança. | 32–45 (proposta) | 113 | Sim |
| Paciente da consulta refeita | Paciente cuja consulta precisa recomeçar. | 30–59 (proposta) | 1 | Falta |
| Paciente na fila | Paciente que reclama da ordem da fila. | 30–59 (proposta) | 1 | Falta |
| Paciente sem documento | Paciente que esqueceu o documento. | 30–59 (proposta) | 2 | Sim |
| Robert | Coordena prazos da equipe de saúde e explica as contas usadas pelas médicas. | 37–49 (proposta) | 83 | Sim |
| Seu Ivo | Paciente que conta à médica sobre o luto e a volta ao cigarro. | 63–75 (estimativa) | 15 | Sim |
| Sônia | Atende no balcão e tenta resolver a falta de documento do paciente. | 36–49 (proposta) | 38 | Sim |

### Startup

| Pessoa | Papel | Idade | Falas no roteiro | Referência |
|---|---|---:|---:|---|
| Atendente do casarão | Atende no casarão da GranaGo. | 22–44 (proposta) | 1 | Sim |
| Bia | Estudante que usa o aplicativo e apresenta as colegas a Lorena. | 20 | 122 | Sim |
| Davi | Desenvolve o aplicativo. | 24 | 257 | Sim |
| Joana | Participa do Clube e cobra identificação dos botões. | 19–28 (proposta) | 20 | Sim |
| Lorena | Organiza testes com calouros e o Clube das Testers. | 30 | 273 | Sim |
| Otávio | Líder técnico da GranaGo. | 50 | 239 | Sim |
| Rayane | Faz entregas de bicicleta e testa no próprio celular antigo. | 19–29 (proposta) | 30 | Sim |
| Tainá | Mentora na GranaGo. | 33 | 260 | Sim |
| Vinícius | CEO da GranaGo. | 36 | 189 | Sim |
| Ítalo | Calouro que interpreta o sinal de mais como depósito. | 18–23 (estimativa) | 18 | Sim |

### Corporativo

| Pessoa | Papel | Idade | Falas no roteiro | Referência |
|---|---|---:|---:|---|
| Edson | Solicitante que acompanha a VPN pelo celular e cobra retorno de Rosângela. | 42 (estimativa) | 96 | Sim |
| Gerente do notebook | Gerente que liga pelo notebook. | 34–55 (proposta) | 1 | Falta |
| Ingrid | Confere permissões e histórico do Compasso com Kauã. | 34 (estimativa) | 257 | Sim |
| Jorge | Conhece o legado e lembra como Neusa validava mudanças. | 61 (estimativa) | 328 | Sim |
| Kauã | Implementa mudanças e leva evidências a Ingrid. | 24 | 275 | Sim |
| Neusa | Atende chamados e precisa dos modelos de impressora. | 52–62 (estimativa) | 7 | Sim |
| Paulo | Atendente jovem da central do Grupo Vértice. | 20–30 (estimativa) | 5 | Falta |
| Rosângela | Supervisiona o atendimento. | 54 (estimativa) | 141 | Sim |
| Solicitante da impressora | Pessoa que liga pela demanda da impressora. | 25–55 (proposta) | 1 | Falta |
| Solicitante da terceira ligação | Pessoa que liga para cobrar andamento. | 25–55 (proposta) | 1 | Falta |
| Supervisor da noite | Representa o turno que vai usar o Compasso de madrugada. | 34–50 (proposta) | 6 | Sim |
| Valéria | Mentora do Compasso. | 46 (estimativa) | 257 | Sim |

### Compartilhado pelas três rotas

| Pessoa | Papel | Idade | Falas no roteiro | Referência |
|---|---|---:|---:|---|
| Aline | Organiza a oficina de sábado e discute a divisão das tarefas. | 23–34 (proposta) | 37 | Sim |
| Aluna da biblioteca | Aluna que citou um livro inexistente. | 18–28 (proposta) | 5 | Falta |
| Antônio | Recebe gente nova e tenta esclarecer as vagas no mural com [player_name]. | 27–42 (proposta) | 37 | Sim |
| Atendente da secretaria | Funcionária que verifica o aviso de matrícula. | 25–50 (proposta) | 1 | Falta |
| Bento | Cuida de animais. | 29–43 (proposta) | 109 | Sim |
| Bibliotecário | Ajuda a encontrar fontes na biblioteca. | 30–55 (proposta) | 3 | Falta |
| Celina | Projeta o filme de Rita e precisa acertar com Seu Ademar a versão anunciada. | 52–63 (estimativa) | 37 | Sim |
| Colega da optativa | Estuda com [player_name] e perdeu a explicação. | 18–26 (proposta) | 4 | Sim |
| Colega do pudim | Colega de turma que apresenta o Rachaí. | 18–29 (proposta) | 8 | Falta |
| Daiana | Qualidade na saúde. | 32–45 (proposta) | 90 | Sim |
| Danilo Moura | Lida com inscrições e pagamento das camisas. | 24–36 (proposta) | 122 | Falta |
| Dona Nair | Recebe visitantes entre objetos usados e combina devoluções. | 67–74 (estimativa) | 36 | Sim |
| Dora | Organiza a mostra com Iara e cuida das peças molhadas. | 52–63 (estimativa) | 17 | Sim |
| Estudante do aviso | Estudante que quase segue um aviso falso. | 18–28 (proposta) | 3 | Falta |
| Guto | Convida gente para comer e esbarra na divisão de tarefas e nas contas, quase sempre na frente de Lia. | 23–33 (proposta) | 152 | Sim |
| Helena Duarte | Professora que organiza a atividade na Maré. | 40–55 (proposta) | 72 | Sim |
| Iara | Fotografa a passagem do dia e discute a montagem com Dora. | 24–37 (proposta) | 29 | Sim |
| Joice | Amiga de [player_name] nas três rotas. | 29 | 666 | Sim |
| Lia | Organiza a cozinha e descobre o que Guto prometeu aos convidados. | 23–35 (proposta) | 62 | Sim |
| Nara | Ilustradora na banca. | 24–36 (proposta) | 33 | Sim |
| Nina | Experimenta roupa e mostra a Joice onde o tecido puxa. | 20–29 (proposta) | 32 | Sim |
| Pessoa no corredor | Avisa quem fotografa que não quer aparecer. | 20–44 (proposta) | 1 | Sim |
| Pessoa no fundo | Questiona uma marca durante a apresentação. | 20–50 (proposta) | 1 | Sim |
| Rafa | Divide a casa com [player_name]. | 21–30 (proposta) | 70 | Sim |
| Renato Nakamura | Confere datas, tabela e desempates do torneio com Tomás. | 24–36 (proposta) | 43 | Falta |
| Seu Ademar | Convidado do cineclube. | 67–75 (estimativa) | 18 | Sim |
| Sérgio | Atende na loja e precisa manter o catálogo de peças únicas. | 35–52 (proposta) | 31 | Sim |
| Tomás Azevedo | Organiza reserva e horários do campeonato com Danilo e Renato. | 24–35 (proposta) | 30 | Falta |
| Visitante da mostra inicial | Pessoa que visita a mostra dos guarda-chuvas. | 20–50 (proposta) | 4 | Sim |
| Visitante do concurso | Pessoa que vê os desenhos de Joice. | 20–50 (proposta) | 3 | Falta |
| Visitante do varal | Pessoa que visita o varal de fotos. | 22–50 (proposta) | 1 | Falta |
| Vó | Avó de quem joga, ouvida nas ligações aprovadas da rodada 8. | 65–80 (estimativa) | 0 | Sim |

## Mais de 50 anos

| Pessoa | Idade para a voz | Base |
|---|---:|---|
| Celina | 52–63 (estimativa) | A direção da rodada pede que soe mais velha; a faixa é proposta. Confirmar com o dono. `docs/evolucao-2026-12-28/achados/rodada-8/voz.md:57` |
| Dona Célia | 62 | A especificação da cena diz 62. `docs/design/intermissoes-saude.md:573` |
| Dona Nair | 67–74 (estimativa) | A direção de arte indica cerca de 70. `docs/arte/convivencia-2026-11-14/sprites-tarefas.json:170` |
| Dora | 52–63 (estimativa) | A direção da rodada pede que soe mais velha; a faixa é proposta. Confirmar com o dono. `docs/evolucao-2026-12-28/achados/rodada-8/voz.md:57` |
| Jorge | 61 (estimativa) | Idade aparente indicada na ficha de arte. `docs/rotas/corporativo-assets.json:27` |
| Neusa | 52–62 (estimativa) | A rodada pede mais idade; a continuidade revista situa quase vinte anos de atendimento. Confirmar com o dono. `docs/evolucao-2026-12-28/achados/rodada-8/voz.md:57` |
| Rosângela | 54 (estimativa) | Idade aparente indicada na ficha de arte. `docs/rotas/corporativo-assets.json:62` |
| Seu Ademar | 67–75 (estimativa) | A direção de arte indica cerca de 70. `docs/arte/convivencia-2026-11-14/sprites-tarefas.json:87` |
| Seu Ivo | 63–75 (estimativa) | A direção da arte descreve homem idoso. `docs/arte/retratos-contatos-2026-11-14/lote-a/tarefas.json:24` |
| Vó | 65–80 (estimativa) | Avó de quem estagia; a direção pede que soe idosa. A faixa é proposta. `docs/evolucao-2026-12-28/achados/rodada-8/ligacoes.md:629` |

Michelle tem direção por volta de 50, com faixa de 48 a 54. Otávio tem 50 na ficha de arte. As faixas em aberto de Helena, Sérgio, Bibliotecário e Gerente do notebook permitem testar vozes acima de 50 se o dono definir a idade.

## Sem referência de voz

- Aluna da biblioteca (`aluna_biblioteca`)
- Atendente da secretaria (`atendente_secretaria`)
- Bibliotecário (`bibliotecario`)
- Colega do pudim (`colega_pudim`)
- Danilo Moura (`copa_danilo`)
- Estudante do aviso (`estudante_aviso`)
- Gerente do notebook (`gerente_notebook`)
- Paciente da consulta refeita (`paciente_retorno`)
- Paciente na fila (`paciente_fila`)
- Paulo (`paulo`)
- Renato Nakamura (`copa_renato`)
- Solicitante da impressora (`solicitante_impressora`)
- Solicitante da terceira ligação (`solicitante_terceira_ligacao`)
- Tomás Azevedo (`copa_tomas`)
- Visitante do concurso (`visitante_concurso`)
- Visitante do varal (`visitante_varal`)

A Vó tem a primeira referência aprovada na rodada 8. A ficha de Michelle aponta a nova K e conserva o registro anterior. O colega da optativa usa a referência `colega_optativa`.

## Os 25 pares de mesmo gênero que mais dividem cena

Cada par conta uma vez por trecho em que as duas pessoas falam. O trecho é delimitado por arquivo, label e mudança de fundo (`scene bg`). A leitura estática reúne alternativas no mesmo trecho e deixa de fora as mensagens digitadas e a presença sem fala. Em caso de empate, a ordem é pelo ID.

| Ordem | Par | Cenas |
|---:|---|---:|
| 1 | Kauã e Jorge | 26 |
| 2 | Lucas e Joseph | 22 |
| 3 | Davi e Otávio | 20 |
| 4 | Joseph e César | 18 |
| 5 | Valéria e Ingrid | 17 |
| 6 | Tainá e Lorena | 17 |
| 7 | Lucas e César | 16 |
| 8 | Daiana e Emily | 13 |
| 9 | Lucas e Heitor | 9 |
| 10 | Joseph e Heitor | 9 |
| 11 | Heitor e César | 8 |
| 12 | Lia e Joice | 8 |
| 13 | Vinícius e Otávio | 8 |
| 14 | Bia e Lorena | 8 |
| 15 | Mateus e César | 7 |
| 16 | Vinícius e Davi | 7 |
| 17 | Bia e Rayane | 7 |
| 18 | Ingrid e Rosângela | 6 |
| 19 | Lucas e Mateus | 6 |
| 20 | Joseph e Robert | 6 |
| 21 | Valéria e Rosângela | 5 |
| 22 | Danilo Moura e Renato Nakamura | 5 |
| 23 | Danilo Moura e Tomás Azevedo | 5 |
| 24 | Renato Nakamura e Tomás Azevedo | 5 |
| 25 | Lucas e Robert | 5 |

Michelle e Nathalia também pedem comparação direta por causa da semelhança que o dono ouviu.

## Divergências e decisões de casting

- Kauã tem 24 anos na história: tinha 16 quando fez a agenda e se passaram oito. Os 26 da arte são só aparência. `docs/rotas/corporativo-assets.json:39`, `game/story/rota_corporativo/evolucao_kaua.rpy:15`
- Neusa tem doze anos de central no roteiro, mas já dava aval a testes no começo do SGC. A revisão aprovada troca por quase vinte anos de atendimento. A idade dela continua em aberto. `game/story/rota_corporativo/co_04_preparacao.rpy:91`, `game/story/rota_corporativo/co_07_cafe.rpy:47`, `docs/evolucao-2026-12-28/achados/rodada-8/incoerencias.md:25`
- Vinícius pergunta “Se recebesse bolsa, ia usar?”. O dono confirmou que o estágio é pago. A fala revista precisa refletir a bolsa na gravação. `game/story/rota_startup/st_16b_duas_noites.rpy:49`, `docs/evolucao-2026-12-28/votos.md:227`, `docs/evolucao-2026-12-28/achados/rodada-8/ligacoes.md:705`
- A pasta de Michelle guarda a referência anterior. O dono preferiu a voz nova K com uma entrega mais calma. Para testar o contraste, Michelle fica mais grave e pausada e Nathalia mais clara e conversada. `docs/evolucao-2026-12-28/achados/rodada-8/voz.md:43`, `docs/evolucao-2026-12-28/votos.md:246`
- Nair, Neusa, Dora, Celina e Jorge soaram jovens no teste da rodada 8. As medidas da rodada estimam a idade percebida das candidatas. Para o casting, usar as fontes de idade das fichas e conferir as faixas propostas de ouvido. `docs/evolucao-2026-12-28/achados/rodada-8/voz.md:57`, `docs/evolucao-2026-12-28/votos.md:247`
- O dono recusou as vozes anteriores da Vó por soarem jovens. A primeira da rodada 8 foi aprovada, com pedido de mais afeto e entonação nas perguntas. `docs/evolucao-2026-12-28/votos.md:219`, `docs/evolucao-2026-12-28/votos.md:262`, `docs/evolucao-2026-12-28/votos.md:263`
- O identificador favor_malu pertence a Antônio. Conservar o ID para procurar a referência e o nome Antônio para a voz e os créditos. `game/data/favores_historias.rpy:5`, `docs/personagens.md:26`
- O dono ouviu diferença de timbre entre as duas falas votadas de Edson. Usar a mesma referência e comparar as duas tomadas antes de fixar os parâmetros de produção. `docs/evolucao-2026-12-28/votos.md:240`, `docs/evolucao-2026-12-28/votos.md:243`

## Amostra de favor

A conferência da Copa do Aterro tem **nove falas seguidas de três pessoas**, todas sem referência. Use o caminho da inscrição por ordem de pedidos completos. Renato passa da conferência seca para uma imitação breve de narrador esportivo. Tomás devolve a brincadeira enquanto organiza o campo. Danilo dá o caso de teste em tom mais firme. O trecho permite comparar timbres e ritmos em conversa e em reação, sem depender de gritos.

| Linha | Pessoa | Fala |
|---:|---|---|
| 128 | Danilo Moura | Eu chamaria de teste. |
| 130 | Renato Nakamura | Esse nome explica melhor o que vou fazer. |
| 133 | Danilo Moura | Testei receber um pedido no papel. Ficou com comprovante e horário como os outros. Quero ver o que acontece quando falta uma pessoa no elenco. |
| 137 | Tomás Azevedo | Preenchi a primeira linha e usei como modelo da segunda. |
| 139 | Renato Nakamura | Clonou o horário junto. |
| 141 | Tomás Azevedo | O campo, infelizmente, não veio junto. |
| 145 | Renato Nakamura | Duas partidas entram em campo! O gramado pede demissão! |
| 146 | Tomás Azevedo | Pode narrar meu time. Só não narra quando eu chutar para fora. |
| 147 | Renato Nakamura | Aí você está cortando quase todo meu material. |

Fonte da amostra `game/story/favores/16_campeonato.rpy:128–147`. A linha 135 é do outro ramo.

## Dúvidas de fato para o dono

- Confirmar as idades de Neusa, Dora, Celina e Vó. As faixas propostas já permitem testar vozes maduras. Confirmar também se Michelle fica com a direção “por volta de 50”.
- Confirmar a origem de Jorge e Mateus, que foi adiada. “Égua” e “oxe” são marcas no diálogo de Bia e Lorena. A origem de Dona Nair está escrita e seu sotaque segue em aberto.
- Confirmar se algum “Paciente”, “Visitante” ou “Atendente” reaparece com o mesmo papel em outra cena. As fichas dão IDs de trabalho às ocorrências em ambientes distintos. Falas únicas têm um exemplo ou dois trechos da mesma fala, conforme o texto disponível.
- Definir se menus da pessoa jogadora, narração e bolhas digitadas do portfólio também vão ter voz. Caio só aparece como remetente e o robô escreve suas respostas. Tia Neide recebe a fala de Jorge e a cena dá a ela bipes. `docs/roteiros/favores/21-pagina-joice.md:73`, `docs/evolucao-2026-12-28/achados/rodada-8/ligacoes.md:435`

## Conferência

O script conferiu **198 referências de arquivo e linha**. validou as citações de fala. conferiu a amostra e testou a simetria dos pares. Foram lidas **4.564** entradas distintas de revisão em JSONL e **5.572** linhas dos TSVs tiveram correspondência inequívoca no roteiro atual. Os exemplos revisados guardam a linha do JSONL e a linha da fala original.

Verificação dos 48 IDs a partir da raiz do repositório, em PowerShell.

```powershell
@'
import csv,json; from pathlib import Path; b=Path("docs/evolucao-2026-12-28/achados"); ids={r[2] for p in (b/"rodada-8/falas").glob("*.tsv") for r in csv.reader(p.read_text(encoding="utf-8-sig").splitlines(),delimiter=chr(9))}; fichas=json.loads((b/"rodada-9/fichas-de-voz.json").read_text(encoding="utf-8"))["fichas"]; faltam=ids-fichas.keys(); assert len(ids)==48 and not faltam, sorted(faltam); print(len(ids),len(fichas))
'@ | py -3 -
```

Modelo e esforço solicitados e configurados no brief do Orca **gpt-6.2-sol / medium**. Pesquisa local, sem geração ou avaliação auditiva de áudio.
