# Retratos próprios — lote B

Oito retratos finais aplicados: Nara, Sérgio, Antônio, Aline, Bento, Tomás Azevedo, Danilo Moura e Renato Nakamura. Os oito arquivos `portrait.png` eram ausentes no inventário inicial; os sprites originais permaneceram byte a byte iguais.

Cada retrato foi gerado com `image_gen` embutida no Codex autenticado, pelo runner existente `tools/arte/gerar_codex.py`, sem API de imagens nem chave. Foram oito gerações aprovadas na primeira tentativa. A produção preserva rosto, pele, idade, cabelo, olhos, roupa e acessórios do source atual; mostra cabeça, pescoço e início dos ombros, sem cintura, pernas, mãos ou objetos.

## Verificação

- Cada saída gerada foi aberta e inspecionada individualmente antes da aplicação.
- [Folha dos oito retratos sobre cinza](qa-retratos.png) e [provas em 140 e 96 px](qa-140-96.png) foram vistas e aprovadas. Os rostos continuam reconhecíveis nas duas escalas; cabelo e identidade estão preservados e não há halo na composição por alpha.
- Oito PNGs finais RGBA 1024×1024, todos com transparência real superior a 20% e mais de 35% de pixels opacos. Hashes finais distintos e iguais aos registrados na procedência.
- A normalização foi apenas redimensionamento uniforme da imagem quadrada gerada para 1024×1024; nenhum retrato foi produzido por recorte do sprite de corpo inteiro.
- `verificacao-estrutural.json` confirma os oito recursos finais e a preservação dos oito sprites originais. `inventario-antes.json` conserva o commit de referência, a ausência inicial dos targets e os hashes dos sources.

Prompts executados estão em `tarefas.json`; entradas e hashes de estilo em `referencias.json`; sessões, origem gerada, normalização e hashes finais em `procedencia.json`. `aprovacoes-visuais.json` registra a inspeção dos oito resultados. Nenhum manifesto histórico foi reescrito.

O projeto atual é a visual novel Ren’Py; não há `requirements/R08-asset-orchestrator.md` nem `engine/assets/`. Não houve alteração de schema, tipos ou WiringIntent. A conexão dos retratos ao cadastro e às telas pertence à coordenação. Esta frente não executou SDK/lint ou testes gerais, para manter a integração serial.

## Recursos e limpeza

Ownership restrito aos oito targets de `alvos.json` e aos documentos deste diretório. Nenhuma fonte, cena, tela, sprite original ou CG foi alterada. Nenhum commit, branch, worktree ou recurso Docker foi criado.

Nenhuma exclusão foi tentada. A coordenação recebeu o inventário dos oito diretórios próprios de sessões em C:, somando **12.026.862 bytes**, em `fontes-geradas.json`. Os descartáveis exclusivos no X: somam **12.260.383 bytes**, em `temporarios.json`, sob `X:/dev-tmp/requirements-whisper/retratos-contatos-20261114/lote-b/`. A limpeza será única e centralizada após preservar as evidências; os alvos bloqueados das entregas anteriores não foram tocados.
