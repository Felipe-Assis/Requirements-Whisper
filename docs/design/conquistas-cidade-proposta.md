# Memórias da cidade — proposta de conquistas

**As memórias futuras dos 14 roteiros continuam propostas.** Já estão implementadas as abas **Conquistas** (desbloqueios reais da campanha) e **Favores** (aceites efetivos), em Mochila → notebook. O aceite de ajuda a Joice na semana 3 registra “Bonita quando se move” e mostra aviso; não significa inscrição num concurso nem integração das 14 histórias. Consulte [acesso atual](conquistas-acesso.md) e [roteiros completos](../roteiros/favores/README.md).

## O que a pessoa encontra

Proposta de caminho: **Mochila → notebook → Memórias da cidade**. Uma única seção reúne acontecimentos, objetos guardados e escolhas lembradas. Não criar outro aplicativo, uma árvore de talentos ou um percentual obrigatório de exploração. A Mochila conserva o item real; a memória pode apontar para ele, sem criar uma cópia.

Cada história descoberta teria um cartão com título, emblema pequeno, estado por escrito, um fato ocorrido e a próxima combinação conhecida, quando houver. Abrir o cartão mostra o artefato da partida e a lembrança de alguém: a foto escolhida, o crédito da mostra, a etiqueta corrigida. Ler o cartão nunca executa a missão, cobra tempo ou concede recompensa de novo.

## Descoberta, conclusão e spoilers

| Situação | Apresentação proposta |
| --- | --- |
| Atividade pública ainda não descoberta | Uma entrada geral “Há encontros pela cidade”, sem nomes, retratos, resultado, contagem de faltantes ou receita de desbloqueio |
| Encontro pessoal oculto | Nenhum espaço vazio nem silhueta denunciando o convite; só aparece depois de um convite efetivamente recebido |
| Convite recebido | Nome e condição conhecida: local, duração, janela; “convite recebido” não equivale a participação |
| Adiado ou recusado | Registrar o combinado com palavras neutras; sem vermelho de erro nem perda de domínio técnico |
| Ação realizada, retorno pendente | Descrever a ação feita e o retorno combinado, sem escrever que a promessa foi cumprida |
| História encerrada | Mostrar o desfecho vivido, inclusive uma desistência acordada; só marcar “objeto guardado” se ele existir |

Oculto significa que a informação não foi revelada. Ainda não descoberto significa uma possibilidade pública sem detalhes conhecidos. Não misturar isso com atividade já recebida e adiada. Sem prêmio por clicar em todos os cenários e sem exigência de uma conclusão “perfeita”.

## Mapa de acontecimentos e lembranças

Os títulos abaixo são propostas de rótulos narrativos, não nomes de certificações. Cada condição precisa ser registrada pelo acontecimento futuro, não deduzida da abertura de uma imagem.

| História | Fato que pode ser reconhecido | Coleção/artefato e retorno | Emblema; duas cores de identidade |
| --- | --- | --- | --- |
| Mostra dos três minutos | Participou da montagem ou apresentação no papel escolhido | Foto da mesa e créditos; colega lembra a contribuição | Três cartões; azul-tinta e cobre |
| Prova de consulta | Realizou a avaliação ou sua reposição | Folha e devolutiva; resultado separado de amizade | Folha dobrada; azul e creme |
| Concurso de Joice | Acompanhou a decisão e a etapa efetivamente realizada | Peça/apresentação escolhida; fala de quem a vestiu | Carretel; ameixa e linho |
| Feira das coisas que ainda servem | Viveu o passeio, com troca ou sem levar objeto | Item consentido ou lembrança desenhada; destino de um objeto | Caixa aberta; ferrugem e areia |
| Jantar para sete | Participou da refeição na combinação escolhida | Receita e mesa; devolução da panela registrada à parte | Panela; vinho e creme |
| Filme que termina antes da hora | Participou da sessão no formato combinado | Cartaz e créditos; áudio posterior | Quadro de filme; índigo e prata |
| Varal depois da chuva | Ajudou a montar a exposição possível | Composição; segunda etapa realizada ou renegociada | Prendedor; coral e azul-petróleo |
| Campus pelo avesso | Preparou e compartilhou a série com autorizações | Série escolhida; comentário do mural, sem exigir prêmio | Três quadros; verde-oliva e papel |
| Uma foto só minha | Atendeu ao favor de Joice respeitando a decisão dela | Foto consentida ou memória da tarde se descartada; mensagem | Moldura; petróleo e dourado suave |
| Uma vitrine, duas histórias | Entregou a versão do portfólio revisada com Nara | Obra e amostra escolhidas; pergunta recebida | Dobra de zine; violeta e creme |
| Catálogo que ficou grande demais | Revisou apresentação e disponibilidade com Sérgio | Cartão atualizado; correção feita pela pessoa responsável | Etiqueta; terracota e papel |
| Tem lugar para mim nessa aula? | Conferiu o fluxo de horário/pedido com Malu | Quadro coerente; pedido pendente ou confirmação, sem inventar vaga | Banco de apoio; verde-folha e areia |
| Sábado não tem gente infinita | Combinou o calendário com Aline | Turnos consentidos; oficina realizada ou adiada | Mesa; cobalto e amarelo |
| Conhecer antes de levar | Revisou a apresentação com Bento | Página e próximo contato; conversa não equivale a adoção | Tigela; ameixa e pêssego |

Os pares de cores identificam histórias; **não representam bom/ruim, saúde da pessoa ou qualidade técnica**. Estados usam texto e forma: envelope para convite, relógio para retorno combinado, marca de registro para ação realizada. Conferir contraste depois de definir os valores das cores, especialmente em texto ampliado. Emblemas são pequenos apoios ao título, não uma nova moeda, ranking ou uniforme visual aplicado a todas as instituições.

## Implementação futura proporcional

Reaproveitar `default`s salváveis, registros de acontecimentos, telas do notebook e inventário existentes. Começar com a história selecionada; não criar um motor genérico de conquistas para todas as propostas antecipadamente. As memórias pertencem à partida atual e seguem save/load e rollback. Uma coleção global entre partidas seria outra decisão, fora deste plano.

Os oito registros de aprendizagem de cada rota continuam separados. ByeByeFumo, GranaGo e Compasso mantêm suas identidades, regras de entrega e avaliações próprias. Uma memória da cidade não aprova requisito, entrevista, segurança, acessibilidade completa, venda ou adoção. Registrar “conferiu o caminho por teclado nesta página” é mais preciso que “domina acessibilidade”.

## Aceitação futura

- Um convite não aparece como participação; um retorno prometido não aparece como cumprido.
- Qualquer desfecho escolhido continua coerente ao abrir o notebook; foto descartada não reaparece e panela devolvida não fica duplicada na Mochila.
- Nenhum conteúdo oculto é revelado por contagem, retrato, emblema ou tooltip.
- O registro vem do evento efetivo, uma vez; consultas repetidas não alteram energia, amizade, progresso ou recompensa.
- Saves anteriores não inventam encontros. Save/load e rollback preservam a diferença entre rascunho, revisão, entrega e retorno.
- As três rotas funcionam com todos os convites recusados e sem modificações automáticas na avaliação do estágio.
- Texto maior, teclado e leitura sem cor permitem identificar título, estado, artefato e saída.
- O atlas só passa uma proposta a “implementada” depois de integração e validação; “observada no motor” exige captura real.

## Fontes existentes

`game/scripts/mechanics/notebook_screen.rpy` abre registros pelo notebook da Mochila e já usa estado escrito. `game/scripts/mechanics/inventory_screen.rpy` e `game/logic/inventory.rpy` controlam itens. `game/logic/learning.rpy` mantém registros e conquistas da rota. `game/logic/intermissao.rpy` distingue conquistas extras do tempo livre das regras do final. `game/data/joice.rpy`, `game/logic/joice.rpy` e `game/story/joice.rpy` dão a base de agenda e memória da amizade. Estes caminhos fundamentam a proposta; não comprovam a existência da seção nova.
