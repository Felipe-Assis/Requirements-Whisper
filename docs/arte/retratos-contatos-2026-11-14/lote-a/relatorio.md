# Retratos — lote A

Oito retratos próprios entregues: Rafa, Sônia, Seu Ivo, Dona Célia, Joana, Rayane, Ítalo e Helena Duarte. Sete arquivos são novos; o retrato antigo de Rafa foi substituído pela identidade atual de cabelo preto. Os destinos exatos estão em [alvos.json](alvos.json).

Cada imagem foi gerada com `image_gen` embutida pelo runner Codex autenticado do projeto, sem API de imagens ou chave. Os oito sources e as duas referências de estilo foram vistos antes da geração. Cada saída foi inspecionada individualmente e depois nas folhas [de retratos](qa-retratos.png) e [em 140/96 px](qa-140-96.png), sobre cinza para conferir o alpha. Nenhuma saída precisou de nova tentativa.

## Resultado visual

Todos mostram cabeça e ombros em close, com rosto legível, sem cintura, pernas, mãos ou objetos. A expressão, o tom de pele, o penteado, a roupa e os acessórios reconhecíveis dos sources foram preservados. Ivo e Célia mantêm idade; Ítalo mantém cachos curtos e laterais baixas; Helena mantém cabelo prateado, óculos amarelos e olhos cinza. Rafa mantém cabelo preto, sorriso descontraído e fones no pescoço.

As saídas quadradas de 1254 px foram redimensionadas para PNG RGBA 1024×1024, sem recorte de corpo inteiro nem alteração de proporção. O alpha é real; o RGB oculto da prévia preta não aparece na composição por alpha. Os oito hashes finais são únicos e os oito sprites de origem permanecem byte a byte iguais.

## Procedência e verificação

- [Inventário anterior](inventario-antes.json): fontes, hash antigo de Rafa, ausência dos sete novos destinos e commit-base.
- [Prompts executados](tarefas.json) e [referências](referencias.json): ordem, papel e hashes das entradas.
- [Procedência](procedencia.json): sessões, arquivo gerado da própria sessão, hashes gerado/final, dimensões, alpha e aprovação visual.
- [Conferência estrutural](verificacao-estrutural.json): oito destinos válidos e fontes preservadas.

O projeto é Ren’Py direto; não há `requirements/R08-asset-orchestrator.md` nem `engine/assets` neste checkout. Não houve mudança de schema ou compiler. A ligação dos novos retratos nos dados/telas e a verificação no motor pertencem à coordenação.

Não executei SDK, lint ou testes gerais, nem alterei fontes, CGs, sprites originais, instruções ou trabalho paralelo. Nenhum stage, commit, branch, worktree ou recurso Docker foi criado por esta frente.

## Temporários para limpeza centralizada

Nenhuma exclusão foi tentada. Os alvos bloqueados das entregas anteriores não foram tocados.

- C: oito diretórios próprios de sessão, **14.223.052 bytes**, em [fontes-geradas.json](fontes-geradas.json).
- X: staging exclusivo `X:/dev-tmp/requirements-whisper/retratos-contatos-20261114/lote-a/`, **23.479.198 bytes**, em [temporarios.json](temporarios.json).

Prompts, hashes, referências, QA e procedência úteis foram preservados neste diretório. Os originais continuam no Git. A coordenação recebeu o freeze dos oito PNGs e fará uma única limpeza após a integração, respeitando qualquer rejeição da ferramenta.
