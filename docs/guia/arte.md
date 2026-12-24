# Direção de arte e recursos visuais

## Linguagem visual

O elenco usa desenho ilustrado, contorno escuro, cores suaves, proporções adultas e acessórios ligados à personalidade ou à ocupação. Os fundos usam perspectiva reconhecível, luz de horário e espaços de apoio para sprites, objetos e interfaces. Emily é a referência de simplicidade do rosto; Tainá e Kauã ajudam a comparar o traço entre rotas. As referências e a procedência ficam em [arte/README.md](../arte/README.md).

O acabamento atual varia entre famílias. Nas imagens de Emily, Tainá e Kauã predominam pele e roupa com sombras simples. Joice, Nara e Dona Nair têm mais modelado no cabelo, tecido ou rosto. Essa diferença é parte do material presente; a existência de uma revisão ou de um manifesto não autoriza afirmar uniformidade completa. Ao expandir, compare a nova imagem ao conjunto em tela, além de conferir uma âncora isolada.

## Elenco e função narrativa

[elenco.csv](elenco.csv) relaciona os 47 objetos `Character` catalogados com IDs, nomes, rota, fonte e arquivos associados. Um `Character` não é necessariamente um contato de celular. Retrato, sprite de corpo, roupa, pose e voz também são recursos distintos.

| Núcleo | Pessoas e função |
|---|---|
| Saúde | Emily conduz requisitos; Joseph, codificação; Robert, gerenciamento; Lucas, IA; Daiana, qualidade; Heitor, projeto; Mateus, segurança; César, testes. Dra. Michelle e Dra. Nathalia trazem o trabalho clínico. Sônia, Seu Ivo e Dona Célia dão continuidade à experiência do ambulatório. |
| Startup | Tainá orienta o estágio; Otávio, arquitetura e integração; Davi, mobile; Lorena, qualidade. Vinícius e Bia tensionam produto e uso. Joana, Rayane e Ítalo participam dos retornos do Clube das Testers. |
| Corporativo | Valéria orienta; Jorge conhece o legado; Kauã desenvolve; Ingrid trata qualidade. Rosângela e Edson representam supervisão e solicitação na central. |
| Cotidiano | Rafa (`npc_roommate`), colega de república, compartilha a moradia. Joice estuda moda e design e acompanha as três rotas. |
| Favores | Helena, Nara, Sérgio, Antônio, Aline e Bento conduzem atividades dos espaços da cidade. Nina, Dona Nair, Lia, Guto, Celina, Seu Ademar, Dora e Iara participam das histórias locais. |
| Copa do Aterro | Tomás Azevedo organiza o campo; Danilo Moura confere inscrições; Renato Nakamura cuida dos avisos. |

**Identidade de texto e identidade técnica:** Antônio usa o ID preservado `favor_malu`; GranaGo conserva helpers e arquivos chamados `trocado`; Compasso conserva helpers chamados `farol`. Esses IDs não significam que Malu, Trocado ou Farol sejam os nomes apresentados atualmente.

Fontes: [character_names.rpy](../../game/data/character_names.rpy), [characters.rpy](../../game/data/characters.rpy), [favores_mundo.rpy](../../game/data/favores_mundo.rpy), [campeonato.rpy](../../game/data/campeonato.rpy).

## Figurino e atuação

As roupas distinguem ocasião e continuidade. A roupa escolhida no início de um encontro deve continuar ao trocar a expressão. `retorno_thinking` e `retorno_positive`, por exemplo, conservam a roupa de retorno; chamar apenas um atributo da roupa-base pode trocar o figurino involuntariamente.

| Família | Organização em uso | Fonte |
|---|---|---|
| Equipes e stakeholders | Roupa-base e retorno; Emily também tem roupa de campo, Lorena de pesquisa, Jorge de arquivo | [figurinos_integracao.rpy](../../game/data/figurinos_integracao.rpy), [figurinos_expressoes.rpy](../../game/data/figurinos_expressoes.rpy) |
| Pessoas do ambulatório e das testers | Neutral, thinking e positive em base e retorno | [figurinos_integracao.rpy](../../game/data/figurinos_integracao.rpy) |
| Joice | Campus, casa, passeio, chuva, celebração; casual preto no café da semana 2 e praia no passeio da semana 7; no encontro, a cor escolhida decide entre passeio, celebração, praia, vermelho e casual preto | [joice.rpy](../../game/data/joice.rpy) |
| Pessoas dos favores | Corpos e expressões da roupa-base e alternativa; retratos independentes | [favores_corpos.rpy](../../game/data/favores_corpos.rpy) |
| Copa | Seis poses de cada organizador, agrupadas em conjuntos A e B | [campeonato.rpy](../../game/data/campeonato.rpy) |

Joice casual preto tem neutral, positive, chiclete e thinking; no café, a pausa pedida como thinking usa o gesto de chiclete, e a pose thinking é do encontro. Praia tem neutral, positive e thinking. O helper só ativa um look novo se seus arquivos forem carregáveis. A rotina semanal e a roupa de uma história específica podem ser diferentes: não substitua automaticamente a roupa de uma CG pelo look semanal.

O agrupamento de roupas do atlas é uma convenção de inventário, não uma contagem universal de figurinos. A Copa e corpos dos favores têm nomes próprios de poses; confira os atributos declarados antes de interpretar um grupo chamado “original” como uma única roupa.

## Cenários e composição

Os ambientes sustentam três escalas: mapa e fachadas orientam a cidade; interiores suportam conversa e exploração; CGs fixam momentos importantes. [salas.csv](salas.csv) informa os fundos dos POIs. O atlas permite consultar arquivos, aliases e ocorrências; [recursos-por-cena.csv](recursos-por-cena.csv) liga os recursos às narrativas.

| Família | Elementos que dão identidade | Fontes de uso |
|---|---|---|
| República | Quarto, materiais sobre a escrivaninha, porta e cozinha coletiva; objetos recebidos ocupam destinos reais | [quarto_objetos.rpy](../../game/scripts/mechanics/quarto_objetos.rpy), [favores.rpy](../../game/logic/favores.rpy) |
| Saúde | Escritório da equipe, reunião, ambulatório, laboratório e refeitório; prancheta e ficha de atendimento | [backgrounds.rpy](../../game/data/backgrounds.rpy), [intermissoes_saude.rpy](../../game/data/intermissoes_saude.rpy) |
| GranaGo | Casarão, coworking, sala de vidro, terraço, café e apresentação; amostras de gastos e interface | [intermissoes_startup.rpy](../../game/data/intermissoes_startup.rpy) |
| Compasso | Torre, baias, arquivo, reunião, central e subestação; chamados, trilha e estados da operação | [intermissoes_corporativo.rpy](../../game/data/intermissoes_corporativo.rpy) |
| Campus | Sala de estudo, praça, bandejão e mesas de criação; aulas, mural e convivência | [universidade.rpy](../../game/data/universidade.rpy), [joice.rpy](../../game/data/joice.rpy) |
| Favores | Galeria, loja, mercado/ateliê, cinema, academia, Pontes, jardim, orla e abrigo do parque | [favores_mundo.rpy](../../game/data/favores_mundo.rpy) |

As variantes de luz podem ser arquivos próprios ou transformações da mesma imagem. O jardim chuvoso, por exemplo, usa o jardim base com cor e saturação alteradas. O abrigo da Copa é seco e tem dia/noite próprios; o Varal usa o abrigo após a chuva. Um arquivo de noite a mais não demonstra conteúdo narrativo novo.

Interfaces, documentos e avisos são desenhados pelo motor quando precisam mostrar texto ou estado atual. O fundo não deve prometer uma ação apenas por representar um telefone, computador ou quadro. Os hotspots existem apenas nos contextos de exploração declarados.

## CGs e animais

[cgs.rpy](../../game/data/cgs.rpy) registra 40 imagens: uma transversal de abertura, três de cada campanha profissional, 14 de Joice e 16 de favores/Copa. As 14 de Joice incluem variantes de clima, lugar e horário; não representam 14 eventos independentes. O encontro com Joice tem um conjunto à parte: 35 ilustrações, uma por look em cada programa e no “sim”, e dez quadros do beijo. A CG corporativa C1 compõe o artefato SGC dentro do monitor para manter legível a interface real.

As CGs entram por [scripts/mechanics/cgs.rpy](../../game/scripts/mechanics/cgs.rpy). O helper conserva o contexto de entrada, controla interfaces sobrepostas e restaura a cena; a imagem sozinha não define em qual escolha aparece. Para o gatilho, consulte o campo `momento` e o label correspondente nos [roteiros](../roteiros/README.md).

O gato do jardim e Pingo usam sprites de animal separados do fundo. Pingo tem deitado, sentado e guia; as escalas dependem do espaço ocupado dentro de cada PNG. A tag é a mesma ao trocar a pose. O animal deve continuar apoiado no chão mesmo com fonte maior, sem reposicionar a anatomia para fugir da caixa de texto.

## Conferência visual e seus limites

Uma amostra útil compara Emily, Tainá e Kauã; Joice no campus; Nara e Dona Nair; a CG U2 da entrevista; e o abrigo seco da Copa. Essas imagens permitem observar contorno, material, reconhecimento das pessoas e espaço de apoio. Elas não demonstram todas as roupas ou expressões em execução.

A [folha do consultório](../catalogo/capturas-cenas/consultorio_dia.png) mostra exploração e documento em fontes normal e maior. Nos recortes, os painéis têm contraste e o material aparece sobre a mesa; ela serve como evidência visual do estado capturado, não como prova de que todas as viagens, escolhas ou a versão atual passaram por ele.

Para verificar uma composição em execução, confira fundo de origem e retorno, pés e apoios, continuidade de roupa, dimensão do objeto, foco de teclado, caixa de diálogo e HUD de localização. O atlas mantém as capturas e a origem para apoiar essa comparação; aprovação artística de todo o elenco exige inspeção de todas as composições relevantes.
