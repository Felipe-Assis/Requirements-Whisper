# Simulação: Bia

Simulação feita por IA (Claude Sonnet 5.6); não é pesquisa com jogadores e não aprova entregas.

**Objetivo:** preparar-se para sair, escolher um estágio, dizer em qual projeto vai trabalhar e viver o primeiro dia e o primeiro tempo livre. Primeira visual novel, sem ler instruções.
**Percurso:** Saúde, do quarto ao fim do primeiro tempo livre. **Evidências:** capturas da 1.8.2 (commit 23a2d497), telas de teste e código. A campanha começa no portal; alarme e apresentação da Joice foram lidos só no código. Captura parada não prova resposta a toque nem som.

## Conseguiu?
Sim: ByeByeFumo fica claro no portal, na confirmação e no convite. "Preparar a mochila" quase não é tarefa: Bia pega notebook e celular, e o resto entra sozinho.

Hesitações: onde é o trabalho, o que é a energia, para que serve a amizade e o que a equipe está dizendo.

**Toques (estimativa, não medida):** cerca de 16 até a primeira escolha (ouvir ou não Joice) e 21 até confirmar a vaga. Depois, cerca de 65 quadros até o primeiro menu da reunião.

## Diário
1. **Quarto** (`telas/dispositivos_capturas/atual/mochila_hover_parcial.png`): "Tem coisa na mesa, quero clicar." Só o objeto pedido por vez responde.
2. **Portal** (`.../atual/portal_lista.png`, `portal_comparar.png`): "Três vagas com desenho, gostei. Não tem resposta errada." Vai na saúde pelas pessoas e pelo coração azul.
3. **Guia** (`.../atual/guia_1_mochila.png` a `guia_5_notebook.png`): "Seis passos antes de sair? Próximo, próximo."
4. **Chegada** (`capturas/saude/00034.png`, `00051.png`): "A Emily é legal. São muitos nomes."
5. **Olhar a sala** (`capturas/saude/00057.png`): "Agora sim, posso mexer! O que é NETT?"
6. **Reunião** (`capturas/saude/00070.png`, `00082.png`): "Elicitação, CI/CD, Jenkins... Estou na aula errada?"
7. **Tempo livre** (`capturas/saude/00094.png`, `00098.png`, `00101.png`): "Cadê a energia embaixo do relógio? E esse monte de prédio?"
8. **Conversas** (`capturas/saude/00121.png`, `00132.png`, `00143.png`): "Risoto e código, isso eu entendi. Ganhei +0,5 de quê?"

## Achados

| Achado | Evidência | Efeito (hipótese) | Gravidade | Como conferir |
|---|---|---|---|---|
| Emily manda olhar a energia "embaixo do relógio", mas ela não está lá; só passa a aparecer nas cenas quando o primeiro tempo livre termina | `capturas/saude/00098.png`; `game/logic/intermissao.rpy:488` (`energia_mostrar = True`), `scripts/mechanics/mapa_screen.rpy:1128` | Procura, não acha e acha que perdeu algo | alta | Partida nova, parar nessa fala |
| Jargão em sequência sem explicação na hora: elicitação, stakeholders, backend, daily, sprint, NETT, DBDiagram, Cypress, Jest, CI/CD, pipeline. O "Glossário" é atividade opcional com outros termos; não achei consulta de palavras | `capturas/saude/00076.png`–`00083.png`; `story/intermissoes/saude/s01.rpy:27` | Passa a tocar sem ler; sente que o jogo é para quem já sabe | alta | Pedir que explique três termos após a reunião |
| A diversão demora: guia, oito apresentações e seis fases em lista antes de agir sobre o projeto. O primeiro menu da reunião só muda qual resposta ouve | `capturas/saude/00029.png`–`00073.png` | Não sabe dizer, em dez minutos, o que há de jogo | alta | Cronometrar até a primeira ação |
| O convite diz "Prédio do projeto, Instituto (ISR-UG)"; o trajeto e o mapa mostram "Prédio da equipe (Polo de Tecnologia)", separado do "Instituto (ambulatório)" | `capturas/saude/00008.png`, `00101.png`; `scripts/mechanics/portal_vagas.rpy:49`; `data/mapa_cidade.rpy:51` | "Fui ao lugar errado?" | média | Perguntar onde Bia trabalha |
| Amizade aparece como "barra" e "+0,5", sem dizer para que serve. Não precisa revelar limites do convite | `.../atual/guia_3_celular.png`; `capturas/saude/00143.png` | Conversa não parece escolha com sentido | média | Perguntar o que o +0,5 muda |
| A abertura do tempo livre mistura "grupo de estudos com César", "Estudar com o grupo", "Faculdade", "folha nova" e "catálogo", com parte em letra pequena | `capturas/saude/00094.png` | Lê duas ofertas como coisas repetidas e vai direto ao mapa | média | Pedir que diga o que há de novo |
| "Esse é o mapa da cidade" é dito sem mapa na tela | `capturas/saude/00096.png` | Olha em volta procurando | baixa | Partida nova |
| Na primeira cena livre há um "1" no aparelho do canto, que ninguém menciona | `capturas/saude/00096.png` | Curiosidade sem saber se pode abrir agora | baixa | Ver se Bia toca no ícone |

Descoberta, não falta: o quarto tem o botão "Objetos desta sala" (`capturas/saude/00002.png`; `scripts/mechanics/favores_interacao.rpy:153`). Bia tenderia a clicar direto nas coisas antes de notá-lo.

## O que Bia adorou
- Tocar nas coisas: pegar os objetos e olhar o quadro, o post-it e as pastas (`00057.png`).
- Gente explicando com exemplo: a recepcionista de Emily e o risoto de Joseph (`00121.png`, `00132.png`).
- O resumo "Ficou para outra vez... é a mesma conta da capacidade no planejamento" (`00143.png`): entende que escolher já era conteúdo.

## Três pedidos de evolução
1. **Ousado: um caso antes da reunião.** Na chegada, uma recepcionista liga: "Perdi tudo de novo." Bia atende, escolhe o que perguntar e toca na tela dela para achar onde o cadastro sumiu. Na reunião, cada fase é explicada em cima desse caso ("onde isso teria sido evitado?"). Dois minutos, sem nota.
2. **Palavra que se toca.** Quando Lucas fala "CI/CD", a palavra fica marcada; um toque mostra uma frase dele ("é um robô que testa e publica para mim") e a guarda no notebook. Aproveita o destaque de cor que já existe para nomes e lugares.
3. **Mochila com uma escolha minha.** Antes de sair, Rafa pergunta o que vai além do kit: biscoito, guarda-chuva ou um enfeite. No mesmo dia alguém reage (César aceita o biscoito na reunião). Sem penalidade para nenhuma opção.
