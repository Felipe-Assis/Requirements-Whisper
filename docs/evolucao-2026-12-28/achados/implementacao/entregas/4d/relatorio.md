# 4D: versão leve, versão completa e créditos

31/12/2026, sobre `6070c197`. Claude Opus 5.6, esforço médio.

## Antes de publicar

A lista completa, com onde conferir cada item, está em [creditos.md](../../../../../itch/creditos.md).

1. **Onze MP3 antigos (dez músicas) estão sem licença registrada, e o jogo toca as dez.** Quatro trazem a Artlist na etiqueta; dois deles dizem *All Rights Reserved*. Com licença ou trocadas, é decisão do dono.
2. **Higgs Audio v3 só permite uso sem fim comercial.** Sem preço, anúncio ou doação na página. A lista de usos comerciais cita uso por gente de fora da organização; se houver dúvida, perguntar à Boson AI.
3. Sem origem ou sem licença conferida: "Opening", o despertador, os pesos do Stable Audio 3 e a licença do Maya1.
4. A disciplina aparece como Game Design na página publicada e como Projeto de Jogos no `README.md`. Usei a da página.

## O que mudou

**E02, créditos.** A tela Sobre tem quatro páginas no desenho do menu: o jogo, vozes, música e sons, letras e programas. A frase exigida pela Boson AI abre a primeira. A linha da Claire (Maya1) aparece sozinha quando a gravação dela entrar. A licença do Higgs e o `NOTICE.txt` vão em `game/licencas/`. A página da loja, as novidades e o texto dos downloads estão em `docs/itch/`.

**E01, peso.** Na montagem da leve, os WAV viram Vorbis e guardam o nome. Os originais não mudam.

| Pacote leve | Antes | Depois |
|---|---|---|
| Total extraído | 476,8 MB | 433,0 MB (−9%) |
| Primeiro carregamento, `game.zip` | 188,1 MB | 153,8 MB (−18%) |
| WAV, 1.126 arquivos | 79,9 MB | 13,8 MB (−83%) |
| Arquivos | 668 | 661 |

Nos dois pacotes, "Stay Focused" vai uma vez só. O `home_dreamy` em OGG e `images/_deprecated` ficam de fora.

| Pacote completo 1.8.2 | Tamanho |
|---|---|
| Windows | 2.204 MB |
| macOS | 2.213 MB |
| Linux | 2.150 MB |

Nos ZIP de Windows e macOS não há testes, documentos, ferramentas, saves nem arquivos de sistema. O do Linux passou pela conferência do próprio montador. Os três levam o roteiro em `.rpy`, como já acontecia. O nome da janela e o dos arquivos trazem a versão, e a tela Sobre diz se é a leve ou a completa.

**Versão.** A tabela do que trocar para 2.0.0 está em [itch-release.md](../../../../../itch-release.md#trocar-a-versão-para-200). `config.version` continua 1.8.2. O projeto não usa `script_version`, e nenhum teste compara o número.

## Provas

- **Som:** os 1.126 arquivos comprimidos abriram no Chromium com a duração e o volume do original. No jogo do navegador, três efeitos foram medidos na saída de som. Também tocaram pelo caminho de reserva, usado quando o navegador não aceita o formato.
- **Rede lenta:** cache vazio, 1,6 Mb/s depois do menu, entrevista da Startup com voz. Mediana de 0,3 a 0,5 s por fala e pior caso de 3,1 s. Sem limite de rede, o mesmo trecho não foi mais rápido (pior caso de 5,2 s), então a espera é da encenação e da máquina.
- **Limite dessa prova:** Chromium sem placa de vídeo e com o computador cheio. Falta Safari e celular de verdade.
- **Python:** dos 84 módulos de `tools/test_*.py`, 75 passam (`test_full_catalog` ficou fora, como pedido). Sete falham por arquivos de `docs/arte`, `docs/catalogo` ou `docs/validacao` que a cópia não traz: `catalog_preservation`, `catalogo_extras_manifest`, `harmonizacao`, `interiores_integracao`, `localizacao`, `revisao_rayane_italo` e `varal_serie`. `test_tampos` pede o `cv2`, que falta neste Python. `test_fusoes` acusa `st_16_codificacao.rpy:295`, já anotado para a frente da luz. O teste novo de som passou no Python do Chatterbox; sem soundfile ele é pulado.
- **Motor:** lint limpo e 122 casos em 11 suítes, sem falha: `evo_sobre` (11, nova), `evo_telas`, `capa_menu_principal`, `localizacao`, `music_player`, `audio_local`, `audio_direction`, `audio_reacoes`, `evolucao_corporativo`, `evo_papo_audio` e `evo_curtir`. Lint, `evo_sobre`, `audio_reacoes`, `localizacao` e `evolucao_corporativo` rodaram já com a `main` junta, que só trouxe documentos.
- Capturas da tela Sobre: [normal](sobre.jpg), [Texto maior](sobre_maior.jpg) e [celular, no navegador](sobre-celular.jpg).

Os pacotes foram montados antes de três acertos na tela Sobre: a licença do Ren'Py em português, o espaço abaixo das abas e o aviso da Boson AI maior. A captura de celular é a anterior. A suíte rodou com os três.

## Commits

`46cf021f` (peso), `68b18bd0` (créditos, loja e versão) e `fe02dbc3` (junção da `main`).

## Pendências e encaixes

- **`logic/intermissao.rpy:655`, `:657` e `:685`:** `renpy.loadable()` recebe o nome antigo do efeito. Por isso `audio/effects` (3,1 MB) continua no pacote. Com `renpy.loadable(rw_audio_filename(...))`, dá para tirar.
- **Menos partículas na leve:** a R4 pede, e nada no código separa isso. Não fiz.
- **Peso:** medir de novo quando as vozes da Claire e as últimas imagens entrarem. Sobram 67 MB até o limite do itch.io.
- **`creditos_finais`**, no epílogo, tem "Felipe Assis|" sem espaço e não cita a Boson AI. É de `game/story/`.
- **Source Sans 3:** somar aos créditos quando a letra entrar no jogo.

## Para traduzir

Todos os `_()` de `game/data/creditos.rpy`, mais "Sobre", "versão completa" e "versão leve, no navegador" em `game/screens.rpy`. As frases da Boson AI ficam em inglês. Os textos antigos da tela About saíram.

## Para o APRENDIZADOS

Tirar um arquivo do pacote exige procurar também `renpy.loadable()`: a troca de `config.audio_filename_callback` só vale na hora de tocar. O mapa perderia os sons de viagem sem erro nenhum.
