#!/bin/bash
# bateria.sh <branch> <nome> <lista.txt>: monta main+branch numa pasta própria, sem tocar no repositório, e prova.
# Lint primeiro (compila); depois as suítes em paralelo, cada uma pela fila.
cd "C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper" || exit 1
export E=X:/dev-tmp/requirements-whisper/evolucao; B=$1; N=$2; LISTA=$3; export D=$E/$N
[ -e "$D" ] && { echo "já existe $D"; exit 1; }
T=$(git merge-tree --write-tree main "$B") || { echo "conflito: $B com a main"; echo "$T" | tail -n +2 | grep -i conflict; exit 1; }
# Sem a lista, só o lint rodava e a saída era 0.
[ -s "$LISTA" ] || { echo "não achei a lista: $LISTA"; exit 1; }
mkdir -p "$D/projeto"; git archive "$T" game project.json docs/catalogo/amostras-audio/favores-piloto-20261114 | tar -x -C "$(cygpath -u "$D/projeto")"
# Um arquivo no lugar de game/saves: o motor desiste dessa pasta, e as suítes em paralelo não dividem mais preferências nem saves.
: > "$D/projeto/game/saves"
export SDK='C:/Program Files (x86)/renpy-8.5.3-sdk'
mkdir -p "$D/ev" "$D/sonia"; export RW_EV_DIR="$D/ev" RW_SONIA_CAPTURAS="$D/sonia" RW_CGS_FINAL=1
# "vida_retorno@2/4" roda só aquela parte da suíte (RW_PARTE). O motor resolve a lista ao compilar, então cada parte
# usa uma cópia por links (sem ocupar disco) em que só o arquivo da suíte e o cache são refeitos.
roda() { t=$1; unset RW_PARTE; r=""; [[ $t == *@* ]] && { export RW_PARTE=${t#*@}; r=.${RW_PARTE/\//de}; t=${t%%@*}; }; s=${t//::/.}; s=${s//:/.}$r; k=${t%%::*}; export RW_COBERTURA_DIR="$D/cobertura/${k//:/.}"; mkdir -p "$RW_COBERTURA_DIR"; unset RW_AUTOPILOTO RW_AUTOPILOTO_RELATORIO; J="$D/projeto"; if [ -n "$r" ]; then J="$D/projeto-$s"; cp -al "$(cygpath -u "$D/projeto")" "$(cygpath -u "$J")"; rm -rf "$J/game/cache"; find "$J/game/tests" \( -name "vida_lugares.rpyc" -o -name "${t%%::*}.rpyc" \) -delete; fi; p="$D/perfil-$s"; mkdir -p "$p" "$D/capturas-$s"; if [ "$s" = lint ]; then a=(lint); elif [[ $t == piloto:* ]]; then export RW_AUTOPILOTO=${t#piloto:} RW_AUTOPILOTO_RELATORIO="$D/$s.json" SDL_AUDIODRIVER=dummy; a=(); else a=(test "$t" --overwrite-screenshots); fi
  RENPY_PATH_TO_SAVES="$p" RW_INSPECAO_DIR="$D/capturas-$s" VAGAS="${VAGAS:-j1 1 2 3 4 5 6}" bash $E/vez.sh "$SDK/lib/py3-windows-x86_64/python.exe" "$SDK/renpy.py" "$J" "${a[@]}" --savedir "$p" > "$D/s-$s.txt" 2>&1
  c=$?; echo "$s saida=$c | $(tr -d '\0' < "$D/s-$s.txt" | tail -4 | tr '\n' ' ' | cut -c1-260)" >> "$D/resumo.log"; }
# Uma partida sorteada por rota joga com as animações ligadas.
um() { unset RW_AUTOPILOTO_EFEITOS; [[ $1 == piloto:*:23 ]] && export RW_AUTOPILOTO_EFEITOS=1; roda "$1"; }
export -f roda um
roda lint; grep -q "lint saida=0" "$D/resumo.log" || { echo "lint falhou"; exit 1; }
tr -d '\r' < "$LISTA" | grep -v '^$' | xargs -P "${TRABALHADORES:-13}" -I{} bash -c 'um "$1"' _ {}
echo fim; grep -v "saida=0" "$D/resumo.log" 
