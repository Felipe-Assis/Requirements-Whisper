# Revisão independente — aprendizagem, agenda e noites

Revisado: base `983d1df` até `8c7d0d4`, no checkout `jogabilidade-sol`; 43 arquivos `.rpy` no diff, mais guia, testes Python e evidências. O pacote completo foi consultado por trechos e o diff das cenas e dos componentes de risco foi inspecionado no checkout. Não houve edição no repositório, execução de suítes, integração nem audição.

**SPEC: não aprovado.** Há falhas importantes na separação entre ajuda, resultado e conquista, e orientação sem motivo concreto. E6 aparenta atender a restrição de reserva e preservação do legado nos caminhos revisados, sujeito aos limites e testes abaixo.

**QUALIDADE: não aprovada para integração como entrega concluída.** Os testes e a apresentação oferecem boa base, mas as inconsistências identificadas precisam de correção e regressões direcionadas. Não encontrei Critical confirmado.

## Achados

### Important — resultado adequado com ajuda é tratado como resposta errada pela narrativa
`game/logic/learning.rpy:138` grava `False` tanto para resposta inadequada quanto para resposta adequada após apoio. `game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:37` confirma a alternativa adequada, mas a condição em `:45` interpreta o mesmo `False` como erro e exige reformular novamente a pergunta já feita; `:60` escolhe também a fala de correção. Isso confunde primeira tentativa, adequação e autonomia e pode ocorrer em outros consumidores de `aprendizagem`. Separar a consequência narrativa da medida de independência, preservando dados legados, e testar uma resposta adequada com e sem orientação e uma resposta incorreta.

### Important — conquista pedagógica considera plano orientado como primeira cobertura independente
`game/scripts/mechanics/learning_activities.rpy:575` revela os cartões necessários e `:639` registra apoio em `st_d15_plano`; `:147` ainda grava cobertura completa como primeira cobertura. `game/story/rota_startup/estado_startup.rpy:224` copia esse valor e `:263` permite `st_conq_foco` quando a métrica também está certa, independentemente do apoio. Assim a pessoa pode ver a solução e receber a conquista pedagógica de foco na primeira tentativa. Conferir todos os consumidores de primeiras coberturas e acrescentar regressão com ajuda antes da conferência, incluindo a conquista, além do caso de ajuda após primeira tentativa.

### Important — orientações sem explicação contextual
Em `game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:37`, a orientação diz apenas “Compare o efeito desta alternativa com o pedido antes de confirmar”, sem explicar por que pedir um episódio concreto é adequado; a mesma fórmula aparece em 24 ocorrências nas cenas. A captura `orientacao_contexto_saude.jpg` confirma que esse é o texto apresentado. Outras cenas repetem falas que nem sempre fornecem motivo, como `game/story/rota_startup/st_06_classificacao.rpy:65`. Isso não atende à explicação curta sobre a solução e não permite, por si, entender o critério. Revisar o conteúdo por questão, inclusive as duas soluções defensáveis, mantendo o texto traduzível.

### Minor — conteúdo móvel invade rodapé fixo no checklist
Em `game/scripts/mechanics/learning_activities.rpy:478`, a captura `criterio_evidencia.jpg` mostra parte de uma linha da área rolável cortada atrás da mensagem fixa de resultado, imediatamente acima dela. O resultado e o retorno são legíveis, mas a composição perde informação visual. Ajustar a área útil e verificar começo/fim da rolagem com texto normal e maior.

## Lacunas e integração

- Save anterior à ajuda: `game/tests/ajuda_desafios.rpy:78` salva **após** obter a orientação e carrega esse mesmo save. Isso não demonstra o contrato quando se salva antes, pede ajuda, carrega o save anterior e responde. `retain_after_load` em `game/logic/learning.rpy:49` trata dados da declaração até o próximo checkpoint no save carregado; não prova retenção de conhecimento adquirido depois de um save anterior. Próximo teste no SDK: salvar antes da orientação, pedir ajuda, carregar aquele slot, confirmar resposta e verificar `aprendizagem` e o indicador de apoio; repetir após reinício do processo e conferir isolamento entre partidas. Não se afirma falha executada para esse caso.
- Enter segurado na ajuda de menu tem evidência SDL; oficinas abrem modal novo com ações separadas. Verificar especificamente tecla segurada ao abrir a orientação da oficina, com foco inicial e escolha explícita, para excluir acionamento automático de “Aplicar exemplo”.
- Integrar e testar com `rw_audio_feedback` real e `vn_emote_preferencia` real: guards em `learning.rpy:48`, `:132` e `screens.rpy:979` apenas permitem ausência no checkout isolado. Conferir mute, evento único e foco/estado da preferência. Integrar também checklist de Terra, sem julgar semanticamente trechos por localização.
- O relatório do autor registra matriz de 96 combinações, 54 testes Python, 104 casos SDK e lint limpo. Li os resumos e o teste SDL; não reexecutei suítes nem tratei isso como campanha integral. Os testes cobrem save/load sintético depois do apoio e rollback, não o cenário anterior. Campanhas completas nas três rotas, saves reais, build, Web/mobile e audição humana permanecem fora da evidência.
- Examinei capturas reais de orientação contextual nas três rotas, três oficinas em texto maior e normal, agenda disponível/indisponível em maior e disponível em normal, noite maior e checklist. A composição é geralmente legível, com dias e fechamento fixos; quadros estáticos não comprovam navegação completa, todos os estados ou aprovação humana.
- O autor informa resíduos em `X:/dev-tmp/Requirements-Whisper/sol-aprendizagem-agenda-20261114a` preservados porque a limpeza foi bloqueada automaticamente. É pendência ambiental do coordenador, não defeito de lógica; não contornei o bloqueio nem limpei recursos alheios. Worktree, branch e integração ficam com o coordenador.
