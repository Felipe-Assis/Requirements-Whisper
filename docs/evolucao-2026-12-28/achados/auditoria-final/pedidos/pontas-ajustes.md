# Pontas visuais: ajustes antes da junção

Parecer do Opus: `X:/dev-tmp/requirements-whisper/evolucao/rev-pontas/relatorio.md`. Imagens: `fins.jpg`, na mesma pasta.
Junte antes `evo/junta` `459569bf` na sua branch.

Aplique os cinco pontos do parecer:
1. `sa_6` de dia (15h29 ou 7h): `images/bg/planos/quarto_manha.webp`. O teste da linha 70 passa a seguir a hora.
2. Tire a entrada `escritorio_noite_bancada` e os três mapas que ninguém vê. Confira que nada mais os cita.
3. `co_6`: o furo da folha não toca as letras. Afaste o texto, sem diminuir a letra.
4. `co_5` e `co_6` às 18h: arte `_poente` quando `sol_baixo()` e a arte existir.
5. Acento em `tests/evo_monitores.rpy:69`.

Decisões da coordenação:
6. `sa_4`: a festa foi no escritório. Use o fundo `escritorio_noite_bancada`. A mesa tem a borda esquerda cortada reta: encoste esse corte na borda da tela ou atrás de algo. Nada pode flutuar. Se existir ilustração da festa, um recorte dela desfocado também serve. Mostre a captura.
7. `st_5`: afaste o slide "Downloads" dos avisos da esquerda, para nenhum aviso cobrir a borda. Confira o mesmo nas outras seis, com três avisos na tela.
8. Itálico: nas imagens, "Fim da Semana" sai em itálico nas semanas 4, 5 e 6, e reto nas 2, 3 e 6 do Corporativo. Veja o que as 24 semanas das três rotas fazem e deixe tudo igual ao padrão da maioria. Só a forma: nenhuma palavra muda.
9. `sa_3`, `sa_4` e `sa_6` sem pergunta em aberto: ficam assim. Não invente texto.

Teste que falhava antes para 1 e 4. Rode `ultima_imagem`, `evo_monitores` e lint. Uma folha com as sete imagens, com avisos e sem. Depois, merge_ready com o SHA.
