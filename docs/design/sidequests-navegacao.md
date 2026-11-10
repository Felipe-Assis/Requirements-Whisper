# Navegação e objetos: estado atual e proposta visual

Revisão de 10/11/2026 no worktree `propostas-visuais-nov10`. Este documento descreve o código atual e orienta os mockups. Não adiciona salas, botões ou interações ao jogo.

## Resposta direta

Já é possível entrar num ambiente, trocar diretamente para outras salas abertas do mesmo prédio e voltar ao mapa. O jogador não precisa encerrar o tempo livre para sair de uma sala. Refeitórios existem nas rotas Saúde e Corporativo; o bandejão da Startup é outro lugar da cidade. A exploração de objetos também existe, em sete ambientes definidos, com cliques e uma alternativa por lista de botões.

O jogo usa telas e transições entre ambientes. Não há caminhada livre do personagem, seleção livre de qualquer andar nem interação com todos os móveis da ilustração. Um botão dedicado chamado “Sair do prédio” e objetos examináveis no refeitório seriam propostas novas.

## Controles que já funcionam

| Onde | Controle atual | Resultado |
| --- | --- | --- |
| Mapa, painel de uma sala | **Entrar e explorar** | Visita a sala, sem executar automaticamente conversa, estudo ou outra atividade. Verifica acesso e saldo para o trajeto. |
| Interior | **Outras salas · sem gastar minutos** | Lista as salas abertas com o mesmo `lugar`. Troca diretamente de sala; a atual fica desabilitada. |
| Interior | **Mapa da cidade · Esc**, Esc ou Backspace | Retorna ao mapa durante o mesmo bloco de tempo livre. |
| Interior ou mapa | **Encerrar o tempo livre** | Encerra o bloco e mostra o retorno para casa. Não significa apenas sair do prédio. |
| Interior com exploração disponível, ou quarto | **Objetos desta sala** | Abre a inspeção do ambiente atual, preservando o local. |
| Inspeção | Clique no objeto ou **Examinar** na lista | Seleciona um objeto real da configuração da sala. A lista oferece alternativa ao clique na imagem. |
| Inspeção | **Voltar à sala · Esc** | Fecha a inspeção e retorna ao mesmo ambiente. Se a folha ampliada estiver aberta, Esc fecha primeiro a folha. |

Fontes: [tela do interior](../../game/scripts/mechanics/mundo_rotina.rpy), [entrada pelo mapa](../../game/scripts/mechanics/mapa_screen.rpy), [fluxo de visitas e saídas](../../game/scripts/mechanics/intermissao_fluxo.rpy), [telas de objetos](../../game/scripts/mechanics/interiores_exploracao.rpy). Pontos centrais: `im_interior`, `im_painel_conteudo`, `im_visitar`, `im_intermissao.local` e `interior_exploracao_entrada`.

## Salas e prédios atuais

As conexões abaixo representam a lista direta de salas, não corredores já desenhados. A disponibilidade depende da semana, do bloco, dos fechamentos e da rota. As pessoas seguem suas agendas; entrar numa sala não garante encontrar alguém.

| Rota | Salas com o mesmo prédio | Acessos que exigem atenção |
| --- | --- | --- |
| Saúde · ByeByeFumo | Prédio do projeto: refeitório no térreo; café/copa no 2º; mesa da equipe e reuniões no 3º; servidores no subsolo, a partir da semana 6. | O ambulatório fica em outro `lugar`, o Instituto; abre na semana 2. A praça também é outro local. |
| Startup · GranaGo | Casarão: mesa e sala de vidro no 2º andar; terraço. A mesa aberta do café público também usa `casarao`. | O Café da esquina tem `lugar` próprio: não aparece como sala interna do Casarão. Há uma exceção de trajeto de zero minutos entre os dois. O bandejão fica na universidade, abre na semana 2 e não é uma sala do Casarão. O auditório privado da aceleradora abre na semana 6. |
| Corporativo · Compasso | Torre Vértice: café térreo; refeitório 2º; central 3º; baia 12º; arquivo subsolo; CAB 15º a partir da semana 5; servidores subsolo a partir da semana 7. O café público também pertence à torre. | Parque do Aterro é externo, a partir da semana 2. A subestação permanece restrita; um balão de pessoa distante não libera a visita. |

Fontes: [Saúde](../../game/data/intermissoes_saude.rpy), [Startup](../../game/data/intermissoes_startup.rpy), [Corporativo](../../game/data/intermissoes_corporativo.rpy), [cálculo de salas abertas](../../game/logic/mundo_rotina.rpy), [trajetos e exceções](../../game/data/mapa_cidade.rpy).

Também já existem espaços públicos comuns às três rotas: entrada do Instituto, mesa aberta do Casarão, café público da Torre e oficina aberta da Aceleradora a partir da semana 2. A ação de conhecer o espaço público custa 15 minutos, além do eventual trajeto; a oficina custa 45 minutos e 1 de energia. Esses acessos não concedem salas privadas, pessoas ou materiais de outra rota. A oficina pública e o auditório privado da Startup têm identificadores e condições distintos. Fonte: [cidade aberta](../../game/data/cidade_aberta.rpy).

## Tempo, entrada e retorno

`im_salas_predio` filtra os POIs abertos com o mesmo `lugar` do ambiente atual. `im_trajeto` atribui zero minuto a esse deslocamento interno, podendo usar dissolução, escada ou elevador como transição. Não se cobra uma atividade só por entrar. Para outro lugar, a visita verifica e paga o trajeto; a atividade escolhida tem custo separado. Abrir o mapa e examinar objetos não são atividades remuneradas com progresso.

Mesmo chegando ao destino com zero minuto, o jogador continua no interior e mantém as saídas para mapa ou encerramento. O retorno visual para casa após encerrar não desconta tempo adicional nem adianta o relógio. Fontes: [regras de deslocamento](../../game/logic/intermissao.rpy), [visitas e retorno](../../game/scripts/mechanics/intermissao_fluxo.rpy).

## Objetos examináveis atuais

| Ambiente | Objetos configurados |
| --- | --- |
| Ambulatório | Fonte de observação, bloco e garrafa |
| Sala de vidro da GranaGo | Fonte de observação, bloco e caneta |
| Central do Compasso | Fonte de observação, bloco e garrafa |
| Quarto | Bloco e garrafa |
| Sala de estudo da faculdade | Mural, bloco e garrafa |
| Café/copa | Garrafa, bloco e caneta |
| Casa de Joice · mesa de criação | Caderno de esboços de Joice, referências de cores e garrafa |

As fontes do projeto exigem a observação correspondente. Bloco, garrafa e caneta dependem da posse ou do estado real do item. Não são novos exemplares distribuídos a cada sala. Beber mantém a garrafa na mochila; reabastecer altera seu estado. Emprestar a caneta a retira da mochila e devolver a recupera uma vez, com a pessoa presente. Guardar notas não conclui entrevista, teste ou entrega e não permite repetir recompensas.

A casa de Joice exige convite, conhecimento da personagem e presença dela. O caderno continua sendo dela: olhar os estudos não o coloca na mochila. Para encher sua própria garrafa, é necessário pedir água. Joice acompanha a criação e a visita; esses objetos não a transformam numa aplicadora de provas.

Fontes: [configuração das sete salas e posições](../../game/data/interiores_exploracao.rpy), [acesso, posse e estado](../../game/logic/interiores_exploracao.rpy), [apresentação e retorno](../../game/scripts/mechanics/interiores_exploracao.rpy). O comentário inicial e o nome de um teste ainda dizem “seis”; a configuração efetiva inclui `joice_casa` como sétimo ambiente.

**Limite atual:** `refeitorio` e `bandejao` não estão em `INTERIOR_SALAS`. Ter um fundo de refeitório, conversa ou descanso não significa que bandejas, cardápios e mesas já sejam clicáveis.

## Orientação para a proposta visual

1. Mostrar a passagem **mapa → painel do lugar → entrar → sala → objetos → voltar à mesma sala** como comportamento existente.
2. Mostrar a lista de salas do prédio e o retorno ao mapa como controles existentes. Um novo rótulo **Sair do prédio**, porta clicável ou painel de elevador deve receber selo **Proposta · não implementada**.
3. Diferenciar **sair para a cidade** de **encerrar o tempo livre**. O primeiro mantém a sessão; o segundo encerra o bloco e retorna para casa.
4. Nos mockups de novos interiores, marcar os pontos clicáveis propostos. Não sugerir que toda a arte é interativa. Uma futura bandeja ou cardápio do refeitório precisa de dados e ações próprios.
5. Biblioteca, feira de bairro e cineclube são locais propostos neste pacote visual. As imagens de conceito não os incluem automaticamente no mapa runtime.
6. Na mochila, mostrar o estado real dos itens e um caminho de retorno para a tela de origem. Reutilizar os estados de posse e empréstimo; o mockup não comprova uma nova interface implementada.

## Verificação nesta revisão

Foram executados **37 testes Python, todos aprovados**, em 10/11/2026:

```powershell
$env:PYTHONPATH = (Resolve-Path -LiteralPath 'tools').Path
python -B -m unittest tools.test_world_routine tools.test_interiores_exploracao tools.test_cidade_aberta
```

Eles verificam abertura e agrupamento de salas, custo interno zero, custo externo, limites de tempo/energia, acesso público e privado, objetos existentes, presença, convite, posse, notas e repetição. Fontes: [rotina](../../tools/test_world_routine.py), [objetos](../../tools/test_interiores_exploracao.py), [cidade pública](../../tools/test_cidade_aberta.py).

As suítes SDK existentes também descrevem troca de sala sem mapa/custo, chegada com saldo exato, saídas com fonte normal e grande, rolagem por teclado, retorno da inspeção e estado dos itens. Foram lidas como evidência da intenção e cobertura existentes; **não foram reexecutadas nesta revisão de propostas**. Fontes: [SDK rotina](../../game/tests/mundo_rotina.rpy), [SDK objetos](../../game/tests/interiores_exploracao.rpy).
