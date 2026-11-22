# Demonstrações visuais · cadernos e plano de implementação

> Na implementação, use a skill de desenvolvimento com subagentes para executar os pacotes abaixo. Cada pacote tem um responsável, um ponto de integração e uma verificação de saída.

**Objetivo.** Dar ao jogador algo para observar, experimentar ou decidir nos trechos em que hoje a conversa explica o que aconteceu. O recurso visual precisa fazer sentido na cena e dar ao jogador uma razão para olhar.

**Como entra no jogo.** Manter a narrativa e o estado no Ren’Py. Reaproveitar a bancada, os artefatos e a projeção onde já entregam boa parte do efeito. Usar ilustração e atuação para colocar esses recursos nas mãos do elenco. O primeiro recorte de cada pacote cabe em uma cena e em seu retorno.

**Base e ferramentas.** Ren’Py 8.5.3, arte original do jogo e validação em desktop e no navegador móvel. O trabalho parte do [mapa das campanhas e dos 15 favores](../2026-11-22-demonstracoes-visuais-em-cena.md) e do [guia de arte](../../guia/arte.md).

A [primeira leva de implementação](execucao-primeira-leva.md) reúne os despachos, os pilotos de objetos e a correção de rolagem por toque.

As [levas seguintes](execucao-demais-levas.md) acompanham as novas interações, a revisão de paletas, as ilustrações e o fechamento do guia.

## Cadernos para produção

| Caderno | O que o executor encontra |
| --- | --- |
| [Campanhas e atuação](campanhas-e-atuacao.md) | Enquadramento, estado que aparece na tela, batidas de fala, expressões e prompts para Saúde, Compasso e GranaGo. |
| [Quadros e Kanban](quadros-e-kanban.md) | Planejamento manipulável, resposta de Bia, reaparição no coworking e variações de quadro projetado. |
| [Escolhas e favores](escolhas-e-favores.md) | Duas páginas clicáveis do Sérgio, correções de Prova e Campus Avesso, consequências na cidade e repertório para os 15 favores. |
| [Cinema e projeção](cinema-e-projecao.md) | Tratamento dos quadros existentes, composição de luz, cena de cabine e [simulação comparativa](cinema-comparacao-de-cor.png). |
| [Repertório de interações](repertorio-de-interacoes.md) | Alternativas ao formato de três respostas, quando aplicar cada uma e como testar se valeu inserir uma interação. |

## Acordos entre frentes

- **A cena tem uma ação.** Um cartão muda de lugar, uma fila responde, a foto continua na pasta ou a projeção apaga. Planejar o momento da imagem junto da fala. Definir qual frase fica, qual pode sair e para onde vai o foco quando a cena retoma.
- **Prévia, ação e prova têm nomes distintos.** Prévia é reversível. A escolha confirma na mecânica proprietária. Se a história separa escolha de formato, aprovação e publicação, manter as três etapas. Um teste observado ou uma publicação só aparecem quando o jogo já registrou o fato. Permitir explorar livremente quando a interação é só de leitura.
- **Conteúdo dinâmico fica no Ren’Py.** Texto em português, números, rótulos, foco, estados e botões são nativos. Ilustração pode trazer mãos, moldura, objetos, luz e textura. Antes de gerar um sprite, testar a expressão ou pose existente com o novo enquadramento. Observar tamanho aparente, encaixe, figurino, lado da luz e expressão no quadro anterior e no seguinte.
- **Começar pela composição com arte existente.** Procurar a necessidade concreta de um novo bitmap no protótipo. Se faltar uma moldura ou um elemento de cena, passar o prompt do caderno ao Codex com a referência local e o tamanho útil. Guardar só a variante escolhida e documentar o que ela substitui ou reaproveita.
- **Toque é caminho principal.** Hotspot e arraste têm equivalente por botão e teclado. A tela estreita pode empilhar. Texto maior mantém ação principal e saída acessíveis. Movimento reduzido preserva a mesma informação e ordem de navegação. No desktop e no iframe, conferir retorno de foco, avanço rápido, recusa, retomada e carregamento.
- **Saves já existentes conservam o percurso.** Quando trocar uma tela de um `call` já publicado, preservar o ponto de retorno e o significado de `_return`. Nenhuma leitura de tela altera pontos, agenda, custo, concessão, consentimento ou conquista. Uma confirmação deve acionar uma única vez a transição de estado existente.

## Sequência de execução

O Orca pode iniciar **CIN**, **ESC**, **QAD** e **ROT** em paralelo. Cada frente trabalha em seu recorte. **INT** começa quando chegarem capturas, resultados e decisões sobre arte. Os cadernos identificam regiões compartilhadas que o integrador deve conferir.

| ID | Entrega que pode ser testada jogando | Responsável previsto | Limite do primeiro recorte |
| --- | --- | --- | --- |
| CIN | Projeção com cor e legenda ajustadas, seguida de teste A/B do halo | Claude Code Opus 5.5 `high` para direção e UI. GPT-6.2 Sol para executar a matriz de regressão após o patch. | Tela comum de cinema e testes do fluxo. A cabine opcional tem avaliação própria. |
| ESC | Duas páginas selecionáveis no Catálogo e reflexo visível na volta | Claude Code Opus 5.5 `high` na UI. GPT-6.2 Astra para verificar dados, estados de retorno e saves. | Piloto do Catálogo. Prova e Campus Avesso entram como correções separadas, com testes próprios. |
| QAD | Montagem do plano de duas vagas dentro do Kanban e resposta causal de Bia | Claude Code Opus 5.5 `high` na tela e na apresentação. GPT-6.2 Astra na atividade, conquista e persistência. | Só a entrada `st_plano` no piloto. A tela de Saúde ou Compasso passa a usar o formato quando houver justificativa própria. |
| ROT | Um antes/depois verificável no notebook da Saúde, seguido de outro no monitor do Compasso | GPT-6.2 Astra para integrar leitura de estado e bancada. Claude Code Opus 5.5 para direção e revisão visual. | Começar pelo notebook da Saúde. O Compasso reaproveita apenas a solução que funcionar em ambos. |
| IMG | Moldura, mão ou objeto solicitado por um protótipo | Codex com a skill ImageGen para bitmap. Claude Code Opus 5.5 para conferir a continuidade em cena. | Uma encomenda por peça necessária, com caminho do arquivo, referência e critérios de aceitação definidos no caderno. |
| INT | Verificação cruzada, aprovação visual e integração local | GPT-6.2 Astra para integração, Claude Code Opus 5.5 para revisar tela, leitura e atuação. GPT-6.2 Sol para checagens pontuais já definidas. | Conservar no relatório resultados, atalhos do percurso e bugs ainda reproduzíveis. |

**Como despachar.** Passar ao worker o ID, o caderno, o recorte, os arquivos que pode editar e as condições de saída. Usar worktrees diferentes se os patches correrem em paralelo. QAD concentra as mudanças na atividade comum de planejamento. ESC concentra as mudanças em folhas de favor. CIN concentra a tela de cinema. Quando ROT e QAD precisarem tocar o mesmo arquivo de projeção, um implementa o trecho usado pelos dois e o outro passa a depender desse resultado. Confirmar o modelo nos metadados e registrar substituições no relatório.

A primeira rodada gera protótipos independentes. Só abrir uma tarefa de ImageGen quando houver uma lacuna no protótipo. A tarefa declara qual imagem receberá a peça, quem aprova a continuidade e como o integrador confere o encaixe. Se uma frente já puder ser integrada com a arte do jogo, ela pode seguir enquanto outra espera por uma imagem.

Uma rodada de implementação começa com `orca orchestration run-create --environment local` e o objetivo da leva. Registrar os IDs de tarefa e despacho ao abrir os workers com `orca orchestration worker-start`, passando o agente, modelo, esforço, contexto e o briefing pelo `--spec-file`. O coordenador usa o relatório do worker para conferir o comportamento e decide se cabe revisão visual, correção técnica ou integração. A tabela acima é a atribuição prevista para essa rodada.

Quando um caderno apresentar mais de um piloto, a coluna **Limite do primeiro recorte** define o que despachar agora. No Campus Avesso, acertar a origem e a exibição das fotos antes de testar a mesa de montagem. Na Prova, separar a troca de folhas da questão jogável. No cinema, só a comparação de cor e luz é necessária para avaliar a projeção. A cabine é caso independente.

No Kanban, o post-it da Bia pode repetir o que a personagem já contou na entrevista. Ele faz parte da cena e é livre para consulta. Indicar quais cartões resolvem o problema continua sendo **Ver uma orientação**, com o registro de apoio que o jogo já usa. Na revisão aberta após a resposta da Bia, começar pelo plano que o jogador acabou de conferir e permitir que ele troque um único cartão. A retomada vale para esse retorno da Startup.

No cinema, fazer a comparação de cor e legenda com os fundos e fluxos atuais. Medir a luz a partir dessa base. Mudanças de público, cobrança, recorte escolhido pelo jogador e ritmo de entrada são decisões separadas do filtro.

### Etapas para cada pacote

1. Fixar um percurso curto e capturar a versão atual. Registrar o resultado do jogo que deve continuar igual e indicar a fala cujo efeito será demonstrado.
2. Prototipar a nova ação com texto e assets existentes. Em movimento reduzido e em tela estreita, conferir que a pessoa vê a diferença antes de interagir e entende a consequência depois.
3. Ligar a ação à mecânica proprietária. Cobrir confirmação, desistência, reabertura, rollback e save antigo. Se for só observação, validar que abrir e fechar a tela duas vezes produz o mesmo estado.
4. Inserir apenas a arte necessária e rever o diálogo no contexto completo. Entregar uma captura de entrada, outra de resposta e outra do reencontro ou da volta ao diálogo.
5. Revisar com alguém que ainda não conhece a cena. Pedir que descreva o que tentou, o que mudou e o que ficou pendente. Registrar onde hesitou, o que precisou reler e como fechou a tela.
6. Rodar o lint do SDK, os testes Ren’Py do recorte e a validação móvel do fluxo afetado. Revisar o patch, integrar na `main` local e conferir o estado das worktrees.

### Cenários que a integração precisa reproduzir

| Pacote | Percursos mínimos para rodar |
| --- | --- |
| CIN | Recusar a sessão, interromper no meio, concluir um filme e assistir ao curta. Conferir retorno visual, áudio e custo uma vez em cada fluxo. Capturar quadro escuro, claro e a cena quente da Rita. [Testes de cinema](../../../game/tests/cinema_localidades.rpy) |
| ESC | Confirmar cada layout do catálogo e revisitar. Abrir a comparação e cancelar. Guardar rascunho e confirmar que a página continua como estava. Revisar a folha em branco e os estados de retorno dos dois favores corrigidos. [Catálogo](../../../game/tests/evolucao_favores_11_15.rpy) · [Prova](../../../game/tests/evolucao_favores_01_05.rpy) · [Campus Avesso](../../../game/tests/evolucao_favores_06_10.rpy) |
| QAD | Experimentar zero, um e dois itens necessários, lotar as duas vagas, trocar a dupla antes da conferência e revisar depois. Conferir primeira cobertura, conquista, agenda, painel de consulta e saves do planejamento comum. [Atividade compartilhada](../../../game/tests/atividades.rpy) |
| ROT | Na Saúde, executar as duas cópias e abrir o notebook antes e depois da evidência existir. No Compasso, abrir a fila antes da mudança e após confirmação ou pausa. Conferir persistência da entrega e o que uma evidência antiga ainda pode mostrar. [Saúde](../../../game/tests/evolucao_saude.rpy) · [Compasso](../../../game/tests/evolucao_corporativo.rpy) |

Além dos testes de estado, cada pacote precisa registrar o foco e a legibilidade com texto ampliado, toque e teclado. O teste Web atual serve como referência para usar iframe e perfis do Chromium. Ele cobre a digitação de candidatura. Exercitar as novas telas no navegador exige um percurso próprio. Anotar se a evidência veio de emulação ou de aparelho. [Teste de toque existente](../../../tools/verificar-toque-web.cjs) · [Como servir o build](../../validacao/revisao-jogo-2026-11-19/implementacao.md#L85)

### Prompt de despacho para o Codex

```text
Execute apenas o pacote [ID] do plano de demonstrações visuais.
Leia o README desta pasta e [caderno]. Use o percurso e as cenas indicadas.
Antes de editar, reproduza a versão base e confira os nomes dos símbolos no checkout.
Trabalhe nos arquivos de seu recorte. Use dados e regras existentes como fonte da UI.
Se a ação for uma prévia, deixe todas as tentativas reversíveis até confirmar.
Se um prompt de bitmap está marcado como opcional, primeiro teste com arte existente.
Use a skill ImageGen apenas para a peça aprovada, com a referência do caderno.
Mostre entrada, ação, resposta, volta ao diálogo e retorno posterior quando houver.
Rode os testes do recorte. Registre lint, save/rollback e evidência de foco e toque.
Informe modelo efetivo, arquivos tocados, mudanças no estado da partida e limitações.
```

### Prompt de revisão visual para o Claude Code

```text
Revise o pacote [ID] no caderno correspondente. Leia o guia de arte e abra
as referências locais, a captura anterior e as capturas do protótipo na
entrada, durante a ação e no retorno. Comece com a captura em tela pequena.
Em cada quadro, diga o que chama atenção primeiro, se o alvo parece clicável
e como a reação do personagem confirma ou muda a leitura. Confira a pose
e o figurino nas cenas vizinhas. No cinema, compare cor isolada e cor com halo.
Marque diferenças de estado que ficariam ambíguas sem cor, som ou animação.
Cite o arquivo ou a captura de cada problema. Aponte o ajuste mínimo e indique
se a arte existente atende ou se vale executar um prompt de bitmap do caderno.
```

## Registro desta preparação

Os quatro cadernos foram despachados para Claude Code Opus 5.5 com esforço `high` no Orca. A consolidação e o plano de implementação foram preparados no Codex. Os prompts documentam a etapa seguinte e podem ser usados por pacote.
