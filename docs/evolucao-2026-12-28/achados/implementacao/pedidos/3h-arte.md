# Frente 3H-arte: a Rua da Ladeira, lá em cima

Arte de **J17**. Leia `docs/evolucao-2026-12-28/achados/implementacao/comunidade/final.md` inteiro e as ressalvas da seção 4 de `critica-fable.md`. Siga `docs/arte/README.md` e `tools/arte/estilo_padrao.py`: estilo C, Emily como referência, mesmos tamanhos e enquadramentos. Use a mesma ferramenta de imagem com que a arte do projeto já é feita nesta máquina; nada pago, nada novo.

**Entregue primeiro, para o dono ver antes de entrar no jogo:**
1. Três estudos diferentes do **largo** no fim da tarde, mesma rua do Pontes mais acima (compare com `favor_pontes_entrada` e `pontes_rua`): largo com espaço livre no chão para o jogo, birosca à direita, janela da avó à esquerda, escada, lajes em alturas diferentes, varais, comércio e moradores fazendo coisas do dia. Bem cuidado, vivo e bonito, com a mesma luz e cor do resto do jogo. Nada de cinza, lixo, arma, polícia ou cartão-postal.
2. **Yasmin**, dez anos: três estudos de rosto e roupa de criança em férias de verão, confortável e coberta, bem diferente das crianças genéricas dos fundos. Expressões infantis naturais. Sem maquiagem e sem pose de adulto.

**Depois da escolha:** largo de dia, fim de tarde e noite; Yasmin neutral, positive, thinking, com giz e retrato; os dois tabuleiros vistos de cima, conforme os mapas; cartões, pote de lápis, ficha do robô, mão da avó, Pingo visto de cima; fita no piso da sala; mural da fachada com a tira e o bilhete. Letra que o jogador lê fica fora da imagem, para poder traduzir.

Registre origem e receita de cada imagem como nas outras. Confira tudo em tamanho cheio: mãos, dedos, janelas, fios, escala das portas, perspectiva do chão. Não mude arquivo de outra frente.

## Cuidados desta onda

- **Fatos.** Antes de escrever fala, número, hora, nome ou papel, leia `fatos.json` (frente Consistência) e a ficha da pessoa em `docs/personagens.md`. A história se passa em janeiro e fevereiro e escurece perto das 19h. A rotina das 72 h roda de hora em hora. Desenhar é da Joice, não de quem joga.
- **Falas.** Humanas, boas de dizer em voz alta, com o jeito de cada pessoa. A frase das propostas é a direção; o texto da 1C é a régua. Quem joga está no centro e não tem gênero definido. Nada de "turma", nada de cobrança, nada de prêmio ou contador.
- **Telas.** Use as peças que já existem: `celular_moldura`, `notebook_moldura`, `painel_botao` e a marca ✓ da 1B, botões e bancadas da 1D. Não crie moldura nova. Confira com teclado, leitura em voz, Texto maior e movimento desligado. Não fixe a fonte no código: ela está em estudo (D14).
- **Estado.** Não esconda a interface mudando variável salva. Prove cada novidade salvando no meio, carregando e voltando a fala. Quem não passou por uma cena opcional nunca ouve falar dela.
- **Aviso no fim.** Atualize `docs/evolucao-2026-12-28/achados/implementacao/encaixes.md` só no relatório: liste o que fechou e o que deixou para outra frente. Diga também o que entra no guia visual.
- Um commit por código. Quando os primeiros estiverem prontos e provados, avise: a coordenação pode juntar em partes.
