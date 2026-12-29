# Restrições do Ren'Py e decisões de arquitetura

> **Documento vivo.** Consolida o que sobrou de valor duradouro das três análises de 2026-06-06
> (`reestruturacao-projeto.md`, `migracao-renpy-8.5.3.md`, `pontos-criticos.md`), removidas em
> 2026-08-22 depois que a refatoração e a migração 8.5.3 foram concluídas. O texto integral delas
> continua no histórico do git (`git log --diff-filter=D --name-only -- docs/`).

---

## 1. Restrições do modelo Ren'Py (respeitar sempre)

Ren'Py não é uma app Python comum. Estas restrições determinam o que é seguro mudar:

- **Namespace `store` único e global.** Dividir arquivos **não** cria módulos nem escopo. Cada
  variável precisa de `default` em **exatamente um** lugar — duas declarações causam sobrescrita
  silenciosa. Rode o lint para conferir.
- **🔒 Regra de ouro: RELOCAR, nunca RENOMEAR identificadores.** Mudar a **localização** de um
  `default` é grátis; mudar o **nome** de uma variável salva ou de um `label` **invalida saves**
  (o `store` e a pilha de `call` são serializados no save).
- **Labels resolvem globalmente.** Mover um `.rpy` entre pastas não afeta `jump`/`call` — por isso
  a reorganização de cenas em `story/actN_*/` foi segura. Renomear **arquivos** também é grátis.
- **Paths de asset são literais.** Mover um `.png`/`.ogg` exige editar **todas** as strings que
  apontam para ele — ao contrário de mover um `.rpy`.
- **Ordem de init.** `define` (prio 0) roda antes de `init python` de mesma prioridade. Tabelas que
  referenciam `NOME_*`/`COR_*` (`AMIGOS_DATA`) **devem** ficar em `init python` prio 0 — **não** em
  `python early` nem prioridade negativa (`NameError`). `generate_user_id` fica em `init -1`, antes
  do `default user_id`.
- **Módulos `.py` puros:** se extrair algo para `game/python/`, **não** importe `store` no topo do
  módulo — receba `base_url`/`user_id`/`assistant_id` por **parâmetro**.
- **Estado transitório não deve ser `default` "puro".** Todo `default` entra no save. Desde o 8.5 as
  variáveis `default` são salvas/carregadas como variáveis normais e só reinicializam num
  start/restart real — por isso o chat reseta o estado transitório em `after_load` (ver §3).

## 2. O que **NÃO** fazer (descartado por revisão adversarial)

Propostas avaliadas e rejeitadas — refazê-las é churn ou bug:

1. **Aprofundar a taxonomia de pastas.** A árvore atual (`story/ logic/ data/ ui/ python/` +
   `scripts/mechanics/`) já captura ~90% do valor. Mais camadas dão **ilusão** de módulos que o
   `store` global não tem.
2. **Espalhar os `default` de estado por mais arquivos.** Em namespace único isso multiplica o risco
   de colisão sem ganho de escopo.
3. **Extrair o chat para um `chat_client.py` "testável".** A função bate num IP fixo numa thread e o
   caminho web é um stub; não há teste unitário realista que justifique importar o pior gotcha do
   Ren'Py (thread + mutação de store + pyodide).
4. **🔴 Mexer no fluxo `call`/`jump` das cenas ou "reativar" `scene_2_escritorio`.** O fluxo atual
   está **correto**: `scene_1` termina em `jump scene_2_escritorio`; a `scene_2`, se
   `chosen_job == "saude"`, toca a intro e dá `return` (volta ao `script.rpy`, que chama a
   `scene_3`); caso contrário dá `jump scene_1_quarto` para o jogador **re-escolher o emprego**.
   Ou seja: a `scene_2` está **intencionalmente** fora da call-chain e o jump-back é **lógica de
   retry**, não bug. Converter para call/return duplicaria a cena e corromperia a pilha.
5. **Unificar `inventario` vs `inventory`.** São sistemas distintos: `inventario` (pt) é o estado
   **real** lido nas condições de vitória da `scene_21`; os `item_*` booleanos são o sistema da
   **UI**; `inventory_enabled` é uma flag legítima de gating. O órfão `inventory` já foi removido.
   **Não renomeie `inventario`** (quebra saves e a lógica da `scene_21`).
6. **Bikeshedding de organização** (ex.: `data/transforms.rpy` vs `ui/transforms.rpy`) para poucos
   blocos de 4 linhas.

## 3. Migração 8.5.3 — o que mudou e por que as flags são explícitas

Concluída em 2026-06-06 na branch `migracao-8.5.3` (8.3.7/Python 3.9 → 8.5.3/Python 3.12).
Referência para uma futura atualização de engine:

| Mudança da engine | Versão | Como este projeto lida |
|---|---|---|
| Python 3.12 (bytecode 3.9 incompatível) | 8.4 | `force_recompile: true` no `project.json`; purgar `game/cache` + `.rpyc` ao trocar de SDK |
| `show expression "x"` ≡ `show x` | 8.4 | `define config.old_show_expression = True` (pop-ups de item dependem do comportamento legado) |
| Oversampling automático / mipmaps | 8.4/8.5 | Backgrounds usam `Transform(xysize=...)`; ficar de olho em nitidez high-DPI |
| `default` salvo/recarregado como variável normal | 8.5 | Replay usa `renpy.full_restart()`; estado transitório do chat reseta em `after_load` |
| `zoom` passa a afetar o eixo Z | 8.5 | `define config.zoom_zaxis = False` (preserva o enquadramento 2D dos transforms `*_zoom`) |
| `pygame_sdl2` removido / Live2D 5.3 | 8.5 | N/A — não são usados |

**⚠️ Armadilha do `config.version`:** o layer de compat (`renpy/common/00compat.rpy`) faz parse de
`config.version` e aplica shims por versão. Com `"1.0"` os shims antigos se aplicavam **por
acidente**. Por isso `config.zoom_zaxis` e `config.old_show_expression` estão setados
**explicitamente** em `options.rpy` — o comportamento não depende mais do parse da versão. **Não
remova essas duas linhas** sem revalidar o enquadramento dos sprites e os `show expression` de item.

**⚠️ Regra de threading do chat (load-bearing):** a worker thread **não pode** mutar o `store`. Ela
só escreve no buffer transitório `pending_response` e chama `restart_interaction()`; o
`timer 0.1 repeat True` da tela `chat_with_backend` roda `drain_pending_response()` na main thread —
único lugar que escreve em `chat_history` e limpa `is_waiting`. O callback `__reset_chat_transient`
(`config.after_load_callbacks`) impede que um save feito durante "está digitando…" trave o chat.

## 4. Verificação (não há suíte de testes)

O gate é **lint + playthrough manual**. No Windows o `renpy.exe` não escreve no console, então rode o
lint pelo Python embutido do SDK:

```powershell
& "C:\Program Files (x86)\renpy-8.5.3-sdk\lib\py3-windows-x86_64\python.exe" `
  "C:\Program Files (x86)\renpy-8.5.3-sdk\renpy.py" `
  "c:\Users\Felipe\Documents\GitHub\Renpy Projects\Requirements-Whisper" lint
```

**Estado atual (2026-08-22):** lint 8.5.3 **100% limpo** — 0 erros, 0 avisos, 0 notices.
728 blocos de diálogo, 49 menus, 121 imagens, 31 telas.

Os classes de defeito encontradas na auditoria de 2026-06-06 (P1–P7: imagens/atributos ausentes,
id de contato errado, replay sem reset, softlock do chat, transform indefinido) estão **todas
corrigidas**. Ao mexer no projeto, use-as como checklist de regressão — a lista resumida está em
[`.claude/CONVENTIONS.md`](../.claude/CONVENTIONS.md) §I.

## 5. Checklist para uma futura migração de engine (8.6+)

1. Instalar o SDK novo mantendo o atual para rollback.
2. Purgar `game/cache` + `*.rpyc`/`*.rpymc`/`*.rpyb`; Force Recompile.
3. Lint no SDK novo → comparar com o baseline limpo acima.
4. Ler o changelog atrás de mudanças em: semântica de `default`, `zoom`/render, `show expression`,
   threading, e disponibilidade de `requests` no runtime empacotado.
5. Playthrough dirigida com foco em: chat (enviar/receber, salvar durante "digitando…"), save/load,
   "Jogar novamente" no epílogo, enquadramento de sprites `*_zoom` e pop-ups de item.
6. Regenerar o esqueleto de tradução (`translate english`) se paths mudarem.
