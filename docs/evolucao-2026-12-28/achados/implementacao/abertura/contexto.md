# Contexto comum: nova abertura do jogo

Repositório (só leitura): `C:\Users\Felipe\Documents\GitHub\Renpy Projects\Requirements-Whisper`. Visual novel educativa. Quem joga vive oito semanas de estágio em software, em uma de três rotas: Saúde (ByeByeFumo), Startup (GranaGo) ou Corporativo (Grupo Vértice).

## O pedido do dono, com as palavras dele
> "Acho que na introdução falta alguma motivação maior para o jogador procurar o estágio. Precisa situar melhor a situação dele, curso, fazendo faculdade, talvez precise de dinheiro, etc. algum monólogo ou pensamento sobre o tema. de forma bem natural. talvez ponderar com receio de entrar no mercado de trabalho, ou vontade de aplicar o conhecimento, ou curiosidade, ou apenas para conhecer novas pessoas, ou ter algum impacto positivo na comunidade. Pq atualmente as coisas começam meio do nada. [...] ter uma ideia cativante e que ao mesmo tempo explique a situacao. Pq o jogo começa sem nem ao menos explicar onde se passa a historia, a cidade, país, etc."

Ele também quer o mar do Rio mais presente, com água animada bem bonita.

## Hoje
Leia `game/story/act1_descoberta/scene_1_quarto.rpy` inteiro (alarme, notebook, celular, bloco, caneta, currículo com nome e gênero, mensagem da Joice, três vagas, convite, mochila, tutorial) e o começo de `scene_2_escritorio.rpy`, `rota_startup/st_01*.rpy` e `rota_corporativo/co_01*.rpy`.

## O que não muda
- Rio de Janeiro, Brasil, janeiro. Universidade da Guanabara, fictícia. Quem joga mora numa república com um colega (veja `NOME_NPC_ROOMMATE` em `game/data/character_names.rpy`).
- Quem joga escolhe nome e gênero só no currículo. Antes disso o texto é neutro e não usa nome. A personagem de quem joga não tem voz gravada nem rosto.
- Estágio pago, com bolsa. A avó de quem joga já existe (H04 em `docs/evolucao-2026-12-28/decisoes.md`), só por voz e foto. **Nenhum personagem novo.** A Joice é coadjuvante: quem joga é o centro.
- Falas e pensamentos precisam soar bem ditos em voz alta, em português carioca natural. Nada de frase de efeito, lição de moral, palestra ou texto de anúncio. Sem travessão no meio da fala.
- Emoção vem de detalhe concreto (um valor, um objeto, um hábito), não de adjetivo.
- Ensina requisitos de software sem parecer aula. Joga-se sozinho.
- As três rotas continuam fazendo sentido para qualquer motivo escolhido.
- Dá para pular a partir da segunda partida.
- Arte: `game/images/evolucao/cidade/praia_areia_*.png`, `game/images/cgs/encontro_orla.png`, `game/images/bg/`, fachadas da cidade, ônibus. Prefira o que já existe; diga se precisar de imagem nova.
- Fatos: `docs/evolucao-2026-12-28/achados/implementacao/fatos.json`, `docs/personagens.md`, `docs/evolucao-2026-12-28/decisoes.md`.
