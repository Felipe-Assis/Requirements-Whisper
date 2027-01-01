# Relógio: o dia e a hora do celular não voltam mais

Branch `evo/relogio`, sobre `evo/junta` `1e1973ac`. Modelo claude-opus-5-6, esforço high. Um jogo por vez, na vaga `relogio`.

## Item por item

Conferi cada ponto no código antes de mexer.

| Item | Ainda procedia? | O que ficou |
|---|---|---|
| **1. Dia e hora nas três rotas** | Sim, nas três | O dia em que a semana termina é marcado por quem chama: `st_16`, `st_17`, `co_16`, `co_18`, `scene_18` e as noites do campus. Na quinta da Startup, a cena começa às 9h e o envio é às 15h. Trecho temporário devolve o dia e a hora de antes |
| **2. Hora da mensagem no Papo** | Sim | `cena_hora` (em `data/tempo.rpy`) vale só dentro da cena, como `cena_dia`. Cartaz da sopa, lista, fórmula, louça, pudim, aviso, bom-dia, apoio e convites de jogo usam a própria hora. Ivo e Joana continuam sem hora, porque a cena não diz |
| **3. Sexta, sábado, domingo** | Sim | `im_ponto_parada` segue essa ordem. As tintas vêm dentro do tempo livre da sexta. O encontro leva o próprio dia |
| **4. Teste que acusa sozinho** | Não existia | Em `evo_tempo`: `o_relogio_nao_volta` (uma partida por rota), `o_fim_de_semana_em_ordem` (13 casos) e `tintas_no_tempo_livre` (4) |
| **C. Pudim e aviso depois do domingo** | Sim | Vêm no sábado, antes do encontro |
| **C. Convite do laboratório na semana 7** | Sim | Domingo à noite, depois de tudo; a abertura diz domingo |
| **C. "Meia hora depois" e bom-dia** | Sim | O apoio vem logo após a ligação, 30 minutos depois. O bom-dia é domingo às 7h |
| **C. Tintas e semana 4 da Startup** | Sim | Convite na sexta; visita a Guto e Danilo às 15h; encontro de sábado depois dela. Nenhum cancela o outro |

Não mexi em fala com voz nem em `inventory_screen`, `celular_home`, `story/vo` e `logic/ligacoes`.

Outros três casos que os pareceres não citavam: o cartão da noite no campus mostrava a hora errada; o cartão do sábado da semana 4 também; e a semana 8 do Corporativo voltava de sábado para segunda.

## O que a costura deixou para esta frente

- **Nomes antigos:** saíram de `22_um_convite`, `joice_tintas` e `intermissao_fluxo`.
- **`ESPERA`:** saiu inteira de `tools/test_passagens.py`. As quatro cenas entraram na regra: eram 34 passagens fora dela. Ir da praça para a sala das tintas agora é `fade`, porque muda de lugar.
- **Painel de tempo livre:** abre sempre sobre o lugar de onde a pessoa sai. Fecha sobre a fachada aonde ela chega, ou sobre a sala, se não saiu dela. Nunca no preto. Tirei das aberturas o fundo que elas repetiam depois do painel (Corporativo 1 a 8, Startup 1 a 4, Saúde 4).

Os nomes antigos continuam definidos em `ui/styles/passagens.rpy`, porque a `evo/acabamento` ainda os usa em cinco linhas. Dá para apagar depois que ela entrar.

## Prova

| O quê | Antes | Depois |
|---|---|---|
| `o_fim_de_semana_em_ordem` | 9 de 13 falhavam | passa |
| `o_relogio_nao_volta` | 3 de 3 falhavam | passa |
| `evo_mensagens::percurso`, Saúde com namoro | 4 mensagens na semana 2, limite 3 (defeito meu) | passa, sobre `7828f361` |

**Na versão final (sobre `1e1973ac`):**

| Prova | Resultado |
|---|---|
| Compilação e lint | limpos |
| `evo_ligacoes` | passa inteira |
| `cronologia_semanal` | passa |
| `evo_sabado` | passa |
| `evo_tempo::dias_das_cenas` | passa |
| `evo_tempo::painel_do_tempo_livre` (novo: 3 rotas, semanas 1, 4 e 7) | passa; olhei as 18 capturas |

Depois dessas provas entrou uma linha só, que tira o botão "Consultar" de cima do painel da Startup. Repeti o caso do painel com ela; as outras suítes, não.

**Antes das duas últimas junções:** `evo_tempo` inteira passou sobre `263ad525`. `evo_ligacoes_percurso::percurso_com_joice` passou nos 5 casos sobre `7828f361`. Sobre `0fc223c8` passaram também: evo_gente_saude, rede, evo_retomada, cidade_viva, autosave_marcos, evo_mar, agenda_semanal, joice_projetos, evo_corporativo, encontros_semana7, ponta_a_ponta, rotas, evo_final, evo_notebook, evo_revisao, mapa_presenca, joice_tintas, revisao_aprendizagem, finais, namoro e jogos_convivencia.

**Testes Python:** 86 módulos, 79 passam. Os outros 7 param por arquivo ausente em `docs/`: catalog_preservation, catalogo_extras_manifest, harmonizacao, interiores_integracao, localizacao, revisao_rayane_italo, varal_serie. `test_full_catalog` não rodou, como combinado.

### Falhas que já vinham da junção

Quatro casos de `evo_ligacoes` falhavam igual na `7828f361` pura. Eram do teste, não do jogo:

- `vo_na_manha_da_impressora`: esperava uma fala que já tinha sido reescrita.
- `vo_no_ponto_de_onibus`: o ponteiro ficava sobre a mochila, e o "avançar" do teste não chegava à fala.

O domingo da Startup na semana 4 também foi acertado: o teste compara com os horários livres de antes da ligação.

## Não rodou, ou ficou sem resultado

- **Não chegou ao fim:** `evo_ligacoes_percurso::percurso` (estourou 1.200 s; só vi passar a Startup que atende); `revisao_percursos` e `evo_mensagens` (estouro por duração); `evo_gente` (travou no início).
- **Sem repetir depois do acerto das tintas:** `evo_mensagens::percurso` da Startup com namoro e do Corporativo.
- **Falhou e não investiguei:** `colega_jantar::abertura_e_recusa`, 2 casos, espera de 45 s estourada. Não comparei com a base.
- **Falhou só por captura já existente, por erro do meu comando, e não repeti:** temas_restantes, evo_abertura, evo_celular, evo_startup.
- **Não repeti depois da correção:** jogos_conversas, evo_publicacao, e o resto de intermissoes.
- **Painel e passagens são novos:** as suítes que abrem o tempo livre (intermissoes, hud_faixa, evo_camera, evo_defeitos, compatibilidade_continuidade) não rodaram com eles.

## Escolhas que quem joga percebe

- Namoro iniciado no domingo empurra as cenas daquela noite para depois das 22h, e o convite de frescobol da semana 7 passa para a 8.
- Se o tempo livre da sexta acaba antes das 17h10, as tintas esperam a sexta seguinte.
- Na semana 4 da Startup, o domingo de manhã sai dos horários do encontro. O motivo mostrado é a chuva.

## Textos para a tradução

- Novo: `{i}Laboratório didático, domingo à noite.{/i}`, no lugar das duas aberturas com quinta e sexta (`interiores/rede.rpy`).
- Novo: `O domingo tem previsão de chuva.` (`logic/namoro.rpy`).
- `O sábado já começou.` já existia e ganhou um segundo uso.

## Encaixes

Nenhum pedido a outra frente. Em `encaixes.md` não havia linha aberta desta frente.

## Commits

```
0641881c Ponha o encontro, as tintas, os momentos e a rede na regra das passagens
cfd24163 Abra e feche o painel de tempo livre sobre um lugar em todas as semanas
f7881871 Compare os horários do encontro com os de antes da ligação e solte o ponteiro da mochila
6d854ab6 Guarde o lugar da conversa da sexta à noite antes das tintas
040bd644 Acuse no teste o dia e a hora que voltam em cada rota
b463eb9b Ponha o fim de semana na ordem e cada mensagem na hora da cena
3374e320 Mantenha no celular o dia em que a semana termina
```

Junções: `0fc223c8`, `263ad525`, `7828f361` e `1e1973ac` (`d0195a9f`, quatro conflitos: ficaram o dia e a hora desta frente e os cortes, a luz e o cartão da costura).

# Segunda entrega: os quatro achados do Astra

Branch `evo/relogio` em `7ce224da`, sobre `evo/junta` `459569bf`. Modelo claude-opus-5-6, esforço high. Uma partida por vez, na vaga `relogio`.

| Achado | O que mudou | Teste novo, no código antigo |
|---|---|---|
| **1. Tintas repetidas na mesma sexta** | `tintas_pode()` recusa a semana que já teve o convite. Vale no caminho, na saída e em casa. A segunda chance fica para outra sexta | `recusar_e_encerrar_no_lugar` (caso da recusa no mapa) e `recusar_nao_tranca` falhavam |
| **2. Resumo no preto** | Sem trajeto, `im_ir_para_casa` e `im_voltar_ao_trabalho` repõem o fundo do lugar (`im_fundo_do_lugar`), sem a chegada animada. O texto da volta ao casarão também sai sobre o lugar | `recusar_e_encerrar_no_lugar`: 3 de 3 falhavam (casarão e cozinha da república) |
| **3. Tintas no epílogo** | A chamada saiu de `encontro_antes_do_fim` | `epilogo_nao_volta_para_sexta`: 3 de 3 falhavam, uma por rota |
| **4. Hora no Papo** | `papo_sem_hora` só liga para Ivo e Joana. Davi e Joice levam 21h, ou a hora empurrada pelo namoro no domingo | `o_fim_de_semana_em_ordem`: 5 de 14 falhavam |

**Por que tirar a chamada do epílogo, em vez de pôr uma condição:** o epílogo começa às 14h sem dia (Saúde), às 22h de quinta (Startup) ou às 19h10 da segunda seguinte (Corporativo). A cena é de sexta às 17h10, então nunca caberia. Saiu junto o retorno `_joice_tintas_fim`: um save feito dentro das tintas do epílogo não volta a esse ponto.

## Prova

- **Passaram inteiras:** lint, evo_tempo, joice_tintas, intermissoes, finais, namoro, jogos_conversas.
- **`evo_mensagens`:** passou com os percursos da Startup e do Corporativo, nos três jeitos (cheio, vazio e namoro). Na cópia, tirei a Saúde dos percursos.
- **`epilogo_vivo`:** 1 falha na primeira rodada, em `quarto_gestos_teclado_e_toque(maior=False)`. O clique que reabre a moldura logo depois do Esc não pegou. Passou nas quatro repetições com a mesma versão (o caso sozinho e três vezes a suíte) e nas duas sem as minhas mudanças. Parece intermitente; não achei a causa e não mexi no teste.
- **Python:** 86 módulos; 79 passam e os mesmos 7 param só por arquivo ausente em `docs/`. `test_full_catalog` não rodou.

`jogos_conversas` cobrava a regra antiga, com toda mensagem de jogo sem hora. Atualizei quatro conferências para a regra nova. Em `finais`, saiu o preparo que evitava as tintas no epílogo.

## Para decidir

No convite das 21h, o alto da conversa de Joice diz "desenhando na sombra". A frase já existia; a hora, que agora aparece, deixa a contradição à vista. Não mexi.

## Textos e commits

Nenhum texto novo para tradução.

```
7ce224da Confira a hora nova das mensagens de jogo no teste das conversas
15a3ae99 Mostre o lugar antes do resumo quando não há trajeto
f410fd7c Ponha a hora da cena nas mensagens de jogo de Davi e Joice
059c28ce Ofereça as tintas uma vez por sexta e nunca no epílogo
```
