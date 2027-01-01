# Distribuição das falas da campanha

As três rotas ficam dentro da [meta da linha 117](../implementacao/encaixes.md#L117). Emily tem 18,21% e César, 14,78%. Na Startup, a inclusão de 210 falas fora dos arquivos numerados reduz a participação de Tainá de 25,35% para 21,83%. No Corporativo, Kauã passa à frente de Ingrid por sete falas.

A base é o roteiro de 2ce527fc1. Cada fala direta de personagem (identificador seguido de texto entre aspas) conta uma vez no código, inclusive nas alternativas de uma escolha. Não entram narração, mensagens de interface, texto montado em Python ou repetições numa partida. O cálculo compara texto escrito, sem medir duração ou falas ouvidas em uma partida específica.

Parti das cenas numeradas de cada rota, desde a chegada até a avaliação, e segui chamadas, saltos e continuações no arquivo. No Corporativo isso inclui a revisão do anexo, a decisão no arquivo e a bancada de resolução. Excluí a abertura e o epílogo comuns, agenda, favores, tempo livre, sábado opcional da Startup e intervalos entre semanas (inclusive as ligações de im_ponto_parada). A coluna de auxiliares inclui os telefonemas e oficinas chamados pelas próprias cenas. As conversas opcionais de presenca_elenco_conversa aparecem separadamente para testar o efeito da escolha.

## Saúde

| Personagem | Numeradas | Auxiliares | Total | Participação |
|---|---:|---:|---:|---:|
| Emily | 150 | 9 | 159 | 18,21% |
| César | 96 | 33 | 129 | 14,78% |
| Joseph | 76 | 28 | 104 | 11,91% |
| Daiana | 87 | 0 | 87 | 9,97% |
| Lucas | 69 | 11 | 80 | 9,16% |
| Dra. Nathalia | 66 | 0 | 66 | 7,56% |
| Joice | 0 | 47 | 47 | 5,38% |
| Heitor | 28 | 11 | 39 | 4,47% |
| Mateus | 38 | 0 | 38 | 4,35% |
| Robert | 37 | 0 | 37 | 4,24% |
| Dra. Michelle | 34 | 1 | 35 | 4,01% |
| Sônia | 1 | 27 | 28 | 3,21% |
| Rafa | 1 | 12 | 13 | 1,49% |
| Recepção do Instituto | 11 | 0 | 11 | 1,26% |
| **Total** | 694 | 179 | 873 | 100% |

Com as 24 falas opcionais de revisão dessa rota, Emily continua em primeiro lugar com 164/897 (18,28%).

Arquivos auxiliares com falas contabilizadas incluem `bilhete_da_mesa.rpy`, `encontros_semana7.rpy`, `equipe_saude.rpy`, `evolucao_joseph.rpy`, `evolucao_saude.rpy`, `joice_celular.rpy`, `joice_projetos.rpy`, `ligacoes.rpy`, `momentos_curtos.rpy`, `nome_rafael.rpy`, `oficina_saude.rpy`.

## Startup

| Personagem | Numeradas | Auxiliares | Total | Participação |
|---|---:|---:|---:|---:|
| Tainá | 201 | 18 | 219 | 21,83% |
| Lorena | 168 | 29 | 197 | 19,64% |
| Davi | 146 | 30 | 176 | 17,55% |
| Otávio | 154 | 11 | 165 | 16,45% |
| Vinícius | 63 | 54 | 117 | 11,67% |
| Bia | 55 | 15 | 70 | 6,98% |
| Joice | 0 | 32 | 32 | 3,19% |
| Rafa | 2 | 21 | 23 | 2,29% |
| Claire | 4 | 0 | 4 | 0,40% |
| **Total** | 793 | 210 | 1003 | 100% |

Com as 13 falas opcionais de revisão dessa rota, Tainá continua em primeiro lugar com 219/1016 (21,56%).

Arquivos auxiliares com falas contabilizadas incluem `encontros_semana7.rpy`, `evolucao_vinicius.rpy`, `joice_celular.rpy`, `joice_projetos.rpy`, `ligacoes.rpy`, `momentos_curtos.rpy`, `nome_rafael.rpy`, `st_aviso.rpy`, `st_bastao.rpy`, `st_bia_texto.rpy`, `st_letra.rpy`, `st_plantao.rpy`, `st_rafa_cozinha.rpy`, `st_tunel.rpy`, `transferencia_reserva.rpy`.

## Corporativo

| Personagem | Numeradas | Auxiliares | Total | Participação |
|---|---:|---:|---:|---:|
| Kauã | 155 | 66 | 221 | 22,48% |
| Ingrid | 171 | 43 | 214 | 21,77% |
| Jorge | 168 | 37 | 205 | 20,85% |
| Valéria | 176 | 0 | 176 | 17,90% |
| Rosângela | 45 | 20 | 65 | 6,61% |
| Edson | 35 | 24 | 59 | 6,00% |
| Joice | 0 | 28 | 28 | 2,85% |
| Rafa | 3 | 12 | 15 | 1,53% |
| **Total** | 753 | 230 | 983 | 100% |

Com as 15 falas opcionais de revisão dessa rota, Kauã continua em primeiro lugar com 225/998 (22,55%).

Arquivos auxiliares com falas contabilizadas incluem `anexo_perfis.rpy`, `arquivo_sabado.rpy`, `bastao_corporativo.rpy`, `co_ensaio.rpy`, `encontros_semana7.rpy`, `evolucao_kaua.rpy`, `joice_celular.rpy`, `joice_projetos.rpy`, `ligacoes.rpy`, `momentos_curtos.rpy`, `nome_rafael.rpy`, `oficina_farol.rpy`, `oficina_limite.rpy`.
