# Mudanças propostas nos guias de agentes

**Aplicadas em 29/12/2026**, no commit `e6694f3d`, com a aprovação do dono. Os textos antigos estão em [anterior/](anterior/).

As duas propostas partem do `CLAUDE.md` da pasta de trabalho, incluindo as alterações locais. Têm o mesmo corpo para poderem substituir os guias da raiz após aprovação. Por isso, os links dentro delas são relativos à raiz do projeto.

## Correções

| Mudança | Motivo e evidência |
| --- | --- |
| Atualizar para 1.8.2, português brasileiro com inglês parcial e SDK 8.5.3 | A versão 1.1 ficou para trás. A configuração de idioma oferece English (parcial). A validação e o empacotamento web usam o SDK 8.5.3. Evidência em `game/options.rpy:26`, `game/screens.rpy:1047–1048`, `tools/build-itch-web.py:21,75`. |
| Identificar as empresas e produtos atuais | Saúde é ISR-UG/ByeByeFumo. A Startup é GranaGo. No Grupo Vértice, Compasso é o projeto e SGC continua como sistema de registro. Evidência em `game/data/routes.rpy:7–45`, `game/story/rota_corporativo/co_05_entrevista.rpy:35,187`. |
| Especificar o que a contagem de cenas inclui | Saúde tem 20 `call scene_*` na sequência mais a chegada por `jump`. Startup e Corporativo têm 18 chamadas principais cada. A contagem exclui a abertura, o epílogo, o tempo livre e as cenas chamadas de dentro dessa sequência. Evidência em `game/script.rpy:7–52`, `game/story/act1_descoberta/scene_1_quarto.rpy:167`, `game/story/rota_startup/rota_startup.rpy:8–50`, `game/story/rota_corporativo/rota_corporativo.rpy:9–52`, `game/story/rota_startup/st_16_codificacao.rpy:336`, `game/story/rota_corporativo/co_16_codificacao.rpy:268`. |
| Trocar as instruções de chat remoto pelas do chat roteirizado | O desktop e a web usam o mesmo roteiro de conversas locais. Retirei endpoint, `assistant_id`, envio HTTP, thread e normalizador da descrição vigente. Os nomes legados do arquivo, da tela e do callback continuam importantes para compatibilidade. Evidência em `game/python/chat_backend.rpy:1–16`, `game/scripts/mechanics/chat_screen.rpy:65–80,232–269`, `game/logic/chat_roteiro.rpy:98–113,156`. |
| Corrigir a disponibilidade e a recompensa de amizade | A grade admite leitura do histórico quando o envio está indisponível. A ordem inclui contatos além da equipe. A amizade é concedida pelo roteiro quando aplicável. Evidência em `game/scripts/mechanics/contacts_screen.rpy:30–66,108–113`, `game/logic/chat_roteiro.rpy:28–37,98–113`, `game/logic/state_flags.rpy:96–109`. |
| Corrigir a descrição de `tl/` | O inglês parcial está no Git. O comando de tradução atualiza o esqueleto e seu diff precisa ser revisto. Evidência em `game/tl/english/common.rpy:1`, `game/screens.rpy:1047–1048` e `docs/APRENDIZADOS.md:161–163`. |
| Dar comandos válidos para Windows, web, testes e autopiloto | O launcher recebe `distribute`; o projeto recebe `lint` e `test`. O projeto tem scripts específicos de build desktop e web e workflow iOS. `game/tests/` existe e sai dos builds. Evidência em `tools/build-windows.ps1:14–18,36–46`, `tools/build-itch-web.py:75–80,160–175`, `.github/workflows/ios.yml:1–17`, `game/options.rpy:195`, `game/tests/autopiloto.ps1:1–15`, `game/tests/rotas.rpy:2–62`. |
| Corrigir a proteção do perfil de teste | `--savedir` deixa o SDK ler e escrever `game/saves`. Há suítes com destinos de captura explícitos. Use cópia exclusiva e confira os destinos. Evidência em `docs/APRENDIZADOS.md:15–17,69–71,137–139`. |

## Entrou ou ficou mais explícito

| Mudança | Motivo e evidência |
| --- | --- |
| Refatoração preserva a experiência e os identificadores usados em saves | A regra se aplica a mudanças de localização sem alterar conteúdo. Estado salvo usa `default`; constantes usam `define`. Evidência em `docs/restricoes-e-decisoes.md:14–32` e nos retornos estáveis de `game/script.rpy:7–52`. |
| Consulta a fichas e rota antes de editar cenas | Separar o que a pessoa sabe da direção sugerida evita falas que importam outra alternativa ou inventam biografia. Evidência em `docs/personagens.md:3–28`, `docs/rotas/startup.md:1`, `docs/rotas/corporativo.md:1`. |
| Preservar IDs das falas com tradução e revisar o áudio associado | O mesmo ID permite ao inglês e à dublagem localizar a fala. Mudança de sentido exige revisão de ambos. Evidência em `docs/APRENDIZADOS.md:161–163` e, no SDK, `renpy/translation/__init__.py:343–379`, `renpy/common/00voice.rpy:345–379`. |
| Incluir verificação de acessibilidade para a tela alterada | Já há alternância de texto, movimento e transições e rótulos acessíveis na grade. Evidência em `game/screens.rpy:11–16,1069–1087`, `game/scripts/mechanics/contacts_screen.rpy:40–56`. |
| Apontar para o fluxo de áudio aprovado e preservar referência e licença | O projeto já registra a procedência das tomadas e usa referências específicas. Clonagem de referência humana exige autorização. Evidência em `tools/audio/README.md:62,78–94,124–128` e no kit recebido, linhas 421 e 532–538. |
| Manter as orientações locais recentes de arte e migração | O estilo C, a pose âncora, o enquadramento e as flags do Ren’Py seguem vigentes. Evidência em `CLAUDE.md:78–83`, `docs/arte/README.md:14,107–108`, `game/options.rpy:29–39` e `docs/APRENDIZADOS.md:3–5`. |

## Saiu ou ficou no documento da tarefa

| Mudança | Motivo e evidência |
| --- | --- |
| Retirar o mínimo histórico 8.2+/Python 3.8+ e a afirmação de ausência de CI | Os comandos têm como alvo o SDK testado pelo projeto e há build iOS automatizado. Evidência em `tools/build-windows.ps1:8,14–18`, `tools/build-itch-web.py:21`, `.github/workflows/ios.yml:1–17`. |
| Encurtar listas duplicadas de contatos, funções e flags | A versão proposta indica os pontos que definem o comportamento. Isso evita manter um segundo cadastro que envelhece quando a cidade ganha contatos. Evidência em `game/data/routes.rpy:14–71` e `game/logic/chat_roteiro.rpy:28–37`. |
| Limitar a referência ao documento de arquitetura aos contratos que ainda valem | O documento conserva o histórico do chat HTTP e descreve a época anterior às suítes. A proposta indica diretamente as seções atuais de chat e testes. Evidência em `docs/restricoes-e-decisoes.md:43–45,79–96`, `game/python/chat_backend.rpy:1–16` e `game/tests/rotas.rpy:2`. |
| Manter instalação de ferramentas, roteiro de voz, metas de volume e calendário fora dos guias | São escolhas de produção específicas. O pipeline já existe, e a rodada vai alterar o texto de cenas cogitadas para voz. Evidência em `tools/audio/README.md:30–76,124–140` e `propostas-rodada-3.md:7–16,74–81,100–122`. Modelos, Git e limpeza continuam nas orientações globais. |

## Perguntas para o dono

- Quais cenas devem abrir o piloto da Saúde e do Corporativo? Na Startup, a entrevista da Bia, a escrita, a revisão e o lançamento eram o recorte inicial. Vale aprovar só os trechos que já estiverem estáveis. Evidência em `propostas-rodada-3.md:74–81` e no brief comum da rodada 4.
- Quando a pessoa escolher English (parcial), a voz em português deve continuar disponível ou ficar em silêncio por padrão? O ID pode ser compartilhado pelas duas línguas. Evidência em `game/screens.rpy:1047–1048` e no SDK, `renpy/translation/dialogue.py:226–267`.
- Onde a proveniência de arte e áudio deve aparecer para quem baixa o jogo: na tela de créditos, num arquivo que acompanha a distribuição ou nos dois? Hoje já há tela de créditos e documentos de produção. Evidência em `game/story/epilogue/scene_epilogo_conquistas_final.rpy:104` e `tools/audio/README.md:78–94`.

Validação desta proposta por leitura de código e fontes locais. Os links das propostas foram conferidos como caminhos relativos à raiz. Lint, suítes, jogo, exportação e geração de áudio ficam para a etapa de implementação.
