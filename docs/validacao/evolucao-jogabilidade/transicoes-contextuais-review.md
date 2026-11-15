# Revisão independente — R29 transições contextuais

Escopo `22fa2ef..cd51560` na branch Terra, especialmente `4c87532` e `cd51560`; o commit documental `6d75e7d` preserva evidência da revisão anterior de títulos. Main consultada em `dd2560d9c7af1b0c7c6e19f8e0b6338cdad93498`. Revisão somente leitura, sem merge, alteração ou limpeza.

## Veredictos

- **SPEC: aprovado para R29.** O cartão estático tem contexto e fallback, as preferências são consideradas, e o complemento narrativo preserva os demais statements examinados.
- **QUALIDADE: aprovado**, com os limites de teste e integração abaixo.

## Achados

- **Critical:** nenhum.
- **Important:** nenhum identificado no lote.
- **Minor — cobertura da matriz de meios:** `cartao_contexto_meios_periodos` testa 18 combinações e verifica a existência de displayable, texto e ausência de `DynamicDisplayable`; isso não prova sozinho que cada uma selecionou a arte semanticamente correta, pois o fallback do mapa também satisfaz a presença. A seleção e caminhos são cobertos separadamente por `cenario_transicao`, regressões e capturas representativas; manter verificação visual dos demais percursos na integração.
- **Minor — janela automática:** o teste do complemento observa os `with` explícitos de entrada e chegada e não certifica que a abertura automática da caixa de fala esteja sem sua própria dissolução. O autor declarou esse limite; não equivale a um fade explícito de deslocamento persistente.

## Evidências

- `im_transicao(cartao=True)` usa `im_transicao_fundo` em camada estática, painel e texto sensível à preferência de fonte, timer e proteção anteriores. Fundo ausente ou não carregável usa a base do mapa. Com transições ligadas e movimento reduzido, o fundo fica sem zoom e o horário é texto fixo; com movimento normal permanece o zoom e relógio dinâmico. A ausência de `DynamicDisplayable` testada ajuda a verificar o relógio, enquanto o ramo estático do código também não aplica o transform de zoom.
- A variante passa a ser preparada no dono do segmento para cartão e transição normal, antes da tela, uma vez por dicionário de segmento, com guarda `_variante_aplicada`; a previsão não seleciona e skip mantém a condição anterior. O diff não adiciona pagamento nem altera chamadas de início/fim de áudio. O autor relata testes de save/load nos três modos (3 casos/9 asserções), rollback da variante (1/4), previsão (1/1), skip (2/6), custos de 16 trajetos (16/160), entrada das três rotas (3/24), mute (2/4), proteção de entrada e sábado sem arte (4/40). As notações são casos/asserções, não taxas de sucesso fracionárias; não houve audição humana.
- O diff de `game/story` tem apenas linhas `with` nos 14 arquivos autorizados: fade/dissolve original quando `im_animacoes_ligadas()` é verdadeiro e `None` em movimento reduzido ou transições desligadas. Diálogos, IDs, cues, custos e calendário de sábado não mudam nesse diff. O teste dirigido relatado cobre três cenas por três modos (9 casos/54 asserções), relógio, energia, minutos e ausência do chip; não substitui percurso das 14 cenas em todos os modos.
- Examinei `antes_cartao.jpg`, `onibus_estatico.jpg`, `onibus_noite_maior.jpg`, `mapa_fallback_maior.jpg` e as três capturas narrativas selecionadas, em `docs/validacao/evolucao-jogabilidade/terra/transicoes-r29/`. Mostram evolução do cartão escuro para ônibus ou mapa contextual, painel legível e cenas das três rotas sem chip indevido nesses instantes. As 11 cópias JPEG conferem com seus hashes no manifesto; há 27 PNGs em `terra-r29-20261115/final` e 9 em `narrativas-estado-real`. Quantidade de capturas não comprova individualmente movimento, duração ou áudio.
- O relatório registra RED 18/18 para imagem e 1/1 para relógio, GREEN 18/54 e 1/2; para cenas, RED com 3 casos reduzidos falhando e GREEN 9/54 após restauração. Lint final relatado sem diagnósticos; `git diff --check 22fa2ef cd51560` não apontou problemas. Não repeti suítes ou ouvi áudio nesta revisão.

## Interface com a main e limites

A prévia somente leitura `git merge-tree 22fa2ef dd2560d cd51560` não apresentou marcadores de conflito textual. A main modifica HUD, inventário e dispositivos em arquivos diferentes dos ramos de cartão, portanto não há conflito textual concreto identificado; isso não prova ausência de sobreposição de overlays R30 durante o cartão nem equivalência de estado após integração. Executar os testes conjuntos e conferir HUD/overlays e ritmo na versão integrada. O antes capturou somente `mapa_screen.rpy` anterior com restante atual, não uma build histórica completa; não houve campanha integral ou aprovação humana.
