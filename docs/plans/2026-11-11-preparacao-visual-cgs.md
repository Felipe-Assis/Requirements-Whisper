# Preparação visual das cenas e das CGs

> Workers: executar por tarefas independentes, com revisão e verificação antes da integração.

**Objetivo:** consolidar a apresentação das cenas, os figurinos e as CGs, atualizando seletivamente os acabamentos dos fundos antigos sem perder a estrutura nem as interações existentes.

**Arquitetura:** manter os labels, escolhas e estado dos favores. Usar fundos, animais e figurinos reais nas cenas correspondentes, com transformações e limpeza explícita de imagens. Os 14 ganchos das CGs já existem; os 17 PNGs foram entregues e passam por validação. A revisão dos fundos precede o fechamento artístico das CGs afetadas.

**Tecnologia:** Ren’Py 8.5.3, arte PNG existente, testes SDK e catálogo HTML local.

**Especificação:** `docs/design/cgs-cenas-importantes.md` e `docs/design/cgs-momentos-auditoria.md`.

## Restrições

- Base única: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`.
- Preservar os arquivos preexistentes e a frente separada de áudio.
- Não mudar custo, acesso, decisão, recompensa ou ordem das histórias para encaixar uma imagem.
- Não usar outro objeto ou personagem como alias; não apagar referências anteriores.
- Não inserir a composição editorial de Joice com Emily como acontecimento do roteiro.
- Temporários no X:, sem executar o SDK simultaneamente em duas frentes.

## Revisão de risco

Animais não podem cobrir texto, personagem ou portas; saída antecipada e recusa não podem deixar sprites na cena seguinte. O jardim precisa respeitar hora/clima e a roupa de Joice. Os fundos de praça/campus não podem mudar a localização lógica nem cobrar viagem. A roupa da apresentação não pode antecipar resultado do concurso. Fonte maior e movimento reduzido devem continuar legíveis.

## Acompanhamento

1. Concluído: preparação visual e revisão do coordenador de jardim/gato e Pingo. A captura final de Pingo mostra Centro Pontes corretamente; o rótulo antigo era um erro de preparação do teste, não de navegação real.
2. Concluído quanto à produção: 17 CGs entregues com manifestos, versões anteriores e prévias de diálogo; três gestos extras de Joice entregues e aprovados na prancha. Os 14 ganchos estão implementados. Isso não equivale à aprovação final da arte no motor.
3. Concluído: seleção e dependências revistas; consultório e quarto escolhidos. Regra de três gestos em cenas alcançáveis fechada para 77 pares, incluindo confirmação visual do positivo de passeio após retirar a CG. Os novos looks não substituem as roupas dos favores.
4. Concluído: quatro fundos nativos aplicados, com originais, hashes e geometria preservados. As versões dia/noite do consultório e manhã/noite do quarto foram comparadas e testadas com objetos e personagem. Escritórios compartilhados continuam como proposta posterior.
5. Concluído nesta onda: S6 alinhada ao consultório; J3 e J5 campus revisadas; T1 mantida após comparação com o quarto. Rodada SDK e capturas dos fundos aprovadas nos casos registrados em `docs/validacao/entrega-cenas-1.7.0.md`. Áudio contextual existente mantido; sem nova trilha exclusiva por CG.
6. Concluído: implementação e documentação na main local, catálogo regenerado sobre `6abab77`, pacote 1.7.0-cenas gerado e conferido (2.172 arquivos de jogo iguais ao checkout), 515 verificações de preservação e 63 arquivos do autor intactos. O atlas final foi aberto no Firefox. A main também contém a entrega de áudio de outra sessão. Novos momentos de CG e escritórios compartilhados ficam planejados para outra onda; não são pendências desta entrega.

### Frentes paralelas e limites de edição

| Frente | Responsabilidade | Dependência |
| --- | --- | --- |
| Arte de fundos | Seleção, acabamento, materiais e mapa fundo → CG; depois produção por sala sem sobrepor propriedade | Seleção e piloto antes de ampliar |
| CGs e lógica | Corrigir J2 e os gestos de passeio, composição de C1, restauração, transições e testes | QA artístico final aguarda fundos afetados |
| Figurinos | Auditar os 77 pares por cena e jornada, incluindo looks novos de Joice | Aguardar correção de 09_foto_joice pelo dono desse arquivo |
| Interações dos interiores | Levantar coordenadas, portas, objetos e variantes que não podem mudar | Leitura paralela; não editar runtime ou arte |
| HTMLs | Corrigir estados, links e layout; documentar propostas, geração, integração e evidência separadamente | Receber cada entrega; não aguardar o fim para corrigir inconsistências |
| Coordenador | Revisão visual, decisões, conflitos, preservação e integração | Uma única reserva de SDK; demais atividades independentes em paralelo |

O SDK fica reservado por uma frente até liberação explícita. Não iniciar uma segunda execução porque o processo sumiu momentaneamente entre suítes. Testes Python e revisão de arte/documentos podem ocorrer durante a reserva.

Por pedido explícito do usuário, o worker `ctx_42dea8989ac6` tem ownership dos HTMLs principal, favores e navegação, sua auditoria e documentação geral. Deve atualizar os estados ao receber arte, hooks e evidências, preservando a diferença entre a entrega 1.6.0-cidade e a nova onda ainda em produção. O coordenador não editará esses HTMLs simultaneamente.

## Coordenação de áudio

O usuário autorizou contato com a sessão **Pesquisar geração local de áudio**. Identificada pelo thread `01a1ca10-075e-7830-bfd8-434a557e72f1`; a mensagem Orca `msg_91c46c56ed94` foi entregue à caixa do terminal ativo. Resposta/aceite de ownership ainda pendentes. A mensagem sugere que essa frente produza `docs/design/cgs-audio-cues.md` e, se necessário, dados/recursos de áudio próprios; esta frente não editará seus arquivos de som ou ferramentas sem combinar.

Usar trilha e ambiência existentes quando servirem à cena, com pausas e efeitos pontuais onde forem relevantes. Não interromper música a cada imagem nem usar efeito de conquista para todo encontro. Som respeita volumes, mudo e contexto; fade visual respeita movimento reduzido. Conquistas dependem dos eventos reais do roteiro. A ficha de produção descreve a intenção sonora, mas não inventa caminhos de áudio ainda inexistentes.

## Divisão dos arquivos

Critério complementar explícito: as três variações de cada par personagem/roupa devem aparecer em cenas alcançáveis do jogo. Existência do PNG, registro de atributo ou presença no HTML não bastam. A auditoria deve registrar arte, resolução de atributo e uso por label/condição separadamente, com evidência no motor. Os 75 pares ativos com arte mínima não estão automaticamente aprovados quanto ao uso. Os looks de praia e casual preto da Joice precisam de três gestos e ativação contextual, sem trocar as roupas das CGs já planejadas. Não inserir mudanças de pose sem motivo na fala apenas para atingir contagem.

Worker de runtime: cenas de Joice e favores relacionadas, dados visuais estritamente necessários, teste SDK próprio e relatório de preparação visual. Não tocar HUD, áudio ou HTMLs.

Worker de direção: somente `docs/design/cgs-producao-onda1.md`, a partir das cenas reais e referências existentes. Não tocar runtime ou gerar imagens.

Coordenador: revisão, catálogo, contratos, commits e registro da entrega.
