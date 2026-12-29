# Pesquisa: o celular dentro do jogo

Data: 2026-12-29. Salvo indicação, as afirmações sobre outros jogos vêm do resumo da busca, sem leitura da página inteira. "Sugestão" é proposta nossa, não dado da fonte.

## 1. Câmera e foto

- **TOEM:** a câmera serve para resolver pedidos de moradores, não para encher álbum, e as tarefas se encadeiam bem. Reclamações: foto em preto e branco, sem filtros, pouca criação, tarefas repetitivas ([Nintendo World Report, página lida](https://nintendoworldreport.com/review/58343)).
- **Season:** elogio à câmera com zoom, foco e filtros e ao diário montado pelo jogador ([PetaPixel](https://petapixel.com/2023/02/06/season-a-letter-to-the-future-review-to-photograph-is-to-remember)). Há queixa de controle da câmera ([Softpedia](https://www.softpedia.com/reviews/games/playstation-5/season-a-letter-to-the-future-review-536910.shtml)).
- **Life is Strange:** fotos opcionais, como o autorretrato no espelho ([TheGamer](https://www.thegamer.com/life-is-strange-every-optional-photo/)). Em Reunion, perder uma foto bloqueia troféu ([guia](https://games.gg/life-is-strange-reunion/guides/life-is-strange-reunion-all-max-collectible-photo-locations/)).
- **Yakuza:** selfie pelo celular, com ajuste de enquadramento e expressão em Kiwami 2 ([GameSpew](https://www.gamespew.com/2018/08/how-to-take-photos-including-selfies-in-yakuza-kiwami-2/)). Pirate Yakuza guarda as fotos em álbum e tem rali de fotos ([Sportskeeda](https://sportskeeda.com/esports/is-photo-mode-like-dragon-pirate-yakuza-hawaii)).
- **A Normal Lost Phone:** fotos e músicas são pistas, e a interface natural é elogiada ([Pocket Gamer](https://www.pocketgamer.com/articles/072818/a-normal-lost-phone-review-a-mobile-based-narrative-adventure/)).
- **Bury Me, My Love:** fotos aparecem só de vez em quando na conversa; a apresentação foi vista como de uma nota só ([148Apps](https://www.148apps.com/reviews/bury-me-my-love-review)).

**Sugestão:** foto opcional, sempre em momentos marcados. Três filtros, legenda escolhida entre frases prontas (ou nenhuma), álbum no celular. Recompensa social: mandar a foto a um amigo rende uma resposta. Sem conquista que exija todas.

## 2. Ren'Py 8.5.3

| Recurso | O que faz | Serve para a foto? |
|---|---|---|
| `renpy.screenshot_to_bytes(size)` | PNG em bytes, exibível com `im.Data` ([doc](https://www.renpy.org/doc/html/screenshot.html)) | Só escondendo a interface antes |
| `renpy.screenshot(filename)` | Salva a tela em arquivo ([doc](https://www.renpy.org/doc/html/screenshot.html)) | Para "exportar foto" |
| `renpy.take_screenshot()` | Prepara a miniatura do save | Não |
| `renpy.render_to_surface(d)` / `render_to_file(d, nome)` | Renderiza um displayable; o arquivo é relativo à pasta base e `.png` ([doc](https://www.renpy.org/doc/html/screenshot.html)) | Possível, com ressalvas |

- A documentação avisa que os bytes podem entrar no save e em `persistent`, mas são grandes, e a função pode ser lenta. Sobre `render_to_file`, diz que não deve criar arquivos usados pelo próprio jogo ([doc](https://www.renpy.org/doc/html/screenshot.html)).
- No SDK local, `screenshot_to_bytes` e `screenshot` capturam toda a árvore desenhada, inclusive telas (`renpy/display/core.py`). `take_screenshot` está em `renpy/exports/displayexports.py`.
- Camadas: `config.layers` lista as camadas conhecidas ([config](https://www.renpy.org/doc/html/config.html)); `renpy.add_layer` cria outras ([imagens](https://www.renpy.org/doc/html/displaying_images.html)). O displayable `Layer("master")` mostra uma camada dentro de outra e é voltado a camadas destacadas ([displayables](https://www.renpy.org/doc/html/displayables.html)).
- Filtro: a propriedade de transform `matrixcolor` aceita `SepiaMatrix`, `SaturationMatrix`, `TintMatrix`, `BrightnessMatrix`, `ContrastMatrix` e outras ([matrixcolor](https://www.renpy.org/doc/html/matrixcolor.html)).
- Web: não há threads ([web](https://www.renpy.org/doc/html/web.html)). No código do SDK, `renpy.screenshot` na web dispara o download do arquivo (`core.py`, `FSDownload`).

**Sugestão (melhor caminho): guardar a receita, não a imagem.** No momento da foto, salvar só texto: nome do fundo, personagens e atributos, posições, filtro e legenda. `renpy.get_showing_tags` e `renpy.get_attributes` informam o que está na tela ([doc](https://www.renpy.org/doc/html/displaying_images.html)). O álbum remonta a cena com as imagens do jogo e aplica `matrixcolor`. Não captura interface, pesa quase nada no save e não depende de gravar arquivo, inclusive na web. Como as cenas com foto são marcadas, cada uma pode ter receita fixa, o que evita ler posições em tempo de execução. Limites: se a arte mudar, a foto antiga muda junto; câmera 2.5D e animações não são reproduzidas sozinhas.

## 3. Joguinhos com nível e amigo

- **Persona 5 Royal:** dardos com um parceiro, opcionais e pagos ([guia, página lida](https://samurai-gamers.com/persona-5/darts-mini-game-guide/)); jogar sobe o Baton Pass do parceiro ([MegaTen Wiki](https://megatenwiki.com/wiki/Baton_Pass)). Há falas do parceiro durante a partida.
- **Stardew Valley:** num evento, Abigail está presa na primeira fase de Journey of the Prairie King e pede ajuda; joga-se junto, e o mesmo jogo existe num fliperama do bar ([wiki](https://stardewvalleywiki.com/Abigail)).
- **Night in the Woods:** Demontower é um jogo dentro do computador da protagonista, com nove fases e chefe ([Gamepressure](https://www.gamepressure.com/night-in-the-woods/demon-tower/z9a0d4)); quem se aprofunda ganha mais ([PC Gamer](https://magzter.com/de/stories/Puzzle-Gaming/PC-Gamer/Night-In-The-Woods-Demontower-Minigame)).
- **Acessibilidade:** a diretriz é permitir pular o que não faz parte da mecânica central ([Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/offer-a-means-to-bypass-gameplay-elements-that-arent-part-of-the-core-mechanic-via-settings-or-in-game-skip-option/)); ver também o padrão "bypass" ([Accessible Games](https://accessible.games/accessible-player-experiences/challenge-patterns/bypass/)).

**Sugestão:** partida de 60 a 90 segundos, uma regra, recomeço imediato. Nível sobe por partida jogada (vitória só acelera). O amigo comenta o nível e o recorde dele. Nenhuma cena principal, rota ou final depende disso; no máximo falas e enfeites. Botão "pular", sem limite de tempo obrigatório.

## 4. Aplicativos

Vistos em outros jogos:

- Contatos, e-mail e apps simulados: [Simulacra](https://www.gamedeveloper.com/design/deep-dive-turning-phone-ux-into-game-mechanics-in-horror-game-i-simulacra-2-i-).
- Rede social, câmera, viagem, jogo e personalização de fundo e capa: The Sims 4 ([Sims Community](https://simscommunity.info/2022/07/27/the-sims-4-update-gives-smartphones-an-upgrade/), [Twinfinite](https://twinfinite.net/2022/07/all-new-apps-in-the-sims-4-phone-update/)).
- Clima que muda o que dá para fazer no dia: Persona 5 ([kamigame, em japonês](https://kamigame.jp/P5R/%E6%94%BB%E7%95%A5%E3%82%AC%E3%82%A4%E3%83%89/%E5%A4%A9%E5%80%99.html)). Não confirmamos que apareça num app.

**Sugestão** para a vida universitária (ideia nossa, sem fonte), só se cada um mudar uma fala ou decisão:

| App | Uso narrativo | Prioridade |
|---|---|---|
| Grupo da turma | fofoca, aviso, reação à foto | alta |
| Ônibus | "o seu passa em 12 min"; atraso justifica cena | alta |
| Bandejão | cardápio do dia vira convite para almoçar | alta |
| Tempo | chuva muda fala e fundo | média |
| Alarme | abre a semana | média |
| Gravador | grava entrevista com cliente e revisa depois; liga à elicitação de requisitos | média |
| Carona, biblioteca, lista da república, passos | só com cena própria | baixa |

Evitar app que só exibe número (passos, saúde).

## Não confirmado

- Câmera de celular em **A Space for the Unbound** e **Later Alligator**: nada encontrado.
- Filtro ou selfie em **NEEDY STREAMER OVERLOAD**, fotos em **Persona** e **Sims**: nada específico.
- Capturar só a cena com `render_to_surface(Layer("master"))`: não testado; a documentação não descreve esse uso.
- `render_to_surface`, `render_to_file`, `screenshot_to_bytes` e `matrixcolor` na web: a documentação não fala; testar num build web.
- Tamanho real de um PNG no save e tempo de captura: não medidos.
- Gravação em disco com `render_to_file` em instalação somente leitura ou web: risco suposto, não testado.
- Conversa sobre nível com um amigo que também joga, em Yakuza, Omori, Final Fantasy e Night in the Woods: não encontrada.
- Duração de 1 a 2 minutos como ideal: nenhuma fonte; é escolha de projeto.
- PetaPixel e a wiki de Journey of the Prairie King recusaram a leitura direta (403).
