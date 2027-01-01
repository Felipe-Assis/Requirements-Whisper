# O jogo atual

The Requirements Whisperer é uma visual novel educacional em português brasileiro. O protagonista é universitário e começa no quarto, prepara a mochila e escolhe um estágio. A campanha acompanha oito semanas de trabalho, aprendizagem e convivência no Rio de Janeiro. A versão declarada no código é **2.0.0**.

## As três histórias

| Vaga | Projeto e conflito | Percurso |
| --- | --- | --- |
| Saúde | ByeByeFumo, sistema clínico do Instituto de Saúde Respiratória da Universidade da Guanabara (ISR-UG): compreender atendimento, requisitos, privacidade e segurança antes de entregar | Abertura, entrevistas, especificação, arquitetura, gestão, implementação, testes e avaliação |
| Startup | GranaGo, aplicativo financeiro universitário: escolher e testar um recorte viável para o demo day | Pesquisa com estudantes, histórias, inspeção, negociação de escopo, implementação e lançamento |
| Corporativo | Compasso, módulo de chamados do Grupo Vértice junto ao legado SGC: melhorar a operação com rastreabilidade | Entrevistas, regras do legado, inspeção, arquitetura, mudança, segurança e implantação |

As rotas compartilham a abertura e o epílogo, que combina um final de carreira e um de vida e termina numa retrospectiva com ranking de D a S+ ([regras](guia/ranking-e-finais.md)). Cada campanha tem cenas próprias e decisões com consequências no projeto, nas relações e nos registros. Os identificadores antigos `trocado` e `farol` continuam no código para preservar referências; os nomes apresentados são GranaGo e Compasso.

## Cidade, convivência e tempo

Os intervalos abrem o mapa. Lugar e sala são níveis diferentes: viajar leva a um destino; dentro dele, **Outras salas** permite consultar ambientes abertos. Agenda, semana, horário, energia, acesso e escolhas determinam quais atividades aparecem. Um objeto desenhado no cenário só é interativo quando o motor oferece uma ação correspondente.

Rafa é o colega da república. Joice acompanha as três rotas com conversas, visitas, criação e memória dos marcos compartilhados. Com 10 de afinidade, dá para marcar um encontro com ela, e o namoro é opcional. Vinte favores oferecem histórias de campus e cidade: mostra, prova, concurso, feira, jantar, cinema, varal, campus pelo avesso, foto, portfólio, catálogo, academia, voluntariado, animais, campeonato, o arquivo perdido de Joice, a planilha da sopa de Guto, as camisas do time de Danilo, a plaquinha de Pingo e a página dos desenhos de Joice. O jardim de Joice tem continuidade própria. Aceitar um convite, concluir uma etapa e viver o retorno são estados distintos.

## Aprendizagem e mecânicas

A mochila reúne itens, celular e notebook. O notebook guarda registros, documentos, favores, conquistas e evidências do projeto. As oficinas permitem experimentar o cadastro clínico, a interface financeira e o fluxo de chamados. Quando a solução muda, a evidência da bancada fica desatualizada. A entrega mantém a última versão incorporada à demonstração. Consultar um documento não executa um teste nem publica uma entrega.

A avaliação técnica deriva dos ensaios e da entrega registrada. Amizade é uma dimensão separada. Não fazer atividades opcionais não impede o fim da campanha principal. O celular oferece conversas roteirizadas com escolhas, assuntos pessoais e retomadas de fatos vividos, sem depender de rede. Ao carregar uma partida antiga, o jogo preserva o histórico e limpa o estado de espera do chat. Em alguns desafios, **Resolver comigo** aplica uma solução e permite continuar. Nos menus com a opção **Ver uma orientação**, o jogo explica as alternativas e você faz a escolha. Nas atividades abertas, você decide se quer adotar a sugestão.

## Fim do estágio

As três rotas terminam no [quarto](../game/story/epilogue/scene_epilogo_conquistas_final.rpy). Antes de apagar a luz, o jogador pode consultar o notebook, o celular e o mural. Essas consultas são opcionais. O encerramento permite ver os créditos, voltar ao menu principal ou começar outra partida.

## Arte e som

O jogo combina cenários ilustrados, sprites com expressões e figurinos, retratos, objetos e CGs de momentos específicos. O mapa usa fachadas; as cenas e salas usam fundos internos e variantes de luz. Uma CG representa um momento e não torna todos os objetos nela clicáveis. Arquivos preservados e propostas não são automaticamente recursos jogáveis.

A trilha depende de rota, lugar e situação. Ambiências, efeitos de objetos e reações vocais curtas complementam o texto; o acervo vocal não significa dublagem integral. As preferências de som e acessibilidade afetam a apresentação.

## Consultar e expandir

- [Guia e blueprint](guia/README.md): regras, estados, recursos e pontos de extensão.
- [Roteiros](roteiros/README.md): fichas por história, etapas, decisões e recursos.
- [Atlas HTML](catalogo/integral.html): apresentação e inventário visual por localidade.
- [Validação](validacao/revisao-2026-12-12.md): evidências, cobertura e questões de consistência.
- Consulte as [regras de persistência](guia/expansao.md#persistência-e-continuidade) antes de mudar nomes de variáveis, cenas ou a ordem de inicialização.

Os planos e relatórios de produção preservam decisões e evidências históricas. Para saber o que uma partida faz, as fontes são o código atual e as fichas acima. Um pacote já exportado pode conter uma versão anterior ao checkout; a versão do código não comprova a existência de um novo ZIP.
