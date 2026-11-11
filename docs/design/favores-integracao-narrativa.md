# Contrato das histórias jogáveis

Lote narrativo escrito por Astra a partir de `docs/roteiros/favores/01-14`. Ainda não constitui 14 favores acessíveis na campanha: o núcleo de Sol e os pontos de entrada precisam implementar o contrato abaixo.

## Entrada e estado

- `FAVORES_HISTORIAS[id]`: `label`, `etapas` (lista ordenada de dicionários com `id`, `titulo`, `semana_min`, `semana_max`, `lugar`, `minutos`, `energia`) e `conclusao` (etapa que efetivamente encerra o favor).
- O núcleo autoriza presença, rota, prazo, bloco principal, tempo, viagem e energia antes de `call expression ... pass (etapa)`; todos os labels retornam `True` ao terminar a etapa, `False` se houve interrupção. Só descontar a atividade iniciada, nunca um convite recusado.
- `favor_estado(id)` devolve dicionário com `escolhas`, `etapas`, `concluido`, `itens`. As narrativas consultam escolhas, nunca alteram o dicionário diretamente.
- `favor_iniciar(id)` inicia depois de aceite explícito; `favor_escolher(id, chave, valor)` grava uma escolha substituindo o registro para preservar rollback.
- `favor_concluir(id, resultado)` confirma a conclusão real; `favor_entregar(id, item_id)` entrega apenas presente aceito. Ambas idempotentes.
- `favor_retornar(id, etapa)` confirma etapa realizada, inclusive preparar/evento; não implica conclusão nem presença em outro evento.
- Adiar/recusar são escolhas `convite=adiado/recusado`; um aceite antigo de Joice importa para o favor, mas não fabrica observação, concurso nem prêmio.
- Empréstimos: `favor_emprestar(id, item_id, dono, prazo)` e `favor_devolver(id, item_id)` mantêm posse distinta da conclusão. `favor_trocas_disponiveis()` retorna lista de pares `(id, nome)` próprios/elegíveis; `favor_trocar(id, oferecido, recebido)` valida e transfere uma vez.
- `favor_emprestar` retorna booleano de retirada confirmada, inclusive para as devoluções dentro da mesma sessão (câmera/chave/tigela). `FAVORES_HISTORIAS_ITENS` enumera os 24 IDs usados, nomes, tipos e imagens; não contém animais. O registro da tigela pode existir sem aceitar a foto.
- Convites extras: `favor_escolher(id, "acesso", True/False)` guarda desejo. O núcleo ainda deve confirmar uma janela antes de chamar `continuidade`; marcar reserva não marca visita.

## Continuidade obrigatória

Joice: semana 3 permanece a conversa original; preparar concurso em 4–5, confirmação em 6 após `joice_semana_6`, evento em 7, retorno em 8. O label tem também etapa `confirmar`. `joice_semana_6` pode reconhecer `observacao` e chamar a confirmação; não criar outra peça. Mensagem após falta usa etapa `relato`, sem marcar presença.

Campus: primeiro passeio em 4–5, segundo em 6, seleção em 6 (15 min separados), retorno em 7; oficina em 8. Foto exige dois encontros reais com Joice. Jardim usa label independente `favor_jardim_joice(etapa)` com convite/presença de Joice e 15 minutos; não depende de aceitar a foto. Nome em `favor_estado("foto_joice")["escolhas"]["gato_nome"]`; texto livre validado e mostrado com `!q`, sem transferir o gato à mochila. Pingo pertence a Bento, em Pontes.

As narrativas não alteram nota técnica, aprendizagem, vínculo punitivo ou produto de qualquer rota. Colegas só aparecem quando conhecidos e convidados; o exemplo comum da optativa sustenta todos os percursos sem antecipar informação profissional.

## Pré-condições do despachante

As cenas recebem uma etapa já autorizada. O despachante precisa recusar etapa fora de ordem, prazo vencido ou repetida; ao sair, esconder `favor_pessoa`, `favor_banco` e `joice` e restaurar o ambiente e a disponibilidade de contatos de origem inclusive quando o retorno for `False`. Os encontros abrem a disponibilidade dos colegas da rota, que não estão presentes nesses favores. Nenhuma cena viaja nem cobra minutos por conta própria.

| Favor | Prova necessária para concluir | Próxima etapa |
| --- | --- | --- |
| mostra | preparar + evento realmente participado | retorno em semana posterior; visita extra só reservada |
| prova | `entregue` + evento + devolutiva | reposição pode repetir rascunho, nunca duplicar entrega/nota |
| concurso_joice | observação entregue + confirmação após semana 6 + evento ou relato + retorno | `relato` em 8 cobre falta ao evento 7; não marca presença |
| feira | visita e escolha final | retorno 8, dívida da luminária independente |
| jantar | refeição e tarefa encerrada | retorno posterior; panela continua pendente se não devolvida |
| cineclube | preparação + formato realizado | retorno posterior; longa da variante roda permanece pendente |
| varal_chuva | composição montada e Dora assumindo a continuação | retorno posterior, sem inventar segunda exposição |
| campus_avesso | dois passeios em semanas diferentes + seleção/destino | seleção 15 min na 6; retorno 7; oficina reservada 8 |
| foto_joice | dois encontros prévios reais + passeio + escolha de guardar/descartar | retorno posterior; curto 30 min e café são opções antes da viagem |
| portfolio | revisão entregue e aprovada por Nara | retorno posterior e mesa reservada |
| catalogo | revisão aprovada + atualização feita por Sérgio no retorno | bancada reservada em outra janela |
| academia | página e quadro conferidos juntos | cartão sem carimbo até comparecer no estúdio |
| voluntariado | calendário aprovado + relato recebido depois do sábado | não dá presença na oficina relatada; chave só na sessão extra |
| animais | apresentação aprovada + devolutiva de Bento | passeio reserva/presença próprias; banco não conta como caminhar |

Para foto curta/café, o núcleo grava `duracao=30` ou `local=cafe` antes do encontro; usa os custos/POI respectivos. Nenhuma escolha dentro do label desconta retroativamente um trajeto. Jardim precisa de três entradas de 15 min em `casa_joice`: conhecer, tigela, retorno; as duas últimas exigem `jardim_encontro`, sem exigir retrato. Apelido anterior fica em `gato_nome_anterior`; o atual em `gato_nome`. No retorno da faculdade, usar o atual, com escape de texto.

Uma etapa interrompida pode ter rascunho, mas não conclusão. Cobrar a visita iniciada uma vez; não reabrir uma etapa concluída para ganhar objetos. Ao repetir apenas a consulta, use os dados salvos, não o label de atuação. `continuidade` requer `acesso=True`, convite confirmado, semana até 8 e pessoa presente; nunca converter desejo em visita automaticamente.

## Interface e arte

`favor_folha` apresenta cartões/documentos com estilos existentes `nb_*`, fonte maior 34 px, rolagem, foco nativo e retorno separado. A prévia selecionada é local até confirmar; cancelar preserva a escolha salva. Ao carregar um save, a folha descarta a seleção ainda não confirmada e pede que seja selecionada novamente, conforme aviso visível; nenhuma escolha é aplicada pelo carregamento. Sem chamada de rede. A origem e o estado ficam escritos.

Imagens usam caminhos de `docs/arte/favores-producao.json`; só são exibidas se `renpy.loadable`. Conceitos sob `docs/arte/sidequests` não são runtime. Fundos, interiores, POIs, notebook e objetos persistentes pertencem ao núcleo; este lote não declara a integração visual completa antes das capturas do motor.

## Verificação

Suíte `favores_historias` no SDK 8.5.3: 13 casos, 34 asserções e 27 hooks passaram em 11/11/2026 (`test-conclusivo.txt`). Verifica catálogo, nome do gato, nota nas três rotas, seleção/revisão por teclado, Esc, restauração da folha com nova confirmação, prévias reais das três rotas sem alterar o projeto e composição de Malu sentado no banco. Capturas de fonte normal/maior, três prévias e pose foram examinadas. Corrigido cancelamento: `Return(None)` no SDK devolve `True`; o contrato usa `Return(False)`.

Lint final sem erros, avisos ou notices: 6011 blocos, 355 menus, 373 imagens e 108 screens (`lint-final.txt`). Evidências temporárias em `X:/dev-tmp/requirements-whisper/integracao-favores-orca/astra/`, retidas para o coordenador conferir a integração; ele deve removê-las após a entrega.

`favores_historias_fluxo` prepara 126 percursos (14 histórias × 3 rotas × 3 alternativas), chamando os labels e APIs reais. Está desabilitada por padrão e NÃO foi executada: o núcleo ainda não existe. Seus fixtures fornecem semana/energia da cena e não substituem testes de viagem, prazos ou campanha inteira. Faltam execução desses percursos, caminhos de recusa/adiamento e prazo, save/load e rollback dos estados integrados, aceitação visual de cada cena no mapa e ligação ao epílogo. O coordenador confirmou o bloqueio do worker responsável pelo núcleo.

O núcleo deve chamar `favores_historias_epilogo` uma vez no epílogo original. A montagem consulta somente resultados efetivamente concluídos, empréstimos pendentes e o apelido atual do gato; não agenda visitas nem entrega recompensas. O jardim continua independente da aceitação do retrato.
