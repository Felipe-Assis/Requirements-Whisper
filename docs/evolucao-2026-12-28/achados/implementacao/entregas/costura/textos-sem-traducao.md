# Textos formatados antes da tradução

Na junção `e5a1204d`, encontrei 136 literais em chamadas diretas de `_()` seguidas de `.format()` ou em alternativas que recebem `.format()` após a escolha. A busca abrange os `.rpy` em `game/` e ignora comentários. Não cobre textos montados por variáveis em etapas distintas. As linhas são as da junção.

O Ren’Py marca o literal com `_()`. Para traduzir antes de preencher os campos, use `__()` no formato e nos valores traduzíveis. Isso depende de existir tradução no idioma escolhido.

## Para os responsáveis das demais telas, regras e cenas (118)

### `game/data/chat_roteiros.rpy`

- L568 · `Podemos falar de novo sobre “{tema}”?`

### `game/data/favores_historias.rpy`

- L234 · `No mural da Maré dá para ver {formato} e os créditos do grupo. Ainda falta decidir se dá para fazer a devolução em outra sala.`

### `game/logic/campeonato.rpy`

- L187 · `Falta confirmação de {time}; versão pública não alterada.`
- L208 · `Política: {p}`
- L209 · `Versão pública: {v}. Consulta não altera publicação.`
- L214 · `v{v} · {estado} · semana {s} · {autor} · {motivo}`
- L218 · `Horário de teste: {h} · {estado} · conferência: {autor}`
- L222 · `Pedido de teste {time}: {n} adultos · {canal} · {estado} · {autor}`
- L224 · `Campo da revisão: {c}.`
- L227 · `Ajuda: {a}. Crédito: {c}.`

### `game/logic/cenarios_novos.rpy`

- L182 · `Semana {n}: {visita}`

### `game/logic/chat_contexto.rpy`

- L82 · `{noite}: {atividade}`
- L84 · `semana {semana}: {escolhas}`
- L85 · `Aqui está o que ficou confirmado em cada semana: {acordos}. Se quiser mudar alguma coisa, a gente conversa de novo. Isso é só o combinado, não diz se você foi à aula ou ao grupo.`
- L92 · `Podemos retomar ‘{tema}’. `

### `game/logic/correspondencia.rpy`

- L149 · `{instituto} / ByeByeFumo\n\nO trabalho acompanha o sistema de apoio ao tratamento do tabagismo. A equipe clínica participa do levantamento e da validação.\n\nPercurso do projeto\nElicitação, especificação, design e arquitetura, codificação, testes e implantação. Os registros da reunião continuam na aba Registros.\n\nPróximo passo\nOuvir as profissionais antes de definir os detalhes do cadastro. Este documento não representa um cadastro implementado nem uma entrega aprovada.`

### `game/logic/evolucao_saude.rpy`

- L111 · `Na cópia que a gente mostrou, passaram {n} de {total} casos de cadastro.`
- L123 · `Em “{titulo}”, a ficha recusada ficou gravada na cópia. Falta corrigir isso.`
- L124 · `Repetir “{titulo}” depois de corrigir a ordem das etapas.`
- L126 · `Para “{titulo}”, falta a equipe clínica confirmar o que fazer quando a pessoa vem sem CPF.`
- L127 · `Repetir “{titulo}” quando a equipe clínica confirmar a regra.`
- L129 · `A gente testou “{titulo}” na ordem antiga. Tem que testar de novo.`
- L130 · `Repetir “{titulo}” na sequência demonstrada.`
- L132 · `A gente ainda não rodou “{titulo}”.`
- L133 · `Rodar “{titulo}” na bancada e mostrar o resultado na demonstração.`
- L136 · `As doutoras já tinham confirmado {itens}. Isso ficou fora do plano da primeira entrega.`
- L137 · `Levar {itens} ao próximo planejamento da equipe.`

### `game/logic/favores.rpy`

- L24 · `Recebido: {nome}`

### `game/logic/favores_mundo.rpy`

- L559 · `Recebido na semana {n}`

### `game/logic/friendship.rpy`

- L101 · `Contato adicionado: {nome}`
- L103 · `Contato adicionado: {nome}`
- L136 · `Pontos de amizade com {nome} +{amount} (Total: {new_value})`

### `game/logic/gente_cidade.rpy`

- L137 · `Aceito na semana {n}`

### `game/logic/inventory.rpy`

- L70 · `Item adicionado ao inventário: {item}`

### `game/logic/joice.rpy`

- L133 · `Conversa compartilhada · {tema}`
- L150 · `Na revisão {revisao} que você me mostrou, comentei: {comentario} Você chegou a mudar alguma coisa depois?`
- L161 · `Você me contou sobre ‘{tema}’. Como ficou isso para você? Se quiser, me conta o que a equipe achou também.`

### `game/logic/joice_previa.rpy`

- L138 · `{origem} · revisão {revisao}\n\n{comentario}\n\nA conversa não executou testes nem alterou a bancada ou a entrega.`
- L141 · `Conversa sobre a interface · semana {n}`

### `game/logic/oficina_saude.rpy`

- L199 · `ByeByeFumo / {instituto} · ensaio de cadastro`

### `game/scripts/mechanics/artefatos_vivos.rpy`

- L73 · `Capacidade adicional: {n} de {total} vagas ocupadas`
- L99 · `Revisão {n}`
- L132 · `Revisão {n} · amostras fictícias`
- L149 · `{n} fichas na cópia`
- L167 · `Compasso / revisão {n} · {mudanca}`
- L172 · `Estados divergentes: SGC — {interno}; portal — {publico}.`

### `game/scripts/mechanics/co_fila_tela.rpy`

- L46 · `chegou {h} · {p}`
- L47 · `prazo {h}`
- L59 · `termina {h} · {m} min atrasado`
- L65 · `termina {h} · dentro do prazo`
- L137 · `Mesma ordem da regra {r}.`
- L137 · `Passa do prazo: {ids}.`
- L139 · `Mesma ordem da regra {r}.`

### `game/scripts/mechanics/favores_interacao.rpy`

- L121 · `Atalho para {sala}. Não gasta minutos.`
- L121 · `Porta para {sala}. Não gasta minutos.`

### `game/scripts/mechanics/hud_faixa.rpy`

- L319 · `Favor concluído · {nome}`
- L333 · `Devolver até a semana {n}`
- L367 · `{n} pessoas conhecidas`
- L437 · `Conquista · {nome}`
- L500 · `Semana {n}`
- L512 · `Notebook, {n} mensagens novas`
- L636 · `{a} → {d} de 10`
- L651 · `Total {t} de 10`
- L674 · `Conquista · {origem}`

### `game/scripts/mechanics/interiores_exploracao.rpy`

- L171 · `Caneta emprestada para {nome}`
- L458 · `Olhar: {nome}`

### `game/scripts/mechanics/interiores_integracao.rpy`

- L42 · `Examinar {nome}`

### `game/scripts/mechanics/intermissao_fluxo.rpy`

- L289 · `Semana {n} concluída`
- L362 · `Semana {n} · {fase}`
- L365 · `Semana {n}`

### `game/scripts/mechanics/jogo_tapa.rpy`

- L99 · `{nome} segue só o que não está riscado.`

### `game/scripts/mechanics/joice_previa.rpy`

- L56 · `Histórico · {n} atualizações registradas`
- L79 · `{produto} · {origem} · revisão {revisao}`
- L137 · `Mostrar a {nome}`

### `game/scripts/mechanics/materiais_cenas.rpy`

- L144 · `Na linha: {a}; {b}; {c}.`
- L146 · `Na linha: {a}. As outras duas janelas ficam protegidas com Iara.`

### `game/scripts/mechanics/mundo_rotina.rpy`

- L129 · ` · Sobram {n} min`

### `game/scripts/mechanics/music_player.rpy`

- L155 · `Músicas encontradas nesta partida ({n})`

### `game/scripts/mechanics/notebook_paginas.rpy`

- L581 · `Apelido combinado entre vocês: {nome}`
- L633 · `Aceito · semana {semana}`

### `game/scripts/mechanics/oficina_trocado.rpy`

- L39 · `{n} lançamentos na amostra`
- L72 · `Posição {n}: {nome}. Colocar o módulo selecionado aqui.`
- L189 · `Excluir o lançamento {id}?`
- L190 · `Total agora: {total}`
- L192 · `IDs presentes: {ids}`
- L270 · `Revisão {rev} · escolha onde remover`

### `game/scripts/mechanics/quadros_cena.rpy`

- L300 · `Arquitetura escolhida: {nome}. {ideia}`
- L304 · `Fica para depois: {depois}`

### `game/scripts/mechanics/quarto_objetos.rpy`

- L147 · `Tirar a foto do mural: {legenda}`
- L169 · `Pegar {nome}. {dica}`
- L192 · `Pegar {nome}`

### `game/scripts/mechanics/reacoes_visuais.rpy`

- L65 · `Resposta de {nome} · anotação para revisão`

### `game/scripts/mechanics/st_fluxo_duplicado.rpy`

- L173 · `Resultado de “{c}”: {n} de 3 passaram.`
- L182 · `Total: {o} (esperado {e}). `

### `game/scripts/mechanics/transferencia_reserva.rpy`

- L90 · `Resultado visível ({versao}): {texto}`
- L95 · `Sua previsão: {texto} · estava certa.`
- L96 · `Sua previsão: {texto} · era outra.`

### `game/scripts/mechanics/tutorial_guiado.rpy`

- L125 · `Guia de uso · passo {n} de {total}`

### `game/scripts/mechanics/universidade.rpy`

- L200 · `Lembrete {n}`
- L228 · `{n} / 90 min`
- L229 · `{n} min além do combinado`
- L229 · `{n} min livres`

### `game/story/epilogue/scene_epilogo_conquistas_final.rpy`

- L11 · `Semana {n} concluída`

### `game/story/favores/08_campus_avesso.rpy`

- L195 · `A organização oferece um suporte de papel para três imagens. Ele traz só os títulos da série exposta ({titulos}); as fotos ficam onde foram autorizadas.`
- L441 · `Posição {vaga} de 3: {titulo}. {descricao}`
- L473 · `Mover {titulo} para antes`
- L482 · `Mover {titulo} para depois`
- L501 · `{titulo} na mão: toque em outro cartão ou use ← →. Esc solta.`

### `game/story/rota_corporativo/co_ensaio.rpy`

- L138 · `A VPN da subestação ficou esperando a impressora! O Wellington ia ficar sem VPN até as {h}.`
- L139 · `A VPN da subestação ainda passa do prazo. O Wellington ia ficar sem VPN até as {h}.`
- L145 · `prazo {h}`
- L146 · `{id} · {prio} · chegou {h} · {limite} · {titulo}`
- L155 · `A ordem fica {ordem}. Todos saem dentro do prazo.`
- L157 · `A ordem fica {ordem}. O {id} ({titulo}) termina {m} minutos depois do prazo.`
- L189 · `Na amostra da fila de sábado, comparei os dois desempates e a ordem mudou de {a} para {b}.`
- L196 · `Na amostra de {n} chamados, as duas sugestões acertaram {k}. A A deixou passar {pa} urgentes sem alarme falso; a B achou os {u} urgentes e deu {fb} alarmes falsos.`
- L231 · `A bancada deixou casos sem comprovar: {casos}. Eu conferiria isso antes de pedir a próxima janela.`

### `game/story/rota_corporativo/estado_corporativo.rpy`

- L237 · `Conquista: {titulo}`

## Corrigidos nesta rodada (18)

### `game/scripts/mechanics/agenda_semanal.rpy`

- L19 · `Agenda · semana {n}`
- L19 · `{destino} (Esc)`
- L317 · `Semana {n} · {dia} · campus`

### `game/scripts/mechanics/campeonato.rpy`

- L82 · `{n} adultos · canal {c} · conferência: Danilo`
- L131 · `R{r} · sábado da semana {s} · {a} × {b} · {h}`
- L142 · `Rodada 2 · v1: 14h / 14h30 → v2: {a} / {b}`
- L163 · `v{v} · {estado} · {motivo}`

### `game/scripts/mechanics/mapa_screen.rpy`

- L390 · `Saída: {inicio}\nChegada: {fim}`
- L779 · `+{n} pessoas`
- L809 · `Sobram {n} min: encerrando agora, você ganha +1 de energia.`
- L809 · `Sobram {n} min: indo agora, você ganha +1 de energia.`
- L865 · `Depois disso sobram {n} min.`
- L899 · `Sobram {n} min de tempo livre.`
- L1366 · `Energia: {a} → {b} ({estado})`
- L1372 · `Ficou para outra vez: {lista}.`
- L1519 · `Notebook: [n_reg] de [total_reg] registros · Extras: {a} de {b}`
- L1521 · `Pistas: {a} · {energia}`
- L1543 · `Tempo livre: mentoria {a} de {b} · pistas {p} (usadas {u}) · extras {e} de {t}`
