# Revisão independente da direção musical

11/11/2026. Leitura do roteiro e do resolvedor anterior à integração. Este relatório não comprova audição nem teste no SDK. TodoWrite não está disponível nas ferramentas desta sessão.

- [x] Ler o plano de trilhas, AGENTS.md e as convenções.
- [x] Conferir contexto, escolhas e convergências dos momentos abaixo.
- [x] Comunicar riscos ao responsável pela integração.
- [ ] Ouvir as variantes no jogo e verificar fades, volumes e loops.

## Trabalho e exceções

| Trecho | Contexto antes e depois | Direção |
| --- | --- | --- |
| Saúde `scene_10`, `scene_12`, `scene_14`, `scene_17` | Casos de uso, inspeção, modelagem e estudo. Há pausas e fechamento do expediente; `scene_14` passa da arquitetura à negociação de integração com outra empresa. | Foco nos exercícios e negociação; base social nas pausas. O rosto sério ou uma resposta corrigida não significam incidente. O exercício livre de `scene_12` pode continuar pendente. |
| Saúde `scene_18` / `scene_18_2` | Implementação com bancada separada. Terminar o módulo não aprova automaticamente a bancada. Se ficar até tarde, o jogador pode virar a noite ou descansar e retomar no dia seguinte. | Foco durante código; reflexão em casa. Evitar celebração por teste verde na madrugada: na manhã seguinte o roteiro mostra cansaço e falhas. |
| Saúde `scene_19` | Testes e revisão de acesso; o teste ausente pode permitir que recepção abra histórico clínico. Há pista de senha emprestada, que exige correção de processo além do perfil. Depois vêm intermissão e fechamento. | Foco na investigação. A comemoração final é pelos bugs corrigidos, não comprova toda a bancada. |
| Saúde `scene_20` | Checklist → café → decisão de infraestrutura → bug acima de mil pacientes → correção ou rollback e novo deploy → mensagem de sucesso. | Foco, pausa social, retorno ao foco. A celebração começa somente na mensagem de deploy concluído, inclusive no ramo de rollback que acrescenta 90 minutos. A avaliação final ainda não aconteceu. |
| Startup `st_06`, `st_09`, `st_11`, `st_13`, `st_15` | Classificação, critérios, inspeção, reprodução do duplicado em celular de teste, arquitetura e planejamento. `st_06` muda manhã/tarde; `st_15` usa label local `.feedback_plano`. | Foco com identidade Startup, sem reiniciar por imagem de horário. Reproduzir duplicado para estudar a causa não equivale a crise nova em produção. |
| Startup `st_16` | Testes antes do código ficam vermelhos de propósito. Bancada pode voltar pendente; os testes posteriores do PR da equipe são outra evidência. | Foco do início ao review e testes, sem tensão por vermelho esperado. Reflexão somente ao sair para casa. |
| Startup `st_17` | Carga simulada, token e exclusão de conta; depois do almoço há bug offline. Pedir ajuda corrige à tarde; trabalhar sozinho termina às 20h sem correção. | Foco e trabalho conjunto. Nenhuma vitória no ramo sozinho. A simulação de carga que encontra limite evita o problema futuro. |
| Corporativo `co_04` | Preparação → observação da central → arquivo onde se descobre a rotina de 72h. | Música de concentração no trabalho; arquivo pode preservar sua identidade. A mudança de espaço acústico não exige reiniciar o tema. |
| Corporativo `co_06`, `co_09`, `co_11`, `co_13`, `co_15` | Avaliação do legado, histórias, inspeção, arquitetura e gestão. `co_13` passa reunião → mesa → negociação do WhatsApp, com label local `.negociar`. | Foco; CAB mantém identidade de reunião quando aplicável. Negociação não é emergência. |
| Corporativo `co_16` | Caracterização detecta fuso antigo; registra-se o problema sem mudar fora da RFC. Validação ausente da API é corrigida no review. | Foco. Falhar um teste em homologação é descoberta útil. Relaxamento de quarta é etapa concluída, ainda antes da qualidade e da janela. |
| Corporativo `co_17` | Testes de perfis → senha antiga encontrada no repositório → cofre, rotação e registro → aceitação na central → CAB aprovado. | Tensão discreta cabe no segredo exposto, sem sugerir ataque comprovado. Retornar ao foco após contenção. CAB aprova uma mudança futura, não uma entrega já realizada. |

## Celebração, tensão e silêncio no mesmo lugar

- `scene_15_aniversario_surpresa`: preparação social, sala decorada e chegada do aniversariante. Celebração segura para todos os ramos; depois despedida e reflexão em casa. Não transformar o escritório inteiro em festa antes da montagem.
- `st_14_comemoracao`: festa dos mil cadastros é legítima. Lorena distingue cadastro de retenção (22%); às 20h40 a música baixa para conversa sobre cansaço e descanso. Cabe reduzir volume/arranjo sem dramatizar fracasso. Não é vitória de retenção.
- `co_14_comemoracao`: preparar surpresa → parabéns → anúncio de aposentadoria → silêncio explícito em que se ouve o ar-condicionado → proposta de homenagem → bolo. Fundo de festa permanece durante o silêncio. Celebrar continuamente apaga a virada central da cena.
- `st_18_lancamento`: segunda decide liberação e recebe pedidos das lojas; quarta há pico. Só `not st_d17_carga` traz lentidão real por vinte minutos. Ramo preparado mantém monitoramento, sem tensão de incidente. Depois há intermissão, ônibus e demo day.
- `st_18_lancamento`: app real da equipe, fala da Bia, aplauso do auditório e bancada demonstrada têm escopos diferentes. Aplauso incondicional não permite música de aprovação técnica: o status da bancada pode ser `revisao`, `pendente` ou sem revisão.
- `co_18_implantacao_avaliacao`: plantão → backup → carga com caracteres corrompidos às 2h10 → decisão → reversão de seis minutos → cuidado com colega nervoso → testes → ativação. O roteiro diz expressamente que nada parou: é problema, não incidente. Tensão cabe na carga e escolha, alívio contido após reversão; não vitória total (histórico ficou para outra janela).
- `co_18` e Saúde `scene_21`: resultado deve respeitar `projeto_avaliar(...)["status"]`. Relações próximas, convite para voltar e aplausos não comprovam correção técnica. Resultado misto pede reflexão.

## Joice e favores

`joice_semana_2/4/5/7` oferecem pausa, companhia e chuva sem obrigação de produzir. Não impor música de trabalho quando o jogador compartilha uma preocupação. A chuva pertence à camada ambiental; jardim nublado não implica temporal. `joice_semana_8` celebra estudos concluídos, explicitamente sem coleção inteira pronta.

`favor_historia_concurso_joice_cena` não concede prêmio em nenhum ramo: versão acabada fica sem classificação; protótipo recebe comentário de acabamento pendente; mostra aberta não tem júri. O retorno admite frustração e gostar apenas de partes. Conclusão do favor não autoriza fanfarra.

`favor_historia_prova(evento)` permite rever, guardar rascunho e reposição. Silêncio concentra sem julgar escolhas de descanso ou nota. Na devolutiva, a nota da optativa permanece separada do estágio.

`favor_historia_cineclube(evento)` distingue curta, sessão comentada e roda. A sessão comentada continua com trecho autorizado **depois dos créditos**; o projetor deve parar depois desse trecho, não no primeiro crédito. Roda não projeta. Depois da exibição há agradecimento, foto, relato e presente: não manter projetor só porque o fundo ainda é sala escura. A preparação também confere uma cópia, mas não é sessão pública.

## Retornos e continuidade

`sa_oficina_cadastro`, `st_oficina_exclusao`, `st_oficina_interface`, `co_oficina_resolucao`, `co_oficina_perfis` e `co_oficina_reabertura` são auxiliares em `game/scripts/mechanics`. Podem retornar com pendências. Preservar o contexto musical do chamador durante a tela e restaurá-lo ao retornar; nome de label auxiliar não deve fazer o foco virar base nem encerrar tensão indevidamente.

Na mesma sala, mudanças de situação precisam de gatilhos narrativos explícitos; mudança de label, fala ou imagem não deve reiniciar uma faixa idêntica. A escuta no jogo ainda deve conferir retorno da intermissão, menu sobreposto, rollback/load e mixer no zero.
