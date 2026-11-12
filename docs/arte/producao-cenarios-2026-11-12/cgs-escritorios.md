# CGs dos escritórios — 12/11/2026

Cinco CGs do registro `game/data/cgs.rpy` foram refeitas com image_gen e inspecionadas visualmente. Os caminhos foram confirmados pelo registro, que resolve `images/cgs/<id>.png`. Os originais estão em `cgs-escritorios-originais/`; hashes SHA-256, referências, prompts completos e caminhos nativos estão em `cgs-escritorios.json`.

## Produção e continuidade

| CG / caminho | Roteiro e necessidade | Resultado inspecionado |
| --- | --- | --- |
| S1 — `game/images/cgs/s1.png` | `scene_2_escritorio`, chegada à Saúde por volta de 13h47; adequar materiais, campus e telas ao escritório final. | Recepção vista da porta, mulher com tablet e três colegas ao fundo; roupas e gesto preservados, campus baixo, piso de madeira e circulação familiar. Telas sem métricas de sucesso. |
| S4 — `game/images/cgs/s4.png` | `scene_15_aniversario_surpresa`, aniversário às 15h; preservar cinco participantes e surpresa. | Contracampo com janelas à esquerda, cinco identidades/roupas e reações preservadas, bolo de chocolate com velas acesas, cartões e decoração. Luz diurna motivada e monitores apagados. Velas acesas representam a celebração, enquanto o BG registra preparação. |
| C1 — `game/images/cgs/c1.png` | `co_01_chegada`, cerca de 9h45; substituir ambiente Saúde pelo escritório Compasso do 12º andar. | Mentora sentada, apontando para monitor frontal; vidro, metal, carpete e cidade abaixo. Monitor claro reservado para o artefato real do legado. |
| C2 — `game/images/cgs/c2.png` | `co_14_comemoracao`, 17h30; homenagem aos 25 anos de empresa, luz geral apagada. | Quatro personagens principais e um colega distante, surpresa preservada, bolo SGC, caneca de faixa azul e cartão aberto com servidor de chapéu e assinaturas. Corrigidas tatuagem triangular e página do cartão em segunda geração. Bolo conserva chamado 48213, Resolvido e solução vazia; não representa sucesso de implantação. |
| C3 — `game/images/cgs/c3.png` | `co_18_implantacao_avaliacao`, 23h30 antes da janela; retirar progresso antecipado e corrigir espaço. | Dupla com roupas e identidades preservadas, pizza fria, caneca, papéis, caneta e dois monitores. Enquadramento oblíquo mais próximo, escritório alto à noite, checklist desmarcado e painel neutro sem progresso/sucesso. Tatuagem fechada corrigida em segunda geração. |

Nenhuma das cinco foi mantida sem geração: S1/S4 precisavam continuidade de ambiente e telas; C1/C2/C3 ainda mostravam o espaço anterior ao desmembramento Saúde/Compasso. Os originais e referências finais foram abertos antes de gerar. As sete saídas foram vistas; duas tentativas foram substituídas por correções pontuais, também registradas no JSON. Não houve filtro, colagem de sprites nem tratamento raster posterior.

## Integração de C1

Preservar `game/images/artifacts/co_sgc_legado.png` como camada do monitor. A imagem base não contém os dados do chamado. O painel claro foi medido aproximadamente em x=893..1565, y=174..536; recomenda-se a região interna 3:2 `(960, 176, 540, 360, 1672, 941)` no contrato atual do registro. A largura nativa anterior registrada era 1671; agora é 1672. O integrador deve validar a composição em jogo, inclusive recorte do `fit cover` e encaixe do artefato; não alterei runtime.

Telas neutras de S1/C3 evitam estados técnicos inventados. Se precisarem de informação legível, usar camada de artefato vinculada à etapa, não supor conteúdo a partir destes fundos.

## Verificação e limites

- [x] Registro e trechos exatos de roteiro consultados.
- [x] Cinco originais preservados antes das substituições e referências abertas.
- [x] Âncoras de ambiente final usadas como referência espacial/material.
- [x] Cinco saídas finais inspecionadas; pessoas, roupas, objetos e evento conferidos.
- [x] Cinco PNGs decodificados: todos 1672×941; hashes ativos iguais aos arquivos nativos do gerador.
- [x] Prompts, hashes de originais/referências/saídas e tentativas corrigidas registrados.
- [ ] Composição C1 e enquadramento com interface em execução: responsabilidade do integrador; SDK não executado nesta frente compartilhada.

Foram alteradas apenas estas cinco CGs e a documentação/proveniência própria. Não houve alteração de áudio, HTML, runtime, outras CGs ou commits. As imagens geradas são continuidade visual revisada, não uma reconstrução arquitetônica pixel a pixel. Não foram criados temporários descartáveis nesta rodada; originais preservados são parte da entrega.
