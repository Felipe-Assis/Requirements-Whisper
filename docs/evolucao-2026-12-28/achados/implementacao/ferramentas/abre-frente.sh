#!/bin/bash
# abre-frente.sh <nome> <base> <agente> <modelo> <titulo>
cd "C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper" || exit 1
n=$1; d=X:/dev-tmp/requirements-whisper/trabalho/evo-$n; [ -e "$d" ] && { echo "já existe $d"; exit 1; }
git worktree add -q --no-checkout -b evo/$n "$d" "$2" && cd "$d" || exit 1
git sparse-checkout set --no-cone '/*' '!/docs/arte/**' '!/docs/catalogo/**' '!/docs/validacao/**' '!/docs/reviews/**' '/docs/arte/**/*.md' '/docs/arte/**/*.json' '/docs/validacao/*.json' && git checkout -q && git log --oneline -1
timeout 100 orca orchestration worker-start --environment local --spec-file "X:/dev-tmp/requirements-whisper/evolucao/briefs/$n.md" --task-title "$5" --worktree "path:$d" --agent "$3" --model "$4" --effort high 2>&1 | grep -iE "dispatch|error|fail" | cut -c1-200 | head -4
