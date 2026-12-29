# Requirements-Whisper — Índice de Agentes Claude Code

> Estado: refatoração e migração para Ren'Py 8.5.3 **concluídas** (branch `migracao-8.5.3`).
> Última revisão: 2026-08-22.

## Agentes ativos

| Agente | Gatilho / Quando usar |
|--------|----------------------|
| `renpy-lint-doctor` | Verificar uma mudança Ren'Py, diagnosticar crash/red-screen, rodar o lint, interpretar `traceback.txt` |
| `renpy-reference-validator` | Validar referências que o lint não pega: `jump`/`call` a labels inexistentes, `show <tag> <attr>` vs `data/characters.rpy`, caminhos de imagem/áudio, consistência de ids de contato |
| `chat-backend-agent` | Mudar `BACKEND_BASE_URL`, novo `assistant_id` para um contato, diagnosticar chat travando / "está digitando…" |
| `screen-ui-agent` | Mudar layout/estilo de telas, mexer no `contact_tile`/`inventory_tile`, barra de amizade |
| `scene-author-agent` | Escrever ou editar uma cena, novo menu de escolha, ligar uma cena nova no chain de `call` em `script.rpy` |
| `i18n-tl-agent` | Embrulhar strings novas em `_()`, regenerar `tl/english/`, mexer no seletor de idioma |

## Agentes dormentes (planos já executados)

Mantidos como referência do processo; os planos que eles executam estão **concluídos** — não os
invoque para "executar o plano" de novo:

| Agente | Plano | Situação |
|--------|-------|----------|
| `refactor-restructure-agent` | `docs/plans/2026-06-06-refatoracao-manutenibilidade.md` | ✅ 6 fases concluídas. Útil só para novas mudanças estruturais, sob a Regra de Ouro (§A). |
| `renpy-migration-853-agent` | `docs/plans/2026-06-06-migracao-e-reestruturacao.md` | ✅ migração 8.5.3 concluída. Útil só para uma futura migração de engine (checklist em `docs/restricoes-e-decisoes.md` §5). |

## Sobre agentes vs. habilidades

Os **agentes** acima são executores isolados de contexto — invoque-os explicitamente para tarefas
focadas. Não há skills neste repositório (skills são companions passivos de edição, relevantes para
projetos maiores com múltiplos subsistemas).

## Gate de qualidade

> **Não há suíte de testes automatizados.** O gate é: lint do SDK 8.5.3 (comando exato em
> `CONVENTIONS.md §B`) + playthrough manual. O baseline é **lint 100% limpo** — qualquer saída é
> regressão. `log.txt`, `errors.txt` e `traceback.txt` são gitignored e regenerados a cada execução;
> regenere rodando, não confie na cópia que já está no disco.

## Referências

- Convenções do projeto: [`.claude/CONVENTIONS.md`](./CONVENTIONS.md) (§A–§I)
- Instruções gerais de sessão: [`CLAUDE.md`](../CLAUDE.md) na raiz do repositório
- Restrições do Ren'Py e decisões já tomadas: [`docs/restricoes-e-decisoes.md`](../docs/restricoes-e-decisoes.md)
- Planos concluídos (registro histórico): [`docs/plans/`](../docs/plans/)

> `.codex/` espelha estes agentes em formato TOML para o Codex; ao editar um agente aqui, atualize o
> `.toml` correspondente (ou apague o espelho se não estiver mais em uso).
