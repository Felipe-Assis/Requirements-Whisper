# Inventário · pendências combinadas · 31/12/2026

Base: `evo/junta` em `1a5d5d48`. "Linha" é a de `achados/implementacao/encaixes.md` na pasta principal. Caminhos relativos a `game/`; `mech/` é `scripts/mechanics/`.
**Feito** quer dizer que o código está na branch, com o lugar. **Feito aqui** entrou nesta frente. **Encaixe** é troca pronta em arquivo reservado (`encaixes.md` desta pasta). **Outra frente** não foi mexido, e a prova diz o que ainda se vê.

## 1. A lista do pedido

| Item | Situação | Prova |
|---|---|---|
| P09, foto da equipe: tira sem som, clarão na borda, número real | Feito | `mech/jogo_foto.rpy:125, 185, 188` |
| C09, lista de compras em Notas | Feito | `mech/celular_agenda_notas.rpy:19–30`, `mech/geladeira.rpy:71`; teste em `tests/evo_celular.rpy:1033` |
| C16, dia do celular | Feito | `data/tempo.rpy:22, 91–99`, `mech/celular_home.rpy:97–118` |
| C15 e C17, conversas dos joguinhos | Feito | `story/jogos/{rafa_louca,joice,papos,pausa}.rpy`; `louca_sabe_leo` em `rafa_louca.rpy:47`, `jogos_segredo` em `papos.rpy:41, 76, 121` |
| Item e kit no mesmo aviso; último objeto da mochila | Feito | `logic/inventory.rpy:9–11, 39–65`; teste em `tests/dispositivos.rpy:95` |
| Toque da chamada | Feito | `mech/mensagens_recebidas.rpy:102` |
| "Onde eu parei" com as frases | Feito aqui | `logic/retomada.rpy`, `mech/retomada_resumo.rpy` |
| Uma lista só de aplicativos | Feito aqui | `mech/notebook_paginas.rpy` lê `CEL_APPS` |
| Bilhete da mesa, uma tela | Feito aqui no Corporativo; encaixe na Saúde e na Startup | `mech/bilhete_mesa.rpy` |
| "da Joice" e "do Guto" | Feito aqui nos arquivos livres; encaixe em `encontros_semana7.rpy` e nos favores | lista em `textos-novos.md` |
| Menos partículas na versão leve | Feito aqui em `ui/styles/movimento_interiores.rpy`; encaixe nas folhas soltas | `movimento_ambientes.rpy:348` |
| Comentário velho de `app_byebyefumo.rpy` | Feito aqui | linha 51 |
| Restos da narração antiga | Encaixe | `scene_4:85`, `scene_5:32`, `scene_6:17`, todos reservados |
| Notebook do epílogo | Encaixe, com pergunta ao dono | `mech/epilogo_vivo.rpy`, reservado |
| `hud_avisos` sobre a Valéria em `co_05` | Não acontece | O aviso fica sobre o quadro, longe do rosto, com letra normal e Texto maior: `capturas/depois/co05_despedida*.png` |
| Clique perdido em `fim_da_semana` | Não se repetiu | 63 rodadas do mesmo caminho, nenhuma falha: `logs/depois-zz_clique.txt` |

## 2. Caixas abertas de `encaixes.md`

| Linha | Situação | Prova ou dono |
|---|---|---|
| 12, 34, 324, 331 (guia), 118 | Outra frente | Guia visual, fora deste pedido |
| 15, 40, 165 | Outra frente | Luz e Encaixe: sombra, solas e pés |
| 18, 26, 203 | Feito | `ui/styles/rostos_vivos.rpy:107` e `mech/hud_faixa.rpy:186` param com `rw_pausa`; quem fala continua mexendo o rosto |
| 22, 145 | Feito | Uma moldura por aparelho; letra pela fonte do jogo (`7bcd55d0`) |
| 29, 205 (glossário) | Feito | `mech/notebook_paginas.rpy:288` |
| 35 | Feito | As falas de `epilogue/desfecho.rpy:151–177` ficam todas no banco da praça |
| 38, 157, 180, 211, 228, 337 | Outra frente | Fotos: falta celular, web e mapa aberto |
| 41, 106–108, 160, 215, 217, 219 | Outra frente | Prova em web e aparelho de verdade |
| 48, 58, 59 | Parte feita | A fala da chuva já segue o lugar (`favores/09_foto_joice.rpy:54`); a arte seca é da arte |
| 54, 66, 93, 101, 329, 334, 345, 355, 356, 363 | Outra frente | Falas e pareceres da história; `evo/costura-cena` está nas cenas |
| 64, 250 | Outra frente | Sinais no Papo |
| 65, 79 | Outra frente | Conversas do Papo |
| 67 | Outra frente | Arte do GranaGo da semana 1 |
| 70, 220 | Feito | Uma pessoa em cada dez: `rota_startup/st_18_lancamento.rpy:106, 165` |
| 71 | Feito | O texto da loja é escrito em `encontros_semana7.rpy:280`, antes da publicação |
| 73 | Falta, da arte | `bg tela_conquistas` ainda abre o epílogo (`scene_epilogo_conquistas_final.rpy:2`, reservado) |
| 74, 95, 295 (README) | Outra frente | Documentos e catálogo de artes |
| 75, 169, 170, 172, 299, 301–304, 307, 318–347, 350, 352, 357, 367, 369, 374, 375 | Outra frente | Passos de junção e recibos da coordenação |
| 78, 149 | Feito | `chegada_saude` em `scene_2_escritorio.rpy:149`, `publicacao_byebyefumo` em `scene_20:239` |
| 80 | Feito | `story/jogos/` |
| 81, 147 | Feito | `st_rafa_cozinha.rpy:154` |
| 82, 113, 120, 122, 255, 378–380, 407 | Espera o dono | Aviso de vazamento, letreiros, áudios, licenças |
| 84 | Feito | `co_bastao_faltou`, `sa_bastao_faltou` e `ST_BASTAO_DEPOIS` |
| 85 | Feito | `mech/epilogo_vivo.rpy:343` |
| 87, 206 | Feito | `autosave_slot` não existe mais; `rw_audio_chamada()` em `mensagens_recebidas.rpy:102` |
| 91 | Feito | Idades em `docs/personagens.md:16`; 23h10 e 23h12 em `co_18:412` |
| 96 | Pergunta | A voz relê a coluna de regras ao voltar da pausa? |
| 98–102, 150, 188, 210, 295 (tradução), 411 | Outra frente | Inglês, fora deste pedido |
| 115 | Outra frente | Fronteiras da HAD com a Saúde |
| 116, 117, 121, 209, 341, 358, 365, 410 | Outra frente | Vozes |
| 146 | Feito | O SGC abre `app_sgc` pela Mesa |
| 151, 158 | Outra frente | Repetição de suítes na versão conjunta |
| 159 | Feito aqui | "Onde eu parei" |
| 163, 189, 270 | Outra frente | Notebook com Texto maior |
| 179, 192, 178 | Outra frente | Testes Python e catálogo; o resultado desta frente está no relatório |
| 182, 191 | Vencido | Patches antigos; `C:\x` e `dev-null` não existem mais |
| 186, 298, 346, 347, 348, 372 | Feito | Aplicativos, aviso de salvamento, curtidas, J18, nuvens da areia e faixa do aviso (`hud_faixa.rpy:601`) |
| 190 | Parte feita | `selected_alt` nas quatro listas do notebook; falta varrer o resto do jogo |
| 216 | Outra frente | Pacote leve |
| 224, 225, 229 | Feito | `logic/abertura.rpy:50`, `story/momentos_curtos.rpy:44`, `favores/01_mostra.rpy:21` |
| 249, 351, 359 | Outra frente | Luz, fusões de cena e cabeçalho do grupo da Saúde |
| 251, 253, 265 | Feito | `logic/music_player.rpy:36`; `mech/celular_home.rpy:150` |
| 258 | Feito aqui e encaixe | "da Joice" |
| 260, 398 | Observar | Falhas que não se repetiram |
| 296 | Encaixe | Três restos de narração |
| 297 | Falta, reservado | `scene_1_quarto_vaga_legado` ainda em `scene_1_quarto.rpy:75, 282`; o teste do inglês (`traducao_abertura.rpy:17`) usa |
| 305, 306, 314, 315, 340 | Outra frente | Já na junção ou em curso |
| 325 | Lista feita aqui; o clique não se repetiu | `mech/notebook_paginas.rpy` |
| 326 | Encaixe e pergunta | `mech/epilogo_vivo.rpy` |
| 342 | Feito aqui e encaixe | `mech/bilhete_mesa.rpy` |
| 343 | Falta, da coordenação | A branch `evo/3b-vozes` ainda existe |
