# A tabela também joga

**História opcional implementada nas três rotas.** Identificador: `copa_aterro`.

Tomás, Danilo e Renato organizam uma copa de quatro times em um único campo. O jogador ajuda num website ficcional: inscrições, limite de vagas, horários, classificação e avisos precisam concordar. Não há partida esportiva controlável.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `combinar` · O quarto time · combinar a copa | 3–4 | `aterro` | 30 min | +0 |
| `conferir` · Duas partidas, um campo · conferir | 4–5 | `aterro` | 30 min | -1 |
| `remarcar` · O aviso que chegou pela metade | 6 | `aterro` | 30 min | +0 |
| `retorno` · Quem olhou antes de sair | 7–8 | `aterro` | 15 min | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Política de pedidos completos ou janela com sorteio registrado; substituir promessa no botão; testar elencos, duplicatas, quinto time, empates e sobreposição; corrigir ou delegar com autoria; revisar aviso e confirmar recebimento pelos times antes de publicar v2; escolher crédito e aceitar cartão.

Quatro encontros reais nas janelas 3–4 / 4–5 / 6 / 7–8. Primeiros dois em semanas distintas. Retomar rascunho não cobra atividade duas vezes; publicação v1 e v2 são separadas. Conclui no retorno, com resultado de revisão conjunta ou com apoio. A organização segue se a janela fechar; contribuição parcial não se torna conclusão.

## Website da Copa: ações, testes e versões

O site ficcional tem três abas: **Inscrições**, **Jogos** e **Avisos**. Consultar uma aba não registra teste, publicação nem presença. As ações abaixo são alternativas da interface `copa_site`, complementando os menus de conversa do apêndice.

### Inscrições

| Ação | Estado e consequência |
|---|---|
| Selecionar time A–E, quantidade de 4–9 adultos, canal digital ou presencial e pessoa repetida | Prepara um pedido de demonstração; ainda não o envia. A–D são Amendoeiras, Maré Alta, Trilhos e Palmeiras; E é o time de demonstração. |
| Enviar pedido de teste (`pedido`) | Cria ou atualiza o pedido como `recebido`, com comprovante e canal. Pedido recebido não ocupa vaga. Um confirmado ou uma janela já sorteada não é editado por esta ação. |
| Conferir pedido com Danilo (`conferir_pedido`) | Verifica 5–8 adultos, pessoas únicas e ausência de vínculo com outro elenco confirmado. Torna o pedido `validado` ou `pendente`; registra a ordem em que ficou completo. |
| Simular fechamento da janela e sorteio (`sorteio`) | Disponível na política `janela_sorteio`, com cinco pedidos de teste validados. A ordem fixa B, D, A, C, E é um exemplo declarado, sem sorteio de participantes reais. |
| Danilo confirma vaga de teste (`confirmar_pedido`) | Na política `ordem_completos`, considera a ordem dos pedidos completos por qualquer canal. Na janela, exige o sorteio registrado. Os quatro selecionados ficam `confirmado`; o quinto fica `espera`. Repetição de confirmação não cria outra vaga; conflito de pessoa mantém pendência. |
| Executar caso rápido (`teste`) | Registra o resultado daquele caso em `site.casos`, com autoria. Os exemplos de saldo e igualdade ficam na aba Jogos. |
| Pedir que Danilo confira comigo (`ajuda`) | Danilo executa os casos restantes; `site.ajudas` conserva que houve apoio. Não atribui esses testes ao jogador. |

Os dez casos preparados em `COPA_CASOS` são:

| ID | Situação | Resultado esperado no exemplo |
|---|---|---|
| `cinco` | Cinco adultos, pedido comunitário sem matrícula | Elenco válido; Danilo ainda precisa confirmar a vaga. |
| `oito` | Oito adultos | Limite superior válido; não dispensa confirmação. |
| `quatro` | Quatro adultos | Pendente por elenco incompleto; não ocupa vaga. |
| `nove` | Nove adultos | Pendente por exceder o limite; não ocupa vaga. |
| `repetido` | Pessoa em dois elencos ativos | Pendente até conferir a correção. |
| `quinto` | Quinto time válido com quatro vagas ocupadas | Pedido preservado na espera. |
| `dupla` | Confirmar o mesmo time duas vezes | Continuam quatro times; não nasce uma quinta vaga. |
| `canais` | Pedido presencial às 13h e digital às 13h05 | Ambos têm comprovante e aguardam conferência; canal não decide prioridade. |
| `saldo` | Mesmos pontos, saldos +2 e +1 | Saldo +2 vem antes de +1; são dados de teste. |
| `igualdade` | Pontos, saldo e gols iguais | Classificação provisória, exigindo sorteio registrado pela organização. |

### Jogos e reserva

A reserva inicial vai de 14h a 15h. Cada partida ocupa 20 minutos mais 10 de troca; Amendoeiras × Maré Alta começa às 14h. O jogador escolhe o segundo horário de teste:

| Ação | Efeito |
|---|---|
| 14h (`horario=840`) | Reproduz a sobreposição dos dois jogos no mesmo campo. |
| 14h30 (`horario=870`) | Cabe na reserva; o roteiro confere o documento com Tomás. |
| 15h (`horario=900`) | Proposta fora da reserva; não é disponibilidade confirmada. |
| Só trocar a ordem dos times (`trocar`) | Retorna ao horário de colisão; trocar nomes não cria outro campo. |

Cada tentativa conserva horário, problemas e autoria. A tabela tem três rodadas nos sábados das semanas 5, 6 e 7. Os horários publicados dependem da versão. Não há placares, campeão calculado nem participação esportiva controlável.

### Avisos, publicação e retomada

| Ação | Gate e consequência |
|---|---|
| Entregar versão conferida para abrir (`publicar`, v1) | Semanas 4–5; exige os dez casos conferidos, horários sem conflito, política escolhida e botão corrigido para “Enviar pedido”. Tomás, Danilo e Renato conferem a publicação da organização. |
| Entregar rascunho e pedir revisão final (`revisao`) | A organização assume os casos restantes, confirma 14h30 e publica v1 com a autoria da revisão registrada. |
| Escolher aviso curto comparativo ou contexto seguido de resumo (`formato`) | Na semana 6, a proposta compara rodada 2: v1 às 14h/14h30 e v2 às 16h/16h30, por manutenção. Escolha muda redação e retorno. |
| Conferir com Renato pelo canal do time (`recebimento`) | Renato confirma ciência do time ainda pendente. Enviar mensagem e receber confirmação são fatos distintos. |
| Aguardar resposta e guardar proposta (`aguardar`) | Conserva rascunho e espera, sem alterar a versão pública. Na retomada da mesma janela, Renato relata a resposta antes de registrar recebimento. |
| Deixar Renato concluir a confirmação (`delegar`) | Registra a ajuda, confirma recebimento pela pessoa responsável e mantém explícita essa autoria. |
| Publicar revisão pela organização (`publicar`, v2) | Somente semana 6; exige v1, revisão preparada, reserva confirmada por Tomás, ciência dos quatro times e formato de aviso. Pendência mantém v1 pública. |
| Guardar rascunho e sair (`guardar`) | Sai sem concluir a etapa. Retomar não cobra novamente a atividade já iniciada, mas o trajeto real continua separado. |
| Consulta posterior | Mostra regulamento, versões e histórico sem alterar dados nem concluir encontros. |

`site.publica` começa em 0 e passa a 1 ou 2 somente após publicação válida; ao publicar v2, o histórico marca v1 como substituída. `site.revisao`, `campo`, `recebimentos`, `formato`, `tentativas`, `pedidos_historico` e `ajudas` conservam como o resultado foi obtido. `credito` e `relato` são definidos no retorno; o cartão é recusável. Se a janela da remarcação fechar, a organização pode publicar externamente: `site.externa` guarda esse relato, sem concluir a etapa do protagonista nem lhe atribuir testes.

Fontes da interface e das regras: [campeonato.rpy — tela](../../../game/scripts/mechanics/campeonato.rpy), [dados e dez casos](../../../game/data/campeonato.rpy), [operações e publicação](../../../game/logic/campeonato.rpy).

## Elenco, encenação e recursos

**Pessoas e animais:** Tomás Azevedo, Danilo Moura e Renato Nakamura.

**Salas:** copa_mesa, no Aterro; fundo seco dia/noite; camada da exposição preservada. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `copa_aterro_revisao_noite`, `copa_aterro_revisao`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** orla_parque; interface e feedback da copa. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `copa_casos` | Casos que a tabela aprendeu | registro consultável; depende do acontecimento |
| `copa_cartao` | Cartão da Copa do Aterro | presente ou produção própria; só entra ao receber |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/16_campeonato.rpy](../../../game/story/favores/16_campeonato.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/16_campeonato.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `copa_encontro_combinar` · `if not favor_aceito("copa_aterro")` · linha 46 | Ajudo. Futebol eu acompanho melhor pela tabela. | `favor_iniciar("copa_aterro")` |
| `copa_encontro_combinar` · `if not favor_aceito("copa_aterro")` · linha 49 | Hoje não cabe; quero guardar o convite. | `favor_escolher("copa_aterro", "convite", "adiado")`; `return False` |
| `copa_encontro_combinar` · `if not favor_aceito("copa_aterro")` · linha 53 | Não consigo assumir esse trabalho. | `favor_escolher("copa_aterro", "convite", "recusado")`; `return False` |
| `copa_encontro_combinar` · linha 67 | Ordem dos pedidos completos, com comprovante de recebimento. | `copa_alterar("politica", "ordem_completos")` |
| `copa_encontro_combinar` · linha 72 | Janela de recebimento; mais de quatro, sorteio registrado. | `copa_alterar("politica", "janela_sorteio")` |
| `copa_encontro_combinar` · linha 78 | Trocar ‘Garantir vaga’ por ‘Enviar pedido’ e explicar a confirmação. | Resposta: copa_danilo "A organização confere elenco e disponibilidade antes de confirmar. Agora o botão cabe no que conseguimos fazer." |
| `copa_encontro_combinar` · linha 80 | Manter o botão e explicar só no rodapé. | `favor_escolher("copa_aterro", "primeira_redacao", "promessa_no_botao")`; `copa_ajuda("Danilo · redação")` |
| `copa_encontro_combinar` · linha 84 | Vamos pôr o limite perto da ação. | Resposta: "Enviar pedido. Recebido ainda não é confirmado." |
| `copa_encontro_combinar` · linha 86 | Prefiro que vocês revisem esse trecho. | `copa_ajuda("Danilo · redação")` |
| `copa_encontro_conferir` · linha 122 | A narração fica. | Resposta: copa_renato "Contrato verbal, testemunhas presentes." |
| `copa_encontro_conferir` · linha 124 | Eu fico com a sombra do banco. | Resposta: copa_renato "Ótimo lugar para notar o que a gente não viu." |
| `copa_encontro_retorno` · linha 303 | Pode usar meu nome escolhido. | `copa_alterar("credito", player_name)` |
| `copa_encontro_retorno` · linha 305 | Prefiro revisão em conjunto. | `copa_alterar("credito", "revisão em conjunto")` |
| `copa_encontro_retorno` · linha 310 | Aceitar o cartão. | `favor_entregar("copa_aterro", "copa_cartao")`; `favor_escolher("copa_aterro", "presente_copa_cartao", True)`; `favor_item_destino("copa_cartao", "mochila")`; `favor_item_destino("copa_cartao", "quarto")` |
| `copa_encontro_retorno` · linha 314 | Guardar na mochila. | `favor_item_destino("copa_cartao", "mochila")` |
| `copa_encontro_retorno` · linha 316 | Deixar no quarto, se houver espaço. | `favor_item_destino("copa_cartao", "quarto")`; `favor_item_destino("copa_cartao", "mochila")` |
| `copa_encontro_retorno` · linha 322 | Vou consultar pelo notebook. | `favor_escolher("copa_aterro", "presente_copa_cartao", False)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 5 | `favor_historia_copa_aterro` | `if favor_estado("varal_chuva")["concluido"]` |
| 7 | `favor_historia_copa_aterro` | `if etapa == "combinar"` |
| 9 | `favor_historia_copa_aterro` | `elif etapa == "conferir"` |
| 11 | `favor_historia_copa_aterro` | `elif etapa == "remarcar"` |
| 13 | `favor_historia_copa_aterro` | `elif etapa == "retorno"` |
| 15 | `favor_historia_copa_aterro` | `else` |
| 43 | `copa_encontro_combinar` | `if not favor_aceito("copa_aterro")` |
| 106 | `copa_encontro_conferir` | `if copa_estado()["politica"] == "ordem_completos"` |
| 108 | `copa_encontro_conferir` | `else` |
| 130 | `copa_encontro_conferir` | `while copa_estado()["publica"] < 1` |
| 133 | `copa_encontro_conferir` | `if _copa_acao == "guardar"` |
| 136 | `copa_encontro_conferir` | `elif _copa_acao == "regulamento"` |
| 139 | `copa_encontro_conferir` | `elif _copa_acao == "teste"` |
| 142 | `copa_encontro_conferir` | `elif _copa_acao == "pedido"` |
| 145 | `copa_encontro_conferir` | `elif _copa_acao == "conferir_pedido"` |
| 148 | `copa_encontro_conferir` | `elif _copa_acao == "confirmar_pedido"` |
| 150 | `copa_encontro_conferir` | `if not _copa_confirmou` |
| 153 | `copa_encontro_conferir` | `elif _copa_acao == "sorteio"` |
| 155 | `copa_encontro_conferir` | `if not _copa_sorteou` |
| 158 | `copa_encontro_conferir` | `elif _copa_acao == "ajuda"` |
| 162 | `copa_encontro_conferir` | `elif _copa_acao == "horario"` |
| 165 | `copa_encontro_conferir` | `if _copa_valor == 870` |
| 167 | `copa_encontro_conferir` | `elif _copa_valor == 900` |
| 169 | `copa_encontro_conferir` | `else` |
| 171 | `copa_encontro_conferir` | `elif _copa_acao == "trocar"` |
| 175 | `copa_encontro_conferir` | `elif _copa_acao == "revisao"` |
| 183 | `copa_encontro_conferir` | `elif _copa_acao == "publicar"` |
| 185 | `copa_encontro_conferir` | `if copa_impedimentos(1)` |
| 187 | `copa_encontro_conferir` | `else` |
| 207 | `copa_encontro_remarcar` | `if copa_estado()["recebimentos"].get("D", "pendente") == "pendente"` |
| 210 | `copa_encontro_remarcar` | `else` |
| 212 | `copa_encontro_remarcar` | `if copa_estado()["ajudas"]` |
| 214 | `copa_encontro_remarcar` | `else` |
| 223 | `copa_encontro_remarcar` | `if copa_estado()["esperando"]` |
| 227 | `copa_encontro_remarcar` | `while copa_estado()["publica"] < 2` |
| 230 | `copa_encontro_remarcar` | `if _copa_acao in ("guardar", "aguardar")` |
| 231 | `copa_encontro_remarcar` | `if _copa_acao == "aguardar"` |
| 236 | `copa_encontro_remarcar` | `elif _copa_acao == "regulamento"` |
| 239 | `copa_encontro_remarcar` | `elif _copa_acao == "formato"` |
| 241 | `copa_encontro_remarcar` | `if _copa_valor == "comparacao_curta"` |
| 243 | `copa_encontro_remarcar` | `else` |
| 245 | `copa_encontro_remarcar` | `elif _copa_acao in ("recebimento", "delegar")` |
| 246 | `copa_encontro_remarcar` | `if _copa_acao == "delegar"` |
| 248 | `copa_encontro_remarcar` | `if copa_estado()["recebimentos"].get("D") == "pendente"` |
| 252 | `copa_encontro_remarcar` | `else` |
| 254 | `copa_encontro_remarcar` | `elif _copa_acao == "publicar"` |
| 255 | `copa_encontro_remarcar` | `if copa_impedimentos(2)` |
| 257 | `copa_encontro_remarcar` | `else` |
| 281 | `copa_encontro_retorno` | `if copa_estado()["politica"] == "ordem_completos"` |
| 283 | `copa_encontro_retorno` | `else` |
| 285 | `copa_encontro_retorno` | `if copa_estado()["formato"] == "comparacao_curta"` |
| 287 | `copa_encontro_retorno` | `else` |
| 289 | `copa_encontro_retorno` | `if copa_estado()["ajudas"]` |
| 292 | `copa_encontro_retorno` | `else` |
| 295 | `copa_encontro_retorno` | `if im_semana_atual >= 8` |
| 297 | `copa_encontro_retorno` | `else` |
| 317 | `copa_encontro_retorno` | `if favor_quarto_cabe("copa_cartao")` |
| 319 | `copa_encontro_retorno` | `else` |
| 334 | `copa_consultar` | `while True` |
| 337 | `copa_consultar` | `if _copa_acao == "guardar"` |
| 344 | `copa_visita_publica` | `if im_local != "copa_mesa" or im_bloco_atual not in FAVORES_BLOCOS or not 3 <= im_semana_atual <= 8` |
| 347 | `copa_visita_publica` | `if _copa_registro["escolhas"].get("convite") == "recusado" or not _copa_registro["etapas"]` |
| 350 | `copa_visita_publica` | `elif "conferir" not in _copa_registro["etapas"] and im_semana_atual > 5` |
| 353 | `copa_visita_publica` | `elif "remarcar" not in _copa_registro["etapas"] and im_semana_atual > 6` |
| 357 | `copa_visita_publica` | `elif "retorno" not in _copa_registro["etapas"]` |
| 359 | `copa_visita_publica` | `elif im_semana_atual >= 8` |
| 361 | `copa_visita_publica` | `else` |
| 363 | `copa_visita_publica` | `if _copa_registro["etapas"]` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 6 | `show varal_exposicao behind copa_tomas, copa_danilo, copa_renato` |
| 27 | `show copa_tomas a_prancheta at copa_posicao(0.08)` |
| 28 | `show copa_danilo a_papel at copa_posicao(0.5)` |
| 29 | `show copa_renato a_notebook at copa_posicao(0.92)` |
| 65 | `show copa_danilo a_escuta at copa_posicao(0.5)` |
| 98 | `show copa_tomas a_comparando at copa_posicao(0.08)` |
| 99 | `show copa_danilo a_pendencia at copa_posicao(0.5)` |
| 100 | `show copa_renato a_anotando at copa_posicao(0.92)` |
| 113 | `show copa_tomas a_aberto at copa_posicao(0.08)` |
| 115 | `show copa_renato a_narrando at copa_posicao(0.92)` |
| 199 | `show copa_tomas b_reserva at copa_posicao(0.08)` |
| 200 | `show copa_danilo b_diferencas at copa_posicao(0.5)` |
| 201 | `show copa_renato b_celular at copa_posicao(0.92)` |
| 217 | `show copa_renato b_conversa at copa_posicao(0.92)` |
| 221 | `show copa_danilo b_escuta at copa_posicao(0.5)` |
| 260 | `$ cg_mostrar("copa_aterro_revisao_noite" if time_period() == "noite" else "copa_aterro_revisao")` |
| 269 | `show copa_tomas b_banco at copa_posicao(0.08)` |
| 270 | `show copa_danilo b_copia at copa_posicao(0.5)` |
| 271 | `show copa_renato b_seta at copa_posicao(0.92)` |
| 307 | `show copa_tomas b_cartao at copa_posicao(0.08)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 8 | `favor_historia_copa_aterro` | `call copa_encontro_combinar` |
| 10 | `favor_historia_copa_aterro` | `call copa_encontro_conferir` |
| 12 | `favor_historia_copa_aterro` | `call copa_encontro_remarcar` |
| 14 | `favor_historia_copa_aterro` | `call copa_encontro_retorno` |
| 32 | `copa_encontro_combinar` | `call convivencia_trocar_contato("copa_tomas")` |
| 34 | `copa_encontro_combinar` | `call convivencia_trocar_contato("copa_renato")` |
| 37 | `copa_encontro_combinar` | `call convivencia_trocar_contato("copa_danilo")` |
| 61 | `copa_encontro_combinar` | `call screen favor_folha(_("Um regulamento que cabe na tela"), [(_("Acordo desta copa"), COPA_REGULAMENTO)], origem=_("Dados inventados para testar; sem cadastro de pessoas reais"))` |
| 103 | `copa_encontro_conferir` | `call convivencia_trocar_contato("copa_danilo")` |
| 105 | `copa_encontro_conferir` | `call convivencia_trocar_contato("copa_renato")` |
| 111 | `copa_encontro_conferir` | `call convivencia_trocar_contato("copa_tomas")` |
| 131 | `copa_encontro_conferir` | `call screen copa_site("conferir", _copa_aba)` |
| 138 | `copa_encontro_conferir` | `call screen favor_folha(_("Regulamento da copa"), [(_("Acordo dos participantes"), COPA_REGULAMENTO)])` |
| 204 | `copa_encontro_remarcar` | `call convivencia_trocar_contato("copa_tomas")` |
| 206 | `copa_encontro_remarcar` | `call convivencia_trocar_contato("copa_danilo")` |
| 209 | `copa_encontro_remarcar` | `call convivencia_trocar_contato("copa_renato")` |
| 228 | `copa_encontro_remarcar` | `call screen copa_site("remarcar", _copa_aba)` |
| 238 | `copa_encontro_remarcar` | `call screen favor_folha(_("Regulamento da copa"), [(_("Acordo dos participantes"), COPA_REGULAMENTO)])` |
| 274 | `copa_encontro_retorno` | `call convivencia_trocar_contato("copa_renato")` |
| 278 | `copa_encontro_retorno` | `call convivencia_trocar_contato("copa_tomas")` |
| 280 | `copa_encontro_retorno` | `call convivencia_trocar_contato("copa_danilo")` |
| 300 | `copa_encontro_retorno` | `call screen favor_folha(_("Casos que a tabela aprendeu"), [(_("Memória da revisão"), copa_documento())], origem=_("Consulta disponível depois nos Documentos"))` |
| 335 | `copa_consultar` | `call screen copa_site("consulta", _copa_aba)` |
| 340 | `copa_consultar` | `call screen favor_folha(_("Regulamento da copa"), [(_("Acordo dos participantes"), COPA_REGULAMENTO)])` |
| 349 | `copa_visita_publica` | `call convivencia_trocar_contato("copa_tomas")` |
| 352 | `copa_visita_publica` | `call convivencia_trocar_contato("copa_danilo")` |
| 355 | `copa_visita_publica` | `call convivencia_trocar_contato("copa_renato")` |
| 364 | `copa_visita_publica` | `call copa_consultar` |

</details>

<!-- story-docs:end -->
