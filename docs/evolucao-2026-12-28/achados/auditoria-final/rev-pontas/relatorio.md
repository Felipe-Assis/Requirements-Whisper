# Revisão de evo/pontas-visuais

Commit revisto: `dee4c726`, contra `1e1973ac`. Só leitura. Modelo: claude-opus-5-6, esforço high.

**Parecer: juntar depois de corrigir o nº 1.** Os nº 2 a 5 são pequenos e podem ir no mesmo passo. Caminhos em `game/`. A junção com `evo/junta` em `c2a77492`, que já tem `13ef26df`, não dá conflito.

## Corrigir

1. **A Semana 6 da Saúde fecha de dia com o quarto à noite.** `scripts/mechanics/ultima_imagem.rpy:15` fixa `quarto_noite_mesa`. Não existe `quarto_tarde_mesa`, então `ultima_lugar` (linha 203) devolve sempre a noite.
   - `scene_18_2_codificacao_final.rpy:189`: a cena acabou de mostrar o quarto de dia e o relógio marca 15h29. Está na captura, em `fins.jpg`.
   - `scene_18_codificacao_implementacao.rpy:219`: quem virou a noite chega aqui às 7h, com `bg quarto_manha` na tela (linha 210).
   - Correção: no `sa_6`, usar `images/bg/planos/quarto_manha.webp`, a arte de `bg quarto_manha`, quando não for noite.
   - O teste `tests/ultima_imagem.rpy:70` hoje exige a noite nos dois casos da `sa_6`. Precisa seguir a hora.

2. **Três telas que ninguém vê.** `data/telas_vivas.json:25`, `escritorio_noite_bancada`: o móvel da frente cobre todos os monitores. Na captura do autor, com e sem a entrada, mudam 0 pixels. Tirar a entrada e os três mapas `escritorio_noite_bancada_{k,l1,l2}.webp`. Na manhã e na tarde (linhas 23 e 24) aparece só um pedaço de 43 x 43 px.

3. **O furo da folha encosta nas letras.** `ultima_imagem.rpy:196`, `co_6`, com 780 x 420: o furo toca o T de "Testes" e o P de "Perfil". A `sa_3`, com 600 x 420, não tem isso.

4. **Azul de meio-dia às 18h.** A `co_6` fecha às 18h e mostra `compasso_escritorio_tarde`. Com a costura, essa hora tem `compasso_escritorio_poente.webp`. A `co_5` já era assim. Em `ultima_lugar`, trocar `_tarde` por `_poente` quando `sol_baixo()` e a arte existir resolve as duas.

5. **Acento perdido.** `tests/evo_monitores.rpy:69`: "ficam no m?vel".

## Gosto, para a coordenação decidir

- `sa_4`: a mesa da festa flutua sobre a cama, com a borda esquerda cortada reta. A festa foi no escritório; o fundo `escritorio_noite_bancada`, já usado na `sa_7`, combinaria mais.
- P10 pede "uma imagem e uma pergunta". Na `sa_3`, na `sa_4` e na `sa_6` não há nada em aberto.
- `st_5`: enquanto os avisos estão na tela, eles cobrem a borda esquerda do slide "Downloads". A palavra continua legível.

## Os cinco pontos pedidos

1. **Sete saídas: certo, fora o nº 1.** Mesmos `from`, `return` e falas. Só o argumento de `fecha_semana` mudou, com o `hide` de sempre depois. Nenhum cartão repetido. As imagens são da semana certa e mostram o que a cena já contou.
2. **Monitores: certo, fora o nº 2.** O meu teste de registros passou na versão conjunta: nenhum mapa ou entrada faltando. O conteúdo segue `telas_etapa`. À noite, fora da janela de mudança, o Compasso mostra só protetor e tela bloqueada, como já era no plano aberto. Nenhuma das artes trocadas tinha poeira em `RW_VIVOS`.
3. **Movimento desligado: certo pela leitura.** Tapa, painéis, Robô e Porta fechada só animam com movimento e transições ligados; sem eles, a peça entra parada. Falta a minha medição no jogo.
4. **Letra: nada cortado nas seis imagens com Texto maior** (`fins-maior.jpg`). Símbolos fora da Atkinson caem na DejaVu, por `gui.rpy:60`. O Robô e a Porta fechada com Texto maior ainda não rodaram aqui.
5. **Peça repetida: nenhuma.** `tapa_treme`, `co_porta_chegou` e `jl_pulsa` já existiam sem uso e foram aproveitadas.

## Testes na versão conjunta

- Passaram: `ultima_imagem` (64 casos) e o teste de registros de `fachadas_progresso`.
- Na fila da vaga 3: `evo_monitores`, `zz_rev` (minha sonda do movimento), `temas_ataque`, `jogos_convivencia`, `texto_do_cartaz` e `evo_robo`.
