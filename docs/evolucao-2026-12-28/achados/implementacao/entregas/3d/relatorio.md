# Frente 3D: fim da história e quarto

Modelo claude-opus-5-6, esforço high, configurados pelo Orca (`ctx_02fc9c315972`). Branch `evo/3d`, commits locais, sem push.

## Correções do parecer (`ctx_90a0f5388cf0`)
Todos os pontos foram conferidos no código e procedem. Fora a primeira linha, cada uma tem um teste que falhava no código de antes (`410d3567`) e passa agora.

| Ponto | O que mudou | Teste em `evo_final.noite` | Antes |
|---|---|---|---|
| 1, frase | "Você e o Rafa leram sobre a troca do sistema que o Grupo Vértice usa desde 2008." Quem diz "Agora não" ao Rafa continua com a vaga de sempre, sem frase | `p15_vaga_explorada` | a recusa já estava certa; faltava prova |
| 2, H08 antes do fato | A caneca espera a volta do túnel; o bilhete espera a Bia no palco; no Corporativo, os dois esperam o SGC religado. Até lá, vale a frase da semana 7 | `h08_antes_do_fato`, `h08_sexta_antes_da_virada` | na quarta à noite já falava do túnel e do palco |
| 2, sete passos | Com a pausa no roteiro, o bilhete e a resposta da Ingrid falam de sete passos | `h08_sete_passos` | "Os seis passos. Eu ainda sei de cor." |
| 3, foto retirada | A foto tirada não volta quando outra é guardada, nem a que foi mandada | `h05_retirada_nao_volta` | guardar C trazia A de volta |
| 3, coração | A mesma imagem, já curtida em outra partida, fica como outra foto. A nova só ganha coração com envio e quarto de volta | `h05_mesma_foto_curtida_antes` | `u1` nova já nascia com o coração da Joice |
| 3, qual sai | O botão diz qual foto tira: "Tirar do quarto: O lançamento". De manhã, "Tirar: …" quando há mais de uma | `p09_tirar_a_escolhida` | tirava sempre a primeira |
| 4, regra legível | A coluna da regra não fica mais sob o escurecimento, com foco visível nas seis opções e na confirmação, com e sem Texto maior | `j04_regra_sem_veu` | o véu cobria a coluna |
| 4, reencontro | Quem já ajudou nesta partida cumprimenta de novo, o cartão diz "Vocês se conheceram ajudando a Bia." e o recado não se apresenta outra vez | `j04_quem_ja_se_reuniu`, `j04_reencontro` | a Emily dizia "Prazer" duas vezes |
| 5, J11 | O encontro da semana 7 aparece na área Vida, sozinho ou com os outros. A nota não muda | `j11_encontro_da_semana7` | um ponto e nenhum momento |
| 6, zerar rotas | O que libera a Bia e os filmes fica em `concluidas`, à parte do álbum. Prova com álbum, letras e melhores partidas preenchidos, cinco fotos na cortiça e posições reais dos aplicativos | `c09_zerar_um_de_cada_vez` | a prova usava álbum vazio |
| Retomada, curta | Imagem em exibição, escolha, destinatário e frase continuam depois de carregar | `h05_carregar_no_meio` | voltava para a primeira imagem |
| Retomada, regra | Metade da regra continua depois de carregar | `j04_carregar_a_regra` | a escolha sumia |
| Retomada, mural | A prévia continua depois de carregar, sem gravar nada | `p09_previa_ao_carregar` | a prévia sumia |
| Filme | Cada filme mostra o que a última conclusão daquela rota viu. Partida abandonada não entra | `h05_filme_da_partida_concluida`, `h05_dois_filmes_sem_foto` | o jantar de uma partida abandonada entrava |
| Mural cheio | Com cinco ou seis imagens, o painel alarga e elas ficam numa fileira. Tudo cabe sem rolagem, com e sem Texto maior, nas três rotas | `p09_mural_cheio` | "Voltar ao quarto" saía por baixo do painel |

Captura do mural com seis imagens e Texto maior: `p09-mural-cheio.webp` (em cima, antes e depois; embaixo, com a foto guardada e o botão da manhã).

**Falas.** Entraram as seis de continuidade e as cinco de gosto. Uma foi acertada: na da Valéria, "quem pediu **pra** receber" virou "quem pediu **para** receber", porque ela não diz "pra" em nenhuma fala do roteiro. As três falas de reencontro (Emily, Otávio e Valéria) são novas, porque o parecer não trazia texto para elas.

**Zerar rotas.** O jogo não tem esse botão, e não criei um. O teste mostra que limpar `concluidas` fecha o caso da Bia e os filmes sem apagar final, letra ou melhor partida.

**Saves antigos.** Rotas concluídas antes desta versão não estão em `concluidas`: a Bia volta depois de concluir de novo. A compatibilidade foi dispensada nas decisões. O álbum continua inteiro.

**Vaga da cozinha.** A 3E já grava `epi_vaga_explorada` (`2a641d1b`), e as três frases batem com as telas dela.

Commits: `5c9080cc` (caneca e bilhete), `78e6f010` (filme e reencontro), `713ed9a1` (fotos, retomada, mural cheio e testes). Junções com `evo/junta` e `main`: `0c03d0d0` e `541489b9`.

**Última rodada, em `541489b9`, com `evo/junta` (`6070c197`) dentro:**

| Verificação | Resultado |
|---|---|
| Lint | limpo |
| `evo_final` | 111 de 111 |
| `epilogo_vivo` | 10 de 10 |
| Python em `tools/`, menos `test_full_catalog` | nada novo: as mesmas 7 por arquivo de `docs/` que não fica nesta cópia e `test_fusoes`, da Startup |
| Python em `tools/audio/` | 11 não abriram, porque este Python não tem `soundfile` e `pyloudnorm` |

Além dos casos da tabela, `h05_troca_conserva_as_antigas` guarda um comportamento que já estava certo. As suítes largas não foram rodadas.

## O que mudou
| Código | No jogo | SHA |
|---|---|---|
| J11 | Cada área da nota abre os momentos que o jogo guardou. Na segunda partida da mesma rota, compara com a melhor. A nota não muda | `8c8c5ce0`, `fc5f97cc` |
| Final com a Joice | Um lugar só: o banco da praça, com caderno. Ela desenha e quem joga escolhe o que entra na folha | `c0487ae2` |
| J04 | Com duas rotas concluídas, a Bia pede ajuda. Você reúne duas pessoas, abre o registro, escreve a regra e ela reage. Dá para mexer na regra e chamar outra dupla | `b550fa72`, `ea4f979c` |
| H05 | "Seu estágio em 12 segundos": até três ilustrações vistas, uma para a parede, uma para mandar, frase opcional e 66 respostas. O coração só aparece quando o quarto volta | `d8dcecc1` |
| P09, item 8 | Prender uma foto é prévia, em silêncio. "No mural" e "Fica no quarto na próxima partida" aparecem separados | `d8dcecc1` |
| P15 | O convite final aponta para a vaga vista com o Rafa e lembra o que vocês viram | `0a0f2826` |
| H08 | No fim do dia, a caneca e o bilhete respondem com uma frase. São 24 frases, por rota e semana | `cd482205` |
| J14 | Dias depois, Tainá, Emily ou Kauã conta o que o papel fez. O papel ganha o terceiro aviso | `3b5bafd0` |
| Encaixe | O convite final chama o colega de Rafa, Rafael ou Fael, conforme a escolha | `571bd2a4` |
| Encaixe | Abertura do epílogo sem o título impresso atrás dos cartões; "Grupo Vértice · Compasso no SGC" no lugar de "SGC" | `26223c06` |
| Encaixe | `$ jogos_epilogo = True` e `jogos_fim_rafa`: o Rafa faz os 730 pontos, na cozinha, antes do quarto | `b550fa72`, `3af23793`, `162d1c82` |

## Provas da primeira entrega
**Lote largo, com o lote 2 da main (`82879cad`) e o código do J04, da abertura e do Rafa, todas sem falha:**

| Suíte | Resultado |
|---|---|
| `epilogo_vivo` | 10 de 10 |
| `evo_final` (nova) | 78 de 78 |
| `finais` | 49 de 49 |
| `finais_telas` | 15 de 15 |
| `quarto_interativo` e `quarto_progresso` | 4 de 4 e 14 de 14, antes dos ajustes finais, que não tocam no quarto |
| Autopiloto, primeira e última opção | Corporativo e Startup chegam ao fim, 0 erros. **Saúde não rodou:** saiu da fila a pedido da coordenação |
| Lint | limpo |

**Depois de juntar a main (`23ca3ad3`) e `evo/junta` (`cbaed6dc`, no commit `88c38bc0`), só o que mudou:**

| Caso | Resultado |
|---|---|
| Lint | limpo |
| `evo_final.noite::p15_vaga_explorada`, `p15_nome_no_cartao` (Rafael, com e sem Texto maior) | 3 de 3, 2 de 2 |
| `evo_final.noite::rafa_faz_730` | 6 de 6 |
| `evo_final.noite::j14_textos`, `j14_dias_depois` (três rotas, textos do jogo) | 1 de 1, 6 de 6 |
| `evo_final::joice_no_banco_da_praca`, `joice_album_mostra_a_praca` | 6 de 6, 1 de 1 |
| `epilogo_vivo::fluxo_completo_titulo_convite_e_creditos` | 1 de 1 |

**Python, com `evo/junta` dentro:** 75 passam. 7 falham só por `FileNotFoundError` em `docs/arte`, `docs/catalogo` e `docs/validacao`, que não ficam nesta cópia de trabalho: `test_catalog_preservation`, `test_catalogo_extras_manifest`, `test_harmonizacao`, `test_interiores_integracao`, `test_localizacao`, `test_revisao_rayane_italo` e `test_varal_serie`. **`test_fusoes` falha por causa de `st_16_codificacao.rpy:295`** (`st_qualidade` troca de plano com fusão). O arquivo é igual ao de `evo/junta`; não mexi. `test_full_catalog` não foi rodado, como manda o brief.

As suítes largas não foram repetidas depois dessas junções. Ficam para `evo/junta`, como pedido.

`c09_zerar_um_de_cada_vez` zera, em separado, rotas concluídas, foto com coração e ordem dos aplicativos. Os outros dois dados e o Texto maior ficam iguais.

O J14 foi provado nas três rotas. No lote largo, os textos da 3A e da 3B entraram só na cópia de teste; com `evo/junta`, os três já são os do jogo. Sem bilhete, a cena não acontece.

## Defeitos achados e corrigidos
- Aberto com o mouse, o curta com movimento desligado não aceitava Enter.
- Voltar a fala depois de mandar a foto mostrava o coração antes da hora.
- No registro do J04, a primeira linha ocupava a tela.
- A Bia chegava às 15h com o sol se pondo. Agora é depois das cinco.
- O Rafa mostrava a tela com o celular na orelha. Trocada a pose e a fala.
- As falas novas do epílogo levaram a conta de reações de voz da Saúde a 16,0, e `test_audio_npc_direction` exige menos de 16. Com "Puts!" na fala do Rafa, que toca o suspiro dele, voltou a passar. A folga é pequena: outra frente que some falas na Saúde pode cair no mesmo limite.
- `tools/test_entrega_projeto.py` quebrava com a classe nova dentro de `logic/finais.rpy`; ela foi para a tela.

## Diferenças para o esboço
Esboço à esquerda e jogo à direita: `h05-curta.webp`, `j04-empresas.webp` e `j11-j14.webp`, nesta pasta.

- **Curta:** a pessoa não foi recortada em primeiro plano. O movimento é aproximação leve, luz, chuva, confete e cursor sobre a ilustração inteira. Recorte pediria arte nova por imagem.
- **Curta:** a tela de escolha ganhou "Salvar no computador" (some na web) e "Agora não".
- **Cortiça:** a foto fica menor que no esboço, porque divide o mural com a lista de progresso e com as fotos de outras partidas.
- **J14:** a segunda resposta era "E a planta, sobreviveu?". O jogo nunca mostrou essa planta. Ficou "Fala que o primeiro dia passa."
- **J14:** o aviso citado aparece entre aspas na mensagem. O balão de citação do Papo só cita mensagem da mesma conversa.
- **J11:** oito áreas em vez de quatro, porque a nota tem oito linhas com os três passos.
- **Rafa e os 730:** o roteiro da rodada 9 valia para todo mundo. Aqui só aparece para quem baixou o jogo da louça ou soube do Léo, pela regra de não citar o que a pessoa não viu. Quem não soube do Léo pergunta do "primo". "O escorredor está cheio" virou "A pia está vazia", que é o que a imagem mostra.

## Encaixes para outras frentes
- **3E, C08 (semana 7):** feito na junção, nada a mudar.
- **Nome do Rafael (`evo/gente-saude`):** nada a mudar. As minhas telas leem o nome por `AMIGOS_DATA` e `NOME_NPC_ROOMMATE`.
- **3A e 3B:** conferido com `evo/junta`, nada a mudar. O epílogo lê `ST_BASTAO`, `ST_BASTAO_DEPOIS`, `SA_BASTAO` e `sa_bastao_faltou()`.
- **Jogos (`evo/jogos-conversas`):** nada a mudar. Quando `louca_sabe_leo` passar a ser ligado por ela, a versão com o Léo entra sozinha.
- **Arte:** `images/cgs/final_joice.png` ficou sem uso. `CGS["final_joice"]` está em `data/cgs.rpy`, e o guia ainda cita a imagem em `tools/guia/curadoria/joice.json` e `mundo.json`.
- **Tradução:** `textos-novos.tsv`, no formato da 1C. As vozes não precisam de inglês.

## Guia visual
- Cortiça: foto da noite 164×92, segunda 140×79, antigas 84×47, moldura de papel e coração no canto.
- Coração de quem curtiu: `images/evolucao/curta/coracao.webp`, vermelho com borda branca. O rosa de `gui/finais` continua sendo o do romance.
- Caneca e bilhete: 66×60 e 62×62, na camada do quarto; o toque fica em outra tela.
- Papel do J14: aviso novo em itálico, `#8a3b12`.

## Arquivos tocados
- `game/logic/finais.rpy`
- `game/scripts/mechanics/`: `epilogo_vivo.rpy`, `finais_tela.rpy`, `quarto_objetos.rpy`
- `game/story/epilogue/`: `bastao_depois.rpy`, `curta.rpy`, `desfecho.rpy`, `scene_epilogo_conquistas_final.rpy`, `tres_empresas.rpy`
- `game/images/evolucao/curta/`: `brilho.webp`, `c1_tela.webp`, `coracao.webp`
- `game/tests/`: `epilogo_vivo.rpy`, `evo_final.rpy`

Conflito resolvido em `desfecho.rpy`: ficaram as falas revisadas da Joice e a escolha do que ela desenha.

## Pendências
- Em `evo/junta`: autopiloto das três rotas, `finais`, `finais_telas`, `quarto_interativo`, `quarto_progresso`, `evo_ligacoes` e as demais suítes largas.
- `test_fusoes` em `st_16_codificacao.rpy:295`, de quem cuida da Startup.
- Inglês dos 312 textos novos.
