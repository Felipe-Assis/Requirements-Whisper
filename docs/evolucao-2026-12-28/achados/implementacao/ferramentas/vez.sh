#!/bin/bash
# vez.sh <comando...>: espera uma das 6 vagas da máquina, ordem de chegada, e roda o comando.
# Quem sai com 75 e repete o mesmo comando em até 4 minutos volta para o mesmo lugar da fila.
# A espera só usa comandos internos do bash: no Windows, abrir programas a cada volta ocupava o processador inteiro.
R=${VEZ_PASTA:-X:/dev-tmp/requirements-whisper/evolucao/.vagas}; F=$R-fila; mkdir -p "$R" "$F"; v=""; b=""
trap '[ -n "$v" ] && rm -f "$v/pid" && rmdir "$v" 2>/dev/null; [ -n "$b" ] && [ -z "$fica" ] && rm -f "$b"' EXIT; trap 'exit 130' INT TERM
V=(${VAGAS:-1 2 3 4 5 6}); ESPERA=${VEZ_ESPERA:-540}; t0=$SECONDS; limpa=0
shopt -s nullglob
vivo() { local x=""; { read -r x < "$1"; } 2>/dev/null; [ -n "$x" ] && kill -0 "$x" 2>/dev/null; }
k=$(printf '%s' "$PWD $*" | cksum | cut -d' ' -f1)
if [ -z "$VAGAS" ]; then
  for f in "$F"/*-"$k"; do vivo "$f" || { b=$f; break; }; done
  [ -z "$b" ] && b="$F/$(date +%s%N)-$k"
fi
minha_vez() {
  [ -z "$b" ] && return 0
  echo $$ > "$b"; local n=0 f
  for f in "$F"/*; do
    [ "$f" = "$b" ] && return 0
    vivo "$f" && n=$((n+1))
    [ $n -ge ${#V[@]} ] && return 1
  done
  return 0
}
# O arquivo .limite diz quantos jogos podem rodar ao mesmo tempo enquanto a pessoa usa o computador. Sem ele, valem só as vagas.
cabe() {
  local m="" q x n=" " c=0; { read -r m < "${R%/*}/.limite"; } 2>/dev/null; [ -z "$m" ] && return 0
  for q in "$R"/*/pid; do vivo "$q" || continue; x=""; { read -r x < "$q"; } 2>/dev/null
    [[ $n == *" $x "* ]] || { n="$n$x "; c=$((c+1)); }; done
  [ $c -lt "$m" ]
}
while [ -z "$v" ]; do
  # uma vez por minuto: tira da fila quem não volta há 4 minutos
  [ $SECONDS -ge $limpa ] && { limpa=$((SECONDS+60)); find "$F" -type f -mmin +4 -delete 2>/dev/null; }
  if cabe && minha_vez; then for i in "${V[@]}"; do
    p="$R/$i"
    if [ ! -d "$p" ] && mkdir "$p" 2>/dev/null; then echo $$ > "$p/pid"; v="$p"; break; fi
    # vaga largada por queda de luz ou processo morto há mais de 20 minutos
    if ! vivo "$p/pid" && [ -n "$(find "$p" -maxdepth 0 -mmin +20 2>/dev/null)" ]; then rm -f "$p/pid"; rmdir "$p" 2>/dev/null; fi
  done; fi
  [ -n "$v" ] && break
  [ $((SECONDS-t0)) -gt "$ESPERA" ] && { fica=1; echo "sem vaga em $((ESPERA/60)) minutos; repita o mesmo comando já, e o seu lugar na fila continua" >&2; exit 75; }
  sleep 9
done
[ -n "$b" ] && rm -f "$b"; b=""
echo "vaga ${v##*/} depois de $((SECONDS-t0)) s" >&2
# Jogo de teste abre no Desktop 1, fora da tela de quem usa o computador (lanca.py; RW_TELA=0 desliga).
a=(); for x in "$@"; do case "$x" in *renpy.py) a+=(X:/dev-tmp/requirements-whisper/evolucao/lanca.py);; esac; a+=("$x"); done
"${a[@]}"
