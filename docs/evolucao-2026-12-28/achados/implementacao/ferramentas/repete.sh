#!/bin/bash
# repete.sh <pasta do lote> <vaga> <rota:modo>...: joga de novo na mesma cópia, com perfil limpo, e exige o relatório.
E=X:/dev-tmp/requirements-whisper/evolucao; D=$E/$1; V=$2; shift 2; SDK='C:/Program Files (x86)/renpy-8.5.3-sdk'
for m in "$@"; do s=repete.${m//:/.}; p="$D/perfil-$s"; mkdir -p "$p"; unset RW_AUTOPILOTO_EFEITOS; [[ $m == *:23 ]] && export RW_AUTOPILOTO_EFEITOS=1
  t0=$(date +%T); RW_COBERTURA_DIR="$D/cobertura" RW_AUTOPILOTO=$m RW_AUTOPILOTO_RELATORIO="$D/$s.json" SDL_AUDIODRIVER=dummy RENPY_PATH_TO_SAVES="$p" VEZ_ESPERA=30000 VAGAS="$V" bash $E/vez.sh "$SDK/lib/py3-windows-x86_64/python.exe" "$SDK/renpy.py" "$D/projeto" --savedir "$p" > "$D/s-$s.txt" 2>&1
  c=$?; [ -s "$D/$s.json" ] && j=sim || j=NAO; echo "$s saida=$c relatorio=$j $t0-$(date +%T)" | tee -a "$D/repete.log"; done
