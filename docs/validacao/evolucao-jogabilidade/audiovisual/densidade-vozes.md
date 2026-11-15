# Densidade de reações vocais (E7)

Medição estática de `tools/audio/voice_density.py`. Ela segue a ordem textual das cenas, com os ramos de menu achatados, e aplica as mesmas regras do runtime: prefixos, deixas por arquivo e fala, regras de abertura, silêncio dirigido e espaçamento. Mede **cobertura de gatilhos**. Não mede ritmo real, volume, fadiga ou qualidade. Isso depende de escuta humana, que não foi feita nesta entrega.

## Antes (base `983d1df`: só prefixos e 104 deixas)

| Grupo | Arquivos | Falas elegíveis | Reações | Suprimidas | Falas por reação | Maior trecho sem reação | Oportunidades silenciosas |
|---|---:|---:|---:|---:|---:|---:|---:|
| saude_s1_s4 | 17 | 412 | 19 | 1 | 21.7 | 46 | 5 |
| saude_s5_s8 | 17 | 600 | 19 | 0 | 31.6 | 143 | 8 |
| startup | 28 | 1222 | 37 | 0 | 33.0 | 63 | 31 |
| corporativo | 27 | 1146 | 29 | 0 | 39.5 | 79 | 9 |
| joice_favores | 18 | 432 | 25 | 1 | 17.3 | 38 | 7 |
| comum | 5 | 156 | 0 | 0 | — | 118 | 1 |


## Depois (regras de abertura + 101 deixas curadas + silêncio dirigido)

| Grupo | Arquivos | Falas elegíveis | Reações | Suprimidas | Falas por reação | Maior trecho sem reação | Oportunidades silenciosas |
|---|---:|---:|---:|---:|---:|---:|---:|
| saude_s1_s4 | 17 | 412 | 66 | 6 | 6.2 | 26 | 3 |
| saude_s5_s8 | 17 | 600 | 43 | 4 | 14.0 | 61 | 5 |
| startup | 28 | 1222 | 93 | 9 | 13.1 | 47 | 29 |
| corporativo | 27 | 1146 | 82 | 4 | 14.0 | 38 | 6 |
| joice_favores | 18 | 432 | 33 | 3 | 13.1 | 23 | 6 |
| comum | 5 | 156 | 6 | 0 | 26.0 | 69 | 1 |

## Saúde S1–S4 por cena

| Cena | Elegíveis | Reações | Falas por reação | Maior trecho |
|---|---:|---:|---:|---:|
| scene_3_reuniao_inicial | 34 | 5 | 6.8 | 11 |
| scene_4_retorno_casa | 2 | 0 | — | 2 |
| s01 | 12 | 2 | 6.0 | 8 |
| scene_5_preparacao_entrevista | 9 | 2 | 4.5 | 4 |
| scene_6_entrevista_stakeholders | 39 | 7 | 5.6 | 19 |
| scene_7_avaliacao_requisitos | 31 | 2 | 15.5 | 11 |
| scene_8_cafe_informal | 17 | 5 | 3.4 | 9 |
| scene_9_retorno_casa_sem2 | 0 | 0 | — | 0 |
| s02 | 36 | 6 | 6.0 | 10 |
| scene_10_criacao_casos_uso | 20 | 1 | 20.0 | 11 |
| scene_11_almoco_equipe | 42 | 10 | 4.2 | 9 |
| scene_12_especificacao_requisitos | 38 | 2 | 19.0 | 26 |
| scene_13_retorno_casa_sem3 | 1 | 0 | — | 1 |
| s03 | 24 | 3 | 8.0 | 12 |
| scene_14_discussao_arquitetura | 43 | 5 | 8.6 | 18 |
| scene_15_aniversario_surpresa | 18 | 5 | 3.6 | 7 |
| s04 | 46 | 11 | 4.2 | 10 |

## Leitura

- Saúde S1–S4 ficou dentro da hipótese de ensaio (4–8 falas elegíveis por reação). As cenas 7, 10 e 12 seguem mais quietas de propósito, porque concentram exercício e leitura de documento (`foco`).
- GranaGo, Compasso, Saúde S5–S8 e Joice/favores passaram de 17–40 para cerca de 13–14 falas por reação. A curadoria dessas campanhas foi parcial e priorizou riso, suspiro e surpresa já escritos no texto. Mais densidade exige nova leitura das cenas, sem forçar gesto em toda fala.
- Das 101 deixas novas, 76 são risos (`risadinha` 50, `risada_contida` 18, `risada_curta` 8) e 19 são suspiros. A variedade de takes e o espaçamento reduzem repetição imediata, mas a predominância de riso precisa de escuta humana para avaliar fadiga.
- `comum` reúne convivência e presença de elenco, com poucas falas e personagens variados. A medição desse grupo é a menos representativa.

## Trace de runtime (autopiloto `primeira`, 14/11/2026)

`RW_AUDIO_TRACE` com o autopiloto, um percurso por rota (`SDL_AUDIODRIVER=dummy`), mostra o que **disparou de fato** num caminho real. O autopiloto é acelerado e segue um único ramo, então não serve para julgar ritmo nem volume.

| Rota | Epílogo | Erros | Falas de personagem | Gestos tocados | Falas por gesto | Takes `_b` tocados | Supressões | Feedback semântico |
|---|---|---:|---:|---:|---:|---:|---|---|
| Saúde | sim | 0 | 487 | 47 | 10,4 | 12 | espaçamento 5, momento 4 | item_recebido 6, fim_dia 3 |
| GranaGo | sim | 0 | 618 | 43 | 14,4 | 12 | espaçamento 1, momento 2 | item_recebido 6, fim_dia 1 |
| Compasso | sim | 0 | 632 | 42 | 15,0 | 12 | espaçamento 3, global 1, momento 6 | item_recebido 6, fim_dia 2 |

Os gestos mais tocados em todas as rotas foram `concordancia`/`concordancia_aham`, seguidos de riso (Saúde) ou percepção (GranaGo, Compasso). As supressões por `momento` confirmam o silêncio dirigido em foco/problema.

**Revisão de 14/11 (rodada 1).** Os takes `_b` contados acima tocaram com a alternância ligada. Ela agora fica desligada (`voice_variants_ativas: false`) até haver escuta humana, e o jogo usa só o take preferido. Foram retiradas três deixas de riso que destoavam (Lorena comovida em `st_14:44`, a confissão de Joice em `joice.rpy:337` e a cobrança da doutora em `scene_21:102`). As regras `Sério?` e `Ai,`/`Xi,` foram corrigidas, porque o `\b` depois da pontuação nunca casava. A densidade estática continua em 6,2 na Saúde S1–S4 e em 13–14 nas demais.
