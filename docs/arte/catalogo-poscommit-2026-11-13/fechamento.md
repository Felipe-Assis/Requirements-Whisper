# Fechamento da entrega de 13/11/2026

- [x] Integração de documentos, CGs, fachadas, conversas e retratos: `2d30817` na main local.
- [x] Proposta do campeonato, sem implementação: `6013fd5`.
- [x] Catálogo e ocorrências reconciliados: `96b3cd1`.
- [x] Conferência do coordenador: 61 testes Python do runtime, seis testes de ocorrências, lint limpo em 13/11 às 04:59, 792 arquivos/hashes, 2.875 links e 83 movimentos preservados.
- [x] Preservação dos 63 arquivos preexistentes conferida antes e depois da integração. Prévia de áudio externa preservada.

O relatório [QA](qa.md) e a lista seletiva registram o snapshot anterior a esta nota de fechamento. Não se alteraram runtime nem recursos visuais depois das verificações. Os checks de execução superados continuam invalidados; referência estática não equivale a playtest.

## Limites e conservação

Não foi produzida nova distribuição executável. A entrega está no projeto fonte canônico `Renpy Projects/Requirements-Whisper`. Testes dirigidos não substituem campanha completa, validação Web ou audição artística.

O C: ficou sem espaço durante o primeiro staging. Foram arquivadas 771 fontes nativas geradas e referenciadas pelos manifestos do projeto em `X:/dev-tmp/requirements-whisper/fontes-geradas-preservadas`, com conferência de SHA-256. O mapa está em [fontes-geradas-arquivadas.json](../mainquests-progresso-2026-11-13/fontes-geradas-arquivadas.json). Os arquivos de produção e referências preservadas no projeto permanecem disponíveis. Reter esse arquivo em X: conserva proveniência e comparação sem ocupar C:.

As pastas temporárias `X:/dev-tmp/requirements-whisper/avatares-integracao`, `presenca-elenco` e `cgs-sete` tiveram limpeza rejeitada pela política automática, conforme relatórios dos workers; nenhuma tentativa alternativa foi feita. Evidências permanentes estão no projeto. Não se criou Docker ou worktree nesta rodada.
