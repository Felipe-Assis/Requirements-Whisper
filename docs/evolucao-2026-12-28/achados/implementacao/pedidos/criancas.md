# J17: falas novas da Yasmin e do Samuel e as quatro voltas ao largo

O dono aprovou em 31/12 o conteúdo das falas e as voltas "Corre, Tampa!". Implemente as duas coisas.

**Fontes, nesta ordem:** respostas de 31/12 em `votos.md`; `entregas/criancas-revisitas.md` e `.json` (roteiro, regras e metas); `entregas/criancas.md` e `criancas-falas.json` (falas novas do favor); `entregas/criancas-revisitas-critica.md` (o que não pode voltar); J17 em `fatos.json`.

## O que entregar

1. **Falas do favor.** Troque pelas aprovadas, sem perder nenhuma informação da cena. Use `!` e `?` onde a criança reage ou pergunta: o dono disse que eles mostram a intenção de quem fala. Preserve o `id` das falas que já têm tradução.
2. **As quatro voltas.** Tudo como no roteiro: quando abre, uma por semana, tempo e deslocamento, volta 4 na semana 8, desafios com 450, 600 e 900 e a lembrança do recorde anterior. São as crianças que desafiam; quem joga aceita ou não. Substitua a conversa do Pingo como único assunto do largo, sem apagar o que ela conta a quem conhece o Bento.
3. **Brincar de verdade.** Quem joga pula, bate palma, conta e decide se foi gol. Contexto, aceite visível, vez clara e fim claro. Teclado, mouse e toque. Regra explicada fora da área do jogo, sem cobrir nada. Texto maior e movimento reduzido funcionam.
4. **Cena com vida.** Lugar, luz da hora, planos e gestos dos personagens coerentes. Use as artes e poses que já existem. Se faltar imagem, descreva o que falta e siga com o que há.
5. **Ficha das duas em `docs/personagens.md`**, tirada da entrega, para a voz e o texto seguirem iguais.
6. **Lista de falas para a voz**, em `docs/vozes/lotes/presenca-robo-espera.json` e nas voltas, no formato dos outros lotes: emoção em toda frase, interjeição solta com `!`, `!` e `?` extras onde há reação, poucas vírgulas. Regras em `docs/vozes/diretrizes-higgs.md`. Não grave nada.

## Não pode

- Yasmin e Samuel nunca viram contato, não mandam mensagem e não aparecem no Papo nem na tabela dos jogos. Tudo acontece pessoalmente, com a Aline por perto.
- Voz de adulto pequeno: ordem seca, frase de efeito no fim, explicação de professor.
- Personagem novo. Nota, contador ou lista de tarefas para as visitas.

## Provas

Lint, `evo_ladeira`, `evo_robo` e uma suíte própria das voltas: tabela de semanas inteira, interrupção no meio, carregar e voltar uma fala, falta de tempo, semana 8 com e sem visita anterior, recusa do convite. Capturas de cada volta em 1280×720 e com Texto maior. Inclua a visita nos percursos de `revisao_percursos.rpy` se for favor ou encontro novo.
