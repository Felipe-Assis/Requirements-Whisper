# Luz do café da esquina à noite com câmera 2.5D

Orca `ctx_f5c2cef556ca` · GPT-6.3-Astra High · `evo/acabamento 3c37ab18` sobre `evo/junta e9644413` · 01/01/2027

## O que a câmera enquadra

A sonda confirmou que o café usa o mesmo objeto `RwRecorte` antes e depois de `cam25_foco`. Os três cinemas também preservam seus objetos `RwPlano`. O enquadramento muda a parte da cena que aparece acima da caixa de fala.

No café, a luz difusa estava concentrada no piso, em y=710 na referência de 1600 × 900. A aproximação de 1,10 em `rw_cena_camera` leva o centro para y=781. A grade mede até y=632. Sobravam principalmente as pequenas janelas dos prédios. Mantive o piso e as janelas e acrescentei um reflexo fraco da luminária no vidro da vitrine, limitado a 250 × 120. A câmera e os limites do teste continuam iguais.

## Quedas acima de 80% no lote 32

Comparei os 254 pares de `provas/lote32/s-vida_lugares.txt`. A última coluna usa a segunda leitura quando a primeira ficou abaixo do mínimo. As leituras são tomadas em momentos distintos da animação.

| Fundo | Sem câmera | Com câmera a 0,8 s | Queda inicial | Com câmera a 2,4 s, se repetido |
|---|---:|---:|---:|---:|
| cafe_esquina_noite | 40 | 2 | 95,00% | 7 (queda de 82,50%) |
| campus_sala_noite | 10 | 0 | 100,00% | 181 (recuperou) |
| favor_cine_sala_escura | 71 | 14 | 80,28% | — |
| favor_cine_sala_escura_noite | 78 | 14 | 82,05% | — |
| favor_cine_sala_escura_publico | 72 | 14 | 80,56% | — |

O valor 147 do recibo é de `cafe_casarao_dia`. Nos cinemas escuros, a luz dos degraus fica em y=650 e a tela deve permanecer apagada. Os três atingiram o mínimo de 10 no lote e novamente na conferência focal, com 213, 60 e 48 pontos com câmera, respectivamente. Preservei a iluminação deles.

## Verificação

- O novo teste de vitrine falhou com 0 pontos antes da correção. Depois mediu 196, com variação máxima de 5 níveis por canal.
- A sonda original de 12 repetições passou de 2–8 para 153–254 pontos ao fim de 2,4 s. No par focal do café, foram 262 sem câmera e 192 com câmera a 0,8 s.
- Ren’Py 8.5.3 pelo `vez.sh` em cópia exclusiva. A suíte `luz_ambientes` passou em 17/17 e a sonda em 16/16, incluindo os quatro fundos. Os quatro testes de `tools.test_vida_lugares` passaram. As demais contagens vêm do lote original.
- Lint limpo. Nesta pasta estão os recibos, as duas capturas do café e a sonda temporária que acrescenta os quatro pares ao teste de 12 repetições.
