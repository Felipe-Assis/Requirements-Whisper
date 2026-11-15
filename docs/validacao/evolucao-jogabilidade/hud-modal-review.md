# Revisão independente — avisos da HUD sob modais

Escopo `16cf1f6..5aed170450798151f0791e983f77d4373ea9b11e`, branch Sonnet. Somente leitura; não foram executadas fixtures com caminhos compartilhados nem usados saves da main. O parecer não reabre R28, R30 ou a revisão do checker.

## Veredictos

- **SPEC: reprovado para a garantia pedida de preservação sem perda em save/load e durante toda a espera.** A sobreposição sob os modais examinados foi corrigida, mas a fila é limpa no load e continua limitada a oito avisos, conforme achados abaixo.
- **QUALIDADE: aprovada com ressalvas para a correção visual e a pausa durante a mesma sessão.** Os limites de perda são comportamentos anteriores, não alterações introduzidas nas linhas do diff; a nova suspensão torna relevante avaliá-los antes de afirmar que toda a fila é preservada.

## Achados

- **Critical:** nenhum.
- **Important I1 — `game/scripts/mechanics/hud_faixa.rpy:233,434`; `game/tests/hud_modal.rpy`, `save_e_load_com_aviso_pendente_nao_duplicam`:** `hud_avisos_limpar` continua registrado em `after_load_callbacks`, e o teste confirma `rw_hm_ids() == []` após load. Assim, avisos pendentes no save são perdidos ao carregar, embora itens e contatos permaneçam e não haja duplicação. Isso é explicitamente descrito como comportamento anterior no relatório, mas não prova preservação da fila/mensagem atual através de save/load nem ausência de perda. Decidir o contrato desejado e, se a exigência for preservar os avisos pendentes, implementar/testar retomada sem duplicação; não chamar o teste atual de prova de preservação da fila.
- **Important I2 — `game/scripts/mechanics/hud_faixa.rpy:20,136-146`:** a fila continua limitada por `HUD_FILA_MAX = 8`, e cada novo aviso executa `del hud_fila.itens[:-HUD_FILA_MAX]`. Com nove avisos enfileirados durante uma modal prolongada, o mais antigo é descartado mesmo sem temporizador ativo. O teste dirigido verifica quatro avisos, não o limite; portanto a afirmação de que nada é descartado durante a espera só vale enquanto não houver transbordamento. Avaliar uma política de fila que satisfaça a garantia pedida e testar mais de oito eventos, sem confundir perda de aviso com perda de item ou contato.
- **Minor — `sala_modal_por_cima`:** usa atributo `modal` não documentado e ignora valores callable; o relatório reconhece que, nessa situação, só a lista explícita oferece cobertura. As capturas e testes demonstram as telas atuais, não todas as possíveis modais futuras ou todos os contextos de menu.

## Evidências positivas

- `hud_avisos_esperam` preserva a lista antiga e consulta o helper com exceções para telas de mapa/interior; o parâmetro padrão do helper continua `SALA_TELAS_BASE`. A coluna e seus timers não são construídos enquanto a condição estiver ativa; o diff não altera mutadores de inventário, amizade ou contatos.
- Examinei `antes_curriculo_maior.jpg`, `depois_curriculo_maior.jpg`, `antes_portal_detalhe.jpg`, `depois_portal_detalhe.jpg` e `depois_sala_depois_do_portal_maior.jpg` em `docs/validacao/evolucao-jogabilidade/sonnet-hud-modal/`. Os avisos deixam de cobrir os campos nas capturas e voltam a ser mostrados na sala. A evidência visual é pontual e não comprova, sozinha, comportamento de save/load ou ausência de perda.
- O autor relata RED 0/2 da partida real e quatro falhas de oito casos controlados; GREEN 2/2, 8/8 e 1/1 no interior, além de dispositivos e portal. O teste de quatro avisos confere IDs, ordem e espera superior a uma duração; após o modal os timers recomeçam com duração inteira. Esse reinício é adequado ao objetivo de dar tempo de leitura e é coerente com o comportamento anterior, embora não preserve precisamente o tempo restante.
- O teste de mute compara estado de itens e contatos; o de load verifica que itens e contatos permanecem e que a fila é esvaziada. `hud_faixa_colisoes::escolha_esconde_avisos` falhou antes e depois, e a suíte legada `hud_faixa` abortou dos dois lados: não há evidência de suíte global verde. Os logs de antes/depois estão em `sonnet-hud-modal-evidencias/`; não repeti suites nem realizei audição.
- `git diff --check 16cf1f6 5aed170` não apontou problemas. O comportamento de avisos após carregar e o teto da fila também existiam na base; estes achados delimitam a garantia solicitada, não atribuem uma regressão nova às alterações do helper.

## Próximo passo

Esclarecer e cumprir o contrato de avisos pendentes ao carregar e de transbordamento sob modal, com testes explícitos de ordem, não duplicação, preservação dos dados do jogador e mais de oito avisos. Permanecem fora desta revisão foco de teclado observado, audição e campanha completa.
