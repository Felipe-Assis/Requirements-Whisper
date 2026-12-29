Pesquisa na web feita por agente (Claude Sonnet) em 28/12/2026. Nada foi instalado.

# Ferramentas do kit: o que vale para este jogo

Como ler: estrelas e datas vêm das páginas públicas (aproximadas). "8.5" diz se a fonte declara suporte ao Ren'Py 8.5; "n/d" = não declara. Não li o código das ferramentas. A coluna "Risco" resume o que a documentação diz; onde ela não fala de coleta de dados, isso **não** prova que não há.

## Ferramentas prioritárias

| Ferramenta | Existe? Licença, estrelas, última atividade | 8.5 | O que faz de verdade | Risco | Situação |
|---|---|---|---|---|---|
| [RenForge](https://github.com/alex-jordan547/renforge-mcp) | Sim. MIT, ~12, 12/12/2026, alfa | n/d | Servidor MCP: abre o jogo, avalia expressões, muda variáveis, captura, traduz, compila | Alto: injeta ponte no jogo, grava `.rpy` e `tl/`, baixa SDK, `uvx @latest` troca de versão a cada início | Redundante |
| [renpy-graphviz](https://github.com/EwenQuim/renpy-graphviz) | Sim. AGPL-3.0, ~185, 26/11/2026 (atualização de dependência) | n/d | Desenha labels e saltos; aceita marcações em comentários | Baixo: gera PNG. A versão web não diz se envia o roteiro | Testar. Não consegui conferir se segue `call` |
| [story-skills](https://github.com/danjdewhurst/story-skills) | Sim. MIT, ~600, 27/12/2026 | não se aplica | Skills e CLI de ficção em Markdown; `check`, `knowledge`, `import` | Médio: instala plugin e pacote npm; cria e altera Markdown próprio | Testar em cópia |
| [game-narrative](https://github.com/huoxuet/game-narrative) | Sim. MIT, ~1, 20/12/2026 | não se aplica | Skill só de texto: diálogo, elenco, falas que dependem de outra rota | Baixo: a página diz que não há scripts | Testar lendo o texto |
| [renpy-ui-screens](https://github.com/hexjasur/AGENTS.md/blob/main/skills/renpy-ui-screens/SKILL.md) | Sim. MIT, ~4, 25/12/2026 | n/d | Guia de GUI, telas, teclado e acessibilidade; sem comandos | Baixo no texto. O `npx skills` do kit executa código de terceiro | Redundante |
| [gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Sim. Apache-2.0, ~18,9 mil, 27/12/2026 | n/d | Guias genéricos (visual novel, UI, áudio) para vários motores | Médio: o comando do kit (`-y`) instala o pacote inteiro | Redundante |
| [ActionEditor3](https://github.com/kyouryuukunn/renpy-ActionEditor3) | Sim. Licença não aparece na página, ~195, 29/04/2025 | diz "7.4.5 em diante" | Edita câmera dentro do jogo e copia o código | Baixo: copia para a área de transferência | Redundante com `cam25_*` |
| [renpy-warp](https://github.com/furudean/vscode-renpy-warp) | Sim. MIT, ~15, 29/12/2026 (fuso) | "8.3+" | Extensão do VS Code: abre o jogo na linha, gerencia SDK | Médio: executa o jogo; tem recursos `.rpe`. O que grava em `game/` não consegui conferir | Só se o dono edita no VS Code |
| [renpy-lint-action](https://github.com/ProjectAliceDev/renpy-lint-action) | Sim. BSD-2, ~22, **15/01/2022** | n/d (exemplo usa 6.99; padrão 7.3.2) | Lint no GitHub Actions | Médio: CI de terceiro parado | Redundante |
| [Encyclopaedia](https://github.com/jsfehler/renpy-encyclopaedia) | Sim. MIT, ~61; versão 3.6.0 (12/2024), último envio 01/2025 (via [busca](https://renpy-encyclopaedia.readthedocs.io/)) | n/d | Glossário com telas e filtros | Baixo: código que entra no jogo e no save | Redundante (há caderno de registros) |
| [Accessibility Add-On](https://minute.itch.io/renpy-accessibility) | Sim. MIT, preço livre, sem data | n/d (comentários citam 6.11 e 7.3) | Fonte, tamanho, cor, avisos de som, desligar tremor, opacidade da caixa | Médio: substitui telas. **Não cita descrição de imagens** | Redundante; kit impreciso |
| [VNCCS](https://github.com/AHEKOT/ComfyUI_VNCCS) | Sim. MIT, ~1,9 mil, 16/12/2026 | não se aplica | Nós do ComfyUI: personagem, roupas, poses, emoções, fundos | Médio: baixa vários modelos; [vários são não comerciais ou restritos](https://github.com/AHEKOT/ComfyUI_VNCCS/blob/main/MODEL_LICENSES.md) (Qwen-Image 2.1, FLUX Klein 9B, Anima) | Não testar agora: o elenco já tem padrão de arte |
| [sprite-kit](https://github.com/LunarLabTech/sprite-kit) | Sim. MIT, 0, 28/12/2026, 3 commits | não se aplica | 15 expressões a partir de 1 imagem, via ComfyUI local | Médio: projeto recém-nascido; executa script. Modelos padrão Apache/MIT; `qwen21` é não comercial | Não testar |
| [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | Sim. Apache-2.0, ~15,6 mil, 17/03/2026 | não se aplica | Voz local, desenho e clonagem, com português | Baixo; consulta o Hugging Face mesmo com cache (`tools/audio/README.md`) | **Já em uso** (`tools/audio/produce.py`) |
| [Kokoro](https://github.com/hexgrad/kokoro) | Sim. Apache-2.0, ~11,2 mil, 06/08/2025 | não se aplica | Voz local leve, tem `pt-br` | Baixo | Redundante com Qwen |

## De passagem

- [renpy-skills](https://github.com/williamrstrebe/renpy-skills): existe, Apache-2.0, ~5, "experimental". Redundante com o `CLAUDE.md`.
- [novel-kit](https://github.com/someamount2190/novel-kit): existe, MIT, 0 estrelas, 1 commit. Não vale.
- [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios): existe, MIT, ~44,9 mil. Dezenas de agentes; grande demais para um jogo pronto.
- [renpy-agent](https://github.com/little-KaoKao/renpy-agent): existe, ~1, sem licença visível, README em chinês. Gera jogos do zero. Não usar.
- Extensão VS Code, Twine, Obsidian, Trello, Ren'Edit, Krita, Material Maker, Image Tools, Easy Ren'Py GUI, guia da NomnomNami, tutoriais da Feniks, Audacity, FFmpeg, Freesound, Kenney: **não conferi** nesta rodada. No Freesound a licença muda de som para som (conhecimento prévio, não conferido hoje).

## Afirmações do kit

| Afirmação | Marca | O que achei | Fonte |
|---|---|---|---|
| Testes automáticos no 8.5 | Confirmado | Entraram no 8.5.0. O projeto já os usa em `game/tests/` | [changelog](https://www.renpy.org/doc/html/changelog.html) |
| Sintaxe `testsuite`, `testcase`, `click`, `advance until screen "choice"`, comando `test` | Confirmado | Bate com a documentação. Não rodei o exemplo. Para avançar fala, usar `advance`, não `click` | [testcases](https://www.renpy.org/doc/html/testcases.html) |
| `config.label_overrides` | Confirmado | Redireciona `jump` e `call`. Não conferi se cobre o ponto de retorno de saves antigos; a regra "relocar, nunca renomear" continua valendo | [config](https://www.renpy.org/doc/html/config.html); SDK `renpy/script.py:1207` |
| `config.auto_voice = "voice/{id}.ogg"` | Confirmado | Toca o arquivo do ID se existir; se não, silêncio | [voice](https://www.renpy.org/doc/html/voice.html); SDK `common/00voice.rpy:348-367` |
| Editar a fala muda o ID | Confirmado | O ID é um resumo (MD5) de quem fala, atributos de expressão, texto, argumentos e `with`. Trocar só a expressão na linha também muda | SDK `ast.py:913-947`, `translation/__init__.py:343-358` |
| ...e "tradução e voz se perdem" | Impreciso | Dá para prender o ID antigo com `id nome_do_id` na fala. Sem isso, o áudio antigo deixa de tocar | [translation](https://www.renpy.org/doc/html/translation.html) |
| Mover fala para outro label muda o ID | Confirmado | O nome do label faz parte do ID | idem |
| Steam: declarar arte, voz, música, texto e tradução feitos por IA | Confirmado | Vale o que o jogador consome. Ganho de produtividade com assistente de código não é o foco. **Falta no kit:** IA gerando durante o jogo exige descrever as travas. (Correção da coordenação: o chat do jogo hoje é roteirizado e local; não há IA em tempo de jogo.) | [Steamworks](https://partner.steamgames.com/doc/gettingstarted/contentsurvey) |
| "Modelos de voz atuais da OpenAI" saem em 06/01/2027 | Impreciso | A data confere para `tts-1`, `tts-1-hd` e `gpt-4o-mini-tts`. A voz continua pelo `gpt-realtime-2.1-mini` | [deprecations](https://developers.openai.com/api/docs/deprecations) |
| Assinatura do ChatGPT não inclui API; CUDA 12.8 para RTX 50; Qwen FP8 ~20 GB | Não consegui conferir | Não pesquisei | - |

## O que testar (4, não 5)

Opinião. Nenhuma outra ferramenta justificou o quinto lugar.

1. **Qwen3-TTS com frases inteiras** (já instalado; o novo é a fala completa). Primeiro teste: 5 falas de um personagem de uma cena da Startup, geradas no `X:`, ouvidas fora do jogo, sem tocar em `game/`. Comparar sotaque, entonação e volume com as reações atuais. Depois, `auto_voice` numa cópia do projeto. Atenção: `game/logic/audio_local.rpy` já define `voice_tag`.
2. **renpy-graphviz.** Primeiro teste: copiar só os `.rpy` de uma rota para o `X:`, rodar o programa lá (nunca a versão web) e conferir 5 ligações à mão, principalmente `call`. Se o desenho perder os `call`, descartar.
3. **game-narrative.** Primeiro teste: ler o `SKILL.md` no GitHub e aplicar o método a um só caminho de uma rota, como instrução a um agente só de leitura. Sem instalar.
4. **story-skills.** Primeiro teste: ler o que o plugin instala; depois, em pasta isolada no `X:`, importar o texto de uma rota e rodar `check`. Contar acertos e alarmes falsos. Se o item 3 já resolver, não fazer.

## Redundantes ou a evitar

- **RenForge e lint-action:** há testes por rota, autopiloto (`game/tests/autopiloto.ps1`) e lint antes de cada commit.
- **ActionEditor3:** há câmera 2.5D própria e o skill `camera-25d`.
- **renpy-ui-screens, gamedev-agent-skills, renpy-skills, Game Studios:** o projeto já tem regras, skills e telas próprias.
- **Accessibility Add-On:** já há texto maior (`persistent.texto_maior`) e a leitura em voz alta do Ren'Py (self-voicing); trocar telas é risco sem ganho claro.
- **Encyclopaedia:** o caderno de registros cobre o papel.
- **Kokoro, `tools/vozes.py` do kit:** duplicam `tools/audio/`, que ainda fixa a revisão dos modelos.
- **A estrutura de pastas e a seção de refatoração do kit:** `docs/restricoes-e-decisoes.md` já rejeita aprofundar pastas, e a refatoração foi concluída.
