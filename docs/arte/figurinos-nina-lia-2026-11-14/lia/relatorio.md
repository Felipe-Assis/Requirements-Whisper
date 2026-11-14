# Roupa alternativa de Lia

As três poses alternativas foram substituídas: `alternativo_neutral`, `alternativo_explicando` e `alternativo_reacao`. A roupa agora combina blusa assimétrica terracota de uma alça larga, ombro oposto exposto, calça ampla de linho cru e sandália marrom. O lado da alça é o da trança nas três expressões.

Rosto, tom de pele, idade adulta, corpo, trança longa, argolas e gestos foram preservados. A âncora neutra foi inspecionada e aprovada antes de gerar as duas expressões dependentes. A coordenação também aprovou a direção da âncora. Cada variante usa a nova base para roupa e identidade, e o alvo anterior para sua pose e expressão próprias.

## Produção e verificação

- Três gerações aprovadas na primeira tentativa, com `image_gen` embutida pelo runner Codex autenticado existente. Sem API de imagens ou chave.
- Normalização pelo `tools/arte/posproc.py`: PNG RGBA 1024×1536, figura com até 1.490 px e pés a 22 px da base. Os três hashes finais são distintos e diferentes dos anteriores.
- Transparência real e margem conferidas; mais de 35% dos pixels têm alpha zero e mais de 12% são opacos em cada arquivo.
- Cada saída bruta e as duas folhas finais foram inspecionadas. [Sprites antes/depois sobre cinza](qa-sprites.png) e [rostos antes/depois](qa-rostos.png) permitem conferir figurino, gesto e identidade. A composição sobre cinza confirma contornos limpos; o brilho visto na prévia preta do viewer pertence a RGB oculto pelos pixels transparentes e não aparece na composição por alpha.
- Roupa principal e retrato permanecem byte a byte iguais ao commit de referência, conforme `preservados.json`. Nenhuma CG, fonte, tela, teste ou declaração foi alterada por esta frente.

`inventario-antes.json` registra o commit e os hashes anteriores; `tarefas-base.json` e `tarefas-variantes.json` preservam os prompts executados; `referencias.json` e `aprovacao-base.json` documentam entradas e aprovação da âncora. `procedencia.json` registra cada sessão, origem gerada, normalização e hash final. Os originais completos continuam preservados no Git. Nenhum manifesto histórico foi reescrito.

Não foram executados SDK/lint nem testes gerais durante esta frente, para manter a integração serial com a coordenação. A conferência estrutural dos três PNGs e a preservação dos quatro ativos não alterados passaram.

## Recursos e limpeza

Nenhum commit, branch, worktree ou Docker foi criado. Nenhuma exclusão foi tentada. Os três diretórios próprios em C: estão em `fontes-geradas.json`; o staging exclusivo de X: está inventariado em `temporarios.json`. A coordenação fará a limpeza centralizada após preservar as evidências, respeitando qualquer rejeição da ferramenta. Os alvos bloqueados da entrega anterior não foram tocados.
