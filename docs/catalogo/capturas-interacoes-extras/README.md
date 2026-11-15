# Capturas das famílias extras (universidade, campeonato, cinema e sidequests)

Capturas reais da interface do jogo no motor Ren'Py 8.5.3, com tamanho físico de janela solicitado de 1920x1080; os PNG originais reais medem 2880x1620 (ficam no X e têm hash no manifesto) e os JPEG publicados 1440x810. Sem mock, sem imagem gerada e sem rede. O catálogo HTML da Luna consome estes arquivos por caminho relativo.

## Como usar

- `manifest.json` é a fonte: para cada captura, `arquivo` (relativo a esta pasta), `familia`, `rota`, `texto` (`normal` ou `maior`), `tela`, `tipo` (entrada, interação ou resultado), `estado_observado`, `testcase`, `fatos` (números lidos do estado real) e `original_png`/`publicado_jpeg` com SHA-256, bytes e dimensões. Entradas com `igual_a` têm os mesmos bytes de outra captura e não têm arquivo próprio.
- `estados_sem_imagem` lista estados lidos do jogo sem captura (por exemplo o retorno depois de concluir uma aula).
- Proveniência: `fonte.head_do_codigo` é o commit do instrumento no momento da captura (`6752d38`), sobre a `main` `6afb020`. O instrumento é o teste opt-in `game/tests/catalogo_extras_capturas.rpy`. Hashes: `fonte.instrumento.sha256_arquivo_fisico_worktree_crlf` (a cópia física usada na captura, CRLF; é o mesmo valor do campo original `sha256`) e `sha256_blob_git_lf` (o conteúdo versionado em `6752d38`, LF). Os bytes efetivamente lidos pelo Ren'Py não foram medidos durante a execução; o estado de cada cena é preparado com os helpers e fixtures que os testes existentes já usam. Isto **não** é uma campanha inteira.
- `build_manifest.py` recria miniaturas e manifesto a partir da saída da suíte.

## Capturas

Quatro capturas existem só em texto normal e estão marcadas: `cinema_abertura_recusada`, `universidade_capacidade_corporativo`, `universidade_criterio_defeito_startup` e `universidade_criterio_testado_startup`. As demais têm normal e `_maior`; nenhuma captura maior foi inferida.

### Campeonato (Copa do Aterro)

| Captura (texto normal; `_maior` quando existe) | Rota | Tipo | Estado observado |
|---|---|---|---|
| `campeonato_documento_notebook` | saude | interacao | documento da copa aberto no notebook, antes da consulta |
| `campeonato_formulario_entrada` | saude | entrada | formulário da copa no encontro de conferência, antes de escolher o elenco |
| `campeonato_formulario_rolado` | saude | interacao | elenco de 5 escolhido; formulário rolado até o envio |
| `campeonato_pedido_conferido` | saude | resultado | pedido conferido com Danilo; resultado mostrado na tela |
| `campeonato_pedido_enviado` | saude | interacao | pedido enviado; ainda sem conferência de Danilo |
| `campeonato_site_avisos` | saude | interacao | aba Avisos |
| `campeonato_site_jogos` | saude | interacao | consulta do site da copa, aba inicial |
| `campeonato_site_regulamento` | saude | interacao | regulamento aberto sobre o site |

### Cinema (projeção do cineclube)

| Captura (texto normal; `_maior` quando existe) | Rota | Tipo | Estado observado |
|---|---|---|---|
| `cinema_abertura_recusada` | saude | interacao | abertura opcional recusada: nenhum quadro, nenhum custo  **(só texto normal)** |
| `cinema_convite_sessao` | saude | entrada | convite para assistir ao filme ou deixar a sessão para depois |
| `cinema_quadro_final` | saude | interacao | último quadro; o filme só conta como assistido ao avançar daqui |
| `cinema_quadro_primeiro` | saude | interacao | primeiro quadro da projeção; Próximo quadro ou Encerrar exibição |
| `cinema_quadro_segundo` | saude | interacao | segundo quadro |
| `cinema_resultado` | saude | resultado | sessão concluída; relógio e minutos do tempo livre inalterados pela exibição |

### Sidequest Mostra de ideias

| Captura (texto normal; `_maior` quando existe) | Rota | Tipo | Estado observado |
|---|---|---|---|
| `mostra_convite` | saude | entrada | convite do favor: aceitar, conferir a agenda ou recusar; nada aceito ainda |
| `mostra_folha_entrada` | saude | entrada | folha Os três cartões aberta, sem opção escolhida |
| `mostra_folha_opcao` | saude | interacao | opção escolhida: a prévia aparece e Confirmar escolha fica disponível (diferente da Prova) |
| `mostra_papel` | saude | interacao | favor aceito; escolha do papel na mostra (apresentar ou ajudar na montagem) |

### Sidequest Prova da optativa

| Captura (texto normal; `_maior` quando existe) | Rota | Tipo | Estado observado |
|---|---|---|---|
| `prova_entrega_escolha` | saude | interacao | menu para entregar, rever ou guardar rascunho; nada entregue ainda |
| `prova_entregue` | saude | resultado | respostas entregues; nota original calculada e guardada |
| `prova_folha_devolvida` | saude | interacao | folha devolvida com a nota original; não altera a avaliação do estágio |
| `prova_oferta_acesso` | saude | interacao | folha aceita; convite para conferir uma janela de visita (só depois, pela agenda) |
| `prova_oferta_lembranca` | saude | interacao | revisão feita; Helena oferece a folha corrigida; aceitar ou deixar com ela |
| `prova_questao_1_entrada` | saude | entrada | questão 1 aberta, sem opção escolhida |
| `prova_questao_1_opcao_clicada` | saude | interacao | opção clicada: a variável de tela selecionada fica definida, mas a folha não mostra a prévia e o botão Confirmar escolha continua desativado nesta tela (achado do motor, produto não alterado) |
| `prova_questao_2_entrada` | saude | entrada | questão 2 aberta depois de Resolver comigo na 1 (caminho que avança); resposta 1 guardada |
| `prova_revisao_escolha` | saude | interacao | escolha entre completar a resposta ou guardar a primeira versão |

### Universidade (aula aberta)

| Captura (texto normal; `_maior` quando existe) | Rota | Tipo | Estado observado |
|---|---|---|---|
| `universidade_capacidade_corporativo` | corporativo | interacao | tema capacidade com três cartões escolhidos; mostra a sobrecarga sem mudar o prazo  **(só texto normal)** |
| `universidade_criterio_defeito_startup` | startup | interacao | critério experimentado: a troca de versão mostra um defeito antes do teste  **(só texto normal)** |
| `universidade_criterio_testado_startup` | startup | interacao | cancelar a troca prova o critério; versão testada  **(só texto normal)** |
| `universidade_entrada_corporativo` | corporativo | entrada | aula aberta antes de escolher tema e modo |
| `universidade_entrada_saude` | saude | entrada | folha da aula aberta (chamada direta do label), antes de escolher modo |
| `universidade_entrada_startup` | startup | entrada | aula aberta antes de escolher tema e modo |
| `universidade_interacao_corporativo` | corporativo | interacao | modo exemplo e ideia de foco escolhidos; nada concluído |
| `universidade_interacao_saude` | saude | interacao | modo exemplo e ideia de foco escolhidos; nada concluído |
| `universidade_interacao_startup` | startup | interacao | modo exemplo e ideia de foco escolhidos; nada concluído |
| `universidade_resultado_corporativo` | corporativo | resultado | aula concluída: o relógio avança 60 min (18:30 para 19:30); minutos do tempo livre e energia já tinham sido cobrados ao abrir a aula, uma única vez; registro anotado |
| `universidade_resultado_startup` | startup | resultado | aula concluída: o relógio avança 60 min (18:30 para 19:30); minutos do tempo livre e energia já tinham sido cobrados ao abrir a aula, uma única vez; registro anotado |

## Limites e achados

- **Prova: a escolha de opção não confirma.** Em `prova_questao` (Questões 1 e 2), clicar numa opção só a destaca: a variável de tela `selecionada` fica definida, mas a folha não mostra a prévia da proposta e o botão **Confirmar escolha** continua desativado (`prova_questao_1_opcao_clicada`). O fluxo só avança por **Resolver comigo**. Na sidequest Mostra, que usa `favor_folha` diretamente, a mesma escolha mostra a prévia e habilita a confirmação (`mostra_folha_opcao`). É um achado do motor; o produto não foi alterado. Os testes existentes só exercitam o caminho de **Resolver comigo** da Prova.
- **Universidade na Saúde:** a aula **não é oferecida na semana 2 da Saúde**: `agenda_noite_disponivel` exclui `rota == "saude" and semana == 2` (a semana mantém os encontros do roteiro), então a reserva é recusada e o mapa não mostra a aula. O fixture antigo usava a semana 2 nas três rotas, por isso o teste existente falhava; a correção do fixture está no commit `39a2507` (branch `Felipe-Assis/fixture-universidade-saude`), que usa a semana 3 e prova o acesso real pelo mapa. As capturas da Saúde desta pasta chamaram `universidade_aula_aberta` diretamente, num contexto de semana 2 que a interface não alcança na Saúde: mostram a tela, mas não provam o acesso nem a cobrança do tempo (os fatos de tempo do manifesto não representam um percurso real). Diagnóstico completo: `e8-universidade-saude-diagnostico-report.md` (pasta de coordenação).
- **Startup e Corporativo:** a folha da aula aberta (tema inicial, entrada, interação e retorno) é idêntica nas duas rotas, byte a byte; só há uma cópia. O Corporativo tem uma captura própria no tema capacidade.
- Os textos "Retorno da aula.", "Fim da sessão alternativa." e "Fim da abertura opcional." são marcadores do teste, não falas do jogo. O estado verdadeiro está nos `fatos` do manifesto.
- Campeonato: as capturas do formulário e do pedido usam dados de demonstração do próprio jogo ("nenhum pedido de pessoa real"). As abas Jogos, Avisos e Regulamento foram consultadas sem custo (`consulta_sem_custo`).
- Cinema: só a projeção da sessão do Cineclube (Maré de Estrelas) e a abertura recusada; as outras sessões usam a mesma tela `cinema_quadro`.
- Nenhuma audição, nenhum foco de teclado e nenhuma aprovação humana de qualidade visual. Tamanho físico de janela solicitado fixo em 1920x1080; arquivos reais 2880x1620 (PNG) e 1440x810 (JPEG).
