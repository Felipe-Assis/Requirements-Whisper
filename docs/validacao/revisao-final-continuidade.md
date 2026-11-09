# Revisão final de continuidade

Revisão independente em 9 de novembro de 2026, comparando o estado de trabalho com `76dda90`. Foram lidos os diffs e os trechos de contexto do fluxo principal, das três rotas, intermissões, agenda e finais; os módulos novos de entrega e avaliação e suas telas foram lidos diretamente. Nenhum runtime foi alterado nesta rodada. Inglês e a conversa de Joice ficaram fora deste recorte.

## Resultado e evidência

Não foi confirmado novo defeito P1/P2 reproduzível de abertura apagada, rota inacessível, nota técnica concedida pela amizade, perda de decisão, recompensa duplicada ou retrocesso de relógio nos caminhos inspecionados. Isso não equivale a aprovação irrestrita de todos os ramos ou de saves reais entre versões.

- A cadeia de chamadas anteriores permanece, na mesma ordem e com os mesmos nomes de retorno: 30 chamadas em `script.rpy`, 29 em `rota_startup.rpy` e 30 em `rota_corporativo.rpy`. A apresentação de Joice é acrescentada antes das vagas; o encaminhamento por `chosen_job` e a chamada de abertura continuam presentes.
- As noites novas ficam nas semanas declaradas e respeitam as exceções do roteiro. A chegada no mesmo dia usa o horário atual se ele já passou de 18h30. Chamadas com `mesmo_dia=False` representam outra noite, com cartão de dia, não uma tentativa de conservar um relógio contínuo entre dias. Foram conferidas as cenas adjacentes das semanas 2–4 e suas marcações de horário.
- A migração copia os registros legados, preserva ações, custos e amizade e mantém o agregado semanal. Pagamento e recompensa têm guardas contra repetição; o bloco principal encerra o fim de semana uma vez. Reservar não registra presença e liberar uma reserva não apaga o acordo anterior.
- A entrega é uma cópia deliberada da bancada. Editar ou repetir ensaios não reescreve a cópia publicada nem o primeiro ensaio. A avaliação distingue ausência, pendência, evidência desatualizada e falha crítica. Relações com a equipe não entram no cálculo técnico. Sem demonstração, o resultado compatível é `None`, com texto próprio.
- As três conclusões técnicas consultam a avaliação da cópia. O final da Startup conserva o relato de uso do app anterior e explicita que ele é separado da demonstração da oficina; essa distinção não autoriza tratar a oficina pendente como aprovada. O epílogo mostra entrega, aprendizagem e relações separadamente.
- A primeira decisão continua registrada em `aprendizagem`. Os testes conferem que a correção posterior não converte uma tentativa com orientação em acerto inicial.

Comando executado nesta rodada:

```text
python -B -m unittest tools.test_entrega_projeto tools.test_agenda_semanal tools.test_world_routine tools.test_desfecho_saude -v
Ran 43 tests — OK
```

Foram feitas também verificações Python isoladas, reutilizando as fixtures existentes, sem criar arquivos ou executar o SDK: nas três rotas, leitura de avaliação, aprendizagem e documento não alterou o estado; remover os resultados da cópia deixou o status pendente e preservou o histórico anterior. Um registro legado em curso, com ação e amizade existentes, foi migrado e agregado sem alterar minutos disponíveis, relógio, energia ou ação. A comparação de chamadas com a base verificou a preservação da ordem, mas não executa os diálogos.

## Limites para o fechamento

Não foi executado SDK por este revisor. Os testes de estado e a leitura das telas não comprovam save/load de uma partida produzida no executável antigo, pilha de chamadas após atualização, foco por teclado ou ausência de bloqueio em cada menu. Foram lidas as fixtures SDK de agenda e avaliação, inclusive save/load; a execução e as capturas pertencem ao coordenador.

O maior limite residual é a migração real entre versões: a revisão simulou dados antigos em Python, mas não carregou aqui um save da base no meio de uma ação paga, na passagem de semana ou no painel final. A passagem de semana tem chamadas nomeadas preservadas e inicialização explícita para o novo calendário; confirmar esse comportamento no motor continua sendo evidência diferente da revisão estática. Não há bug confirmado a corrigir por essa observação.

Não foram alterados hashes do contrato de preservação. Os hashes abaixo delimitam os arquivos inspecionados; não são autorização automática para aceitar toda mudança posterior nesses arquivos. A análise de arquivos preexistentes concentrou-se nos diffs e nos caminhos relacionados ao escopo, não em uma auditoria linha por linha de todo o jogo.

## Fontes inspecionadas

SHA-256 do conteúdo integral no fechamento desta revisão:

```text
bf6c45faa90e89882cab89d5bb788b5c2c1932dfd9c9e3b00decfd3dcd0c2951  game/script.rpy
ef09b326cd3412d8b3c8a32e955032319d3038bbd85ffc897c02a58701a77418  game/logic/intermissao.rpy
7f9e4ad4f972caa1400706a2a37409fbaf3c15f55599065039da38f3d6b84bdf  game/logic/agenda_semanal.rpy
9752dfe85293bbef40cb76739f4a4572f06a2110655ca23ad6df1e614b419410  game/scripts/mechanics/agenda_semanal.rpy
82826f23df981de5eec65b872897e01cdbd3179a8ddc5ea61ed50dbe704a2431  game/logic/entrega_projeto.rpy
4a33835d74715109b258f352424feadc803ce8193a899e2f92951730d7e60054  game/logic/avaliacao_projeto.rpy
5437883473f3f69d532962766395a276fd2379847fd16f57ec4f8696c31607ae  game/scripts/mechanics/entrega_projeto.rpy
b20c0ca9c5258900ce7a79c46126f54fdc5ae8f4827bd816c155c3d60f9b4df4  game/scripts/mechanics/intermissao_fluxo.rpy
b95bb2ba6f642e18769bde202da5c16138beab5b0a95256d971a5d70415ae309  game/story/rota_startup/rota_startup.rpy
6b448a5816915148338787ea19fdefdb78c5bec411f1425ab4f58ff7a9da750c  game/story/rota_corporativo/rota_corporativo.rpy
a7c6917e5268d352594dc87b13e3ad8b0ecc2cb9bf936c3ea98dfab5b3269730  game/story/act1_descoberta/scene_1_quarto.rpy
35922aeb15cc3e82759e991a2f95fe1ba8c6994316c08c916dba22236d39f299  game/story/act5_implementacao/scene_21_avaliacao_final.rpy
36e48bffd18e523da9d0ab002dbcd4546b4b7ec45e863caa8deb36312f0fe1ed  game/story/rota_startup/st_18_lancamento.rpy
fd4ff201ec9c99950987590a6043aa2ed2fa55a10ce8c5d10986c440b32ba928  game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy
8ab7634842ce492a1236d4b2e733742ec82bd93e6641aeeaf78930203be4fb68  game/story/epilogue/scene_epilogo_conquistas_final.rpy
c47040929e2487e9efe7705a6c2aa1e7b2cb2ab3db1941f4ef898a82940f1743  game/story/rota_startup/estado_startup.rpy
9e693144bcaac341a12d3e4a87dd91326fe9731ac3342c76de2fb13b3c935ab5  game/story/rota_corporativo/estado_corporativo.rpy
510690ea238368a1dc45e0fae15d447c9de3a0eb80d948fba44fbe5ce8d7f5ee  game/data/routes.rpy
```
