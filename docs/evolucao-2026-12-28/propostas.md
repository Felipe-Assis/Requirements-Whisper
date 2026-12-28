# Propostas de evolução

28/12/2026 · versão 1.8.2 (`23a2d497`). Nada aqui foi implementado. Fatos e esforços conferidos por revisão independente (`achados/revisao-das-propostas.md`). As falas de personas vêm de **simulações por IA**, não de pesquisa com jogadores. "Efeito" é hipótese até alguém de carne e osso jogar. Esforço: P (ajuste local), M (mais de uma cena ou tela), G (roteiro, bancada e avaliação juntos). Exemplos são cenas ilustrativas, a revisar por quem escreve o jogo.

**A ideia central.** O jogo já tem mundo, arte, vozes e uma bancada séria. Falta o jogador sentir que *o que ele pensou* muda alguma coisa: hoje dá para acertar sem ler, o texto que ele escreve quase não volta, e a versão que ele entrega não chega a ninguém.

## As três mais fortes

### 1. Acertar precisa exigir leitura (P para uma rota, M para todas)
- **Hoje:** em 67 menus com uma só resposta adequada, ela é a mais longa em 56 (84%; 57 se contado o texto como aparece na tela). Na Startup, é a primeira em 22 de 26. O piloto, clicando sempre na primeira, acertou sem apoio 28 de 36 decisões. Em 78 dos 148 menus de ensino, a revisão depois do erro é um botão só.
- **Proposta:** (a) alternar a posição e igualar o tamanho das respostas; (b) trocar o botão único por uma segunda pergunta de verdade nos momentos que importam.
- **Exemplo:** você pergunta a Bia "modo escuro ou medalhas?". Ela escolhe medalhas. Tainá: "Agora a gente sabe do que ela gosta. E o que aconteceu no ônibus?". Você escolhe entre três novas perguntas.
- **Por quê:** é a base das outras; sem isso, as decisões e a letra medem pouco.
- **Risco:** embaralhar às cegas quebra menus cuja ordem faz sentido ("nenhuma das anteriores", cronologia) e o histórico. Preferir reordenar à mão ou marcar os que podem variar.
- **Como saber:** repetir o piloto "sempre a primeira" e "sempre a mais longa": nas perguntas de três opções, ambos devem cair para perto de um terço. Preservar identificadores, primeira tentativa e a volta de fala.
- **Quem pediu:** Nando, Ivo, parecer Astra (2), medidas da coordenação.

### 2. O que você escreve volta para te cobrar (M)
- **Hoje:** Tainá promete levar o seu texto para Bia (`st_11_inspecao.rpy:176`) e, passada a conversa de casa na mesma semana 3, nada mais usa o texto na história (o notebook o guarda); na Saúde, o mesmo com a Dra. Nathalia (`scene_12_especificacao_requisitos.rpy:257`).
- **Proposta:** semanas depois, a pessoa volta com um caso concreto. O jogo mostra o seu critério ao lado e você diz se ele cobre, contradiz ou não fala do caso, e pode reescrever. O jogo continua sem julgar texto livre.
- **Exemplo:** Bia corrige R$ 45 para R$ 4,50. Total antes: R$ 100. Você prevê R$ 59,50, R$ 104,50 ou R$ 100 e confere se o seu critério pegaria um total congelado.
- **Por quê:** é a única hora em que o jogador produz algo próprio. A literatura aponta que poucos jogos treinam especificação e validação.
- **Risco:** alongar a cena; manter uma única retomada por rota.
- **Como saber:** pedir a pessoas reais que contem, no fim, o que escreveram e se mudariam algo.
- **Quem pediu:** Nando, Marina, parecer Astra (3).

### 3. A sua versão vai para a rua (G)
- **Hoje:** na Startup, a versão escolhida na bancada só muda falas e o resumo; liberação e pico acontecem antes do painel (`st_18_lancamento.rpy:16-171` e `:314-370`). Na Saúde, a história diz que o sistema está no ar mesmo sem demonstração. A separação entre demonstração e app publicado é intencional; a proposta muda essa decisão.
- **Proposta:** na semana 8, a versão que você entregou roda com gente usando, em pequena escala, e você reage.
- **Exemplo:** GranaGo libera para 10%. Se a versão ainda apaga antes de confirmar, Bia escreve: "cancelei e o almoço sumiu". Você desliga a novidade, corrige na hora ou segura e avisa. Na Saúde, é o balcão da Sônia. No Compasso, o telefone toca: "por que fecharam o meu?".
- **Por quê:** transforma teste, versão e implantação em consequência visível; foi pedido de forma independente por três personas, uma por rota.
- **Risco:** punir quem errou. Todo caminho precisa terminar bem, com história diferente. Começar por uma rota (GranaGo, que já tem liberação por etapas).
- **Como saber:** duas partidas com versões diferentes devem ter cenas diferentes; pessoas devem conseguir dizer por quê.
- **Quem pediu:** Ivo, Talita, Denise, Marina.

## As outras

### 4. "Onde a gente estava?" (P, depois M)
- **Hoje:** carregar mostra data e imagem, mas não o assunto; o nome do save só muda no fim da semana (`intermissao.rpy:1241`). A Agenda já mostra semana, motivo e próxima oportunidade, mas não a tarefa de trabalho em aberto. Uma semana tem de 12 a 23 minutos só de leitura (estimativa).
- **Proposta:** nome do save com semana, cena e assunto; bloco "Esta semana" no topo da Agenda; depois, um recado no celular ao voltar após dias.
- **Exemplo:** Kauã: "Semana 3, histórias e critérios. Ficou em aberto quando um chamado conta como reaberto." Você responde "me lembra", "já sei" ou "abrir a agenda".
- **Risco:** revelar algo de outra partida; usar só dados do próprio save.
- **Como saber:** reabrir um save após dias e dizer a próxima tarefa em menos de 30 segundos.
- **Quem pediu:** Caio, auditoria Sol.

### 5. Comece resolvendo um problema (M)
- **Hoje:** a chegada da Startup tem 40 falas seguidas (675 palavras) sem escolha e, logo depois, mais 30. Na Saúde, a primeira reunião já tem escolhas e explica alguns termos na fala, mas junta muitos em pouco tempo (CI/CD, Cypress, pipeline).
- **Proposta:** antes da reunião, um caso jogável de dois minutos que depois serve de fio para explicar cada fase. E uma resposta do jogador no meio da apresentação de Vinícius.
- **Exemplo:** o telefone da recepção toca: "Perdi tudo de novo". Você escolhe o que perguntar e aponta na tela onde o cadastro sumiu. Na reunião, Emily: "Onde isso teria sido evitado?".
- **Risco:** antecipar a oficina da semana 6; manter o caso curto e sem solução técnica.
- **Como saber:** estreantes dizem, em dez minutos, o que o jogo pede deles.
- **Quem pediu:** Bia, auditoria Sol.

### 6. A bancada responde às suas perguntas (P, depois M)
- **Hoje:** quem não viu a pista do CPF só confirma a regra aceitando a solução inteira (`game/logic/oficina_saude.rpy:144-154`). No Compasso, a regra é de 72 horas, mas só um dos três chamados segue essa regra, fixo em 72 (`oficina_farol.rpy:30,45`).
- **Proposta:** separar "perguntar à clínica" de "aplicar exemplo"; deixar testar 71, 72 e 73 horas; dizer sempre o que falta e o que precisa ser repetido.
- **Exemplo:** você marca 71 horas, prevê "não fecha", executa e lê no histórico a hora e o autor.
- **Risco:** mais botões numa tela já cheia; fazer junto da proposta 7.
- **Como saber:** quem consulta a clínica ainda precisa ordenar e testar por conta própria.
- **Quem pediu:** Talita, Denise, Ivo, parecer Astra (1 e 8).

### 7. Um só rosto para a interface (G no todo, M por etapa)
- **Hoje:** três visuais convivem (painel escuro, papel claro, padrão do Ren'Py); 455 cores e 31 tamanhos de letra escritos direto nas telas; foco nos menus com contraste 1,37:1; "Texto maior" amplia falas, escolhas e a lista do mapa, mas não os menus do sistema, salvar, rodapé e os rótulos do mapa.
- **Proposta:** poucas cores com nome, cinco tamanhos de letra que respeitam Texto maior, foco com borda e marca em tudo, Preferências e Carregar vestidos como o caderno do jogo, e a bancada em um passo por vez.
- **Risco:** mudança espalhada; fazer tela a tela, começando por Preferências, Carregar e bancadas.
- **Como saber:** percorrer tudo só com teclado e Texto maior, sem se perder.
- **Quem pediu:** Lúcia, Talita, Ivo, crítica de design.

### 8. Um sábado, dois pedidos (M, com arte)
- **Hoje:** Danilo, Bento e Guto só aparecem em histórias opcionais (Danilo: 122 falas em 3 arquivos). Poucas escolhas fecham outra coisa.
- **Proposta:** dois amigos precisam de você na mesma hora. Você escolhe; o outro conta depois como foi, sem mágoa. Cena e foto diferentes.
- **Exemplo:** Danilo precisa de alguém no jogo no Aterro; Guto, na cozinha da República. No fim, cada um lembra quem apareceu.
- **Risco:** sensação de perda; o outro lado precisa contar algo bom, não cobrar.
- **Como saber:** pessoas querem rever o sábado que não viram.
- **Quem pediu:** Ravi, auditoria Sol; alinhado ao equilíbrio do elenco já combinado.

### 9. Palavra que se toca (P, depois M)
- **Hoje:** alguns termos são explicados na fala e há um glossário opcional, mas não dá para consultar uma palavra no momento em que ela aparece.
- **Proposta:** o termo fica marcado; um toque mostra uma frase do próprio colega e guarda no notebook. Já existe destaque de nomes e lugares para servir de base.
- **Exemplo:** Lucas diz "CI/CD". Toque: "É um robô que testa e publica para mim".
- **Risco:** texto poluído; no máximo um ou dois termos por fala, e opção para desligar.
- **Como saber:** estreantes explicam três termos depois da reunião.
- **Quem pediu:** Bia.

### 10. Folha para a aula (M)
- **Hoje:** não há como o aluno entregar o que fez; a letra mistura até 30 pontos de convivência com 70 de trabalho.
- **Proposta:** um resumo gerado pelo aluno, sem amizade nem letra: casos, entrega, decisões com ou sem apoio e, se ele quiser, seus textos. Depois, três pontos de partida para uma aula de 50 minutos.
- **Exemplo:** "GranaGo: cancelar aprovado na revisão 2; entrevista com apoio; requisito em duas versões".
- **Risco:** virar nota automática. A folha diz que não certifica domínio. Começar em papel, com uma professora de verdade.
- **Como saber:** duas docentes leem a mesma folha e apontam a mesma evidência.
- **Quem pediu:** Marina, parecer Astra (7), auditoria Sol.

### 11. Suas viradas e a carta do estágio anterior (M)
- **Hoje:** a retrospectiva cita algumas evidências, mas não diz qual escolha pesou; o portal não mostra rota já feita. Só cerca de 8% do texto da campanha se repete entre rotas, mas o jogador não sabe disso.
- **Proposta:** três linhas no resultado (escolha, efeito, o que faltou); marca de rota feita no portal; e uma cena opcional em que alguém do estágio anterior escreve.
- **Exemplo:** na semana 5 da GranaGo, Emily pede sua opinião sobre uma mudança no ByeByeFumo.
- **Risco:** inventar causa; mostrar só efeitos que o jogo de fato calcula.
- **Como saber:** a pessoa aponta uma escolha que mudou a partida e diz se jogaria outra rota.
- **Quem pediu:** Hugo.

### 12. Próximo passo e onde está cada pessoa (P para favores, M para contatos)
- **Hoje:** a etapa do favor aceito mostra título e "pendente · semanas X a Y", sem lugar nem pessoa (`favores_mundo.rpy:544-555`); o contato cinza diz só "Indisponível agora".
- **Proposta:** lugar, pessoa e quando, usando o que o mapa já sabe.
- **Exemplo:** "Cozinha da República, com Lia, a partir da semana 4". "Vinícius está em reunião no casarão."
- **Risco:** entregar surpresa; esconder nos favores marcados como surpresa.
- **Como saber:** a pessoa diz aonde ir sem abrir três telas.
- **Quem pediu:** Ravi.

## Defeitos encontrados (não são propostas)

| # | Defeito | Onde |
|---|---|---|
| D1 | Sem entrega, Joseph diz "Os 0 casos de cadastro" | `game/logic/evolucao_saude.rpy:120-121`; visto em captura |
| D2 | O painel da Saúde conta 18 decisões e o desfecho, 21 | `game/logic/avaliacao_projeto.rpy:80` contra `game/logic/finais.rpy:33`; visto em captura |
| D3 | "Conferir este plano" aparece cortado, metade fora do painel, no quadro usado por Saúde e Corporativo (a Startup usa outro); conferir em partida | `game/scripts/mechanics/learning_activities.rpy:579-700`; visto em captura |
| D4 | O Ren'Py salva a cada escolha (`config.autosave_on_choice`, ligado por padrão), e esses salvamentos dividem os 10 espaços com os marcos de semana; dez gravações novas apagam o marco | `game/logic/autosave_marcos.rpy:6`; padrão do Ren'Py |
| D5 | Emily manda olhar a energia, que ainda não está na tela | `game/logic/intermissao.rpy:488`; visto em captura |
| D6 | Menu "Aceitar este favor" sem dizer qual | `game/story/favores/00_comum.rpy:204`; visto em captura |
| D7 | GranaGo: os três casos passam e o botão segue "Guardar pendente"; o texto da bancada pede a versão anterior, mas nada junto ao botão diz que é isso que falta | `game/logic/oficina_trocado.rpy:129-135,172-180` |
| D8 | O convite da Saúde dá o Instituto como prédio do projeto; o mapa separa os dois lugares | `game/scripts/mechanics/portal_vagas.rpy:49`; `game/data/mapa_cidade.rpy:51` |
| D9 | A orientação do Compasso manda conferir um prazo que não aparece | `game/scripts/mechanics/learning_activities.rpy:27` |
| D10 | Aba atual do notebook não é anunciada na leitura em voz | `game/scripts/mechanics/notebook_screen.rpy:244-256` |
| D11 | Cabeçalho do celular com texto de sistema | `game/logic/chat_contexto.rpy:61` |
| D12 | Protótipo da GranaGo mostra total de R$ 100,00, mas os quatro gastos somam R$ 33,80 | `game/images/artifacts/st_app_gastos.png`; `st_16_codificacao.rpy:34-38` |

Capturas dos defeitos: [zero casos](capturas/zero-casos.jpg), [21 decisões](capturas/decisoes-21.jpg), [botão cortado](capturas/plano.jpg) e [menu longo](capturas/menu-longo.jpg).

## Ordem que eu seguiria

1. **Defeitos e a parte (a) da proposta 1, começando pela Startup**, com os itens P das propostas 4, 6 e 12.
2. **Playtest curto com 3 a 5 pessoas** (o protocolo já existe em `docs/validacao/revisao-jogo-2026-11-19/playtest.md` e nunca foi usado).
3. **Propostas 2 e 5**, na Startup.
4. **Proposta 3 só na GranaGo**, como piloto. Se funcionar, Saúde e Corporativo.

**Suposição mais arriscada:** que o jogador quer ver a consequência do que construiu, e não só seguir a história. O playtest do passo 2 responde isso antes do investimento grande.

## Guardadas para depois

Defender a mudança no comitê com o ensaio como prova (Astra 5) · Custo concreto da semana de Otávio (Astra 6) · Negociar a exceção da RN-07 (Astra 4) · Grampear falas no notebook (Lúcia) · Ler em página única (Lúcia) · Item extra na mochila (Bia) · Dias até o semestre (Ivo) · "E se...?" vira caso novo (Denise) · Semana em episódios com tempo estimado (Caio).

## Descartadas

Tornar a visita à recepção obrigatória · Baixar a energia para criar drama · Usar a letra como nota · Embaralhar todos os menus por código sem revisar.
