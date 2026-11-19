# Protocolo de playtest com estreantes (frente G)

Preparado em 19/11/2026 para a versão 1.8.0-trilhas. Este documento descreve como conduzir as sessões. Ele não contém resultados: até esta data não houve participantes nem aparelhos físicos. [Plano, seção G](../../superpowers/plans/2026-11-19-evolucao-jogabilidade-campus-e-transicoes.md#g--playtest-de-orientação-e-valor-da-universidade) · [Comparação do campus](universidade.md#piloto-jogável-e-critério-para-expandir) · [Matriz de transições](transicoes.md)

Os três estados da oficina da Startup podem ser carregados na mesma fala de Davi. O guia identifica o pacote Windows, os arquivos e a condição preparada em cada slot. [Partidas do piloto](partidas-piloto.md)

## Estado da evidência

| Item | Situação em 19/11/2026 |
|---|---|
| Sessões com pessoas | 0 |
| Aparelhos físicos (Android, iPhone) | 0 |
| Toque | Somente emulação no Chromium, feita pela frente A. [Resultados](implementacao.md#da-tela-inicial-às-vagas-por-toque) |
| Comparação A/B do campus | Não iniciada |

**Condição para expandir pilotos.** Nenhum piloto posterior a G (telão do Demo Day, linha original/importada no Corporativo, decisão lembrada no epílogo, cartela de semana em outras semanas da Saúde) deve ser expandido com base em emulação, testes automáticos ou opinião da equipe. A expansão depende de sessões com pessoas registradas nas fichas abaixo. Atualize a tabela acima a cada sessão, só com contagens.

## Perguntas que a rodada responde

1. **Orientação.** Depois de um corte, a pessoa sabe dizer o que aconteceu, onde está, em que dia ou fase e qual é o próximo compromisso?
2. **Primeiro acesso por toque.** A pessoa começa, preenche o currículo e chega à escolha de vaga só com toques, sem bloqueio?
3. **Valor do campus.** Quem foi à aula reconhece e explica, na oficina, a consequência do que levou? Quem não foi continua tendo acesso à mesma oficina?
4. **Interface de retomada (frente H).** A pessoa encontra e carrega o próprio salvamento, relê a conversa de um contato indisponível e mantém a lista de destinos quando a escolheu?

## Rodadas

| Rodada | Quem | Objetivo | Referência proposta pelo plano |
|---|---|---|---|
| 0 · Ensaio | Equipe, sem participantes | Conferir builds, saves, roteiro e fichas. Gera apenas a lista de problemas do protocolo. | Nenhuma. Os registros do ensaio não contam como dados de jogadores. |
| 1 · Exploratória | 5 estreantes, pelo menos 2 no celular | Orientação, primeiro acesso e retomada | 4 de 5 situam cada corte crítico; 0 bloqueios por toque |
| 2 · Comparação do campus | 12 estreantes, 6 em A e 6 em B | Valor da aula na oficina | Expandir se pelo menos 4 de 6 em B mostrarem e explicarem o resultado sem ajuda, com resultado melhor que A e acesso preservado para quem faltou |

As referências servem à decisão editorial. Não são testes estatísticos. Registre sempre o denominador de cada condição.

**Estreante** é quem nunca jogou nenhuma versão de The Requirements Whisperer. Não inclua pessoas da equipe nem quem acompanhou o desenvolvimento.

## Builds e estados de partida

### Builds

Registre na ficha o SHA do commit e o tipo do build de cada sessão.

| Uso | Build |
|---|---|
| Rodada 1, computador | ZIP Windows gerado por `tools/build-windows.ps1` a partir do candidato |
| Rodada 1, celular | Pacote web do candidato (`tools/build-itch-web.py`), aberto no navegador do aparelho. Anotar navegador, versão do sistema e orientação. |
| Rodada 2, **A** | O candidato com `11aac65` e `9630e46` revertidos num branch temporário. Assim, A e B diferem apenas no piloto da frente D. Se a reversão não for limpa, usar o par `1094718` (A) e `9630e46` (B) e anotar que esse par ainda tem defeitos corrigidos depois, como o Esc que encerrava a noite no campus. |
| Rodada 2, **B** | O candidato, que inclui o piloto da frente D |

### Saves preparados

Prepare os saves no build A da rodada 2 e confira se cada um carrega também em B. Use um diretório de saves exclusivo por sessão e restaure a cópia original antes de cada participante. A própria partida pode ter saves automáticos de fim de semana com o nome “Semana N · Empresa”. Esses saves servem de atalho para chegar perto do ponto desejado. Ainda assim, cada save preparado precisa da conferência listada abaixo.

| ID | Rota e momento | Estado que precisa ser conferido |
|---|---|---|
| S-ORI-1 | Saúde, fim da semana 4, antes do novo dia da semana 5 | Corte sem cartela de dia. A primeira fala é “O novo dia começa”. |
| S-ORI-2 | Startup, semana 8, início da montagem do lançamento | O relógio se recolhe durante a montagem e volta na quarta ao meio-dia. |
| S-ORI-3 | Corporativo, semana 7, antes da central | Trabalho, local e hora mudam juntos. Serve de corte claro. |
| S-RET | Qualquer rota, num slot da página 1 com o nome “Semana N · Empresa” | O slot mostra data, hora e o nome da semana. |
| S-CAMPUS | Startup, semana 3, antes da noite de quinta, com aula reservada | A reserva aparece na agenda, ainda sem presença. |
| S-OF-AUS | Startup, chegada à oficina da semana 6, sem ter ido à aula de critério | Caderno sem a folha de critério. |
| S-OF-GUA | O mesmo ponto, com a folha de critério guardada e sem levar ao projeto | Caderno com a folha. Ideia não preparada. |
| S-OF-PRE | O mesmo ponto, com a ideia de critério levada ao projeto | Caderno com a folha. Ideia preparada para a oficina. |
| S-CHAT | Startup, cena com a mentora presente e uma conversa já trocada com ela pelo celular | Na lista de contatos, a mentora aparece como indisponível, com “Ver histórico”. |

Os mesmos IDs devem aparecer nas fichas. Registre também o nome do arquivo de cada save e seu SHA-256.

## Roteiro da sessão

Duração prevista de 45 a 60 minutos. Uma pessoa modera e outra anota. Se só houver uma pessoa, grave a tela mediante consentimento e preencha a ficha logo depois.

### Antes de começar

1. Leia o consentimento verbal da ficha e anote o código do participante. Não anote nome.
2. Configure o jogo na tela inicial: som ligado ou desligado, texto maior, movimento reduzido. Registre o que a pessoa escolheu ou pediu.
3. Diga: “Estamos testando o jogo, não você. Pense em voz alta. Se travar, me diga o que procuraria. Posso não responder de imediato.”

### Escada de ajuda

Registre o nível mais alto usado em cada tarefa. A pessoa só é contada como “sem ajuda” se ficar no nível 0.

| Nível | O que a moderação faz |
|---|---|
| 0 | Nada além do silêncio ou de “continue pensando em voz alta” |
| 1 | “O que você procuraria agora?” |
| 2 | Aponta a região da tela, sem nomear o controle |
| 3 | Indica o controle ou executa a ação |

### Trechos

O trecho T1 é sempre o primeiro. A ordem dos demais segue a tabela de ordens.

| Trecho | Estado inicial | Tarefa ou situação | Onde parar e o que perguntar |
|---|---|---|---|
| T1 · Primeiro acesso | Partida nova | “Comece um jogo e escolha uma vaga.” No celular, só toques. | Na escolha de vaga. Registre bloqueios, toques fora do alvo, uso do editor de nome e se o tratamento foi deixado vazio. |
| T2 · Orientação | S-ORI-1, S-ORI-2 e S-ORI-3, nesta ordem | Avançar normalmente | Depois da primeira fala após cada corte, antes de abrir o mapa: “Conte o que acabou de acontecer e o que você espera fazer agora.” Anote a resposta espontânea. Depois pergunte diretamente: dia ou período, lugar e próximo compromisso. Aceite “na semana seguinte” quando é tudo o que a história informa. Abrir o mapa para se localizar conta como recuperação. |
| T3 · Retomada | Menu principal, com S-RET na pasta de saves | “Volte para a partida da semana N.” | Quando a partida carregar. Registre se a pessoa achou o slot sem ajuda, se leu data e nome e se entendeu a confirmação de carregar. |
| T4 · Noite livre | S-CAMPUS | Escolha livre: “Faça o que quiser com esta noite.” Ir embora também vale. | Ao voltar do campus: “O que você espera conseguir fazer depois?” Registre a escolha espontânea antes de qualquer tarefa dirigida. |
| T5 · Celular e mapa | S-CHAT, depois um tempo livre com mapa | “Veja o que você conversou com a mentora.” Depois: “Mostre os lugares como lista, entre num lugar e volte.” | Registre se a pessoa achou “Ver histórico”, se tentou mandar mensagem e se a lista continuou ativa ao voltar. |

**Ordens da rodada 1.** T1 sempre primeiro. Depois alternar as três ordens: P01 T2-T3-T4-T5 · P02 T3-T4-T5-T2 · P03 T4-T5-T2-T3 · P04 repete a ordem de P01, e assim por diante.

### Comparação do campus (rodada 2)

1. **Alocação.** Antes da sessão, pergunte “Com que frequência você joga visual novels?” e responda com nunca, às vezes ou com frequência. Dentro de cada faixa, alterne A e B por ordem de chegada. Registre o grupo antes de iniciar.
2. **Escolha livre primeiro.** Comece em S-CAMPUS com a mesma instrução de T4. Anote quem escolhe espontaneamente o ciclo completo: ir à aula, guardar a folha e levar a ideia ao projeto.
3. **Estados equivalentes.** Para comparar presença e ausência sem depender da escolha anterior, cada pessoa joga a oficina a partir de um dos três saves. Distribua S-OF-PRE, S-OF-GUA e S-OF-AUS de forma que cada grupo tenha pelo menos dois S-OF-PRE e um S-OF-AUS. Na ficha, marque se a pessoa chegou à oficina por escolha livre ou por tarefa dirigida.
4. **Na oficina, sem pistas.** Observe se a pessoa reconhece a relação com a aula, executa o ensaio de exclusão por iniciativa própria e distingue a mensagem da tela do que aconteceu com o gasto e com o total.
5. **Depois da oficina.** Pergunte “O que ajudou você a chegar a essa conclusão?” e “Você gastaria outra noite nessa atividade? Por quê?”. A quem veio de S-OF-AUS, pergunte “Como você chegou à solução?”.
6. **Passagem contínua.** Em uma sessão por variante, jogar da noite de quinta da semana 3 até a oficina sem saltos, para verificar se o intervalo faz a pessoa esquecer a ideia. Registrar essas sessões à parte.

### Encerramento

Pergunte o que foi mais confuso e o que a pessoa faria de novo. Agradeça. Restaure os saves originais e apague a gravação se não houver consentimento para guardá-la.

## Simulação mobile antes dos aparelhos

Este roteiro serve para a rodada 0 enquanto não houver aparelhos. Ele confere o protocolo e os builds. Seus registros não substituem sessões com pessoas e devem levar a etiqueta **emulação**.

**Ambiente.** Chromium com emulação de toque. Use o perfil Pixel 7 em paisagem, 844 × 390 pixels CSS, e em retrato, 390 × 844. Use também o perfil de iPhone do Chromium, nas mesmas orientações. O jogo deve estar num iframe do tamanho da tela, como na página do itch.io. O WebKit do Windows não carregou o jogo (`AudioContext`), por isso Safari no iOS continua pendente. [Medição anterior](implementacao.md#da-tela-inicial-às-vagas-por-toque)

| Passo | Ação somente por toque | O que conferir |
|---|---|---|
| M1 | Tocar em “Começar”, coletar os objetos do quarto e abrir o currículo | Nenhum caractere é inserido sem querer. Os três tratamentos respondem a um toque no centro. |
| M2 | Abrir o editor de nome, digitar “João”, girar a tela, concluir. Repetir e cancelar. | O nome mostrado é “João” e o acento fica preservado. Cancelar mantém o valor anterior. |
| M3 | Avançar até a escolha de vaga e salvar no menu | O título da tela é “Salvar”. A página aparece como “Página 1”, o slot como “Espaço vazio” e a data no formato dd/mm/aaaa. |
| M4 | Voltar ao menu principal, tocar em “Carregar” e depois em “Automáticos” | A confirmação aparece em português, com os botões “Sim” e “Não”. O slot carregado leva ao ponto salvo. |
| M5 | Num tempo livre, tocar em “Ver como lista”, entrar num lugar e voltar | A lista continua ativa. O rodapé traz instruções de toque, sem citar Tab ou Backspace. |
| M6 | Em S-CHAT, abrir a mochila, depois o celular e tocar no cartão “Ver histórico” | A conversa abre sem campo de envio. Ao fechar, a hora e a afinidade são as mesmas. |
| M7 | Em S-CAMPUS, abrir e fechar o menu durante a noite | A reserva, os minutos e o local continuam iguais. |
| M8 | Com “Texto maior: sim”, repetir M3 e M5 | O texto cresce perceptivelmente e todos os botões de confirmação continuam alcançáveis. |

Registre para cada passo: aprovado, falhou ou não testado, com captura e build. Uma falha de emulação vira item a corrigir antes da rodada 1. Ela não é contada como bloqueio de jogador.

## Dados e privacidade

- Use códigos P01, P02… Não registre nome, e-mail, idade exata nem imagem do rosto.
- Fichas preenchidas e gravações ficam fora do repositório, numa pasta da equipe com acesso restrito. Apague as gravações depois de transcrever as falas, salvo autorização expressa.
- Só entram no repositório contagens por condição e falas literais anonimizadas, sem detalhes que identifiquem a pessoa.
- A pessoa pode parar a qualquer momento sem explicar o motivo. Registre “interrompeu” e não use os trechos não jogados.

## Ficha do participante

Copie este bloco para cada sessão. Deixe em branco o que não foi observado. Não preencha por inferência.

```text
FICHA DE SESSÃO · PLAYTEST G · 2026-11
Código: P__        Rodada: 0 / 1 / 2        Grupo (rodada 2): A / B
Data: __/__/____   Moderação: ______        Anotação: ______
Consentimento verbal lido e aceito: sim / não
Gravação de tela autorizada: sim / não

Familiaridade com visual novels: nunca / às vezes / com frequência
Plataforma: computador / celular físico / emulação
  Sistema e navegador (sem identificar o aparelho da pessoa): __________
  Orientação: paisagem / retrato / alternou
Build: commit ________  tipo: Windows / web
Preferências: som ligado / desligado · texto maior sim / não · movimento reduzido sim / não
Ordem dos trechos: ______________________

T1 · PRIMEIRO ACESSO
  Chegou à escolha de vaga: sim / não        Ajuda máxima (0-3): __
  Bloqueios por toque (descrever): ______________________
  Toques fora do alvo (contagem): __   Abriu o editor de nome: sim / não

T2 · ORIENTAÇÃO (repetir para cada corte)
  Corte: S-ORI-1 / S-ORI-2 / S-ORI-3
  Resposta espontânea (literal): ______________________
  Após pergunta direta:
    dia ou período: certo / parcial / errado / não sabe
    lugar: certo / parcial / errado / não sabe
    próximo compromisso: certo / parcial / errado / não sabe
  Abriu o mapa para se localizar: sim / não

T3 · RETOMADA
  Encontrou o slot: sim / não     Ajuda máxima (0-3): __
  Citou data ou nome da semana ao escolher: sim / não
  Entendeu a confirmação de carregar: sim / não / hesitou

T4 · NOITE LIVRE
  Escolha espontânea: aula / grupo / outro lugar / foi embora / outro: ____
  Ciclo completo espontâneo (aula, folha guardada, levada ao projeto): sim / não
  Resposta a "O que você espera conseguir fazer depois?" (literal): ____

T5 · CELULAR E MAPA
  Achou "Ver histórico": sim / não    Ajuda máxima (0-3): __
  Tentou enviar mensagem a contato indisponível: sim / não
  Lista mantida ao voltar do interior: sim / não / não usou a lista

OFICINA (rodada 2)
  Save: S-OF-PRE / S-OF-GUA / S-OF-AUS     Chegada: escolha livre / tarefa dirigida
  Relacionou com a aula sem pista: sim / não / não se aplica
  Executou o ensaio por iniciativa própria: sim / não
  Mostrou o resultado (gasto e total): sim / não     Explicou o resultado: sim / não
  Ajuda máxima (0-3): __
  "O que ajudou você a chegar a essa conclusão?" (literal): ____
  "Você gastaria outra noite nessa atividade? Por quê?" (literal): ____
  Para S-OF-AUS, "Como você chegou à solução?" (literal): ____

ENCERRAMENTO
  Mais confuso (literal): ____
  Interrompeu a sessão: não / sim, no trecho ____
Observações da moderação (fatos, não interpretações): ____
```

## Consolidação

Ao final de cada rodada, preencha uma tabela por pergunta com o número de pessoas que atenderam ao critério e o denominador de cada condição. Para a comparação do campus, separe A e B, os três saves da oficina e a forma de chegada (escolha livre ou tarefa dirigida). Anote quantas pessoas escolheram o ciclo completo por conta própria. Se houver poucas visitas livres, registre os resultados da tarefa dirigida como tal. Cite falas literais anonimizadas ao lado dos números. Os resultados entram no [relatório de implementação](implementacao.md), com a data e os SHAs dos builds. A tabela “Estado da evidência” também precisa ser atualizada.
