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

## Continuação: leitura em dois painéis, ganchos E7 e integração

| Arquivo | Mostra |
|---|---|
| `notebook_leitura_mensagem` | Mensagem aberta com a lista de mensagens ao lado (selecionada) e leitura própria. |
| `notebook_leitura_documento`, `notebook_leitura_rolada_maior` | Documento longo em texto maior: a leitura rolou e a lista lateral permaneceu, com o documento selecionado. |
| `celular_emote_ensaio_api_opus` | **Ensaio** numa cópia temporária com a branch do Opus mesclada (API real `vn_emote_icone`): emote ao lado do retrato só na resposta roteirizada curada. Não existe nesta branch isolada, onde o provedor devolve `None` sem a API. |

### Ganchos para a frente de áudio e emotes (E7)

- `inventario_feedback(evento, alternativa)` (`logic/inventory.rpy`): chama `rw_audio_feedback(evento)` se existir. `True`/`False` encerram o assunto (False = suprimido, não repete); só `None` (evento fora da tabela) usa o cue de interface `alternativa`. Eventos: `acesso`, `kit`, `item_emprestado`, `item_devolvido`, `mensagem`, `confirmacao`.
- Portal: `confirmacao` sai uma vez no label `portal_vagas_candidatura`, depois da candidatura confirmada; abrir, comparar e voltar não chamam. O botão "Confirmar candidatura" usa `activate_sound None` para não somar o clique genérico.
- Celular: `CHAT_EMOTE_PROVEDORES` (lista de `fn(contato_id, historico)`), `CHAT_EMOTES_ROTEIRO` (tabela autoral `(contato, assunto, escolha|None) -> tipo`) e o provedor `chat_emote_roteiro`, que usa `vn_emote_icone(tipo, 56)` quando a função existe. Só a última mensagem roteirizada curada ganha emote; nunca resposta remota nem inferência de texto. Hoje há três entradas (`developer_requirements`, `st_mentora`, `st_mobile`, assunto `apresentacao`), para ensaio; ampliar a curadoria é acrescentar chaves.
- Preferências: `screen tutorial_rever_botao` (id `pref_rever_guia`), usado pelo hook guardado em `screens.rpy` (Sol).

### Compatibilidade de save (script anterior)

`game/tests/compatibilidade_vaga_legada.rpy` (opt-in): um slot salvo pelo script de `983d1df` dentro do menu antigo da vaga, num savedir de teste, é carregado pelo script atual. Resultado observado: o Ren'Py reposiciona na fala que apresenta as três oportunidades (último ponto de retorno antes do menu); nome, gênero, itens e hora são preservados; o avanço de 4 minutos é cobrado uma vez; a pessoa escolhe pelo portal. O menu antigo não reaparece nesse caminho (continua em `scene_1_quarto_vaga_legado`).

### Correções da revisão (`a244687`, `e3f013b`)

| Arquivo | Mostra |
|---|---|
| `mochila_dica_com_aviso`, `mochila_dica_com_aviso_maior` | Resumo da mochila legível abaixo do chip, com o aviso empurrado para baixo (sem sobreposição). |
| `notebook_escritorio`, `notebook_escritorio_maior`, `notebook_cozinha` | `notebook_na_mesa` com âncora própria por fundo: mesa do escritório (acima da janela de fala em texto maior) e balcão da cozinha. Ajuste por captura; sem aprovação humana. |
| `sonia_oferta_presente`, `sonia_oferta_presente_maior` | Menu da troca de contato com Sônia atrás do balcão, depois do retorno narrado ao balcão. |
