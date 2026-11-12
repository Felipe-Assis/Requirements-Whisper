# Conteúdo contextual das localidades

Implementação restrita a `game/scripts/mechanics/conteudos_localidades.rpy` e `game/tests/conteudos_localidades.rpy`. Integração dos consumidores e execução do SDK pertencem a `ctx_025ed6959295`. Este documento não declara as chamadas já instaladas.

## Contrato

```renpy
$ localidades_conteudo_mostrar("coworking", "metricas")
# Conversa e artefatos obrigatórios existentes continuam aqui.
$ localidades_conteudo_limpar()
```

`mostrar(local, etapa)` substitui a consulta anterior, sem acumular telas. `limpar()` é idempotente e só oculta `conteudos_localidades`; não fecha folhas de outras histórias. Não há defaults, registros, callbacks globais, consumo de tempo, escrita em escolhas ou nova abstração de artefatos. Os argumentos da tela pertencem ao estado normal do Ren'Py; os seletores leem novamente a partida após interação/load/rollback.

`localidades_conteudo(local, etapa)` retorna uma projeção de leitura ou `None`. `localidades_conteudo_inspecionar` abre `favor_folha`, `artefatos_vivos_tela` ou `st_produto_previa`, sem opções que gravem escolhas. A ação conserva `_return` anterior ao fechar, inclusive por Esc. A consulta usa estilos `nb_*`, fonte maior e navegação da UI existente.

Chamar `limpar()` antes de mudar de local/cena e na saída comum do chamador, incluindo recusa, cancelamento e retorno antecipado. No fluxo de favores, o ponto central recomendado é depois de `call expression fx_alvo["label"]` em `favor_executar`, antes de devolver o controle; o integrador decide sua inserção. Uma troca de fundo incompatível também suprime o botão, mas não substitui a limpeza explícita: sem limpar, voltar ao mesmo fundo pode recuperar a consulta antiga.

## Chamadas exatas e pontos de inserção

| Consumidor | Chamada / condição |
| --- | --- |
| st_01_chegada | `localidades_conteudo_mostrar("coworking", "metricas")` depois da apresentação obrigatória de st_painel_metricas e seu hide; limpar ao sair. |
| st_02_reuniao_ciclo | Preservar o artefato obrigatório st_quadro_kanban na reunião. Não adicionar botão sobre a reunião: a consulta coworking só é visível no fundo coworking. Na revisita ao coworking após o plano, `localidades_conteudo_mostrar("coworking", "kanban")`. |
| st_15_gestao | No coworking, após os hides dos artefatos obrigatórios: `localidades_conteudo_mostrar("coworking", "metricas")`; para a consulta do ciclo, `localidades_conteudo_mostrar("coworking", "kanban")`. O quadro lê `artefato_vivo("startup")`; antes de haver plano, a UI informa indisponibilidade. |
| st_18_lancamento | Somente depois da fala sobre a folha 1.0/quarta: `localidades_conteudo_mostrar("coworking", "lancamento")`. Depois de projeto_painel/projeto_entrega/st_produto_previa obrigatórios, pode trocar por `localidades_conteudo_mostrar("coworking", "demonstracao")`. A prévia consulta a entrega real; não cria snapshot nem status de sucesso. |
| favor_historia_cineclube, preparar | Quando estiver no foyer: `localidades_conteudo_mostrar("foyer", "preparar")`. Sem formato escolhido, mostra preparação; comentada sem trecho_autorizado continua pendente. Não instalar no auditório nem durante projeção. |
| favor_historia_cineclube, retorno | `localidades_conteudo_mostrar("foyer", "retorno")` ao entrar no foyer. O programa só diz realizado se evento consta nas etapas. Limpar antes de entrar em cinema/cabine. |
| favor_historia_concurso_joice_cena, preparar | Após aceite e antes da observação: `localidades_conteudo_mostrar("atelie", "preparar")`. Sem aceite retorna None. |
| mesmo label, confirmar | Depois da fala “A linha saiu”, `localidades_conteudo_mostrar("atelie", "confirmar")`: a própria cena confirma a remoção antes da escolha de modalidade. |
| mesmo label, retorno | No ateliê, `localidades_conteudo_mostrar("atelie", "retorno")`; revisão depende de confirmar registrado, sem inventar prêmio. Não mostrar durante J3 ou no salão do evento. |
| mesmo label, continuidade | Após acesso autorizado à mesa e fala do retalho: `localidades_conteudo_mostrar("atelie", "continuidade")`. Usa amostra_tecido na leitura, não a peça inteira como se fosse retalho. |
| favor_historia_voluntariado, preparar | Após aceite: `localidades_conteudo_mostrar("pontes", "preparar")`. Rascunho/entregue depende de calendario_aprovado; o plano turnos mantém Davi pendente. Não converte calendário em oficina realizada. |
| mesmo label, retorno | Após gravar tarde=adiada ou nao_programada: `localidades_conteudo_mostrar("pontes", "retorno")`. Caderno amarelo é o de Aline no relato; consulta não atribui presença no sábado. |
| mesmo label, continuidade | Só depois de fh_chave verdadeiro: `localidades_conteudo_mostrar("pontes", "continuidade")`. A projeção exige pontes_chave emprestada. Limpar antes de devolver a chave/sair; após devolução o conteúdo também se torna None. |

Etapas desconhecidas retornam None. Nenhuma chamada muda autorização de acesso: o consumidor continua responsável pelos gates existentes. `lancamento`, `confirmar` e `continuidade` são marcadores do trecho narrativo em execução, não um mecanismo para avançar esse trecho.

## Arte e composição

Contrato recebido do produtor `term_8e542b6885af9b76c7705637267dfd6e` e do integrador: fundos 1536×1024, apresentados por cobertura central no canvas 1920×1080 (100 px recortados verticalmente após escala). Foyer: cartaz nativo (1220,230)/(1410,171)/(1410,511)/(1220,503); ateliê: assento (700,592)/(829,592)/(848,614)/(678,614), bancada principal (282,413)/(710,414)/(731,435)/(242,435); Pontes: bancada (591,487)–(950,512), clips x610–840/y327. Não aplicar essas coordenadas nativas diretamente ao canvas.

Coworking: notebook focal inclinado TL1161,582 TR1253,594 BR1227,690 BL1142,669 em 1536×1024. Conforme acordo, permanece neutro fora da apresentação; a UI existente exibe conteúdo legível. O botão não é um artefato projetado sobre o notebook e não substitui exibições obrigatórias do roteiro. Durante st_painel/st_kanban/tela_painel, CG ou uma folha/modal conhecida ele não aparece.

Inspecionados os assets peca_cadeira_original, pontes_arranjo_dois_turnos e cine_cartaz_corrigido. A peça inclui cadeira completa: o integrador já colocou peça/manequim com pos=None na exploração, mantendo consulta pela lista. O cartaz tem ilustração e área sem letras; toda informação essencial vem de texto real. Ferramentas do plano de dois turnos não são coladas na sala como prova de oficina realizada. A continuidade usa o arranjo menor de papel/cola somente com chave emprestada.

Limite explícito: esta implementação entrega consulta contextual com imagens e texto, não projeção em perspectiva, máscara de assento, montagem da peça sobre a cadeira ou bilheteria com atendente. O Kanban 1.0/quarta aparece na leitura textual apenas no trecho de lançamento. Foyer e notebook continuam sem texto espacial enquanto não houver composição validada; isso não encerra sozinho as lacunas espaciais da matriz de 24 fichas. Nenhum personagem é inferido como presente.

## Verificação e entrega ao integrador

Sete casos de seleção do arquivo de testes foram executados com o bloco Python extraído e dependências de estado simuladas: autorização do trecho, roda sem longa, peça original/revisada/retalho, oficina pendente e chave, leitura sem mutação, substituição/limpeza idempotente e destinos de consulta do GranaGo. Passaram; arquivos referenciados foram conferidos. Essa execução não valida screen language, save/load real, rollback real nem composição.

Suítes opt-in para o integrador: `conteudos_localidades` e `conteudos_localidades_visual`. A visual cobre três fundos × dia/noite × fonte normal/ampliada, captura do botão, clique real para favor_folha, captura da leitura, Esc preservando _return e cleanup ao terminar. Inclui prova de seleção da peça na lista de favor_explorar com pos=None. Usa `rw_insp.cap`, respeitando `RW_INSPECAO_DIR` e `RW_INSPECAO_FASE` já existentes, com saída no X:. Não roda SDK paralelo nem atualiza referências.

Ainda verificar no motor: botão com HUD, fonte maior, inspeção e cancelamento, save/load com consulta aberta, rollback de escolha, ausência de consulta após saída/CG e porta do foyer (hotspot 770,230,420,370 mantido pelo integrador). Testes de porta já existem em favores_portas; não foram duplicados. TodoWrite indisponível: leitura/alinhamento, implementação, verificação Python e contrato concluídos; SDK delegado ao integrador conforme autorização.
