# Blueprint para expansão e variação

Uma campanha combina uma cadeia narrativa, um registro de rota, decisões de aprendizagem, uma oficina observável e uma agenda espacial. Os sistemas compartilhados fornecem mochila, notebook, chat, energia, cidade, favores e apresentação. A forma mais simples de variar o jogo é trocar conteúdo nesses pontos existentes, mantendo claro quem lê e quem altera cada estado.

## Fontes de cada responsabilidade

| Parte a variar | Onde começa | Contrato a preservar |
|---|---|---|
| Ordem da campanha | [script.rpy](../../game/script.rpy) e cadeias de rota | Labels chamados e retornos; não depender da ordenação das pastas |
| Equipe e identidade de produto | [routes.rpy](../../game/data/routes.rpy), [character_names.rpy](../../game/data/character_names.rpy) | ID técnico separado do nome apresentado |
| Registros, decisões e exercícios | [learning.rpy](../../game/logic/learning.rpy), dados de estado da rota e cenas | Primeira tentativa não é sobrescrita pela correção |
| Bancada e entrega | `oficina_*.rpy`, [entrega_projeto.rpy](../../game/logic/entrega_projeto.rpy), [avaliacao_projeto.rpy](../../game/logic/avaliacao_projeto.rpy) | Configuração, revisão, evidência, ensaio e publicação separados |
| Tempo livre | `data/intermissoes_<rota>.rpy`, [intermissao.rpy](../../game/logic/intermissao.rpy) | Custos e agenda determinam elegibilidade; apresentação não concede ação |
| Nova sala ou prédio | [mapa_cidade.rpy](../../game/data/mapa_cidade.rpy), POIs e estados de portas | Lugar ≠ sala; horário, acesso e motivo de bloqueio explícitos |
| Contato | Character, nomes, flags, amizade, `AMIGOS_DATA` e ordem de contatos | Desbloqueio ≠ disponibilidade; contexto compartilhado por contato |
| Favor | [favores.rpy](../../game/data/favores.rpy), etapas, mundo e história | Aceite, conclusão, posse e retorno são eventos diferentes |
| Sprite, roupa e CG | Declarações `image`, atributos completos e `CGS` | Não trocar identidade ou roupa ao mudar expressão; restaurar cena |
| Música e efeitos | JSONs de áudio, cues e direção contextual | Não tocar efeitos por mera consulta de estado; limpar contexto na saída |

## Ficha mínima de uma história

Cada história precisa de uma ficha em [roteiros/](../roteiros/README.md) que diga: papel no arco, acesso, semana, local, participantes, gatilho de entrada, labels, alternativas, estado alterado, custo, resultado e retorno. Liste cenários, figurino, CG, objeto, artefato e direção de som que realmente participam. Se a recompensa depender de consentimento, posse ou devolução, escreva essa condição na ficha.

Uma expansão não exige uma abstração nova para cada caso. Reaproveite o mutador de amizade, o registro de etapas, as tabelas de mapa e a consulta do notebook. Crie regra própria quando o comportamento concreto exigir, como inscrições e rodadas da Copa; documente como ela devolve o controle à cidade.

## Persistência e continuidade

O Ren'Py usa um `store` global. `default` é salvo; labels podem estar na pilha de uma partida. Preserve seus nomes em atualizações compatíveis. Renomear arquivos é diferente de renomear identificadores. Campos novos precisam de valores iniciais e leitura segura de saves que não os possuíam. Não transforme atributos transitórios de transporte ou callbacks em fatos da história.

As tabelas de conteúdo dependem da ordem de `init`. A rota precisa existir antes de receber suas intermissões, o mapa antes de receber lugares adicionais e nomes antes de entrarem nos dados. Reaproveite as prioridades dos arquivos vizinhos. Ao mexer em dados já salvos, confira o [procedimento de teste com uma versão anterior](../validacao/compatibilidade-saves.md) e os [cuidados com compilados e perfis](../APRENDIZADOS.md).

No replay, conserve o reinício completo para limpar `default`. Em rollback, escolhas, posse e conclusão precisam voltar juntas. Os favores substituem registros por cópias para preservar snapshots; não introduza mutações silenciosas que sobrevivam indevidamente ao desfazer.

## Validação proporcional ao que muda

Mudança de roteiro exige lint, referências resolvidas e percurso dos gatilhos e retornos. Uma nova escolha precisa de estado inicial e consequência demonstrável, incluindo recusa e repetição. Uma oficina deve distinguir falha, evidência antiga e correção; uma narrativa de amizade não pode aprovar o projeto por tabela.

Um recurso visual deve ser visto sobre seu fundo real com HUD, diálogo e texto maior; teste também a variante de luz usada. Áudio deve ser ouvido durante as transições, não só aberto no player. Save/load e rollback são especialmente relevantes em escolhas, empréstimos, entrega e chat.

Atualize a ficha da história, as matrizes e o atlas com o novo conteúdo. `tools/build_full_catalog.py` atualiza o inventário do HTML. A cobertura de código serve para localizar o que conferir; a [matriz de balanceamento](balanceamento.md) ajuda a comparar partes equivalentes. Registre resultados de teste em `docs/validacao/`, mantendo o guia expositivo livre de relatos de rodada e aprovação.
