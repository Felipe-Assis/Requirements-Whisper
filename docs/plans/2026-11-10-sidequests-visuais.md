# Desenvolvimento visual das propostas de sidequests

**Documento e protótipo de navegação. Nenhuma das 14 sidequests está implementada no jogo.** Trabalho de 10/11/2026 sobre o plano de cidade e campus.

TodoWrite não está disponível nas ferramentas desta sessão. Acompanhamento equivalente, com um item em andamento:

1. Concluído: mapa 2560 × 1440, bairros, trajetos e ancoragens consultados; navegação atual conferida pelo agente de campus; caminhos das artes combinados.
2. Concluído: mapa ilustrado de propostas, fichas de pessoas e cenários, relações entre interiores e objetos.
3. Concluído: cena explorável documental verificada com hotspots, teclado, troca de cenário e empréstimo/devolução da mesma caneta.
4. Concluído: seis NPCs, dois figurinos e gesto de Joice, três cenários e prancha de objetos ligados; matriz das 14 propostas revisada. A prancha com fundo permanece conceito, não sprites de produção.
5. Concluído: links, comportamento, desktop e celular verificados; fontes estáveis entregues para integração pelo coordenador.

## Direção

Reaproveitar o papel claro, tinta azul-petróleo, hierarquia editorial e foco visível do atlas. O mapa real e as ilustrações dão a identidade; não redesenhar a cidade nem vestir todas as instituições com a marca de um produto. A navegação deve permitir reconhecer um lugar, conhecer uma pessoa e experimentar uma interação curta antes de ler a especificação extensa.

O HTML terá seis destinos propostos identificados sobre uma cópia visual do mapa atual: biblioteca, mercado, cineclube, galeria, academia e centro comunitário. A primeira produção concentra arte em três espaços compartilhados — galeria, academia e centro comunitário — e reutiliza campus, orla, café, casa de Joice, República e Aceleradora quando servirem ao roteiro. Marcadores novos são sugestões de colocação, não coordenadas integradas ao jogo.

## Entrega documental

- `docs/catalogo/sidequests.html`: mantém as 14 histórias e acrescenta desenvolvimento visual.
- `docs/catalogo/sidequests.css` e `sidequests.js`: estilos e interações locais do caderno, sem rede, saves ou execução Ren’Py.
- Artes conceituais em `docs/arte/sidequests/`, com procedência pelos agentes responsáveis.
- Elementos existentes apontam para os arquivos atuais de `game/`; as imagens novas nunca se apresentam como captura do motor.

## Limites da demonstração

Selecionar pontos no mapa mostra uma proposta e seus vínculos. Na cena, clicar ou focar objetos revela observação e consequência possível. Uma simulação pequena mostra item disponível, emprestado e devolvido, sempre com estado escrito e reinício visível. Ela não concede conquistas, edita projeto, faz compras ou acrescenta conteúdo à campanha.

Figurinos, NPCs, objetos e cenários precisam indicar: existente, conceito novo ou ainda necessário. Helena, Nara, Sérgio, Malu, Aline e Bento são personagens propostos; as novas roupas e o gesto com chiclete de Joice não substituem automaticamente suas imagens atuais.

## Distribuição visual proposta

| Destino | Bairro atual | Posição ilustrativa na base 2560 × 1440 | Produção mínima |
| --- | --- | --- | --- |
| Biblioteca das Palmeiras | Cidade Universitária | 2190, 405 | Reaproveitar sala de estudo no primeiro lote; fachada e interior próprios só depois |
| Mercado das Oficinas | Botafogo | 1055, 1195 | Banca/ateliê compartilhado; não duplicar o casarão da equipe |
| Cineclube do Centro | Centro | 950, 660 | Foyer e parede de projeção; pode começar com uma mesma base |
| Galeria Estação | Centro | 1125, 760 | Um corredor com exposição e balcão para Nara e Sérgio |
| Academia Passo Livre | Laranjeiras | 700, 1000 | Recepção e quadro no mesmo ambiente |
| Centro Comunitário Pontes | Caju | 1200, 330 | Sala com mural e mesa, compartilhada em horários distintos |

As posições indicam regiões de estudo, sem alterar `MAPA_LUGARES` ou definir um endereço. A base e os 13 edifícios atuais são reproduzidos visualmente a partir de `game/data/mapa_cidade.rpy` e `game/data/joice.rpy`; os seis marcadores propostos são numerados e têm lista textual equivalente. As viagens mantêm os bairros atuais. Trocar de sala no mesmo prédio custa zero; viajar no mesmo bairro custa dez minutos. Biblioteca e Mercado não se tornam salas da equipe só por proximidade.

## Pessoas e arquivos combinados

Seis conceitos de corpo inteiro em `docs/arte/sidequests/npcs/{helena,nara,sergio,malu,aline,bento}.png`. Helena coordena a optativa; Nara mostra arte; Sérgio mantém a loja; Malu recebe na academia; Aline coordena a oficina social; Bento orienta interessados no cuidado animal. Joice, César, Bia, Kauã e Daiana são reaproveitados conforme encontro, rota e presença — não substituídos por personagens novos.

A revisão posterior mantém Malu como nome de um instrutor, homem branco de estilo esportivo, e aproxima as proporções dos seis NPCs do elenco existente. Pingo, cachorro já acolhido de Bento, acompanha alguns encontros sem ser item nem animal anunciado para adoção. A revisão e seus limites estão em `2026-11-10-revisao-elenco-sidequests.md`; imagens anteriores são preservadas como histórico pelos responsáveis pelas artes.

Joice ganha estudos em `docs/arte/sidequests/joice/praia.png`, `casual-preto.png` e `casual-preto-chiclete.png`: dois figurinos e uma variação de gesto, sem afirmação de animação pronta. As três bases compartilhadas ficam em `docs/arte/sidequests/cenarios/{galeria,academia,centro-comunitario}.png`; a prancha de objetos em `docs/arte/sidequests/objetos.png`. A procedência fica com os respectivos responsáveis pelas gerações.

## Navegação atual e evolução proposta

O jogo já lista “Outras salas · sem gastar minutos” para POIs abertos do mesmo prédio. Mapa da cidade/Esc retorna ao mapa; Encerrar tempo livre termina o bloco. Isso não é exploração em 360 graus nem torna todos os objetos de todas as salas clicáveis. Na Saúde, térreo/segundo/terceiro andares compartilham o prédio; no corporativo, café, refeitório, central, baia e salas abertas também. O bandejão da Startup é outro lugar, não um andar do casarão. A auditoria detalhada está em `docs/design/sidequests-navegacao.md`.

O protótipo visual usa corredores curtos e transições explícitas: cidade → entrada → sala → objeto → conversa/retorno. As novas plantas não acrescentam caminhadas custosas entre hotspots. A pessoa volta ao painel da missão sem perder a escolha; o estado da demonstração fica só na página e some ao recarregar.

## Próximas etapas de produção — ainda propostas

1. Escolher uma história curta: o favor fotográfico de Joice ou o portfólio de Nara. Fixar duas visitas no máximo, diálogos de recusa, um retorno e uma consequência visível. As três rotas devem acessar a história sem alterar o projeto principal.
2. Preparar apenas o pacote dessa história: expressões necessárias, objetos separados com transparência, artefato final e estados de empréstimo/consentimento. O estudo de praia de Joice já usa chinelos de dedo com tiras azuis. A prancha de objetos tem fundo e ainda não serve como sprites recortados.
3. Só então implementar e testar integração de mapa, agenda, custos, mochila e caderno. Não criar seis prédios funcionais de uma vez. O plantão animal e a oficina social usam o mesmo cenário em horários diferentes; não prometem adoção nem inscrevem pessoas sem confirmação.

Aceite futuro: aceitar, adiar e recusar funcionam nas três rotas; a missão cabe no orçamento de tempo/energia e continua após reagendamento; um item emprestado existe em um único lugar e volta uma vez; publicar exige escolha explícita e consentimento; a memória registra o que aconteceu, sem certificar competência técnica. A campanha principal continua se todas as propostas forem recusadas.

## Verificação realizada

Conferir todos os arquivos e âncoras; mapa com lista textual equivalente; hotspots por Tab/Enter e foco visível; estado do objeto após inspeção/empréstimo/devolução/reinício; textos de conceito; ausência de navegação horizontal indesejada em 390 px; composição em 1440 px; imagens com dimensões reservadas; ausência de dependências externas e de efeitos no jogo.

Em 10/11/2026, `node --check docs/catalogo/sidequests.js` e `git diff --check` passaram. Playwright, em contexto isolado, verificou 1440 × 1000 e 390 × 844: sem erro JavaScript, sem rolagem horizontal da página, sem imagem quebrada, sem ID duplicado e sem âncora ausente. Os 25 destinos locais de links, estilos e script responderam com sucesso. As 14 linhas da matriz estão presentes.

Mapa por clique e Espaço, inspeção por Enter, empréstimo, estado preservado ao trocar de cenário, devolução única, retorno da imagem da caneta e reinício foram exercitados. Aline/Bento alternam com a indicação de outro horário. Capturas temporárias de mapa, elenco e cena foram inspecionadas em desktop e celular. Estes testes validam o caderno HTML; não afirmam que as missões foram implementadas ou testadas no Ren’Py.
