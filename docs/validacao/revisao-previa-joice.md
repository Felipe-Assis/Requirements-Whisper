# Revisão da prévia compartilhada com Joice

Data: 2026-11-09. Revisão dos fontes atuais de prévia, encontros, memória do chat, correspondência e microaulas. Sem executar o SDK nesta revisão. A única alteração de runtime autorizada após o diagnóstico foi a prioridade de assunto em `joice_chat_resposta`.

## Achado P2 corrigido: pergunta sobre a interface desviava para o mapa

Em `game/logic/joice.rpy`, o ramo de localização procurava `onde` e `encontr` antes de procurar `interface`, `tela`, `design` e `visual`. Com uma prévia já compartilhada, as perguntas abaixo ignoravam a revisão guardada:

- “Onde vejo o total na interface que te mostrei?”
- “Como encontro a resposta na tela?”

Antes: ambas recebiam “Dá uma olhada no mapa quando tiver um intervalo…”, mesmo com a memória disponível. Depois: ambas retomam o comentário da revisão efetivamente compartilhada. O ramo explícito de interface agora é verificado antes do ramo de localização. “Onde você está?” e “Onde te encontro?” continuam retornando a orientação de encontro. Sem prévia compartilhada, uma pergunta sobre a tela convida a mostrá-la, sem inventar revisão ou feedback.

Dois testes de regressão foram adicionados em `tools/test_joice.py`. Antes da mudança, falharam nas três perguntas que combinam localização e interface, incluindo o caso sem memória. Depois da correção, `python -m unittest tools.test_joice_previa tools.test_joice tools.test_universidade` passou nos **35 testes**. A fixture carrega as funções reais de memória e confirmação; não substitui o comentário por uma resposta simulada. O SDK da rodada global fica com o coordenador.

## P3 pendente: “agora” também oferece uma entrega anterior

Em `game/story/joice.rpy`, `joice_compartilhar_projeto` oferece “Mostrar como a interface está agora”. Há um caminho legítimo em que `joice_previa_disponivel` usa a cópia entregue: na rota Startup, publicar a revisão e depois abrir uma confirmação de exclusão deixa uma operação pendente; o candidato retorna `None`, e a prévia usa a entrega anterior.

O cabeçalho e a memória identificam corretamente essa origem; não há troca de estado nem perda de dados. O texto do menu é que promete uma atualidade que esse caminho não garante. Sugestão pequena: “Mostrar uma cópia da interface”, mantendo a origem e revisão já exibidas na tela. O caso Python `test_operacao_pendente_usa_entrega_com_origem_explicita` cobre o comportamento correto dos dados.

## Estado, privacidade e saves

Não foi encontrada outra falha funcional reproduzível neste recorte. A análise confirmou:

- A prévia copia a bancada disponível ou uma entrega existente. Abrir a tela, calcular o comentário ou cancelar não inicializa oficinas, publica revisão, executa ensaio ou altera aprendizagem, relógio, energia e amizade.
- Só a confirmação guarda memória. A cópia e a memória usam `deepcopy`; alterações posteriores na bancada e alterações feitas no objeto devolvido pelo leitor não reescrevem o recorte lembrado.
- A rota da prévia precisa ser a rota atual. Chat e notebook leem a memória da rota atual; o teste de mudança de rota não encontra a revisão anterior. Os fatos textuais do estágio também exigem compartilhamento explícito.
- Saúde compartilha presença ou ausência dos campos, não seus valores. Startup compartilha IDs conhecidos e valores numéricos da amostra. Corporativo compartilha IDs conhecidos, estado público, presença de solução e quantidade de eventos; exclui nomes, motivo livre, descrição da solução e notas internas.
- Joice usa `assistant_id=None`; o envio do chat segue o caminho local antes do POST. O histórico da conversa e as cópias continuam no save.
- Os estados são `default` salváveis. Os testes Python verificam isolamento das cópias e serialização da memória. O teste SDK já existente cobre save/load com a prévia aberta, mas não foi executado por esta revisão independente; essa evidência pertence à rodada do coordenador.

Não foram tratados como bugs cenários que exigem editar manualmente o save ou chamar helpers com payload fabricado fora dos fluxos do jogo.

## Aula, aplicação e caderno

A integração atende ao requisito didático inspecionado. As três folhas trabalham hierarquia/feedback, critério observável e capacidade/prazo. Concluir exige modo, ideia e interação; registra a primeira ideia por tema e rota como extra opcional. Repetir não regrava a primeira ocorrência. O extra não entra em `registros_contagem()` nem em `aprendizagem`.

Abrir a nota ou preparar apoio não registra aplicação. A aplicação exige uma operação real posterior: ensaio de cadastro em Saúde; mudança de composição ou ensaio de exclusão em Startup; operação ou ensaio no Farol; conferência do planejamento para capacidade nas três rotas. O primeiro resultado é conservado, inclusive quando falhou. A nota diz que esse acompanhamento não certifica a revisão atual. Mostrar uma prévia para Joice não chama esses hooks e não duplica pontuação.

## Apresentação

A tela revisada pelo coordenador já usa o retrato fixo do contato, convite curto para observar a interface, origem/revisão persistidas e uma linha sobre demonstração, privacidade e não publicação. Saúde usa labels e caixas para os campos; Corporativo usa cards e badge textual de estado. Os controles continuam sendo de observar, mostrar ou voltar, sem sugerir que a cópia permite editar dados ou testar o produto.

Essa leitura dos fontes não substitui a captura em fonte normal/maior, a navegação por teclado nem a verificação de save/load no motor. Essas verificações permanecem na rodada SDK do coordenador.
