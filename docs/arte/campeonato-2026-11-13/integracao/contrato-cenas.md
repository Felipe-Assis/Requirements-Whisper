# Contrato de cenas — A tabela também joga

13/11/2026 · run_b68375908c15 · task_b3c4c1cafc43

Produção aprovada pelo usuário em 13/11, conforme plano de produção. Os avisos de proposta/não autorizado do design e roteiro são históricos. Este contrato fixa interfaces para produção; não declara código, arte, áudio ou QA concluídos.

## Identificadores fixados

Favor: `copa_aterro`. Label: `favor_historia_copa_aterro`, em `16_campeonato.rpy`. Não alterar `15_epilogo.rpy`. Personagens e tags: `copa_tomas`, `copa_danilo`, `copa_renato`. Nome de exibição por define: Tomás Azevedo, Danilo Moura, Renato Nakamura. Não adicionar contato de chat externo.

Etapas: `combinar`, `conferir`, `remarcar`, `retorno`. POI interno proposto `copa_mesa`, lugar `aterro`, porta a partir do parque existente. Presença dos três durante a janela principal/legado das semanas 3–8; ação depende da etapa, recusa e semana. Porta pública não significa tarefa disponível. Registros integrados em janela coordenada já devolvida; baseline e limites em `estado-integracao.md`.

## Arte: nomes de consumidores e gestos

Arquivos propostos `game/images/characters/<tag>/<roupa>_<gesto>.png`; imagem Ren'Py `<tag> <roupa>_<gesto>`. Roupa `a` nas etapas combinar/conferir; `b` em remarcar/retorno. Cada linha abaixo é uma pose de corpo inteiro distinta, usada no diálogo indicado. Total 18. Produtor deve manter identidade entre poses e dimensões/âncoras compatíveis com elenco; integração visual ainda não validada.

| Tag | Roupa e pose | Consumidor narrativo |
|---|---|---|
| copa_tomas | a_prancheta | Encontro 1, vento levantando a reserva |
| copa_tomas | a_comparando | Encontro 2, comparar duas linhas da reserva |
| copa_tomas | a_aberto | Encontro 2, admitir duplicação do campo |
| copa_danilo | a_papel | Encontro 1, garrafa segurando papel |
| copa_danilo | a_pendencia | Encontro 2, pedido sem elenco completo |
| copa_danilo | a_escuta | Encontro 1, ouvir política escolhida |
| copa_renato | a_notebook | Encontro 1, inclinar notebook para consulta |
| copa_renato | a_anotando | Encontro 2, folha de casos de teste |
| copa_renato | a_narrando | Encontro 2, brincadeira com duas tampinhas |
| copa_tomas | b_reserva | Encontro 3, apresentar reserva revista |
| copa_tomas | b_banco | Encontro 4, contar que conseguiu jogar |
| copa_tomas | b_cartao | Encontro 4, oferecer cartão antes do aceite |
| copa_danilo | b_diferencas | Encontro 3, apontar mudança de horários |
| copa_danilo | b_escuta | Encontro 3, ouvir como comunicar |
| copa_danilo | b_copia | Encontro 4, relato da política adotada |
| copa_renato | b_celular | Encontro 3, conferir recebimentos |
| copa_renato | b_conversa | Encontro 3, abaixar aparelho para ouvir |
| copa_renato | b_seta | Encontro 4, apontar versão substituída |

**Figurinos vigentes — alteração expressa do usuário, 13/11:** roupa A esportiva casual nos encontros 1–2; roupa B uniforme de time nos encontros 3–4 e nas duas CGs. A mantém peças leves de treino, sem inventar novos gestos ou props. B: Tomás amarelo/verde, referência de cores Brasil; Danilo vermelho/preto listrado, referência de cores Flamengo; Renato azul/branco/vermelho, referência de cores Japão. Não são seleções oficiais, clubes profissionais ou novos times da tabela: são as camisas escolhidas para os treinos amadores da copa, sem necessidade de logos reais. As referências visuais não alteram os times ficcionais A–D nem resultados esportivos.

Tomás continua ruivo com sardas e corpo largo; Danilo, homem negro de cabelo crespo curto e corpo magro. Renato continua brasileiro de ascendência japonesa, 31 anos, com os óculos e identidade estabelecidos; revisar rosto/cabelo com o produtor, sem caricatura. Nenhuma mudança na biografia dos três. `b_banco` permanece em pé, antebraço junto ao quadril, sem apoio invisível. IDs, nomes A/B, 18 poses e props da tabela permanecem fixos.

A direção civil anterior foi substituída, não validada como entrega atual. Ver `supersessao-figurinos.md` para origem da decisão e responsabilidade pelos arquivos antigos.

Props: prancheta/reservas sem texto legível, garrafa, notebook, celular, cópia e cartão pequeno. Tampinhas permanecem objetos da pausa, nunca item. Cartão opcional `copa_cartao`; documento `copa_casos` com texto dinâmico. Não pintar horários, nomes de atletas, versões ou formulários na arte. Ícone solicitado: calendário com círculo de bola e duas linhas deslocadas, SVG no padrão do projeto, accent terracota/ardósia; sem troféu.

## CG, cenário e períodos

CGs propostas `copa_aterro_revisao` e `copa_aterro_revisao_noite`: encontro 3, somente após publicação efetiva v2, três homens nos novos uniformes B (amarelo/verde, vermelho/preto listrado, azul/branco/vermelho); Tomás segura reserva antiga e nova, Danilo aponta diferença, Renato confirma no celular. Sem placar, medalha, vitória ou texto legível. Rostos e gestos acima da caixa de diálogo.

Noite obrigatória: bloco Startup s6 às 18h, ida habitual 15 min, atividade até 18h45. Saúde e Corporativo permitem tarde e também noite após exploração; selecionar pelo relógio da cena, nunca pela rota nem pelo relógio do computador. O motor desconta o saldo ao iniciar e avança o relógio da atividade no fechamento; a CG usa o horário efetivamente exibido durante a conversa. CG diurna deve tolerar manhã/tarde ou produtor deve informar restrição antes da integração. Não abrir SDK nesta etapa.

Abrigo existente dia/noite, mesa temporária lateral, passagem livre. Não alterar/excluir exposição do Varal, não herdar chuva. Caso composição não caiba, usar contracampo da mesa com abrigo reconhecível; nenhum novo prédio/marcador. Sprites, CG, camada de site e props devem ser retirados antes de navegação e restaurar contexto da visita. Combinar integração da limpeza com ctx_5f219fcc57c2.

## Cronologia conferida e decisão editorial

`script.rpy` entra nas semanas 6/7/8 antes de chamar codificação/testes/deploy. `scene_18_codificacao_implementacao.rpy:119` abre intermissão 6 antes da saída noturna; ramo de descanso chama `scene_18_2_codificacao_final` no dia seguinte e só então retorna. A intermissão 7 ocorre em `scene_19_testes_seguranca.rpy:246`, em outra semana explícita. Não há nome de dia da semana para esses expedientes.

Decisão: apenas no novo roteiro, situar encontro 3 como “nesta semana, antes do sábado da segunda rodada”; o bloco da Saúde s6 é um expediente anterior ao sábado, compatível inclusive com a manhã posterior de finalização. Não afirmar que o código anterior já dizia sexta-feira, nem trocar relógio/cena central. Encontro 4 na semana 7 relata R2; na 8 relata também encerramento de R3, sem inventar campeão. R1 sábado s5; R2 sábado s6; R3 sábado s7. Encontro 2 em s4 diz “antes de abrirmos”, nunca “semana que vem” para encontro 3.

Janelas 3–4 / 4–5 / 6 / 7–8, sempre anterior em semana menor. Atividades 30/30/30/15 min, energia 0/−1/0/0. Ida habitual campus 35 min, Botafogo/Centro 15 min; origem real após exploração governa custo. Saldo nominal 3/4/6/7: Saúde 145/145/145/160, Startup 165/165/135/150, Corporativo 135/135/135/150. São cálculo de início de bloco, não evidência de campanha percorrida; saldo/energia reais e `mesmo_dia` serão testados. Volta só se realmente feita, conforme motor.

## Estado e interface

Reutilizar registro de favor (`escolhas`, `etapas`, `cobradas`, `itens`, conclusão), cópia ao escrever e helpers atuais. Convite adiado não é recusado; ambos antes do aceite sem custo. Retomar rascunho conserva cobrança única, mas deslocamento real continua cobrado. Etapas vencidas não são marcadas; relato público distingue trabalho assumido pela organização. Conclusão/recompensa só após retorno ouvido.

Website local com abas Inscrições/Jogos/Avisos, dados de teste e regulamento acessível. Casos 5/8 válidos, 4/9 inválidos, pessoa repetida, pedido comunitário, quinto time em espera, confirmação idempotente. Pedido manual/digital tem comprovante. Política ordem ou sorteio documentado não pode favorecer conhecido. Calendário R1 A×B/C×D, R2 A×C/B×D, R3 A×D/B×C; 20 min + 10 de troca. 14h30 resolve colisão; 15h fora da reserva permanece pendente. Desempate por pontos/saldo/gols; igualdade completa aguarda sorteio, nunca nome.

v1 pública conserva histórico; v2 muda só R2 para 16h/16h30, campo por Tomás e ciência A/B/C/D por Renato. Envio não é ciência. Publicar sem D bloqueia; conversa narrada resolve. Ajuda registra quem fez, sem completar testes do jogador por inferência. Guardar v2 permite sair sem concluir; retomada na janela não cobra atividade. Consulta nunca publica, recompensa ou cria resultado esportivo.

## Integração e limites atuais

Produção e roteiro aprovados; avisos anteriores de “não implementado” ou de autorização pendente são históricos. Produtor `ctx_308f5ed2752e` entregou 18 sprites esportivos e duas CGs nos paths acordados; hashes conferidos. Módulos e registros escritos, 82 testes CPU aprovados. Janela SDK autorizada em `msg_e98ba41bb47b`; resultados e limites atuais em `qa-motor.md`, substituindo a pendência anterior de motor. Não houve geração nem audição de áudio por este worker; eventos previstos: entrada seca no abrigo, navegação de abas, bloqueio explicativo, publicação efetiva v1/v2 e retorno ao contexto anterior; resolver sob responsabilidade externa. Sem commit, Docker ou novo worktree; coordenador faz integração seletiva e HTML.
