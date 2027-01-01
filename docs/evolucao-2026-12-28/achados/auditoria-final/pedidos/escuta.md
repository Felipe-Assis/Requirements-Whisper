# Página para o dono escutar as vozes e os sons novos

O dono vai ouvir uma seleção antes da publicação. Hoje há cerca de 194 falas marcadas para "ouvir" na conferência das vozes, além de sons novos. Faça uma página HTML local em `docs/evolucao-2026-12-28/escuta.html`, em português simples, que respeite o tempo dele.

1. Ache a lista: `docs/vozes/` (README, `confere.py`, lotes em `docs/vozes/lotes`), `game/data/voz_cena.json`, `D/achados/implementacao/encaixes.md` (D = `docs/evolucao-2026-12-28/`) e, se preciso, `EVO/vozes`. Confira que cada fala ainda existe no roteiro com o mesmo texto e que o áudio publicado é o atual.
2. Organize em dois níveis. **Primeiro:** no máximo 25 itens que mais valem o ouvido dele: uma fala por personagem principal, Yasmin e Samuel, a Claire (Maya1), as frases mais duvidosas pela medição e os sons novos (despertador, abrir e fechar o celular, documentos e atividades). **Depois, recolhido:** todo o resto, agrupado por personagem. Diga quantos são e quanto tempo de áudio dá cada nível, medido.
3. Cada item: foto da pessoa, nome, rota, semana e cena, o texto como aparece na tela, tocador, e três opções: "boa", "refazer" e "só texto", com campo curto para comentário. As respostas ficam guardadas no navegador, e um botão copia um resumo em texto para ele colar na conversa. Inclua "marcar todas as restantes como boas".
4. Visual igual ao das páginas anteriores (`D/antes-e-depois.html` foi aprovada). Use caminhos relativos para os áudios que já estão no repositório, sem duplicar arquivo. Teclado, foco visível, contraste, movimento reduzido, 1500 e 390 px. Nada de fonte ou script externo.
5. Não gere voz nova: a gravação está encerrada. Não mexa em `game/`.

Confira a página no navegador por servidor local (encerre ao terminar), com um áudio de cada grupo tocando de verdade. **Não abra a página para o dono:** a coordenação abre depois de conferir. Entregue merge_ready com o SHA e capturas em `EVO/escuta/`.
