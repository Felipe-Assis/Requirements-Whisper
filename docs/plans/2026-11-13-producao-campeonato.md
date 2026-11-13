# Produção — A tabela também joga

O usuário confirmou em 13/11 que aprovou o roteiro e autorizou produção paralela e coordenação com a sessão de áudio `db38d49b-70e3-46c8-9412-cdf2bc2dba63`. Os avisos de proposta nos documentos anteriores são históricos; o favor está implementado e verificado por etapas no motor.

Design: [favor-campeonato-futebol](../design/favor-campeonato-futebol.md). Roteiro: [15-campeonato-proposta](../roteiros/favores/15-campeonato-proposta.md). A numeração documental não permite sobrescrever `15_epilogo.rpy`.

A única etapa coordenadora em andamento permanece no [plano dos corpos inteiros](2026-11-13-corpos-inteiros-favores.md); esta frente é parte da mesma entrega. TodoWrite indisponível; acompanhamento equivalente abaixo.

- [concluído] Contrato de produção entregue: [cenas e interfaces](../arte/campeonato-2026-11-13/integracao/contrato-cenas.md), ID `copa_aterro`, cronologia editorial da Saúde explícita; acesso e saldo ainda exigem teste no motor.
- [concluído] Website ficcional operável: inscrição, conflito de horários e publicação versionada com confirmação; escolhas e consultas persistentes.
- [concluído] Tomás, Danilo e Renato: 18 sprites, duas roupas e três gestos por roupa, com consumidores narrativos.
- [concluído] Aterro com fundos secos próprios de dia/noite, duas CGs, ícone e recompensa; Varal alinhado à corda por contexto de enquadramento.
- [concluído] Ambiente seco/noite vinculado aos recursos existentes; chuva herdada corrigida. Nenhum áudio novo produzido, nem audição artística realizada nesta rodada.
- [concluído] Registro no mapa, inventário, conquistas e retornos; coexistência com o Varal verificada.
- [concluído] Testes CPU/motor, save/load/rollback, teclado/texto ampliado, HTML e revisão documentados nos relatórios abaixo.
- [concluído] Conferência consolidada e integração na main local em `7cac26b`; suíte CPU final com 431 testes, zero falhas e um teste opcional pulado. Lint limpo e fechamento em `../reviews/2026-11-13-fechamento-elenco-copa-varal.md`.

## Supersessão documental após QA final

As pendências de implementação acima são o registro inicial. Site ficcional, 18 sprites esportivos A/B, duas CGs, ícone/cartão, registros e quatro encontros estão integrados e verificados: 28 casos/207 asserções, três checks legados/13 asserções, 82 testes CPU e lint13h42 limpo. Ver [QA do motor](../arte/campeonato-2026-11-13/integracao/qa-motor.md) e [catálogo atual](../arte/catalogo-final-elenco-copa-2026-11-13/qa-documental.md). O 15º favor é jogável; os documentos chamados “proposta” permanecem históricos. Áudio artístico externo, consolidação/commit e exceção de limpeza de saves continuam separados, sob coordenação. Não foi testada campanha inteira nem Web.

## Paralelismo e preservação

A frente do campeonato possui scripts, lógica, telas, arte e relatório próprios. Alterações em registros compartilhados de favores, HUD, transform de retratos e limpeza de cena precisam de janela de integração coordenada com a frente dos sete corpos inteiros; não escrever simultaneamente os mesmos arquivos. Nenhum worker pode reverter mudanças alheias ou fazer commit abrangente.

Pasta canônica: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. Temporários no X:, preservando arquivos preexistentes e áudio externo. C: com pouco espaço: não criar cópias desnecessárias. Fontes nativas desta produção podem ser arquivadas em X: com hashes e mapa; recursos finais usados pelo jogo permanecem no projeto.

## Critérios de entrega

Não basta existir roteiro ou galeria: verificar acesso real nas três rotas, prazos, recusa, ajuda delegada sem falsa autoria, rascunho e retomada sem custo repetido, v1/v2, comunicação pendente, recompensa única, consulta posterior, saídas e efeitos futuros. Todas as 18 variações precisam aparecer em consumidores narrativos reais. Conferir identidades masculinas aprovadas (Tomás ruivo, Danilo negro, Renato brasileiro de ascendência japonesa), proporção e detalhe com os canônicos. Nenhuma mudança automática de resultado esportivo por acerto técnico. Nova CG deve respeitar roupas B, fundo e horário do encontro 3. O áudio será validado no fim sobre cenas estáveis.

## Despachos e revisão inicial

### Mudança de figurino solicitada pelo usuário às 12h16

O usuário pediu roupas mais atléticas e um uniforme de time por personagem, além de revisar o desenho de Renato mantendo os óculos. Esta instrução supersede os figurinos civis anteriores: roupa A esportiva casual; roupa B uniforme amador inspirado nas cores de Brasil para Tomás (amarelo/verde), Flamengo para Danilo (vermelho/preto) e Japão para Renato (azul/branco com vermelho). Sem transformar personagens em atletas profissionais ou representantes oficiais. Revisar o rosto/cabelo de Renato conforme a identidade ficcional brasileira de ascendência japonesa, sem caricatura. Arte anterior preservada como histórico, não aceita para o lote final; produtor e integrador notificados antes de novas variações e CGs.

82 testes CPU passaram na entrega parcial (18 próprios da Copa e 64 legados). Testes de motor aguardam a nova arte estável e janela exclusiva; o código não é considerado aceito só por ter consumidores declarados.

Integração `ctx_e1d57997d7a6`: pasta canônica e HEAD confirmados, nenhum arquivo escrito no clone antigo. Arte `ctx_308f5ed2752e`: três âncoras entregues e inspecionadas. Identidades aprovadas; Tomás v2 liberado para variações. Danilo precisa aproximar proporção corporal e sombreamento dos canônicos; Renato precisa reduzir textura e gradientes. Os ajustes devem usar arquivos de referência visuais na ferramenta, não apenas descrições. Transparência e resíduos de alfa serão conferidos sobre fundo real; não há aceite final de arte nesta etapa.

Às 11h48 o integrador dos sete personagens cedeu a janela de escrita compartilhada. Futebol autorizado a registrar seus dados aditivos e devolver a janela com deltas e hashes assim que terminar, sem esperar arte e sem abrir SDK. Os 18 nomes contextuais de poses do contrato substituem a convenção genérica inicial apenas nesta frente. A pose `b_banco` será conversa em pé se não houver apoio real alinhado.

Pedido de áudio enviado à sessão indicada, com alerta sobre a pasta canônica. Ainda sem confirmação de produção ou entrega sonora; não declarar áudio gerado.

Atualização 11h59: Danilo e Renato ajustados e inspecionados pelo coordenador; variações em produção. Integrador devolveu a janela compartilhada com nove caminhos, patch e hashes em `docs/arte/campeonato-2026-11-13/integracao/`. Doze testes CPU passaram, incluindo custos iniciais nas três rotas, noite natural da Startup, rascunho/retomada e acesso a item/documento. Implementação e testes de motor ainda parciais; não há aceite final de arte, áudio ou favor jogável. A frente dos sete corpos foi avisada para reler a nova baseline antes de retomar seus hunks.

Atualização 12h08: 17 testes CPU próprios da Copa e 64 testes legados passaram após ajuste das fixtures para 15 favores e nomes definidos. O grid de teste passou de 7×2 para 5×3; a interface do produto não usava esse grid. Autorizada atualização explícita do convite `copa_aterro:combinar` na expectativa da semana 3 da suite SDK, preservando os demais gates. Sem execução do motor nesta janela; arte e áudio seguem pendentes de entrega/validação.
