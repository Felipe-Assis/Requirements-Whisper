# Direção de vozes e objetos nas conversas

11/11/2026. Revisão editorial das cenas usadas como âncora. Não houve audição nesta etapa, execução do SDK nem geração de novos áudios.

- [x] Conferir o banco instalado e as células de voz escolhidas.
- [x] Ler o contexto anterior, escolhas e desfecho das cenas selecionadas das três rotas, intermissões, Joice e favores.
- [x] Preservar as 55 deixas anteriores e acrescentar respostas ocasionais ao longo do trabalho e das pausas.
- [x] Registrar objetos apenas quando a ação acontece na narração.
- [x] Conferir texto literal, dono, arquivo, linha, célula de voz e arquivo instalado com testes CPU.
- [ ] Conferir por audição a integração final no jogo, volumes relativos e eventuais sobreposições.

## O que passa a ter direção explícita

`game/data/audio_voice_cues.json` contém 106 deixas para 35 pessoas: 55 preservadas e 51 acrescentadas. Cada entrada conserva texto completo sem tags de formatação, pessoa, reação, motivo e `source` no formato `game/story/arquivo.rpy:linha`. As deixas antigas mantêm o texto e a reação; uma referência de linha foi atualizada para a posição real.

A ampliação privilegia respostas durante classificação, arquitetura e revisão de código. Um `Uhum` pode anteceder uma concordância que a fala já exprime, mesmo sem estar escrito. Não significa dublar o restante da frase. Os exemplos abaixo dão o critério de escolha; as justificativas de cada ocorrência estão no JSON.

| Situação | Antes e depois da deixa | Decisão |
| --- | --- | --- |
| Saúde, reunião inicial | Colega explica por que testes e documentação importam; Emily acolhe a observação. | Aham de concordância. Não preencher toda a apresentação com murmúrios. |
| Saúde, entrevista | Jogador propõe equilibrar avisos e relatórios ou apoia os relatórios no ramo específico. | Concordância apenas da pessoa que aprova aquela proposta. Não atribuir ao outro lado a mesma aceitação. |
| Saúde, arquitetura | Abordagem híbrida é proposta; Heitor percebe um começo simples e Lucas oferece ajuda na migração. | Percepção e assentimento de pessoas diferentes, sem sugerir integração já implementada. |
| Saúde, revisão e testes | Refatoração, documentação e log de auditoria são decisões distintas. | Respostas locais a cada ação; não declarar a bancada inteira concluída nem a avaliação técnica aprovada. |
| Startup, classificação | Exclusão é classificada; depois vêm restrições da importação; à tarde Lorena mostra como reescrever uma anotação. | Gestos distribuídos por blocos diferentes do expediente, incluindo a retomada após o almoço. |
| Startup, marmita | Otávio confirma total certo antes de investimento; Davi e Tainá têm risos atribuídos explicitamente em momentos diferentes. | Uma concordância e risos com dono, sem rir de toda piada. |
| Startup, PR | Otávio aceita testes primeiro; Davi percebe o log esquecido; mais tarde aceita o argumento sobre nome de função. | Uhum, Ah de descoberta e Aham em problemas diferentes. Teste vermelho esperado não recebe tensão nem alarme. |
| Corporativo, chegada e classificação | A ausência de descrição gera ligação; desempenho e regra do CAB são classificados em perguntas separadas. | Concordâncias específicas sobre o entendimento, não sobre um projeto já entregue. |
| Corporativo, arquitetura | Kauã entende a tradução do código 3, aceita destino/caminho; Edson confirma o acordo após sua leitura. | Ah para compreensão, Uhum/Aham para aceitação. Entender não vira a palavra falada “Certo”. |
| Corporativo, PR | Jorge aceita caracterizar antes de alterar; Kauã descobre que a API não era testada e depois aceita a correção no servidor. | Descoberta e assentimento antes da implementação. Não aprovar antecipadamente a correção. |
| Intermissões | Glossário contém perguntas abertas; Lorena distingue sucos legítimos de duplicatas; Edson descobre que a inspeção já tratou da reabertura. | Aprovação ou descoberta pertencem à pessoa presente, não à voz do jogador. |
| Joice e favores | Recusa de empréstimo, companhia quieta, descarte de imagens e legendas autorizadas continuam sendo escolhas válidas. | Acolhimento sem inventar presença, prêmio, publicação, empréstimo ou entrega. |

Os três risos narrados de Davi no almoço, Tainá no almoço e Iara com o envelope, antes tratados por condições especiais no runtime, agora têm âncoras editoriais no mesmo arquivo das outras vozes. A integração deve remover as condições antigas correspondentes. O intervalo entre reações da mesma pessoa e as guardas contra skip/rollback continuam responsabilidade do runtime.

## Objetos e efeitos

`game/data/audio_sfx_cues.json` contém 28 deixas usando 19 efeitos já instalados. Todas as âncoras atuais são narração: `character: null` casa com o narrador do callback; `actor` registra quem executa a ação na história, incluindo jogador, grupo ou animal. `actor` não é chave de voz nem filtro de falante. `sfx` é chave de `RW_AUDIO.assets.sfx`, e `volume` é o ganho relativo proposto para o disparo, entre 0,28 e 0,40. Cada âncora escolhe apenas um efeito.

A seleção inclui escada de madeira, caneta no quadro/vidro, cadeira puxada, entrega de post-it, abertura e fechamento do notebook, apostila fechada, copo de água colocado, pratos e talheres, etiquetas, fita retirada, telefone tocando, fotografias efetivamente tiradas, dobra de papel, chave devolvida ao gancho e passos de Pingo até a porta. São ações presentes dentro de ramos concretos.

O telefone de Sérgio recebe toque, não um segundo efeito para apoiar a luminária na mesma linha. O riso coletivo da mostra e as fotografias das duas composições de Joice passam ao JSON; retirar os respectivos disparos especiais antigos evita duplicação. Os efeitos de projetor continuam ligados ao estado de projeção tratado pela direção musical/runtime: a roda não projeta e a sessão comentada tem trecho separado depois dos créditos.

Não usar latido só porque Pingo ou Jujuba aparecem; Pingo está dormindo em boa parte da conversa. Não usar giro de chave na devolução ao gancho. Não usar obturador na câmera de feira com mecanismo emperrado. Não sonorizar uma tesoura, pote, máquina de costura ou caneca apenas porque alguém os cita, conta uma história passada ou planeja usá-los. O brinde foi deixado sem nova deixa: `cup_place` não comprova timbre de copos se tocando. Guardar notebook na mochila também não comprova o movimento de fechar zíper.

O café da garrafa usa `water_drink` como gole breve, com volume baixo; conferir por audição se o take é suficientemente neutro. Não há necessidade concreta de gerar novos efeitos para esta seleção. Se a escuta mostrar incompatibilidade, é preferível retirar a deixa e registrar uma lacuna específica antes de produzir mais material.

## Verificação e limites

`python -m unittest tools.test_audio_npc_direction -v` passou com cinco testes. Eles conferem a linha indicada, o texto completo sem tags, o dono das falas diretas, unicidade por arquivo/texto, célula no banco de vozes, arquivo instalado, volumes e exemplos de distinção entre compreensão/concordância, inspiração/suspiro e passos/latido.

A verificação é textual e de disponibilidade; não prova qualidade sonora ou sincronização. As referências `source:line` precisam ser atualizadas caso outra frente insira linhas no roteiro. A integração final deve conferir no jogo a densidade real por percurso, o intervalo entre vozes, o encerramento da voz ao avançar, mixers no zero, skip, rollback e retorno de intermissões. A leitura desta frente não é alegação de auditoria linha a linha de todo o repositório.
