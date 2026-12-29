# CONVENTIONS.md — Requirements-Whisper

> Documento de referência compartilhado. Agentes referenciam seções por `§` (ex.: `CONVENTIONS.md §A`).
> Regras detalhadas de arquitetura, comandos e fluxo de trabalho estão em `../CLAUDE.md`; este
> documento **distila** as políticas mais críticas para acesso rápido e não duplica o `CLAUDE.md`.
>
> Estado do projeto: refatoração e migração para **Ren'Py 8.5.3 (Python 3.12) concluídas**.
> Última revisão: 2026-08-22.

---

## §A Regra de ouro: RELOCAR, nunca RENOMEAR identificadores

> **Nenhuma variável `default` salva e nenhum `label` ganha nome novo.**

O `store` do Ren'Py é serializado no save junto com a pilha de `call`. Renomear qualquer
`default`-variável ou `label` **quebra saves existentes** e pode corromper o estado de jogos em
andamento. As únicas exceções seguras são:

- **Arquivos** `.rpy`: renomear/mover o arquivo é grátis — labels resolvem globalmente.
- **Literais de texto** (`_()`): envolver strings de UI em `_()` é save-safe (só afeta strings).

Detalhes e o resto das restrições do modelo Ren'Py: `../docs/restricoes-e-decisoes.md` §1.

---

## §B Verificação: lint + playthrough manual

Não há suíte de testes, Makefile, nem CI. A única verificação automatizada é o lint do SDK. No
Windows o `renpy.exe` **não escreve no console** — rode pelo Python embutido do SDK:

```powershell
& "C:\Program Files (x86)\renpy-8.5.3-sdk\lib\py3-windows-x86_64\python.exe" `
  "C:\Program Files (x86)\renpy-8.5.3-sdk\renpy.py" `
  "c:\Users\Felipe\Documents\GitHub\Renpy Projects\Requirements-Whisper" lint
```

**Baseline:** o lint 8.5.3 está **100% limpo** (0 erros, 0 avisos, 0 notices — verificado em
2026-08-22). Logo, **qualquer** saída do lint é regressão introduzida pela mudança em avaliação.
O SDK 8.3.7 continua instalado apenas como rollback.

Verificação completa = lint + playthrough manual do trecho afetado.

`log.txt`, `errors.txt` e `traceback.txt` na raiz são **gitignored** e regenerados a cada execução;
uma cópia parada no working tree pode ser mais velha que o código. Regenere rodando o jogo — nunca
tire conclusões da cópia que já está no disco.

---

## §C Fluxo da história

A ordem narrativa vive **exclusivamente** na lista de `call`s em `game/script.rpy` (`label start`).
As cenas não se auto-descobrem. Para alterar a sequência de cenas, edite a lista de `call`s em
`script.rpy` — somente lá.

`scene_2_escritorio` está **intencionalmente** comentada fora da cadeia principal (branch via `jump`,
com jump-back para `scene_1_quarto` = re-escolha de emprego). Isto **não é um bug** — ver
`../docs/restricoes-e-decisoes.md` §2.4.

O epílogo oferece replay via `renpy.full_restart()` (restart real que reinicializa todos os
`default`) — **não** troque por `jump start`.

---

## §D Estado: flat `default` globals, store único

O estado do jogo é um conjunto plano de variáveis `default` em `game/logic/`
(`state_flags.rpy`, `state_time.rpy`, `state_progress.rpy`, `state_player.rpy`, `friendship.rpy`),
todas no namespace global `store` do Ren'Py — sem classes, sem módulos separados de escopo.
Conteúdo estático (personagens, nomes, itens, áudio, backgrounds, `AMIGOS_DATA`) fica em `game/data/`.

- Todo `default` é **salvo automaticamente** no save.
- Cada `default` deve existir **uma única vez** em todo o projeto (colisão causa sobrescrição silenciosa).
- Tabelas que referenciam `NOME_*`/`COR_*` devem ficar em `init python` prio 0 (não `python early`).
- `generate_user_id` (`game/python/user_id.rpy`) fica em `init -1`, antes do `default user_id`.
- Estado transitório do chat (`is_waiting`, `user_input`, `server_response`, `pending_response`) é
  `default` mas **resetado em `after_load`** — ver §G.

---

## §E Telefone: gating de 2 flags

Cada contato é controlado por **duas flags independentes**:

| Flag | Semântica |
|---|---|
| `contato_<id>` | O jogador já conheceu este contato (mostra na grade de Contatos). |
| `disponivel_<id>` | O contato pode ser chamado agora (click habilitado). |

Ao editar uma cena, chame **`set_available(...)`** (definido em `game/logic/state_flags.rpy`) no
início do label para declarar quem está fisicamente presente: ele zera todos os
`disponivel_developer_*` e liga só os ids passados (`set_available('all')` = todos). Exceções
deliberadas: `scene_5`/`scene_7` mantêm blocos inline parciais e a disponibilidade das doutoras é
setada por linhas explícitas na `scene_21`.

Contato indisponível é renderizado em cinza e não é clicável na tela de Contatos.

---

## §F Personagens: sempre via `NOME_*` defines

**Nunca hardcode nomes como `"Emily"` ou `"Lucas"` em diálogos ou telas.** Use sempre os defines
`NOME_*` (`game/data/character_names.rpy`, junto com as cores `COR_*`).

**Adicionar um novo contato exige tocar todos estes pontos (sem exceção):**

1. `game/data/characters.rpy` — `Character()` + `image` mappings.
2. `game/data/character_names.rpy` — `NOME_<ID>` e `COR_<ID>`.
3. `game/logic/state_flags.rpy` — `default contato_<id>`, `default disponivel_<id>` e o id na lista
   `DEVELOPERS`; `game/logic/friendship.rpy` — `default amizade_<id>`.
4. `game/data/friends_data.rpy` — entrada em `AMIGOS_DATA` (`{name, portrait, assistant_id, desc}`)
   e o id em `CONTACTS_ORDER`.

A grade de contatos é **data-driven** (`for cid in CONTACTS_ORDER: use contact_tile(cid)`), assim como
o inventário (`ITENS_ORDER` + `inventory_tile`) — **não** crie bloco de UI por contato/item.

---

## §G Chat: cliente LLM load-bearing

O chat é um cliente HTTP real (`game/python/chat_backend.rpy`), não diálogo scriptado. Pontos
críticos a preservar em qualquer edição:

- **Endpoint único:** `define BACKEND_BASE_URL` — não reintroduza URL hardcoded.
- **Split desktop/web:** desktop usa `threading.Thread` + `requests`; web é detectado por
  `renpy.variant("web")` (não por `import emscripten`) e usa `js.fetch`.
- **Normalização defensiva de resposta:** o backend pode retornar uma `string`, uma JSON list
  (`[...]`) ou uma lista stringificada. Existe **um** `normalize_resposta()` — não duplique.
- **🔴 Regra de threading (8.5-safe):** a worker thread **não pode mutar o `store`**.
  `process_respostas` só escreve o buffer `pending_response` e chama `restart_interaction()`; o
  `timer 0.1 repeat True` da tela `chat_with_backend` roda `drain_pending_response()` na **main
  thread** — único lugar que faz append em `chat_history` e limpa `is_waiting`.
- **Estado transitório:** `__reset_chat_transient` está registrado em `config.after_load_callbacks`
  para que um save feito durante "está digitando…" não trave o chat ao carregar.

Veja `CLAUDE.md §AI chat` para detalhes de implementação.

---

## §H Commits

- Linha de assunto única e concisa; **sem** trailers `Co-Authored-By` ou "Generated with".
- **Não commitar** bytecode nem artefatos regeneráveis (`*.rpyc`, `*.rpyb`, `game/cache/`,
  `game/tl/`, `log.txt`/`errors.txt`/`traceback.txt`) — já cobertos pelos `.gitignore`.

---

## §I Classes de regressão conhecidas (ex-P1–P7)

A auditoria de 2026-06-06 encontrou 7 defeitos (P1–P7). **Todos foram corrigidos** e o lint 8.5.3
está limpo. A lista sobrevive como **checklist de regressão** — são as maneiras já comprovadas de
quebrar este jogo:

| # | Classe de defeito | Como evitar hoje |
|---|---|---|
| **P1** | Arquivo de imagem ausente via `show expression "<path>"` (o lint não pega: o caminho é string avaliada em runtime) | Prefira imagens **definidas** (`show item notebook_fechado`) a `show expression`; `config.missing_image_callback` em `options.rpy` é rede de segurança, não substituto |
| **P2** | Atributo de sprite inexistente (`show dev_X enthusiastic`) | O lint pega — rodar §B; adicionar alias em `data/characters.rpy` |
| **P3** | Imagem/background referenciado mas nunca definido (`bg creditos`) | O lint pega — rodar §B |
| **P4** | Id de contato errado (ex.: `"amizade_doutora_2"` em vez de `"doutora_2"`) → persona/portrait/afinidade errados, silenciosamente | Ids canônicos vêm de `CONTACTS_ORDER`; a grade data-driven elimina a classe — não volte a escrever tiles por contato |
| **P5** | Replay sem reset de estado (`jump start`) → final "excelente" imerecido no 2º ciclo | Manter `renpy.full_restart()` no epílogo (§C) |
| **P6** | Save durante request do chat → `is_waiting=True` persistido → softlock | Manter o dreno na main thread + `after_load` reset (§G) |
| **P7** | Transform indefinido no `at` (`left_zoom2` vs `left_zoom_2`) → NameError em runtime | O lint pega (`Could not evaluate`); transforms válidos em `ui/styles/sprite_transforms.rpy` |

Contexto completo da auditoria original: histórico do git (`docs/pontos-criticos.md`, removido em
2026-08-22 após todas as correções).
