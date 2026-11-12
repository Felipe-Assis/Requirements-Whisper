# Diagnóstico local de Bad Request — 12/11/2026

## Resultado

Comprovado: o backend Codex rejeitou três requisições de continuação com HTTP 400 e corpo genérico `{"detail":"Bad Request"}`. Os registros consultados não fornecem `error.param`, código de imagem inválida, motivo de validação nem causa raiz. Portanto, não é possível atribuir com certeza a falha a `view_image`, ao Orca, ao modelo, à compactação ou ao tamanho do histórico.

A retomada de Celina em contexto novo é a mitigação mínima coerente com a repetição no contexto antigo; não representa correção comprovada de um defeito do aplicativo. A tentativa antiga já foi encerrada pelo coordenador. Este diagnóstico não encerrou/reiniciou processos, não reenviou requisições e não mudou configuração, modelo, credenciais, arte, runtime ou SDK.

## Evidência correlacionada

Horários locais UTC−3, com UTC para correlação. O relato aproximado de 14h23/15h09 corresponde nos registros a 14h22/15h07, respectivamente; não deslocar os registros para caber no relato.

| Frente | Hora local / UTC | Registro Codex | Request ID |
|---|---|---|---|
| Cafés | 14:22:04 / 17:22:04Z | logs IDs17126906 e17126908: POST responses, HTTP400, corpo genérico | f341587b-fd48-46a6-8b7d-52bf60087ba5 |
| Celina | 15:00:15 / 18:00:15Z | IDs17144464 e17144466: mesmo endpoint e corpo | 57a65bcc-1286-4490-ac12-0abba445da9c |
| Celina follow-up | 15:07:43 / 18:07:43Z | IDs17146924 e17147146: mesmo endpoint e corpo; cabeçalho Date marca18:07:44Z | 1a729035-e8b7-46ca-a38c-e93f01ac13c0 |

Todas as respostas registram corpo de24bytes. Não são erros de lint ou da geração de arte: são rejeições da requisição de amostragem/continuação ao backend Codex. A documentação oficial orienta verificar os detalhes de parâmetros de um BadRequest; aqui esses detalhes não vieram no corpo disponível. [OpenAI — Error codes](https://developers.openai.com/api/docs/guides/error-codes).

### Celina

Thread `01a1cfcd-0991-77f0-a92c-74fad9458ecc`; rollout em `.codex/sessions/2026/11/12/rollout-2026-11-12T09-48-04-01a1cfcd-0991-77f0-a92c-74fad9458ecc.jsonl`.

- Linha1176: chamada `exec` contendo `view_image`, às14:56:37; linha1182: saída às14:56:39, cerca de1,84milhão de caracteres serializados. O conteúdo de imagem não foi copiado nem publicado.
- Às15:00:15, HTTP400. A ferramenta já havia retornado; o erro surge ao continuar o turno.
- Linhas1186/1188: novo turno e mensagem de follow-up às15:04:32. Linha1190: término às15:07:43; nenhum novo tool call entre essa mensagem e o segundo erro.
- Log17143434: uso estimado233859 tokens, gatilho automático244800, limite258400; `full_context_window_limit_reached=false` e `token_limit_reached=false`. O contexto estava grande, mas o cliente não registrou estouro. Não confundir estimativa com tamanho real da requisição ou prova de limite do servidor.
- Banco Orca `dispatch_contexts`: ctx_208418e85f53 associado a term_a05ca058ccc72dcb67eed106da350c1c, status failed, concluído18:12:33Z; ctx_39b8f9182fe3 despachado18:14:42Z para term_0e002c67-7927-465f-8489-d4580f8b7dcf. Isso confirma a troca de tentativa, não a conclusão bem-sucedida da recuperação.

### Cafés

Thread `01a1cfcd-0999-7a01-9e50-82c38e740767`; rollout homônimo iniciado09:48:04.

- Linha1061: saída de ferramenta com cerca de3,32milhões de caracteres às14:15:23. Seguiu-se outra ferramenta às14:18:31, saída pequena224caracteres na linha1068, antes do erro às14:22:04.
- Assim, houve imagem anterior no histórico, mas a afirmação “a falha veio imediatamente da ferramenta de imagem” não é sustentada por esta sequência.
- O mesmo thread registra novas ferramentas e amostragem depois, inclusive às15:06/15:09. Não há evidência de sessão permanentemente irrecuperável neste caso; não reiniciá-la por analogia com Celina.

## Hipóteses e limites

1. Histórico multimodal ou sua serialização/retomada: plausível pela saída de imagem anterior e repetição no mesmo contexto de Celina, mas sem campo rejeitado ou payload de requisição sanitizado não está demonstrado.
2. Restrição de tamanho de entrada no servidor: plausível pelo histórico grande, porém os indicadores locais não apontam estouro; tamanho serializado de uma saída isolada não mede o request enviado.
3. Rejeição transitória do serviço: compatível com recuperação dos cafés, mas não explica comprovadamente a repetição de Celina.
4. Imagem inválida, autenticação, quota ou rate limit: não há mensagem específica que sustente essas causas. HTTP400 sozinho não autoriza trocar credenciais, modelo ou assinatura; também não equivale a429/401.

## Correção mínima proposta

- Preservar a tentativa antiga e seus artefatos; continuar somente o trabalho restante na nova tentativa de Celina já aberta, com resumo textual curto, caminhos e hashes. Não reimportar integralmente o histórico multimodal antigo nem duplicar produção concluída.
- Na retomada, conferir primeiro os arquivos e inspecionar uma referência necessária por vez. Isso reduz o escopo de uma eventual reprodução, mas não deve ser anunciado como solução garantida.
- Confirmar sucesso por uma continuação normal após a ferramenta de imagem, além da ausência de novo400; tarefa despachada por si só não confirma recuperação. Não provocar nova falha só para testar nesta sessão.
- Se repetir, encaminhar os três request IDs, horários, versão do cliente observada pelo responsável e sequência mínima ao suporte/mantenedor, sem credenciais nem imagens embutidas. A instrumentação futura deve preservar status, request ID e corpo de erro sanitizado; não registrar corpos completos de fotos.
- Não atualizar aplicativo/modelo/configuração como tentativa cega. Mudança de código só após localizar a camada e o campo rejeitado; este repositório de Ren’Py não é a camada que produziu o400.

## Método e escopo

Skill OpenAI Docs consultada. Leitura somente de metadados/sequência dos rollouts, logs SQLite Codex via `mode=ro`, esquema/metadados Orca via `mode=ro` e busca nos logs daemon/main do Orca. Estes últimos não deram detalhamento adicional correlacionado. Não foram lidos arquivos de autenticação nem extraídos payloads de fotos. Fontes locais: `C:/Users/Felipe/.codex/logs_2.sqlite` e `C:/Users/Felipe/AppData/Roaming/orca/orchestration.db`; identificadores de linha/registro acima permitem conferência sem publicar os bancos.

TodoWrite indisponível: leitura/contrato, correlação, avaliação e relatório concluídos. Única escrita desta tarefa é este relatório; nenhum temporário, commit ou ação sobre workers. Causa raiz permanece indeterminada; a mitigação já iniciada pelo coordenador ainda precisa confirmação operacional.


## Resultado posterior da recuperação

O coordenador confirmou conclusão de Celina em contexto novo sem HTTP400; celina-transito-entrega.md registra cinco chamadas novas de image_gen concluídas e preservação das quatro artes existentes. A mitigação operacional teve sucesso nesta tentativa. Isso não identifica o campo rejeitado no contexto antigo nem comprova que a causa raiz foi corrigida; não houve alteração de aplicativo, modelo ou credenciais por este diagnóstico.
