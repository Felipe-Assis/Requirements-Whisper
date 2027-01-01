# Revisão dos interiores: janelas, luz e pequenos movimentos

**Parecer: não juntar ainda.** Há dois defeitos visíveis, fortes em seis fundos e fracos em mais três. O resto pode ser corrigido depois.

- Commit revisto: `59b7b3228e590a7a12995cb2635b7f24d89cbdf2` (inclui `7b42ec17ae558bf49fd15e8fe3fe0643a033af71`), contra `evo/costura-cena` em `889008abc1d1d15d5cd9e8be9505f51caca4bcad`.
- Revisor: claude-opus-5-6, esforço high (o configurado para a sessão). Nada foi alterado no worktree da frente.
- As linhas citadas são as do commit `59b7b322`. `MI` = `game/ui/styles/movimento_interiores.rpy`; `LA` = `game/data/luz_ambientes.rpy`.
- As imagens estão em `provas/`, nesta pasta. Salvo indicação, cada linha mostra 0, 4, 8,5, 13, 19 e 26 s.

## Impede juntar

### 1. A mancha de sol fica cinza e ganha contorno

- **Fundos:** `escritorio_medica_mesa` (o pior), `torre_reuniao_mesa` (quadro branco e parede) e `casarao_reuniao_mesa` (parede). Em `escritorio_medica` há uma versão fraca.
- **Quando:** mais forte em 0 e 13 s. Em 26 s é leve no consultório e clara nos outros dois.
- **Onde:** `MI:231-241`, efeito `projecao`. Retângulos em `LA:37`, `LA:42` e `LA:46`.
- **Causa:** a máscara da linha 238 só pega os pontos quase brancos. O miolo escurece e a borda da mancha continua clara.
- **Imagens:** `1-consultorio-faixas-cinza.jpg` e `1b-torre-e-casarao-contorno.jpg`.
- **Correção:** escurecer a mancha inteira, com a borda junto. Dá para usar uma máscara da mancha feita uma vez por arte ou alargar a faixa de cor até a meia-sombra. Conferir os quatro fundos em 0, 13 e 26 s.

### 2. Madeira verde da janela entorta como se fosse folha

- **Fundos:** `startup_coworking_chegada` e `startup_coworking_parede` (venezianas), `casarao_reuniao_dia` (arco, em 19 s). Mais fraco em `casarao_reuniao_mesa`, `cafe_esquina_manha` e `cafe_esquina_tarde`.
- **Onde:** `MI:221`, chave de cor `folha` do efeito `vista`. Retângulos em `LA:40`, `41`, `42`, `43` e `65`.
- **Medida:** nos recortes da veneziana, de 32% a 49% dos pontos mudam na chegada e de 47% a 68% na parede. No arco do casarão, de 8% a 19%. Os recortes também pegam um pouco de folha e de facho, então o número serve para comparar, não como valor exato.
- **Imagens:** `2-venezianas-tortas.jpg` e `3-esquadria-casarao.jpg`.
- **Correção:** limitar o movimento ao vidro, com máscara ou um recorte por vão. Só ajustar a cor não resolve, porque a tinta da madeira e a folha têm o mesmo verde.
- **Atenção:** o trabalho ainda sem commit (`ar_lugares.rpy`, `pl_folha`) usa uma chave de verde parecida. Não testei essa parte.

## Não impede, mas vale corrigir

| # | Fundo | Onde | O que se vê | Imagem | Correção |
|---|---|---|---|---|---|
| 3 | `cafe_esquina_noite`, `quarto_noite_mesa`, `laboratorio_noite_ativo`, `campus_sala_noite` | `MI:246`, pontos em `LA:68-79` | A janela apaga em forma oval e os cantos continuam acesos. No laboratório viram dois ovais escuros. Só aparece de perto. | `7-janela-apagada-oval.jpg` | Recorte retangular de borda macia, do tamanho do vidro |
| 4 | `cozinha_noite`, `cozinha_noite_mesa`, `cozinha_risoto_noite`, `favor_republica_cozinha_noite` | `MI:255`; valores em `LA:153-164` | A luz da coifa, que é fixa, clareia e escurece a cada 10 s, aproximadamente | `5-luz-fixa-pulsando.jpg` | Tirar a pulsação da lâmpada e deixar só o vapor, ou reduzir muito a força |
| 5 | `laboratorio_noite_ativo`; `escritorio_noite_bancada` | `LA:173-180` | O brilho dos monitores passa para a parede e a mesa em 13 s. Na bancada, o monitor da frente cobre quase tudo na tela real. | `5b-brilho-monitores.jpg` (arte parada, movimento desligado, 8,5, 13 e 19 s) | Reduzir a força e prender o brilho ao entorno das telas |
| 6 | `sala_arquivo_tarde` (o mais claro), `sala_arquivo_mesa`, `favor_republica_cozinha`, `torre_reuniao_mesa` | `MI:219`, chave `ceu` | A nuvem passa na frente do prédio claro ao longe. Em vidro espelhado parece reflexo; no prédio liso parece erro. | `4-nuvem-sobre-predio.jpg` | Tirar os prédios da máscara do céu |
| 7 | `casarao_reuniao_mesa` (26 s), `escritorio_tarde_bancada` (19 e 26 s) | `MI:214-230` | Borrão pequeno junto do caixilho | sem recorte guardado | Resolve junto com o defeito 2 |
| 8 | `campus_sala_dia` | `MI:221` | A folha verde se mexe e a buganvília rosa ao lado fica parada | sem recorte guardado | Incluir a flor na máscara da copa |

## O que foi pedido, item por item

1. **Mancha, recorte e móvel que muda junto:** defeitos 1, 2, 3, 6 e 7. O facho também escurece de leve os móveis que cruza, mas não chama atenção.
2. **Luz dos prédios:** certa. Nos 10 fundos de noite, cada janela tem seu ritmo, com ciclo de 20 a 33 s. Ela leva de 1 a 2 s para mudar e fica apagada de 3,5 a 5,5 s. Medi 30 janelas por 120 s cada, a cada meio segundo.
3. **Sol, céu e hora:** nenhum erro visto nos quadros de dia e de noite. Não capturei o pôr do sol.
4. **Tratamento desigual:** existe.
   - `sala_arquivo_mesa`, `sala_arquivo_tarde` e `demo_day_coxia` ficam sem movimento das 17h30 em diante (`so_dia`).
   - Fundos muito usados ainda não têm movimento de janela neste commit: `escritorio_interior_tarde_ocupado` (22 usos no roteiro), `startup_coworking_manha` (18), `compasso_escritorio_tarde_ocupado` (10) e `escritorio_interior_manha_ocupado` (9). Já `startup_coworking_chegada`, do mesmo lugar, tem tudo.
   - O trabalho sem commit parece tratar disso, mas não o revisei.
5. **Câmera, segundo clique, segunda visita e carregar:** o movimento continuou nos 9 fundos testados: `escritorio_medica_mesa`, `demo_day_coxia`, `sala_arquivo_mesa`, `campus_sala_dia`, `startup_coworking_chegada`, `compasso_escritorio_janela_manha`, `escritorio_chegada_perto`, `cozinha_noite` e `sala_servidores_neide`.
6. **"Movimento na tela" desligado:** nos mesmos 9 fundos, nenhum ponto da amostra mudou em 1,5 s. **A versão leve (web) não foi testada**, nem o peso em máquina fraca.
7. **Peça repetida:** nenhuma encontrada. Comparei, pela leitura, as artes novas com a tabela antiga de movimento. Nas quatro artes com vapor que ampliei, não havia vapor pintado (`6-vapor.jpg`).

Na sala dos servidores, os racks dos dois lados piscam (`8-racks-neide-ok.jpg`: 0, 1, 2, 4, 8 e 15 s, com o lado direito em cima).

## Por que os testes não pegaram

- `game/tests/luz_ambientes.rpy:30-33`: o `recorte` só compara vermelho com azul. O cinza do defeito 1 passa. Falta comparar o miolo da mancha com a borda.
- Nenhum teste confere se a esquadria fica parada. Falta medir pontos da madeira em 0, 13 e 19 s.
- `game/tests/luz_ambientes.rpy:88`: o teste dos racks usa `x < 200 or x > 1200` e passa mesmo que só um lado pisque. Hoje os dois piscam.
- Nas capturas da frente, só os 12 fundos do `recorte` foram refeitos depois que este commit mudou `projecao` e `cidade`.

## O que rodei

Numa cópia própria do commit, um Ren'Py por vez, pela fila `vez.sh`:

- `rv_quadros`: 44 fundos em seis instantes cada, sem falha.
- `rv_percurso`: 20 casos, sem falha. Os números acima vêm dos registros, porque a suíte mede e não tem verificação automática.
- Não repeti as suítes da frente. Li o registro dela de `luz_ambientes`: 18 casos, sem falha.

## Não conferido

- Versão web e desempenho.
- Pôr do sol.
- Os outros nomes de fundo que usam a mesma lista de efeitos: `campus_sala_estudo`, os bandejões `_ocupado`, `compasso_escritorio_janela_tarde`, `compasso_escritorio_telas_manha` e `_tarde`, `compasso_escritorio_quadro_tarde` e `escritorio_manha_quadro`.
- A tela real, com os objetos da frente, foi olhada em 15 dos 44 fundos.

## Limpeza e o que ficou

Apaguei a cópia do jogo (`projeto/`), as capturas e o perfil de teste, e conferi que não existem mais. Ficaram cerca de 10 MB: este relatório e `provas/`, com as imagens, a visão geral dos lugares (`visao-geral/`), as medições (`percurso.jsonl`), as duas suítes e os registros (`suites/`). Podem sair quando os defeitos 1 e 2 forem corrigidos.
