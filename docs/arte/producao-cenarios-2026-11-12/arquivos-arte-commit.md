# Seleção de arte para commit — 12/11/2026

Lista em `arquivos-arte-commit.json`, gerada do `git status --porcelain=v1 -uall -z`, com caminhos exatos, status, tamanho, SHA-256, motivo e manifesto/referências. Nenhum stage, commit, SDK, alteração de runtime, HTML ou asset foi realizado. Apenas esta lista e este relatório foram criados.

## Resultado

| Categoria selecionada | Arquivos |
|---|---:|
| Imagens finais em `game/images/` | 141 |
| Backups de originais/revisões anteriores | 87 |
| Evidências visuais duráveis | 139 |
| Manifestos, direção, proveniência e QA documental | 155 |
| Total em `files` | 522 |

O JSON lista também estes dois documentos em `self_documents`, separados para evitar hash autorreferente. São 524 caminhos se o coordenador incluir ambos. **Não executar add de diretório inteiro**: usar somente os caminhos selecionados depois de revalidar hashes e reconciliar listas do integrador/documentador. Um caminho selecionado indica pertinência e rastreabilidade, não aceite artístico, runtime aprovado ou autoria exclusiva de todo o conteúdo.

Todos os 141 arquivos de imagem têm nome e hash corrente encontrados em pelo menos um manifesto de produção, desconsiderando agregadores de inventário/revisão para essa prova. Não foram encontradas imagens alteradas/novas sem essa associação. A busca de referências explícitas `game/images/...` nos manifestos de produção não encontrou alvo ausente. Referências externas ao gerador não são tratadas como arquivos a commitar; originais no repositório preservam a proveniência.

## Preservação do autor e exclusões

O snapshot `X:/dev-tmp/requirements-whisper/continuidade-qa/main-estado-autor.json` contém 63 caminhos. Todos foram excluídos antes da seleção, independentemente do status atual. Conferência contra os hashes do snapshot: **zero divergências**, incluindo ausência dos arquivos que já constavam apagados. Nenhuma imagem de `game/images/` pertence a esses 63 caminhos.

O campo `excluded` enumera 339 entradas do estado Git que não fazem parte desta seleção: arquivos do autor, runtime/testes/ferramentas/HTML de outros donos, áudio e registros específicos do integrador de áudio, além dos 106 logs intermediários em `qa-arquivo-runtime/`. Estes logs históricos não foram apagados; sua eventual preservação pertence à lista de QA do coordenador. O relatório sonoro desta frente permanece documento, não implica incluir assets de áudio. Os oito arquivos técnicos da correção sonora e respectivas evidências têm lista própria no manifesto de áudio.

Não foram incluídos temporários de X:, fontes nativas externas em `.codex/generated_images`, capturas soltas na raiz do repositório, arquivos descartados ou pastas de testes pessoais. Nenhuma evidência visual selecionada é cópia byte a byte de uma imagem final selecionada. Backups intencionais podem compartilhar bytes entre revisões históricas: não são descartes gerados e foram conservados com motivo de proveniência.

Dois pares de capturas têm bytes idênticos entre si e foram mantidos porque representam verificações distintas, não fontes nativas redundantes: `vida9-celina_preparo_conferir.png`/`vida9-celina_save_restaurado.png` (restauração), e `campus_apoio_False.png`/`campus_apoio_True.png` (configuração de interface). A igualdade não prova que os testes sejam redundantes nem autoriza apagar suas referências. Há 13 capturas históricas no diretório durável de evidências sem referência por basename nos documentos raiz examinados; foram mantidas como histórico de composição, sem apresentá-las como aceite atual. O JSON permite ao coordenador conferir `referenced_by` vazio e decidir retenção documental.

## Limites e uso seguro da lista

O checkout é compartilhado e a leitura não é uma transação atômica. O JSON registra instante UTC, HEAD e hash do snapshot autoral. Revalidar cada SHA-256 imediatamente antes de stage; divergência pede revisão do dono, não sobrescrita. Os 141 hashes atuais foram associados aos manifestos, mas isso não reabre ou substitui a inspeção artística feita pelos produtores.

A seleção inclui documentos/evidências da rodada de cenários e da auditoria de conteúdo; HTML/JS/CSS do catálogo e documentos externos a esses diretórios permanecem na lista do documentador. Runtime/data/story/testes pertencem ao integrador. Arquivos compartilhados já modificados pelo autor foram excluídos integralmente, mesmo que a rodada também tenha mexido neles: o coordenador deve revisar hunks por sua lista própria, nunca por esta seleção de arte.

Não foi detectado faltante que bloqueie a seleção de arte neste snapshot. Ainda cabe ao coordenador estabilizar runtime, reconciliar sobreposições de documentos entre listas, escolher retenção dos logs históricos e executar o commit seletivo. Nenhum arquivo foi movido ou removido nesta tarefa.
