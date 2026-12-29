# Falas do jogo inteiro, para serem ditas

O dono aprovou o jeito de falar da rodada 7 e pediu para estender ao jogo todo, porque pretende ter voz em tudo. Aqui ficam as propostas. **Nada muda em `game/`.**

## Leia antes

1. `../../rodada-7/falas-para-falar.md`, inteiro. É o padrão aprovado, com sinais, consertos e o que é de cada pessoa.
2. `../../rodada-6/guia-de-texto.md` e `../../rodada-6/textos-antes-e-depois.md`. As trocas da rodada 6 já foram aprovadas: se a fala do seu lote estiver lá, parta do texto novo. O mesmo vale para as falas da rodada 7 (scene_6, st_05, co_16b e as vinte extras).
3. `docs/personagens.md` e a ficha da rota em `docs/rotas/`.

## Como trabalhar

- Leia cada cena inteira no arquivo `.rpy`, com menus e ramos, e depois reescreva. A fala responde a quem falou antes.
- **Mude só o que soa escrito.** Fala que já está boa fica como está. Não há meta de quantidade.
- Pense em alguém do Brasil falando com um colega. Frases ligadas por vírgula, "e", "aí", "que". Ponto só onde a pessoa respira ou muda de assunto. Exclamação e pergunta onde há emoção de verdade: a voz usa isso.
- Não troque um tique por outro. No máximo um apoio ("né", "olha", "então", "aí", "viu") por fala, e a maioria sem nenhum. Não repita o mesmo apoio em falas vizinhas.
- Sem frase de efeito, sem moral no fim, sem "não é X, é Y", sem trio de itens por hábito, sem travessão e sem ponto e vírgula.
- **Preserve:** fatos, números, prazos, pistas, o que a cena ensina, o que cada pessoa sabe naquele ponto, a graça que funciona, `[NOME_*]`, marcas `{...}` e o sentido que os menus e as respostas seguintes esperam. Termo da matéria que a cena apresenta continua.
- **Quem fala solto** usa "tá", "tô", "tava", "pra", "pro" na tela. **Jorge (`co_legado`), Valéria (`co_mentora`), Ingrid (`co_qualidade`) e Michelle (`doutora_1`)** ficam com "está" e "para". Se uma fala da rodada 7 deles traz "pra" ou "tá", passe para a forma inteira.
- Sotaque só de quem tem origem na ficha, no máximo um traço por cena.
- **Quem joga não tem gênero.** Nada de "menino", "querido", "bem-vindo", "sozinho" para quem joga.
- **`[player_name]`:** a voz não consegue dizer. Tire quando a fala continuar natural sem ele ("Ei," ou nada no lugar). Se o nome for necessário, como numa apresentação, mantenha e escreva `"nota":"só texto"`.
- Falas marcadas "(mensagem)" ou "(enquete)" são texto escrito: mexa só se estiverem artificiais.
- O estágio é pago, com bolsa. As escalas HAD e AUDIT se dizem como palavra; na tela, a sigla continua.

## Entrega

Um arquivo `<lote>.jsonl`, uma linha por fala que muda:

`{"a":"rota_startup/st_01_chegada.rpy","n":126,"depois":"texto novo","nota":"opcional"}`

`a` e `n` são os do `.tsv` do lote. Aspas dentro da fala com barra, como no `.rpy`. Grave em UTF-8.

Rode da raiz do repositório até dar zero erros:

`python docs/evolucao-2026-12-28/achados/rodada-8/ferramentas/confere_falas.py <lote.tsv> <lote.jsonl>`

Depois releia em voz alta na cabeça, cena por cena, com as falas vizinhas. Confira o placar de apoios: se "né" ou "aí" dobrou, corte.
