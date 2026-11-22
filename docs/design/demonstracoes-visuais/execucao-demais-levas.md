# Próximas levas de interações e direção da interface

A [primeira leva](execucao-primeira-leva.md) entregou o Catálogo, o Kanban, a bancada da Saúde, a projeção, a rolagem por toque e exploração em dois cenários. O notebook da Saúde foi a única ilustração nova dessa etapa. As [texturas de projeção](../../../game/images/favores/cinema/fx/cinema_fx_halo.png) são máscaras feitas por código. O [mapa das campanhas e dos favores](../2026-11-22-demonstracoes-visuais-em-cena.md) e os [cadernos](README.md) registram as outras oportunidades.

## Levas e decisões

Todo pacote começa com brainstorming. O worker compara ao menos duas formas de encenar o mesmo ponto e escolhe o gesto mais claro e interessante. Antes de aprovar, deve conseguir dizer o que a pessoa pode fazer, o que a cena mostra em resposta e se o gesto muda algo na partida. Onde já há uma boa interação, a escolha pode ser preservar ou encurtar a cena. Não transformar toda fala ou todo cenário numa atividade.

| Leva | Pacote | Resultado que precisa aparecer em jogo | Referência |
| --- | --- | --- | --- |
| 2 | PAL · Paletas e ações reconhecíveis | Brainstorming, auditoria de contraste e direção validada por Claude. Aplicar primeiro à caixa de diálogo, ao menu, ao notebook da Saúde e à Prova. Registrar o que outros módulos devem preservar. | [Direção de arte](../../guia/arte.md) |
| 2 | OBJ · Mais lugares exploráveis | Estender a exploração do quarto e dos dois pilotos a outros pontos da história. Um objeto visível precisa reagir ou revelar algo e a saída continua livre. | [Repertório](repertorio-de-interacoes.md) |
| 2 | COMP · Compasso em cena | O jogador consulta no monitor um chamado coerente com a história e compara o que aconteceu no ensaio. As provas vêm da partida e as simulações têm rótulo próprio. | [Campanhas](campanhas-e-atuacao.md) |
| 2 | CAMP · Montar uma série | No Campus Avesso, o jogador muda a ordem dos três quadros olhando a série. O destino continua separado e respeita a autorização. | [Mesa de montagem](escolhas-e-favores.md#piloto-3--campus-avesso-a-mesa-de-montagem) |
| 3 | QUA · Quadros da Startup e da Saúde | Fazer os post-its mudarem durante a classificação e a projeção acompanhar a decisão de arquitetura. Reaproveitar quadros e fundos que já funcionam. | [Quadros e Kanban](quadros-e-kanban.md#suportes) |
| 3 | FAV · Escolhas e consequências pela cidade | Começar pelas duas aberturas do Portfólio, pelo caminho da panela no Jantar e por um aviso visível na Copa ou pela ordem dos cartões na Mostra. Após cada intervenção, conferir a reação e o retorno. | [Expansões dos favores](escolhas-e-favores.md#expansões) |
| 3 | PRO · Prova manipulável | Resolver a primeira questão atualizando o registro e conferindo o que o balcão mostra. Manter os resultados aceitos, a entrega e a devolutiva. Depende da linguagem de superfície da Prova. | [Questão jogável](escolhas-e-favores.md#questão-1-com-o-suporte-na-mão) |
| 3 | CIN · Cabine opcional | Comparar enquadramentos com Celina e ver onde um corte perde parte do quadro. A sessão principal mantém o ritmo, o custo e as saídas. | [Cabine](cinema-e-projecao.md#piloto-cin-2--janela-da-projeção-na-cabine) |
| 3 | NOV · Experimentos jogáveis | Comparar mecânicas novas e encaixar um protótipo curto que responda ao gesto do jogador. O experimento deve caber numa cena existente com saída fácil. | [Repertório](repertorio-de-interacoes.md) |
| Final | REV · Ritmo e integração | Jogar trechos no contexto, conferir texturas, leitura, toque, saída, consequências e o contraste entre escolhas reais e exercícios. Documentar a decisão sobre as oportunidades que sobraram. | [Validação da primeira leva](execucao-primeira-leva.md) |

O Orca coordena esta execução no run `run_ea8dd1f78626`. Claude Code Opus 5.5 conduz direção, UI e encenação. Codex integra, confere a lógica e gera arte raster com ImageGen onde houver espaço e propósito definidos. Executores usam checkouts isolados para patches simultâneos, com responsabilidade por arquivos definida no despacho.

## Revisão de cores como etapa do pipeline

Primeiro reconhecer em que superfície o jogador está. O diálogo precisa funcionar sobre cenários claros e escuros. Menu e preferências podem usar base neutra. Notebook e celular podem carregar o acento do produto dentro de uma moldura reconhecível. Prova e documento podem usar papel fosco e tinta escura. Estados de escolha, foco e saída conservam contorno, peso, palavras e posição coerentes. Um acento de cor identifica a superfície, e um estado ganha rótulo ou forma mesmo sem cor. Evitar preencher a tela toda com a cor de marca.

Antes de incorporar cada tela, verificar:

1. Mostrar capturas com e sem texto maior, por teclado e toque quando possível. Conferir também o caso com fundo claro, escuro e movimento reduzido.
2. Medir contraste de texto, foco e controles sobre a cor efetiva composta. Ler a tela em cinza para perceber se os estados continuam distintos.
3. Reconhecer uma ação principal, como voltar e como confirmar numa primeira olhada. Com o polegar a leitura e a ação precisam caber no mesmo fluxo de rolagem.
4. Em um teste curto, perguntar o que a pessoa tentou, o que mudou e o que quis fazer em seguida. Separar execução técnica, avaliação editorial e evidência obtida com jogadores.

As alternativas que exigem fotos novas, mudanças amplas de elenco ou novos minigames passam primeiro pelo protótipo. A decisão final deve indicar o que entrou, o que a mecânica existente já cobre e o que depende de outra proposta.

## Imagens da série do Campus Avesso

O Codex gerou oito imagens com ImageGen para que as três séries tenham material visual distinto. São impressões ilustradas em 1536 × 1024, sem interface e sem pessoas. A [foto do banco](../../../game/images/favores/artefatos/campus_foto_banco.png) e a [foto existente do corredor](../../../game/images/favores/artefatos/campus_foto_corredor.png) definiram traço, campus e acabamento da borda. Os quadros novos aparecem conforme os registros dos passeios.

- Lugares cuidados · [corrimão](../../../game/images/favores/artefatos/campus_foto_corrimao.png) e [sala](../../../game/images/favores/artefatos/campus_foto_sala.png).
- O que quebra a rotina · [placa de silêncio](../../../game/images/favores/artefatos/campus_foto_silencio.png), [cadeiras](../../../game/images/favores/artefatos/campus_foto_cadeiras.png) e [cartaz](../../../game/images/favores/artefatos/campus_foto_cartaz.png).
- Linhas e luz · [janelas](../../../game/images/favores/artefatos/campus_foto_janelas.png), [sombra](../../../game/images/favores/artefatos/campus_foto_sombra.png) e [reflexo](../../../game/images/favores/artefatos/campus_foto_reflexo.png).
