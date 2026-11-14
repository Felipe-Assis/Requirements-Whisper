# O jogo atual

The Requirements Whisperer é uma visual novel educacional em português brasileiro. O protagonista é universitário e começa no quarto, prepara a mochila e escolhe um estágio. A campanha acompanha oito semanas de trabalho, aprendizagem e convivência no Rio de Janeiro. A versão declarada no código é **1.8.0-trilhas**.

## As três histórias

| Vaga | Projeto e conflito | Percurso |
| --- | --- | --- |
| Saúde | ByeByeFumo, sistema clínico do Instituto de Saúde Respiratória da Universidade da Guanabara (ISR-UG): compreender atendimento, requisitos, privacidade e segurança antes de entregar | Abertura, entrevistas, especificação, arquitetura, gestão, implementação, testes e avaliação |
| Startup | GranaGo, aplicativo financeiro universitário: escolher e testar um recorte viável para o demo day | Pesquisa com estudantes, histórias, inspeção, negociação de escopo, implementação e lançamento |
| Corporativo | Compasso, módulo de chamados do Grupo Vértice junto ao legado SGC: melhorar a operação com rastreabilidade | Entrevistas, regras do legado, inspeção, arquitetura, mudança, segurança e implantação |

As rotas compartilham a abertura e o epílogo. Cada campanha tem cenas próprias e decisões com consequências no projeto, nas relações e nos registros. Os identificadores antigos `trocado` e `farol` continuam no código para preservar referências; os nomes apresentados são GranaGo e Compasso.

## Cidade, convivência e tempo

Os intervalos abrem o mapa. Lugar e sala são níveis diferentes: viajar leva a um destino; dentro dele, **Outras salas** permite consultar ambientes abertos. Agenda, semana, horário, energia, acesso e escolhas determinam quais atividades aparecem. Um objeto desenhado no cenário só é interativo quando o motor oferece uma ação correspondente.

Rafa é o colega da república. Joice acompanha as três rotas com conversas, visitas, criação e memória dos marcos compartilhados. Quinze favores oferecem histórias de campus e cidade: mostra, prova, concurso, feira, jantar, cinema, varal, campus pelo avesso, foto, portfólio, catálogo, academia, voluntariado, animais e campeonato. O jardim de Joice tem continuidade própria. Aceitar um convite, concluir uma etapa e viver o retorno são estados distintos.

## Aprendizagem e mecânicas

A mochila reúne itens, celular e notebook. O notebook guarda registros, documentos, favores, conquistas e evidências do projeto. As oficinas permitem experimentar o cadastro clínico, a interface financeira e o fluxo de chamados. Alterar uma solução invalida a evidência anterior; consultar um documento não executa um teste nem publica uma entrega.

A avaliação técnica deriva dos ensaios e da entrega registrada. Amizade é uma dimensão separada. Não fazer atividades opcionais não impede o fim da campanha principal. O celular oferece conversas roteirizadas com escolhas, assuntos pessoais e retomadas de fatos vividos, sem depender de rede. O cliente remoto permanece para integração futura, com ativação explícita; a campanha padrão não o utiliza. Nos desafios com solução definida, **Resolver comigo** aplica uma solução e deixa continuar; atividades abertas oferecem uma sugestão para adoção pelo jogador.

## Arte e som

O jogo combina cenários ilustrados, sprites com expressões e figurinos, retratos, objetos e CGs de momentos específicos. O mapa usa fachadas; as cenas e salas usam fundos internos e variantes de luz. Uma CG representa um momento e não torna todos os objetos nela clicáveis. Arquivos preservados e propostas não são automaticamente recursos jogáveis.

A trilha depende de rota, lugar e situação. Ambiências, efeitos de objetos e reações vocais curtas complementam o texto; o acervo vocal não significa dublagem integral. As preferências de som e acessibilidade afetam a apresentação.

## Consultar e expandir

- [Guia e blueprint](guia/README.md): regras, estados, recursos e pontos de extensão.
- [Roteiros](roteiros/README.md): fichas por história, etapas, decisões e recursos.
- [Atlas HTML](catalogo/integral.html): apresentação e inventário visual por localidade.
- [Validação](validacao/revisao-integral-2026-11-14.md): evidências, cobertura e questões de consistência.
- [Restrições técnicas](restricoes-e-decisoes.md): persistência, nomes de estado, init e compilação.

Os planos e relatórios de produção preservam decisões e evidências históricas. Para saber o que uma partida faz, as fontes são o código atual e as fichas acima. Um pacote já exportado pode conter uma versão anterior ao checkout; a versão do código não comprova a existência de um novo ZIP.
