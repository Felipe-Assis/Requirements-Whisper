> Estado atualizado: QA localizada concluída; veja [qa-documentos.md](qa-documentos.md). O texto abaixo conserva a entrega pré-QA.

# Seis prioridades didáticas — implementação para teste

Código implementado nesta rodada, ainda sem lint, captura ou teste no motor. Janela SDK será solicitada separadamente. Este registro não promove CGs recebidas a integração ou aprovação.

| Prioridade | Implementação | Fonte e limite |
|---|---|---|
| BBF-1 | Ficha antes/revisada na scene_12, consulta no notebook e retomada na scene_19 | saude_reg_inspecao libera consulta; aprendizagem conserva primeira análise, inclusive ausência em saves antigos; casos propostos não são casos executados |
| BBF-2 | Consulta de ligações depois do quadro da scene_17 e no notebook | rast_quadros guarda seleção e lacuna; não altera ligação, pontuação ou retrospectivamente acerto; retomada existente na scene_19 preservada |
| GG-1 | Kanban explicita capacidade e definição de pronto; Tainá retoma cartões exatos | planejamentos seleciona; st_reg_metricas libera definição; evidência da oficina continua limitada à revisão/amostra atual |
| GG-2 | Ficha de coorte após acordo e no lançamento; notebook persistente | st_reg_metricas não depende de acerto inicial; marcador específico st_metricas_apresentadas só após fala com 41%→57% e 312 estudantes; 22%/30 dias separado |
| CO-1 | Regra de 72h e linha de eventos na consulta existente, após resolução e reabertura | co_farol identifica revisão/patch/amostra; eventos continuam no chamado; snapshot de entrega separado |
| CO-2 | Caminho da requisição após arquitetura e consulta após rastreabilidade | co_reg_transicao libera referência; critérios só aparecem após quadro concluído; nenhuma declaração de teste executado inferida da ligação |

Telas reaproveitam notebook, produto_assinatura, styles de cada produto e viewport com teclado/rolagem. Consultas não adicionam minutos, energia ou recompensa. Nenhum asset de imagem/áudio foi editado por esta frente.

## Verificações executadas

`python -m unittest tools.test_mainquest_documentos tools.test_catalog_occurrences`: 12 testes passaram (7 de documentos + 5 do catálogo). Houve falha inicial esperada pela ausência das consultas, e teste adicional falhou ao detectar inferência indevida sobre primeira análise ausente; implementação agora explicita dado não registrado. Os testes executam as funções Python reais e dados de rastreabilidade, fora do SDK; não comprovam renderização nem comportamento Ren’Py.

`git diff --check`: passou; apenas avisos de normalização LF/CRLF nos arquivos já sujeitos à configuração Git.

Suite `game/tests/mainquest_documentos.rpy` preparada, desabilitada por padrão: seis combinações rota/texto, retorno e ausência de efeitos, notebook, marco de lançamento com save/load e quatro cenários de lacuna. Executar junto de `artefatos_vivos` para verificar kanban e histórico já existentes. Capturas contextuais e lint ainda pendentes; não há aceite de UI.

Lista e hashes dos 14 caminhos desta implementação: [runtime-documentos-inicial.json](runtime-documentos-inicial.json). Não é lista final de commit e não inclui mudanças autorais, áudio ou imagens dos produtores.
