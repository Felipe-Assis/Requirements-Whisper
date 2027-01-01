#!/bin/bash
# segura.sh <comando...>: segura três vagas de teste e roda o comando na placa.
# O gerador usa cerca de 10 GB da placa de 16; com seis jogos abertos não cabe.
# Enquanto espera, segura o começo da fila: quem já está rodando termina, e as próximas três vagas livres são da gravação.
E=X:/dev-tmp/requirements-whisper/evolucao; R=$E/.vagas; F=$R-fila; N=${VAGAS_GRAVA:-3}; minhas=(); t=$SECONDS
solta_fila() { rm -f "$F"/0-gravacao-*; }
fim() { solta_fila; [ -n "$m" ] && kill $m 2>/dev/null; for v in "${minhas[@]}"; do rm -f "$v/pid"; rmdir "$v" 2>/dev/null; done; }
trap fim EXIT; trap 'exit 130' INT TERM
while [ ${#minhas[@]} -lt $N ]; do
  for i in 1 2 3 4 5 6; do echo $$ > "$F/0-gravacao-$i"; done
  for i in 6 5 4 3 2 1; do
    [ ${#minhas[@]} -lt $N ] && mkdir "$R/$i" 2>/dev/null && { echo $$ > "$R/$i/pid"; minhas+=("$R/$i"); echo "vaga $i depois de $((SECONDS-t)) s"; }
  done
  [ ${#minhas[@]} -lt $N ] && sleep 1
  [ $((SECONDS-t)) -gt 5400 ] && { echo "sem vaga em 90 minutos"; exit 75; }
done
solta_fila
echo "antes: $(date +%H:%M)"; t=$SECONDS; "$@"; r=$?; echo "saida $r em $((SECONDS-t)) s; $(date +%H:%M)"; exit $r
