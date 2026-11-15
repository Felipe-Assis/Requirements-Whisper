# Revisão independente — Preferências com guia opcional

**SPEC: aprovado para o escopo `9197009..6905d7b`. QUALIDADE: aprovada para esta alteração de teste.** Não encontrei findings Critical, Important ou Minor no diff revisado. A alteração de código se limita a `game/tests/revisao_aprendizagem.rpy`; produção e R27 não mudam.

O caso parametrizado cobre menu inicial/partida, texto normal/maior e consulta real/ausência simulada. Quando a tela está presente e a ausência não é simulada, exige botão real, sensibilidade correta e abertura/saída do guia em partida sem alteração do snapshot; quando simulada, exige ausência do botão e mantém a definição original registrada. O wrapper intercepta apenas `tutorial_rever_botao`, encaminha outras consultas e restaura `renpy.has_screen` tanto no corpo quanto no `after testcase`; as preferências também são restauradas. MainMenu e Escape continuam exercitados. O ramo presente é condicional, portanto a execução no checkout sem Sonnet, isoladamente, não prova presença; o ensaio separado é a evidência para esse ramo.

Conferi os resumos: reprodução anterior de quatro falhas, ensaio com componente real de Sonnet com 8 casos/68 asserções e suíte local com 40/188. Comparei por bytes o componente do ensaio com o blob `66dcf5c` e confirmei igualdade; o SHA-256 do teste no checkout coincide com o manifesto. Executei `git diff --check 9197009 6905d7b`, exit 0. Não reexecutei as suítes nem alego aprovação da integração completa ou da suíte global; o ensaio copia o componente real, não toda a branch Sonnet.

A pasta de ensaio permanece preservada após bloqueio automático da limpeza, sob responsabilidade da coordenação. Os achados independentes da revisão Sonnet seguem com o respectivo owner e não são avaliados por esta correção de teste.
