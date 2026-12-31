# Frente 3A · o que se joga na Startup

Modelo: Claude Opus 5.6, esforço high. Branch `evo/3a`, a partir de `24d7ff64`.

## O que mudou

| Código | O que a pessoa vive | Onde |
|---|---|---|
| J09 | Recebe o celular com o rascunho e mexe antes de qualquer pergunta. A Tainá comenta o que foi tocado primeiro. Dá para recusar | `st_01_chegada.rpy`, `st_telas.rpy` |
| J05 (piloto) | Lê o caso num papel, escolhe entre respostas curtas de tamanho parecido e, se errar, recebe um caso concreto. Sete perguntas em cinco cenas | `st_09`, `st_11`, `st_16`, `st_17`, `st_18`. As peças comuns às três rotas estão em `scripts/mechanics/leitura.rpy`; `st_leitura.rpy` guarda só o celular da Bia |
| J06 | Na semana 5, a Bia volta com um caso para o requisito escrito na semana 3. Aceita "Não sei ainda". O acréscimo fica ao lado do texto antigo | `st_bia_texto.rpy` |
| C06 | Escolhe a versão candidata na semana 6 e a leva para a cozinha. O Rafa usa, o gasto some na A, e o conserto fica para quarta | `st_rafa_cozinha.rpy` |
| J01 | Quarta da semana 8, a Bia liga. A pessoa repete os passos dela, vê quem recebeu o botão e decide | `st_plantao.rpy` |
| J12 | Escreve a frase de ajuda, e a Bia faz ao pé da letra | `st_letra.rpy` |
| J03 | No sábado da semana 4, com os dois favores abertos, escolhe entre o Danilo e o Guto, ou nenhum | `st_sabado.rpy` |
| P12 | Volta ao túnel com o aplicativo na mão, a caminho do demo day | `st_tunel.rpy` |
| P13 | O brinde da pizza aparece impresso no notebook da mesa, só para quem brindou aos bugs | `st_14`, `st_16` |
| P14 | Escolhe a primeira frase do aviso sobre os dados. Na semana 7, ela muda o que a Rayane faz quando ligam. Texto conferido em 31/12/2026 com o art. 9º da Resolução CD/ANPD nº 15/2024; não é parecer jurídico | `st_aviso.rpy` |
| Tempo livre | Toda cena opcional tem ao menos uma escolha de resposta, com reação própria. A escolha entrou no lugar de narração | `intermissoes/startup/` |
| J14 | Dois avisos no fim mostram o que fica para quem chega depois | `st_bastao.rpy` |
| C07 | Teste animado do café repetido na semana 4 e das duas versões na semana 6, com o componente da 1D | `st_13`, `st_16` |

Correções só da Startup: o botão novo fica com uma pessoa em cada dez até o almoço de quarta, na fala e no estado; a Tainá aprova o texto da página na quinta de manhã e o envio é à tarde; a Lorena não testa mais "excluir" na versão que ainda não tem o botão.

## Provas

Na primeira junção com a main (`2861be3d`), em cópias exatas, cada suíte num processo próprio. A segunda junção (`e3aff26d`, com o lote 2) está logo abaixo.

| O que | Resultado |
|---|---|
| Lint | saída 0 |
| Plantão, lançamento, sábado, tempo livre, avisos do fim | 47, 17, 7, 1 e 2 passaram |
| Peças de leitura, revisão da aprendizagem, teste animado | 3, 45 e 16 passaram |
| Quadro do GranaGo, café repetido, reserva, fluxo duplicado, planos da Startup | 21, 24, 23, 9 e 7 passaram |
| Rotas, ponta a ponta, calendário, agenda, favores e histórias | 8, 8, 19, 61, 7 e 13 passaram |
| Figurinos, rotina, retornos (continuidade e pessoas), mentoria | 31, 26, 61, 5 e 5 passaram |
| Startup, com as 18 capturas; 3 capturas do lançamento; 80 do tempo livre | 22, 18, 3 e 80 passaram |
| Conversas, publicação, passos, revisão, fases, retomada | 7, 11, 8, 30, 7 e 13 passaram |
| Documentos, jogos, cidade, narração, áudio, última imagem, documentos principais | 61, 22, 33, 6, 11, 43 e 14 passaram |
| Produtos, celular, aplicativos, quadro, conquistas, retomada na tela, inspeção, direção de cena, olhar | 61, 113, 7, 4, 4, 4, 27, 14 e 6 passaram |
| Piloto automático na Startup, modos primeira, última e sorteado | epílogo nos três, 8 de 8 registros, sem erro, imagem ou áudio faltando |

Tempo livre: o teste repete cada uma das 80 cenas até tocar toda opção, e inclui o descanso com cansaço e em outras semanas.

Falham na main pura também, sem a 3A: `escritorios_profundidade` (`coworking_em_planos`; a mesa passou a ficar na tela em `d4cb168d`) e `favores_integracao` (`mapa_so_oferece_etapas_abertas_na_semana`).

### Segunda junção

Só as suítes próprias, como a coordenação pediu. As largas estão na lista seguinte.

| Suíte | Resultado |
|---|---|
| Lint | limpo |
| `evo_startup`, `evo_plantao`, `evo_lancamento`, `evo_tempo_livre` | 22, 47, 17 e 1 passaram |
| `evo_startup_capturas`, `evo_sabado_capturas` | 18 e 3 passaram, telas vistas |
| `evo_sabado`, com os três casos da conta de mensagens | 10 passaram |
| Aviso do P14: `evo_lancamento` e `evo_lancamento_capturas` de novo | 17 e 3 passaram; o texto cabe inteiro, também com Texto maior |

Commits depois da junção: `fdc85955` (P14), `5e9e5d57` (lugar da foto) e `b95c517a` (teste do mapa). Capturas da última rodada em `X:/dev-tmp/requirements-whisper/evolucao/3a/capturas-f1/`, guardadas até a revisão.

### Suítes largas para a coordenação

| Suíte | Por quê |
|---|---|
| `evo_mensagens` | as mensagens da Bia (semana 5) e do Rafa (sábado) entraram na conta da semana, e a semana 4 ganhou uma reserva. O que mais interessa é `percurso` na Startup |
| `intermissoes` | duas conversas do teste do mapa agora pedem resposta (Bia e Davi, semana 2). Corrigi o teste; a do Davi ainda não rodou. Na última rodada foram 46 certas e esta falha |
| `favores_campanha` | não terminou em 600 s; os casos passavam até o corte |
| `evo_emotes`, `emotes_curadoria_20261115`, `interiores_integracao`, `temas_ataque`, `temas_restantes`, `hud_faixa`, `gestos_figurinos` | passam por cenas do tempo livre que ganharam escolha. Se alguma parar, a causa provável é um `advance until` diante do menu novo |
| `rotas`, `ponta_a_ponta`, `cronologia_semanal`, `agenda_semanal` | passaram na primeira junção; a segunda mexeu na ordem das noites das semanas 6 e 8 |
| `kanban_granago`, `oficina_trocado`, `favores`, `revisao_aprendizagem` | do pedido original; passaram na primeira junção |
| Piloto automático na Startup, três modos | passou na primeira junção; faz a rota inteira |

Defeitos plantados numa cópia, para provar que os testes do J05 pegam: registrar o caso como nova tentativa, repetir só o aviso "Adequado" e esconder o papel só no caso. Os três reprovam.

## Tempo livre refeito e áudio da Claire

O tempo livre tinha encolhido com as escolhas, e muitas respostas viraram frases soltas. As escolhas ficaram. Voltaram as falas antigas que eram boas, e cada resposta agora reage e continua a conversa.

Quem joga lia 14.360 palavras nessas cenas na main, 12.477 na entrega anterior e 15.545 agora (8,3% a mais que a main). Nenhuma cena ficou menor do que na main. A conta de cada uma está em `tamanho-tempo-livre.md`.

| Arquivo | Falas lidas | Falas mudadas |
|---|---:|---:|
| `mentoria.rpy` | 148 | 31 (21%) |
| `retornos_pessoas.rpy` | 15 | 1 (7%) |
| `s01.rpy` | 164 | 56 (34%) |
| `s02.rpy` | 145 | 52 (36%) |
| `s03.rpy` | 124 | 49 (40%) |
| `s04.rpy` | 112 | 42 (38%) |
| `s05.rpy` | 151 | 53 (35%) |
| `s06.rpy` | 164 | 65 (40%) |
| `s07.rpy` | 164 | 59 (36%) |
| `s08.rpy` | 141 | 51 (36%) |
| **Total** | **1328** | **459 (35%)** |

"Falas mudadas" compara com a entrega anterior e inclui o texto das opções.

- **Claire:** o áudio toca no fim do planejamento da semana 5, em `st_15_audio_claire`. São quatro falas dela e uma escolha de conversa, sem pergunta certa, amizade ou contato novo. O botão "Lançar gasto" não muda: a dúvida vai para o clube, se quem joga já participa, ou para mais gente.
- **Áudio do sábado:** a transcrição que fica no Papo começava com "(áudio)", a marca que só a cena usa. Agora começa com "Áudio:". Era isso que derrubava `evo_mensagens::percurso` na Startup; a mensagem de Lorena da semana 8 chegava.
- **Regra da semana 4:** a foto do sábado guarda um dos três lugares da semana. O caso `evo_mensagens::fila` passou a contar com ela.
- **Testes que não respondiam às escolhas novas:** `interiores_integracao`, `emotes_curadoria_20261115`, `hud_faixa`, `mainquest_documentos`, `temas_ataque`, `evo_emotes` e `temas_restantes::duas_noites`.

**Provas.** Os testes Python das vozes, das linhas citadas, dos sinais, dos figurinos, do encaixe e do áudio passaram antes da junção com a `7c555217`. Depois dela, `test_voz_cena` acusou 23 falas gravadas cujo texto mudou nesse commit; nenhuma é do tempo livre da Startup. Com a `aabf0411`, sobraram sete falas de "Onde eu parei" (`semana_…`) sem par no lote `retomada`; o jogo aqui é igual ao da junção, e a falha vem de lá. Não rodei lint nem suíte do Ren'Py nesta volta: a coordenação roda tudo no lote da junção, e as capturas da cena da Claire ainda precisam ser olhadas.

## Junção com o lote 2

- **Semana 6:** a mensagem do Davi chega em casa, depois da cozinha do Rafa.
- **Semana 7:** a conversa da Bia sobre apagar a conta é guardada e, em seguida, ela lê o aviso.
- **Semana 8:** ponto de ônibus às 19h40, casa e mensagem da Lorena às 21h, e só depois a quinta cedo.
- **Conta de mensagens:** `recados_reservas()`, em `recados_semanais.rpy`, guarda na semana 4 o lugar da foto do sábado (autorizado pela coordenação). Se mesmo assim não houver lugar, a foto não chega e quem esperou conta no domingo.

## Diferenças em relação aos esboços

- **J12** vem depois do plantão, para não contar o defeito da versão B antes da hora.
- **J01** é às 12h50, e não às 14h20: o tempo livre da semana 8 abre às 13h30.
- Quem pula a bancada ou não escolhe segue com a versão A, que é a do PR da equipe.
- **J09:** o jogo diz que a Tainá desenhou o rascunho e o Davi o fez funcionar. O esboço dava tudo ao Davi.
- **J06:** "bandejão" e "você", como a Bia fala. A conta só aparece depois de "Não sei ainda". O caso guardado abre no caderno do notebook.
- **C06** abre direto no aplicativo, e o conserto de quarta reaproveita o teste animado.
- **Tempo livre:** com Texto maior e três opções, a lista comum do jogo cobre o rosto de quem está no centro em algumas cenas. É o comportamento atual do menu; não mexi nele.
- **P12** usa a moldura atual do celular. Lorena e Vinícius ficam no corredor do ônibus, porque sentados apareciam cortados.
- O celular em tamanho real ao lado da fala deixa a caixa com 1150 pixels em J09, J06, C06, J01, J12 e P12.
- **J05:** as opções ficaram em uma linha para não cobrir rostos. O papel de cima guarda o texto maior.
- **J03:** o áudio do sábado tem som e transcrição na tela, sem voz gravada, porque a gravação está parada.

## Encaixes pedidos

- `logic/retomada.rpy` ou `retomada_resumo.rpy`: os textos de "Onde eu parei" estão em `onde-eu-parei.md`.
- `ST_BASTAO_DEPOIS`, em `st_bastao.rpy`, é a lista que a 3D lê.
- `app_granago.rpy` (fora da minha reserva): uma linha deixa a cena da história trazer o próprio `operar`.
- `celular_home.rpy` (fora da minha reserva, aprovado): `veu=True` como padrão.

## `encaixes.md`

- Fechados: 70 e 214 (o botão novo fica com uma pessoa em cada dez até o almoço de quarta), 71 (a Tainá aprova o texto antes do envio), 81 e 141 (`rw_app_apresentar("copia_rafa", "startup", 6)` na entrega em casa, em `st_rafa_cozinha.rpy`), 84 (avisos com ID em `ST_BASTAO_DEPOIS`), a parte da Startup no 125 e a escolha de resposta no tempo livre (271).
- 82, proteção de dados: a coordenação comparou o aviso com a orientação da ANPD, e os dois parágrafos foram trocados.
- Fica para a junção da 2E: 281, abrir o GranaGo pelo ícone depois do plantão.

## Para outras frentes

- `chat_valor_junto`, em `chat_screen.rpy`, ainda deixa o "R" e o "$" em linhas diferentes. Contornei na mensagem da Bia, sem mexer na função.
- No teste animado da 1D, o ✓ encosta nos rótulos "Normal" e "Movimento na tela: ligado".
- `tools/guia/mundo.json` e `quadros.json` ainda citam respostas antigas. São gerados.
- `tools/test_favores_avisos_sala.py` falha na main desde `18c6be5e`.
- `preservacao_integracao`, caso `save_original_defaults_e_continuidade`: é opcional e exige um save antigo gravado à mão, que não existe na cópia.

- `learning_activities.rpy:387`: Enter no campo de texto também bloqueia os botões, o mesmo defeito que corrigi na tela da Bia. O campo provavelmente prende as setas também; não medi.
- Sair de um favor no meio ainda custa energia (`favor_op_fechar`).

## Falta

- As perguntas de aprendizagem fora do piloto: `st_02`, `st_04`, `st_05`, `st_06`, `st_09` (limite), `st_11` (RF03 e RF08), `st_13`, `st_15`, `st_16` (abordagem), `st_16b` e `st_17` (exclusão).
