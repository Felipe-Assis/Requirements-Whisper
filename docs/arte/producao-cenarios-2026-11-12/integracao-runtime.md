# Integração de runtime — primeira onda, 12/11/2026

Base exclusiva: `Renpy Projects/Requirements-Whisper`. Worker `task_81e4170cbaec`. Entrega parcial concreta; não encerra o plano ampliado de revisão dos fundos antigos. Sem commits durante o trabalho compartilhado. Arte, catálogo e áudio pertencem às outras frentes.

## Andamento

- Concluído: leitura, integração dos cinco ambientes, quatro fachadas e seis famílias de viagem.
- Concluído: visitas, custos, retornos, notebook, ajustes locais de composição e QA desta onda.
- Em andamento: alinhamento dos arquivos da segunda onda e separação dos escritórios Saúde/Compasso.
- Pendente: validar a segunda onda no motor e entregar a integração consolidada ao coordenador.

TodoWrite não está disponível nesta sessão; a lista conserva uma etapa em andamento.

## O que entrou no jogo

Biblioteca e laboratório são salas do Polo e areia é sublocal da orla, sem marcador novo. As três rotas conservam suas cadeias e podem ignorar as visitas. Leitura livre custa 15 min; consulta 30 min/−1 energia com nota opcional; revisita 15 min; companhia silenciosa 30 min mediante convite no grupo para a semana seguinte. O grupo escolhe a biblioteca pelos mesmos 45 min. A nota pode ser conservada ou revista e Helena a retoma sem mudar a nota da prova.

A praia oferece 15 min sem prêmio ou 30 min/+1 energia, uma recuperação por bloco compartilhada com o descanso comum. Abre das 6 às 20 h nos blocos existentes; após 18 h só visita curta. A volta é pelo mesmo acesso da orla; viagem para outro bairro continua no motor. Não foi criado passeio novo com Joice nem movida sua CG/fotografia. As visitas feitas aparecem em “Pausas e leituras” no notebook, derivadas do registro existente.

O laboratório oferece alternativa dentro da aula noturna das semanas 3/4 e revisão diurna de 15 min sem presença automática. Comparar, ouvir ou encerrar continuam escolhas; a aplicação no estágio depende da operação real do sistema existente. A retomada no grupo consulta a aplicação registrada, sem certificar versões posteriores.

Recepção entra nas observações Saúde 2/5 e no trecho apropriado da mentoria 3; atendimento nas observações 3/4/6/8. Ao terminar, o fundo anterior volta antes das inspeções/retornos. Semana 7, entrevista inicial e apresentação/S6 mantêm a sala atual. Outras rotas não recebem acesso clínico.

Fachadas de Polo, Instituto, Torre e Casarão aparecem por endereço/período, com cartão de orientação no alto e Enter/Escape. A primeira chegada e mudanças relevantes mostram a entrada, sem novo custo. O Polo usa “3º piso, térreo=piso 1” para corresponder aos três níveis desenhados. O seletor de viagens usa a luz no final do trecho: ônibus e escada possuem dia/tarde/noite; metrô conserva o túnel; calçada/campus/hall têm dia/noite. Entre andares, não mostra hall térreo como destino; calçada identificável fica nos bairros compatíveis, com cartão textual nos outros trechos. Não há fallback para arquivo faltante.

## Composição e arte consumida

Os manifestos de ambientes/fachadas/transições entregaram 31 PNG produzidos: 27 caminhos novos e quatro substituições. Mais cinco bases mantidas fecham 36 arquivos ativos. Conferência SHA-256 das 31 entregas: zero divergências; os cinco mantidos também constam no manifesto integrador. Originais e proveniência dos produtores foram preservados.

Retratos remotos usam base y624, acima do diálogo ampliado. O notebook foi reduzido e apoiado na mesa. Joice e os encontros do campus usam posição no piso, antes da mesa. Nas novas salas clínicas, médicas ficam na faixa de piso livre e Sônia recebe recorte local alinhado ao balcão. Não houve edição dos PNGs por este worker.

Capturas do motor foram inspecionadas: retrato/notebook normal e ampliado, campus, quatro endereços, ônibus, calçada/campus/hall/escada, biblioteca, laboratório, praia, recepção e atendimento. O cartão superior corrigiu a entrada escondida pelo diálogo; o menu rápido foi retirado das telas de viagem para não cobrir sua barra. Evidências selecionadas em `evidencias-runtime/`. A inspeção é amostral por composição; não é uma revisão de todas as falas ou combinações de sprites da campanha.

## Verificação executada

SDK 8.5.3, janela exclusiva concedida pelo coordenador, renderer angle2, áudio dummy, capturas 1920×1080. Suítes executadas sequencialmente, sem backend remoto.

| Suíte | Casos aprovados | Asserções |
| --- | ---: | ---: |
| cenarios_novos | 15 | 39 |
| cenarios_transicoes | 12 | 0 |
| cenarios_ambientes | 27 | 0 |
| universidade | 6 | 21 |
| agenda_semanal | 8 | 20 |
| Total | 68 | 80 |

As suítes visuais verificam renderização e capturam telas; os zeros não significam aprovação estética automática. `cenarios_novos` cobre cobrança idempotente, janela/privacidade, leitura nas três rotas, retorno, companhia, save/load da nota/convite, recusa e rollback da consulta e aula de 60 min. O teste da aula foi corrigido para quinta (terça não aceita reserva de aula). Uma primeira tentativa de save estava antes do checkpoint correto; foi corrigida e reexecutada. Diferenças de captura durante ajuste de HUD foram investigadas; nenhuma baseline anterior foi sobrescrita para esconder falha.

Lint de 12/11 às 10:28:24: sem erros/avisos/notices; 6.090 blocos, 364 menus, 442 imagens, 123 telas. Logs finais preservados em `evidencias-runtime/`. Não foi rodada a suíte global de 1.377 casos nem um playthrough integral das três rotas.

## Limites e próxima onda

A coordenação abriu produção paralela dos escritórios Saúde/Compasso, cozinha/cinema e trânsito antigo. O levantamento de aliases e CGs está em `preparacao-escritorios-runtime.md`; os nomes finais de Compasso ainda precisam ser alinhados com o produtor. S1/S4 e C1/C2/C3 exigem comparação de continuidade após os novos fundos; não foram alteradas. A revisão de todos os fundos antigos não está concluída.

As capturas de visita não autorizam conteúdo noturno fora da agenda. Não há nova pose sentada: companhia silenciosa é narrada sem sprite fingindo sentar. O arquivo antigo de trânsito noturno tem chuva, segundo a frente responsável, e não deve virar noite seca universal. A viagem pública usa a família `transicao_*`, não esses arquivos antigos.

Áudio preservado. Solicitação à frente de som: conferir biblioteca/laboratório (estudo), areia (baía calma), entrada/saída e interrupção ao pular; esta execução com áudio dummy não constitui QA auditivo.

Temporários desta integração estão exclusivamente em `X:/dev-tmp/requirements-whisper/cenarios-integracao`, mantidos pelo worker para a segunda onda e revisão do coordenador. Nenhum Docker ou worktree novo foi criado. Capturas e mudanças preexistentes de outras sessões foram preservadas.