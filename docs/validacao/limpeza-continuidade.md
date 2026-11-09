# Temporários e preservação — continuidade

O destino do jogo é `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`, branch main. O donor `X:/dev-tmp/requirements-whisper/campanha-completa/worktree` e os demais trabalhos anteriores foram preservados. Nenhum recurso Docker foi criado ou removido nesta revisão.

As 63 alterações anteriores da pasta principal foram registradas por hash antes da integração e permaneceram intactas após o primeiro merge. Os compilados existentes no canônico foram preservados e usados pelo SDK para manter identificadores de fala.

## Remoções bloqueadas automaticamente

A ferramenta rejeitou as operações abaixo como `blocked by policy`. Não foi fornecida uma razão mais específica; não se tentou contornar o bloqueio por outra ferramenta. Os caminhos ficam registrados para limpeza posterior autorizada:

- `X:/dev-tmp/Requirements-Whisper/evolucao-mundo`
- `X:/dev-tmp/requirements-whisper/continuidade-visual-qa`
- `X:/dev-tmp/requirements-whisper/interiores-review`
- `X:/dev-tmp/requirements-whisper/continuidade-compat-base`
- `C:/Users/Felipe/AppData/Roaming/RenPy/backups/continuidade-compat-base`
- `X:/dev-tmp/requirements-whisper/atlas-final`
- `X:/dev-tmp/requirements-whisper/continuidade-qa` (3.871 arquivos, aproximadamente 1,6 GB na conferência anterior à tentativa final)
- `C:/Users/Felipe/AppData/Roaming/RenPy/backups/continuidade-visual`

O worktree de compatibilidade ficou sem alterações rastreadas. As evidências necessárias do teste foram copiadas para `docs/validacao/evidencias-compatibilidade`; saves binários, perfis e chaves de assinatura não entram no repositório.

## Entrega mantida intencionalmente

`X:/dev-tmp/requirements-whisper/entregas/1.4-campus` guarda o ZIP, seu SHA256 e o jogo extraído para teste pelo autor. Essa pasta é uma entrega, não sobra descartável. O encerramento do worktree principal e dos demais temporários próprios é registrado ao final da integração.

## Encerramento da integração

O worktree `X:/dev-tmp/requirements-whisper/continuidade-visual` foi removido com `git worktree remove`, depois de confirmar status limpo e HEAD `f334b24` contido na main. A branch local `continuidade-visual` foi apagada com `git branch -d` e os registros foram podados com `git worktree prune`.

A conferência após os merges preservou as 63 alterações anteriores do autor. Não foram removidos o donor, o worktree de compatibilidade bloqueado, saves do autor ou backups da pasta canônica. SDK e executável usados nos testes foram encerrados. O script do build removeu seu próprio diretório de staging após gerar a entrega.

A última tentativa de apagar `continuidade-qa` e o backup de `continuidade-visual` foi rejeitada antes da execução do PowerShell. Ambos permaneceram. A limpeza do atlas também permanece limitada pelo bloqueio já registrado; a QA final reutiliza esse diretório, sem criar uma coleção de ambientes novos.
