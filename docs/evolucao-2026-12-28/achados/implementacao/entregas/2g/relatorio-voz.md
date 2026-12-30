# Frente 2G: consulta de pontos, segunda correção

Claude Opus 5.6, esforço high (configurados pelo Orca, `ctx_b4267fb4a6aa`). Branch `evo/2g`, HEAD `51d4ccaa`, com a main até `3a44bfb7`. Sem push.

| SHA | Correção | Antes | Depois |
|---|---|---|---|
| `74a6b01d` | O total espera a voz terminar | 8 casos falham | passam |
| `65953032` | O painel Agora mantém a orientação, e o total não aparece duas vezes | 1 caso falha | passa |
| `3ac83d21` | "Aperte Q para ouvir seus pontos." | | |

## Versão final
- `evo_jogos`: 33 casos, 156 verificações, passou em 83 s (`voz-depois.txt`). Lint limpo.
- Depois dessa rodada entrou só o merge de uma nota em `docs/APRENDIZADOS.md`.
- Falhas no código anterior: `voz-antes.txt`. A do painel foi vista só com a primeira correção aplicada, porque antes dela o teste parava na espera da voz.

## Como funciona
- **Computador:** o jogo pergunta ao motor se o processo da voz ainda está vivo (`tts.is_active`). O total sai sozinho, uma vez, com o valor da hora em que é enviado.
- **Web, celular e área de transferência:** o motor não informa. Vale a estimativa de 3 s mais 7 letras por segundo, ajustada às medidas da revisão com a Microsoft Maria. A anterior era de 14 por segundo, com teto de 6 s.
- **Botão:** encostar nele durante a partida também cortava a dica, porque o motor lia o nome do botão. Agora não lê.
- **Dica nova do jogo:** continua cortando a fala anterior, como antes. O total pendente espera essa também.

## O teste pega o corte
- Nos três jogos e dois modos, uma voz de mentira ocupa o lugar do processo e anota se a fala nova cortou a anterior.
- Um caso usa a voz real do Windows, sem volume, e exige que o processo da dica termine com código 0. Cortado, ele devolve 1.
- Outro caso cobre a estimativa.

## Para a coordenação decidir
- **A espera pode ser longa no começo.** Ao abrir a partida, a voz lê a dica e toda a coluna de regras: de 340 a 610 letras, uns 45 a 75 s no ritmo medido. O mesmo acontece ao voltar da pausa. Um Q nesse trecho espera o fim, ou a próxima dica. Textos em `voz-abertura.txt`.
- **Por isso, na pausa o total sai na hora,** cortando a leitura das regras. A dica já tinha sido interrompida pela própria pausa. P e depois Q dão o total sem esperar.
- Se quiserem encurtar, sugiro não reler a coluna de regras ao voltar da pausa. Não mudei porque é o único lugar em que a voz lê essas regras.

## Limites
- Verifiquei o processo da voz, sem ouvir. Não testei web, celular nem o pacote gerado.
- Uma rodada da suíte falhou em dois casos novos. Outra janela tirou o foco do jogo, ele pausou e disse o total junto com "Pausa.". Reproduzi essa situação e protegi os testes de voz contra ela.

Texto alterado para tradução: "Q diz os seus pontos." virou "Aperte Q para ouvir seus pontos." (`textos-novos.md` atualizado). A cópia de teste foi apagada.
