#!/bin/bash
# Copia para o repositório os achados pequenos (até 1 MB) que as frentes escrevem no disco de temporários.
# Uso, da raiz: bash docs/evolucao-2026-12-28/achados/implementacao/ferramentas/guarda.sh
E=X:/dev-tmp/requirements-whisper/evolucao; G=docs/evolucao-2026-12-28/achados/auditoria-final
for d in planos-historia planos-visual rev-abertos rev-luz-gente cobertura ingles-final guia-final janelas janelas-b auditoria-final auditoria-final/visual auditoria-final/sistemas costura-cena 3e pendencias perguntas ar-ladeira acabamento abertos relogio nomes-fundo luz-gente pontas-visuais rev-cena rev-perguntas rev-acabamento rev-pendencias rev-ladeira rev-relogio rev-pontas; do
  n=${d#auditoria-final/}; [ "$d" = auditoria-final ] && n=juncoes
  find "$E/$d" -maxdepth 1 -type f \( -name "*.md" -o -name "*.tsv" -o -name "voltas.*" -o -name "*.diff" \) -size -1024k 2>/dev/null | while read -r f; do
    mkdir -p "$G/$n"; cmp -s "$f" "$G/$n/$(basename "$f")" || { cp "$f" "$G/$n/"; echo "$n/$(basename "$f")"; }
  done
done
mkdir -p $G/pedidos
for b in planos-historia planos-visual cobertura ingles guia-final janelas abertos aud-visual aud-sistemas acabamento ar-ladeira perguntas pendencias acabamento-comum; do cmp -s $E/briefs/$b.md $G/pedidos/$b.md || cp $E/briefs/$b.md $G/pedidos/; done
for b in acabamento-1b pequenos-cuidados piso-acabamento; do cmp -s $E/briefs/$b.txt $G/pedidos/$b.txt || cp $E/briefs/$b.txt $G/pedidos/; done
