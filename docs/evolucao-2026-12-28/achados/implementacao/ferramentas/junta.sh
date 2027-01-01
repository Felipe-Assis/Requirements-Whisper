#!/bin/bash
# junta3.sh <branch> <nome> <suite...>: monta main+branch numa pasta própria, sem tocar no repositório, e prova.
# Lint primeiro (compila); depois as suítes em paralelo, cada uma pela fila.
cd "C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper" || exit 1
E=X:/dev-tmp/requirements-whisper/evolucao; B=$1; N=$2; shift 2; D=$E/$N
[ -e "$D" ] && { echo "já existe $D"; exit 1; }
T=$(git merge-tree --write-tree main "$B") || { echo "conflito: $B com a main"; echo "$T" | tail -n +2 | grep -i conflict; exit 1; }
mkdir -p "$D/projeto"; git archive "$T" game project.json | tar -x -C "$(cygpath -u "$D/projeto")"
# Um arquivo no lugar de game/saves: o motor desiste dessa pasta, e as suítes em paralelo não dividem mais preferências nem saves.
: > "$D/projeto/game/saves"
SDK='C:/Program Files (x86)/renpy-8.5.3-sdk'
roda() { t=$1; export RW_COBERTURA_DIR="$D/cobertura"; mkdir -p "$RW_COBERTURA_DIR"; s=${t//::/.}; s=${s//:/.}; unset RW_AUTOPILOTO RW_AUTOPILOTO_RELATORIO; p="$D/perfil-$s"; mkdir -p "$p" "$D/capturas-$s"; if [ "$s" = lint ]; then a=(lint); elif [[ $t == piloto:* ]]; then export RW_AUTOPILOTO=${t#piloto:} RW_AUTOPILOTO_RELATORIO="$D/$s.json" SDL_AUDIODRIVER=dummy; a=(); else a=(test "$t" --overwrite-screenshots); fi
  RENPY_PATH_TO_SAVES="$p" RW_INSPECAO_DIR="$D/capturas-$s" VAGAS="${VAGAS:-j1 1 2 3 4 5 6}" bash $E/vez.sh "$SDK/lib/py3-windows-x86_64/python.exe" "$SDK/renpy.py" "$D/projeto" "${a[@]}" --savedir "$p" > "$D/s-$s.txt" 2>&1
  c=$?; echo "$s saida=$c | $(tr -d '\0' < "$D/s-$s.txt" | tail -4 | tr '\n' ' ' | cut -c1-260)" >> "$D/resumo.log"; }
roda lint; for s in "$@"; do roda "$s" & done; wait; cat "$D/resumo.log"
