# Figurinos de Nina e Lia — 14/11/2026

Pedido: tornar Nina mais jovem no vestuário, com vestido estampado de inspiração africana e alternativa cotidiana carioca; diferenciar a roupa alternativa de Lia da combinação verde/jeans de Diana. Conferir as CGs consumidoras. O usuário autorizou a evolução e os ajustes; as escolhas abaixo são decisões de direção desta execução.

## Direção

- Nina principal: vestido jovem de alças, cintura marcada e saia levemente evasê acima do joelho, com estampa geométrica contemporânea inspirada em tecidos africanos. Paleta ocre, coral e azul-petróleo, desenho gráfico legível no traço do jogo; sandália simples. Preservar pele retinta, afro preto muito volumoso, argolas, idade, rosto e corpo aprovados. Não acrescentar adereços cerimoniais ou trocar identidade.
- Nina alternativa: regata canelada coral, short jeans de cintura alta e sandália rasteira, roupa cotidiana para o calor do Rio. Preservar proporções adultas, rosto, cabelo, pele e argolas. Mesma roupa nas três expressões.
- Lia alternativa: blusa assimétrica terracota de uma alça larga, um ombro exposto, calça de linho clara de corte amplo e sandália marrom. Preservar trança, argolas, rosto, corpo, idade e gestos; manter as três expressões. O figurino principal de cozinha e o retrato de avental permanecem adequados ao contexto.

Cada roupa terá uma base inspecionada antes das outras expressões. Nina também terá o retrato atualizado com o vestido. Conservar caminhos ativos, dimensões, alpha e escala das figuras; não alterar labels, lógica ou saves. Reutilizar `image_gen` embutida pelo runner Codex autenticado do projeto, sem API de imagens.

## Acompanhamento

- Concluído: inventário inicial e direção dos figurinos. TodoWrite não está disponível nesta sessão; este registro acompanha a execução.
- Concluído: sete imagens de Nina e três alternativas de Lia geradas, inspecionadas e aplicadas; presença e figurinos das CGs conferidos.
- Concluído: revisão independente, verificações de estrutura, 32 testes de arte, lint e 16 casos no motor.
- Concluído: inventário geral atualizado e arte integrada à main local no commit `fa4343a`, seguida do registro documental; sem push.
- Em andamento, bloqueado pelo ambiente: excluir os descartáveis próprios, conforme inventário e motivo abaixo.

## Entrega e provas

[Prévia dos três figurinos](previa-figurinos.png). São nove sprites e um retrato próprio; cada geração foi feita com `image_gen` embutida no Codex autenticado, usando as bases aprovadas antes das variantes. Não houve API de imagens, chave ou alteração da lógica do jogo.

- [Nina: produção, prompts, procedência e QA](nina/relatorio.md): seis poses e retrato; vestido e alternativa cotidianos coerentes entre expressões. O retrato único atende celular, mapa e fala remota, com o crop existente de 1254×1254.
- [Lia: produção, prompts, procedência e QA](lia/relatorio.md): três alternativas com a mesma alça/corte, trança, rosto e gestos. As três poses principais de cozinha e o retrato permanecem byte a byte iguais ao Git.
- [Revisão independente](revisao-final.md): dez ativos aprovados, sem bloqueios visuais ou estruturais. O RGB oculto em pixels transparentes foi conferido por composição sobre cinza, sem halo no resultado por alpha.
- [Verificação central](verificacao-final.json) e [cadeia de substituições](supersessoes.json): hashes antigos conferidos contra o commit-base e os manifestos anteriores; novos hashes exatos e únicos, RGBA/dimensões preservados, nove sprites com figura de 1490 px e pés a 22 px da base. Nenhum manifesto histórico foi reescrito.

### CGs

**Nenhuma CG precisou ser regenerada.** A [auditoria das 40 CGs e 12 artefatos/objetos](auditoria-cgs.md) confirmou que Nina não aparece em CG alguma. `j3` mostra Joice e a peça de Joice no manequim; não é o vestido pessoal de Nina. Lia aparece somente em `favor_jantar.png`, com camiseta vermelha e avental, que continuam adequados à etapa de cozinha. Sua alternativa é usada no retorno e na convivência, sem CG. Os 52 hashes permanecem intactos.

### Verificação

Os mesmos sete módulos de arte passaram antes e depois da troca: **32 casos**, com `RW_CGS_FINAL=1` e nenhum skip de CG. Os comandos e resultados estão em [verificacao-sdk.json](verificacao-sdk.json). Lint Ren’Py 8.5.3 limpo: [saída preservada](lint.txt).

No motor passaram **16 casos e 87 asserções**: [convivência — 7/33](convivencia-sdk.txt) e [contatos — 9/54](contatos_completos-sdk.txt). Essa rodada usa as suítes existentes, com preferência normal/ampliada, save/load e teclado. Os demais casos exibidos como skipped não foram executados. [Nina no reencontro em texto ampliado](nina-no-jogo.png) foi inspecionada pela coordenação, junto às folhas de poses e avatares. As poses de Lia foram inspecionadas em escala de folha; não houve alteração de transformação ou tela.

## Preservação e limpeza

Trabalhar no checkout atual com ownership separado. Não incluir alterações preexistentes de instruções, documentos antigos, áudio ou capturas soltas. Temporários exclusivos em `X:/dev-tmp/requirements-whisper/figurinos-nina-lia-20261114/`. Antes de excluir, preservar prompts, procedência, hashes e provas úteis; confirmar caminho resolvido e ausência de links/junctions. Não apagar a fotografia original nem qualquer alvo cuja limpeza anterior foi bloqueada. Se uma exclusão desta execução for rejeitada, registrar o caminho e não repetir por outra ferramenta. Nenhum Docker, branch ou worktree é necessário; commits pertencem à coordenação.

A exclusão desta revisão foi tentada uma única vez após o commit e rejeitada antes de iniciar pela política da ferramenta: `rejected: blocked by policy`, sem motivo mais específico. Nenhum alvo foi apagado ou repetido por outra ferramenta. Permanecem **89.972.692 bytes**: dez diretórios próprios de sessões em C: (**16.170.911 bytes**) e a raiz exclusiva acima no X: (**73.801.781 bytes**). O [inventário completo](limpeza.json) conserva caminhos, tamanhos e hashes; responsável: coordenação desta entrega, revisão em 14/11/2026. As fontes e o staging bloqueados da entrega anterior não foram tocados.

Prompts, referências, manifestos, QA, logs aprovados e uma captura útil foram preservados no Git antes da tentativa. Os saves e backups sintéticos das duas suítes foram removidos pelo `finally` do runner; nenhum processo SDK desta revisão permaneceu ativo. O diretório sintético de preferências do lint está incluído no inventário retido, sem tocar nos saves reais.

Não foram criados/removidos worktrees, branches ou recursos Docker. A conferência final mostrou apenas o checkout canônico na main. O engine Docker estava indisponível nas consultas; não foi iniciado. Espaço livre observado após o bloqueio: **C: 98,75 GiB; X: 325,36 GiB**. Alterações anteriores do usuário foram preservadas.
