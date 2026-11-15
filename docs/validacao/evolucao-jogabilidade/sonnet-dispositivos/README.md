# Capturas do motor: E3 (abertura e guia) e E4 (celular, notebook, objetos)

Capturas feitas pela suíte opt-in `game/tests/dispositivos_capturas.rpy` no Ren'Py 8.5.3, em 1920×1080 (reduzidas para 1440×810 em JPEG). Texto normal e maior onde o nome termina em `_maior`. São evidência de leitura e enquadramento no motor, **não** aprovação humana de qualidade visual nem audição de som.

| Arquivo | Mostra |
|---|---|
| `portal_lista`, `portal_lista_maior` | Três vagas com marca, nome curto e título; comparar; aviso de que nenhuma vaga é a certa. |
| `portal_detalhe_saude_maior` | Detalhe da vaga com produto, propósito, equipe/ambiente, retratos e rolagem. |
| `portal_comparar` | Colunas alinhadas das três vagas. |
| `portal_confirmacao` | Confirmação modal com dia e horário prometidos (previsão do portal, não e-mail recebido). |
| `curriculo_preenchido` | Currículo com nome e tratamento. |
| `guia_2_kit`, `guia_4_disponibilidade_maior` | Guia sobre a Mochila real e prévia de contato identificada. |
| `celular_conversa`, `celular_historico_longo_maior` | Chat como aparelho: barra de estado, contato com status, balões, assuntos; `Fechar` fixo. |
| `notebook_registros`, `notebook_registros_maior`, `notebook_mensagens` | Moldura, seis abas com ícone, não lidas, registros pendentes compactos. |
| `notebook_mesa_8`, `notebook_mesa_20_maior` | Notebook de cena sobre a mesa, manhã e noite, arte aprovada. |
| `mochila_hover_parcial`, `mochila_hover_completa` | Mochila fechada→aberta no hover com resumo escrito; completa usa a arte do kit. |
| `caneta_devolvida_aviso` | Aviso "Caneta devolvida · De volta à mochila". |

Limites: o foco por teclado não é observável no runner (`get_focused()` fica `None`); os botões têm `default_focus`, ids e `alt`, mas a navegação por setas não foi exercitada por teste automático. O voo da caneta até a mochila foi capturado em movimento só como quadro isolado.
