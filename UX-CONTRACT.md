# Contratos de interação

O jogo usa Ren’Py, teclado/mouse e resolução virtual 1920×1080. As regras de negócio estão na especificação de continuidade visual e em `docs/design/cronologia-semanal.md`. Este documento reúne as regras de interface; não substitui o estado salvo.

| Fluxo | Fonte e comportamento |
| --- | --- |
| Mochila e notebook | À esquerda na cena. Notebook abre registros, documentos, mensagens e agenda. Fechar devolve à camada anterior. |
| Documentos e oficinas | Estilos `nb_documento*` e `nb_botao*` do notebook. Conteúdo longo rola no próprio painel; retorno fica fora da rolagem. Texto ampliado não é comprimido. |
| Agenda | `agenda_semanas` é a fonte para calendário, mensagens e documentos. Reserva não marca presença. Alterar reserva conserva a última combinação. Confirmar acontece na conversa. |
| Demonstração | `projeto_entrega()` é a cópia incorporada; a bancada é separada. Alterar a bancada não apaga a entrega anterior. Publicar pendências é permitido e continua indicando pendências. |
| Objetos | Hover e foco destacam o mesmo alvo; teclado oferece a mesma ação. Estado do inventário é respeitado. Examinar não concede aprendizagem técnica. |
| Modais | `game_menu`/Esc fecha uma camada. `Show` fecha com `Hide`; `call screen` encerra com `Return`. Não devolver ao mapa ao fechar um documento de uma sala. |
| Feedback | Estado escrito acompanha a cor. Sem recompensa repetida por reabrir, beber, emprestar ou reservar. Mensagens importantes ficam consultáveis. |
| Chat | Falha remota tem fallback local. Resposta é texto e não altera progresso. Fatos dependem de rota, marco e conhecimento do contato. |
| Localização | Português é a edição principal. Inglês parcial é identificado nas preferências. Tags, nomes e interpolações são preservados. |

Validação: suites Ren’Py exercitam ações, retorno e save/load; capturas opt-in conferem composição e fonte maior. O atlas distingue captura de inspeção, cena de jogo, referência estática e funcionalidade planejada. Testes automáticos não medem diversão nem duração humana.
