# Contrato de cenas — sete corpos inteiros

Base lida: main `619e2be`, projeto canônico `Renpy Projects/Requirements-Whisper`. Integração responsável: `ctx_5f219fcc57c2`; arte A `ctx_e24698e50d5c`; arte B `ctx_1c667299051a`. Esta é uma entrega parcial de contrato, não integração concluída. Nenhum SDK, geração de arte ou regeneração de HTML nesta etapa.

## Acompanhamento do integrador

- Concluído: leitura dos cinco roteiros, agenda/custos, identidades, manifesto de retratos, hook de fala e limpeza de cena.
- Concluído: inspeção das CGs canônicas jantar, varal, feira e cineclube; contrato de consumidores abaixo.
- Em andamento: receber os lotes de arte e confirmar dimensões, alfa e encaixe antes de integrar.
- Pendente: implementar consumidores, retomadas curtas e isolamento corpo/retrato/CG; validar CPU.
- Pendente: janela SDK autorizada, evidência das 42 variações em consumidores reais, hashes e delta final.

O coordenador mantém o plano geral; este acompanhamento não cria outra etapa coordenadora.

## Arquivos e regra de roupa

Para cada id `dora`, `iara`, `lia`, `guto`, `nair`, `ademar`, `nina`: pasta `game/images/characters/favor_<id>/`, arquivos `neutral.png`, `explicando.png`, `reacao.png`, `alternativo_neutral.png`, `alternativo_explicando.png`, `alternativo_reacao.png`. Total 42. `portrait.png` fica intacto. As três variações de cada roupa devem manter dimensões de canvas, altura do corpo, eixo e linha dos pés consistentes; informar esses dados e bbox alfa no manifesto. Não colocar mesa, cadeira ou cenário no PNG. Objetos pequenos só quando pertinentes; nenhuma luminária permanentemente carregada ou panela entregue antes da escolha.

Roupa escolhida uma vez por etapa/encontro. A alternativa pertence a outro encontro existente, nunca a uma expressão ou ramificação da mesma conversa. Base acompanha as CGs: Dora jaqueta oliva/calça escura/botas; Iara blusa petróleo/calça escura; Lia camiseta vermelha/avental creme/calça escura/tênis; Guto mostarda listrada/calça escura/tênis; Nair vestido terracota. Ademar conserva camisa petróleo do retrato; Nina camiseta azul acinzentada. Alternativas civis ficam a cargo dos produtores, preservando idade, proporções, acessórios e identidade, sem uniforme de profissão inventada.

## Consumidores das seis variações por pessoa

Cada célula N/E/R indica um ponto de diálogo real ou uma extensão curta identificada como **nova**. Todos os pontos abaixo serão comandos de apresentação no roteiro; declarações e testes isolados não contam como consumidores.

| Pessoa / fonte | Roupa base: etapa, N / E / R | Alternativa: etapa, N / E / R |
|---|---|---|
| Dora — `07_varal.rpy`, `favor_historia_varal_chuva` | preparar: N «Veio ver a mostra?»; E convite «Quer ajudar por quarenta e cinco minutos?»; R **nova** reação breve após a CG, confirmando que as obras molhadas seguem para secagem, antes de decidir montagem | retorno: N saudação **nova**; E resultado existente rodízio ou abrigo ainda pendente; no ramo história, **nova** fala sobre manter a identificação da obra; R **nova** resposta à oferta da cópia, sem antecipar aceite |
| Iara — mesma fonte | preparar: N «E o meu trabalho é a parte comprida»; E **nova**, após retirar CG, explicando que as três imagens formam um conjunto; R recusa «Vai por ali…» ou escolha «Prefiro mostrar juntas…» / reação curta **nova** antes da folha para assegurar uso fora da CG | retorno: N reencontro **novo**; E fala existente sobre mãe/história ou **nova** sobre conjunto ainda protegido no ramo pendente; R «Mandei fazer algumas cópias…»; não marcar segunda etapa realizada |
| Lia — `05_jantar.rpy`, `favor_historia_jantar` | preparar: N «Como assim sete?»; E «Eu combinei macarrão para três»; R «Você falou isso para eles?»; quando ela se senta, retirar corpo em pé | retorno: N fala existente sobre refeição ou acolhimento **novo** no ramo turnos; E «O pessoal concordou em separar uma prateleira…»; R **nova** «Planejar já ajuda. A comida a gente combina antes.» |
| Guto — mesma fonte | preparar: N «Pequena com sete pessoas»; E «Achei que cada um ia trazer…»; R confirmação existente de contribuição ou «Pode ficar um pouco com raiva de mim» antes de ocultar para a refeição | retorno: três falas **novas**, no encontro já existente: N «Dessa vez vou perguntar antes de contar gente.»; E contribuição condicionada ao cardápio registrado, sem inventar quem veio; R «Combinado tem menos surpresa. Ainda pode ter conversa.» |
| Nair — `04_feira.rpy`, `favor_historia_feira` | preparar: N «Pode olhar. Só o rádio…»; E «Tem uma hora para passear?»; R recusa ou comentário existente após escolher item, fora da CG | retorno: N acolhimento **novo**; E fala existente correspondente à escolha real; R despedida **nova**, sem resolver empréstimo pendente: «Quando quiser olhar de novo, pode chegar sem trazer nada.» |
| Ademar — `06_cineclube.rpy`, `favor_historia_cineclube` | preparar: apresentação presencial breve **nova** após retirar CG: N «Eu fico para combinar isso.»; E «Se tiver conversa, prefiro saber antes.»; R «Assim venho sem ensaiar uma fala que ninguém pediu.»; falas antigas dentro da CG continuam sem corpo | evento: N entrada presencial antes da sessão/roda; E fala existente de cada formato depois da projeção; R «O relato pode guardar por escrito…». Inserir breve saudação **nova** antes de apagar luz; esconder durante filme, folha e CG. É participante, não funcionário |
| Nina — `03_concurso_joice.rpy`, `favor_historia_concurso_joice_cena` | preparar, depois de aceitar: N «Posso sentar…»; ocultar ao sentar; E «Aqui puxa quando levanto o braço», após levantar; R frase existente de limite/relato («Uma vez, devagar…», «Melhor…» ou «Combinado…») | continuidade no Mercado, semana 8: breve reencontro **novo**, N «Hoje vim só olhar o retalho.»; E «Dá para comparar as dobras sem vestir de novo.»; R «Assim eu acompanho sem virar prova outra vez.»; sem vestir o estudo, sem nova autorização de imagem ou biografia |

**Correção de localização importante:** `confirmar` de Joice é no Prédio do Projeto, não no ateliê. Nina NÃO será acrescentada ali. Sua alternativa entra apenas na continuidade já existente no Mercado, sem deslocar o encontro. Não há necessidade de nova etapa, flag de recompensa, custo ou NPC. Se uma arte depender de adereço ou pose incompatível com esses pontos, alinhar antes de integrar.

## Agenda e custos preservados

Fonte: `game/data/favores_historias.rpy`, `_fh_expansoes`. Preparar/retorno: varal semanas 5–6 / 6–8, 45 min e energia −1 / 15 min; jantar 3–4 / 4–8, 60 min e −1 / 15 min; feira 7 / 8, 60 / 15 min; cineclube preparar 5–6 (45 min), evento 6–7 (60 min); Nina preparar 4–5 (Mercado, 45 min, −1), continuidade 8 (Mercado, 30 min, −1). Não alterar esses registros. Período é o horário da visita válida; não exigir noite artificial para jantar. Retomadas são falas dentro do encontro pago existente, não ação gratuita adicional.

## Presença, CG, retrato e superfícies

Usar tags próprias `favor_<id>` e aliases com os nomes dos seis arquivos. Não usar `npc_roommate` como Guto, nem compartilhar `favor_pessoa` entre pessoas simultâneas. Ampliar a lista de tags de limpeza existente, reaproveitando `favor_cena_guardar/restaurar` e o despachante; não criar gerenciador paralelo. Saves/rollback devem guardar as mesmas tags e atributos de imagem do Ren'Py.

O hook `retrato_remoto_na_fala()` deverá retornar None quando o corpo do falante estiver visível localmente. Continuará retornando o retrato no remoto e sem corpo. CG ativa suprime retrato e corpos; remover/restaurar explicitamente o elenco pertinente em torno da CG, sem assumir que ocultação pelo fundo limpa o estado. Narração de sentar, filme, consulta isolada e saída retiram os corpos quando incompatíveis; narração ambiental comum pode conservar quem está de pé no lugar.

Posições são propostas até medir as artes: Aterro nos vãos entre painéis, exposição atrás das pessoas; cozinha no piso livre, sem ocupar mesa/pia, alternando presença do colega quando necessário; Nair ao lado da mesa ou com oclusão do balcão existente, nunca pés sobre o tampo; Ademar no corredor do auditório/foyer, separado de Celina; Nina na área livre do ateliê, Joice na posição existente. Transform por apoio real, não zoom único aplicado cegamente. Manifesto deve permitir ajustar a linha dos pés sem editar PNG. Capturas normal/ampliada decidirão os valores finais.

## Verificação preparada

1. Conferir 42 paths/hash/alfa/bbox, seis variações por id, retratos inalterados e referências aprovadas. Fonte snapshot em `snapshot-contrato.json`.
2. Teste estático: cada variação tem pelo menos um show/helper literal em diálogo de produção; cada roupa permanece constante na etapa; todos os ids entram na limpeza e supressão do retrato. Não contar game/tests como consumidor.
3. SDK somente após lotes estáveis e autorização: sete pessoas × duas roupas × três gestos em etapas reais, capturas selecionadas normal/ampliada, sem 42 capturas redundantes se uma sequência registrar os gestos de forma verificável.
4. Recusa inicial, cancelamento de folha, encerramento parcial, todos os formatos do cinema, saída ao mapa/consulta, telefone sem corpo, CG sem duplicação, corpos fora de mesas/hotspots. Confirmar agenda/custos e consequências idênticos antes/depois.
5. Save/load no gesto, rollback entre gestos e entre encontro/CG; nenhum sprite ou roupa vazando para outro encontro. Regressão dos retratos, do seletor de chamadas e isolamento do colega de República. Lint e logs frescos; áudio externo preservado. Sem afirmação de campanha inteira ou Web.

## Limite desta entrega

Os pontos **novos** são contrato de redação, ainda não implementados. Sem arte final não há posicionamento aprovado, captura de corpo no motor ou integração concluída. Contrato, snapshot e verificação das identidades são a preparação entregue para os produtores; aguardar notificação de entrega sem polling.

## Recebimento do lote B

Recebido `lote-b/manifesto.json` por `msg_bc76f9e3158a`: 18 arquivos Nair/Ademar/Nina. O integrador conferiu os 18 SHA-256, PNG RGBA 1024×1536 e os sete hashes de retratos originais. Inspecionou os seis gestos de cada pessoa em três pranchas de comparação sobre fundos claro/escuro, criadas apenas para QA em `X:/dev-tmp/requirements-whisper/corpos-favores-13nov/integracao/`. Silhuetas distintas, pés completos, roupas consistentes e sem objetos de recompensa antecipada nessa inspeção reduzida. Isso não substitui inspeção de composição no motor nem comprova ausência de halo em qualquer escala.

Nair explicando exige margem lateral para a mão aberta; Ademar reação base leva a mão à nuca; Nina explicando base ergue o braço e aponta a área da costura, enquanto a alternativa compara alturas com mãos vazias. Resíduos alfa 1–8 e bbox documentados pelo produtor permanecem pendência de composição real, sem alteração de pixels pelo integrador. O lote A e a janela SDK continuam pendentes. A baseline compartilhada após Copa está em `baseline-pos-copa.json`; seus nove hashes foram conferidos antes desta retomada. O snapshot inicial permanece histórico e não será reescrito para simular a nova base.

## Implementação parcial B autorizada por msg_976389f6ff8f

Concluídos em código: 18 aliases explícitos, consumidores dos seis gestos de cada pessoa nas etapas acima, retomadas curtas B, supressão de retrato quando a tag local está presente, ocultação antes de CG/projeção e wrappers de limpeza de feira/cineclube. Nina reaproveita o wrapper existente. O arquivo novo `game/data/favores_corpos.rpy` contém somente B, sem apontar para artes A ausentes. Nenhum registro de agenda/custo foi alterado. Tags Copa preservadas.

CPU: testes novos primeiro falharam por falta dos aliases, limpeza e supressão; após implementação, três testes novos e um teste de avatares passaram. O teste de consumidores exige cada um dos 18 comandos em arquivo de produção e o arquivo correspondente entregue; não concede check de execução. `git diff --check` passou. Quatro testes CPU não comprovam save/load/rollback ou composição.

Ainda em andamento: aguardar A e a janela SDK, validar posição nas superfícies e atualizar os testes visuais dos avatares para distinguir corpo local de retrato remoto. Os valores de transform são iniciais, não aprovados. Não foram executados SDK, lint, geração de imagens ou HTML. A nota anterior de runtime intacto é histórica e está supersedida por esta implementação parcial B.


## Fechamento da integracao A+B em 13/11

As notas anteriores de A ausente, valores iniciais e SDK pendente sao historicas e estao supersedidas por `qa-integracao.md` e `snapshot-integracao-final.json`. Os 42 arquivos foram ligados a consumidores reais; as duas roupas permanecem por encontro, com tres gestos cada. Os sete portraits continuam intactos. Passaram 62/308 corpos, 11/36 isolamento, 16/79 avatares, 32/146 presenca, cinco testes CPU e lint limpo 13h10. SDK liberado ao coordenador em msg_80da6e5a1a0c; sem commit ou HTML nesta frente. Limites e tentativas anteriores permanecem registrados no QA.
