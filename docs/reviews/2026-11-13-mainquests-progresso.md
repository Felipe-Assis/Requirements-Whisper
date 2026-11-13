# Revisão independente — mainquests, quarto e ocorrências

13/11/2026 · tarefa `task_e684e53114f2`. Revisão somente leitura de código, diff, contratos, logs, hashes e amostra visual. Nenhum SDK, teste de jogo, arte, runtime, HTML ou áudio alterado. TodoWrite não está disponível nas ferramentas desta sessão; checklist de revisão abaixo.

**Resultado:** nenhum P1 encontrado nas seis melhorias. Há um P2 documental transitório no catálogo gerado: checks ainda refletem fontes/evidências já superadas durante mudanças paralelas. A primeira leitura encontrou três; a gravação do JSON encontrou seis. Não é evidência de falha das cenas e está em tratamento pela regeneração da integração.

## P2 — checks do catálogo não correspondem ao estado atual

Em `docs/catalogo/localidades-data.js`, estas imagens ainda têm `occurrence_status=execucao_confirmada`, mas `tools/catalog_occurrences.py:verified_evidence` retorna falso usando os arquivos atuais e o registro de evidências:

- `game/images/evolucao/quarto/quarto_manha_base.png`
- `game/images/evolucao/quarto/quarto_noite_base.png`
- `game/images/cgs/favor_academia.png`

Reprodução somente leitura: carregar `ocorrencias-evidencias.json`, calcular SHA256 atual de cada imagem e passar cada prova a `verified_evidence`; comparar com o status gravado no JS. Os dois quartos dependem de `game/tests/quarto_progresso.rpy`, modificado após a rodada registrada. A academia também perdeu correspondência de evidência atual. O gerador tem a regra correta: evidência inválida vira `evidencia_superada`; o problema observado é o produto gerado ainda antigo durante trabalho paralelo.

Antes do freeze, regenerar catálogo com as evidências novas ou deixar essas ocorrências sem check. Não substituir hashes históricos pelos atuais sem reexecução. Este achado é temporal: uma regeneração posterior pode resolvê-lo; registrar a nova evidência em vez de tratar a lista como permanente.

Na gravação do JSON, Mostra, Portfólio e Voluntariado também já tinham evidência divergente, totalizando seis. O JSON registra essa segunda amostra; não representa seis defeitos de runtime. Resposta do integrador `msg_07a0c968ff36`: nova evidência quarto14/84 registrada, recaptura30/210 e lint03h03 limpo, catálogo em regeneração, sem freeze. São informações recebidas após a auditoria, ainda não reinspecionadas nesta revisão. Achado encaminhado, fechamento documental condicionado ao catálogo regenerado; não bloquear a rodada em andamento por esse estado transitório.

## Seis critérios

| Critério | Conferência | Parecer |
|---|---|---|
| BBF-1 | `scene_12` apresenta ficha após revisão obrigatória, antes de DR01; `saude_reg_inspecao` só é registrado depois. `av_primeira_analise` mantém False e distingue save sem resposta. | Atende. Ficha diz Revisado e casos não executados; notebook não libera antes do registro. Teste real percorre resposta errada e revisão, inclusive rollback. |
| BBF-2 | `av_trilha_documento` lê ligações de `rast_quadros`; quadro concluído libera consulta. `rast_lacuna_achada` conserva descoberta ou ausência; retomadas de scene_19 mantidas. | Atende. Selecionar ligação não executa teste nem concede crédito retroativo. Quatro combinações de rota/lacuna constam da suíte. |
| GG-1 | `artefato_vivo` deriva selecionados/adiados de `planejamentos[st_plano]`, capacidade 2; evidência exige revisão, patch e amostra atuais. Definição de pronto só após `st_reg_metricas`. | Atende. Tainá retoma itens reais; fora do ciclo não vira implementado. Cancelamento com R$100 e nome acessível aparecem como critérios, não como testes aprovados automaticamente. |
| GG-2 | Primeira resposta separada do acordo; `st_metricas_apresentadas` só muda após fala de lançamento. | Atende. 22%/30 dias separado de 41→57% semanal; 312 estudantes é relato da equipe. Save/load testa ausência do marco, sem antecipar lançamento. |
| CO-1 | RN-07 explicitamente restrita a Reset de senha sem resposta por72h; patch atômico recusa espaços e rotina inelegível; autor sistema e solução anterior persistem no histórico. | Atende na leitura. Comparação exige revisão/patch/descrição/amostra; entrega é cópia separada. A rodada nova não executou toda co_18/RN-07; não ampliar aceite do log6/46 para esses fluxos. |
| CO-2 | Referência só com `co_reg_transicao`; C6 só após quadro concluído; autorização é servidor antes de SGC/API e histórico. Oficina mantém negação por perfil/setor e registra tentativas negadas. | Atende. Referência não finge prova de execução. Consumidor Compasso foi testado por retorno real `_rast_co16` com pré-condições controladas, não pela campanha inteira. |

As consultas adicionadas não chamam avanço de minutos, energia, recompensa, aprendizado, publicação ou alteração de ligações. Comparações de estado na suíte sustentam ausência de efeitos nas consultas amostradas. `projeto_entrega` retorna cópia; `projeto_publicar` continua ato separado. Rascunho/autoavaliação, referência revisada, bancada e demonstração entregue continuam fontes distintas, sem exigir que toda ficha passe artificialmente pelos mesmos três estados.

Gates documentais usam fatos da cena/quadro da rota atual, não semana isolada. Isso é coerente com o contrato: mudar relógio/semana não libera ficha. A agenda consultada no mural conserva `agenda_semana_visivel` e reserva não equivale a presença. O teste abre notebook por `Show` para inspecionar conteúdo; isso não é demonstração independente de toda navegação pelo inventário/HUD. Nenhuma alteração nesses gates de acesso foi encontrada no diff desta melhoria.

## Evidência conferida

- Snapshot compacto: **15/15 fontes e32/32 evidências** ainda correspondem aos hashes; log `test-compacto-final.txt` contém **14 casos/42 asserções, PASSED**. Não apenas declaração do Markdown.
- Artefatos vivos: log `test-artefatos-3.txt` contém **6 casos/46 asserções, PASSED**; o teste exercita cancelamento, revisão, save/load e divergência público/interno do chamado.
- Snapshot sete/quarto: **103/103 evidências históricas** correspondem, mas **6/18 fontes e3/13 imagens** mudaram. São mudanças paralelas reais, não motivo para atualizar o snapshot antigo. A lista exata está no JSON desta revisão.
- Log histórico do quarto contém8/48; teste atual adicionou parâmetro de fonte maior no mural. Portanto esse log não prova a matriz nova. Integrador já tem ownership da execução atual.
- O verificador de ocorrências confere imagem, fontes, captura e log por hash, e separa referência estática de execução. Hash sozinho não valida conteúdo de log/captura: por isso o conteúdo e as capturas foram abertos nesta revisão. Não houve exemplo concreto de referência estática promovida por regex.

## Inspeção visual amostrada

Abri as três capturas `evidencias-documentos-compactos/documento_notebook_{saude,startup,corporativo}_maior.png`. Título/marca, origem e limite de estado estão legíveis; Startup mostra período30dias; Compasso mostra autorização antes do legado. A viewport corta continuação na borda e oferece rolagem explícita. Isso não é corte irreversível de conteúdo; nenhuma redução de fonte recomendada. Não afirmo inspeção de todas as capturas ou todos os estados.

Abri `evidencias-sete-quarto/quarto_celular_hover_maior.png`: celular destacado permanece separado do despertador, tooltip e ação legíveis. O teste histórico também desloca mouse ao alarme e exige foco vazio. Abri `mural_startup_h19.png`: texto do marco e revisão2 cabem com as duas lembranças, sem ocupar porta-lápis. Mural usa registro real e `projeto_entrega`; semana8 vazia não preenche. A demonstração do mural usa snapshot controlado, não prova uma publicação completa desde a bancada. Não foi identificado bug concreto de colisão do alarme nesta amostra.

## Limites e encaminhamento

Não há P1 a escalar. Encaminhar P2 de checks superados ao integrador para fechar junto da rodada atual. Capturas compactas bastam para esta revisão de leitura; sugestões de maior área útil/menos navegação seriam qualidade opcional, não bug confirmado. Arte do quarto foi produzida anteriormente por este mesmo worker: a revisão de código/evidência é independente da integração, mas a avaliação estética do quarto não constitui segunda opinião de outro autor.

- [x] Ler proposta, contratos, implementação e diff.
- [x] Conferir seis critérios e invariantes.
- [x] Conferir logs, hashes e amostra visual das três rotas/quarto.
- [x] Registrar achado concreto e limites, sem alterar produto.
