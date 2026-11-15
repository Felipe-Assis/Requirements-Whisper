# Prova: seleção, prévia e confirmação

Data: 15/11/2026. Responsável: Sol, task_6069fe3828d1. Implementação pronta para revisão independente; sem integração na main e sem push.

## Base e escopo

Branch `Felipe-Assis/jogabilidade-sol`, atualizada por fast-forward de `e976e26` para a main `f065f4fdc2588eba9481d5182d5542d8565d7fe6` antes do reparo. Commit de produto: **`67b1085497c47761b99dd2c6ce96c4269e6008c8`**. A observação de origem é o relatório de Sonnet sobre `1685a98`; nenhuma captura original desse relatório foi alterada.

Arquivos modificados: `game/story/favores/00_comum.rpy`, apenas a UI final de `02_prova.rpy`, novo `game/tests/prova_confirmacao.rpy`, caso específico da Prova em `game/tests/ajuda_desafios.rpy` e expectativa específica da Prova em `tools/test_ajuda_desafios.py`. Nenhum label/default existente foi renomeado; nenhuma fórmula, resposta salva, nota original/revisada ou mutador de favor foi alterado. Arquivos de Luna, áudio, Sônia, catálogo e índices permanecem fora deste reparo.

## Causa e correção

O `default selecionada` pertence à folha usada por `use`, mas `SetScreenVariable` escrevia no escopo externo de `prova_questao`. A opção aparentava seleção pelo estado da própria ação; a folha continuava lendo `None`. Seleção e desfazer agora usam `SetLocalVariable`, construída no componente. Confirmar continua retornando somente `selecionada`.

API conferida na instalação local **Ren'Py 8.5.3.26051504/Python 3.12.7**, em `doc/screen_actions.html:547–557` e `renpy/common/00action_data.rpy:149–160`: ScreenVariable atua na tela externa; LocalVariable captura o escopo local em que é construída. Isso foi exercitado tanto por `use` na Prova quanto por chamada direta da folha/Mostra.

`prova_resolver` preserva o ID e passa a revelar **Ver uma orientação** dentro da folha. O botão não seleciona resposta, não retorna, não registra resposta e não pontua. A recomendação recebe texto **Solução possível**, negrito e a cor de destaque existente, com foco de teclado preservado no botão de ajuda. O motivo contextual da questão 1 distingue atualizar de verificar; o da questão 2 admite tanto perguntar quanto declarar uma hipótese a confirmar. Todas as frases novas usam `_()`; nenhuma síntese ou asset novo.

## RED e correções do próprio ensaio

O baseline de lint foi regenerado no snapshot **antes da primeira edição de produto**: relatório sem diagnósticos, 417 menus/570 imagens/160 telas. O wrapper inicial terminou com erro de impressão de BOM no console CP1252 depois de o SDK produzir o relatório; o log do SDK foi preservado. O wrapper passou a emitir UTF-8; os lints finais terminaram com saída **0**.

Primeira execução da suíte nova contra o produto original: 7 falhas. Quatro capturaram os defeitos de confirmação/ajuda; o caso save/load também encontrou o avanço indevido pela ajuda; duas eram erros de preparação da Mostra, já aceita pelo fixture antes de procurar seu convite. Esse preparo foi corrigido, sem alterar a Mostra. A primeira rodada após o reparo teve 4 PASS/3 FAIL: duas chamadas inválidas a `Text.get_text()` no teste, substituídas por `.text[0]`, e um comando `keysym ... repeat` que expirava no teste maior. A repetição passou a usar os eventos KEYDOWN/KEYUP já adotados pela suíte de ajuda. Esses logs de diagnóstico estão preservados, sem apresentação como defeitos novos do produto.

RED dirigido com os testes corrigidos e os dois arquivos de produto restaurados **somente no snapshot** a `f065f4f`:

- `red-final` / `prova_confirmacao::duas_respostas_manuais_previa_desfazer_confirmar`: **2 FAIL**, Confirmar ainda desativado após o clique, normal/maior.
- `red-stable` / `prova_confirmacao::orientacao_nao_seleciona_nem_entrega_e_aceita_alternativa`: **2 FAIL**, a ajuda retorna da tela (normal alcança widget inexistente após o retorno; maior falha em permanecer na questão).

Depois o snapshot recebeu novamente os bytes do commit corrigido; a comparação de bytes está no manifesto. O teste Python antigo exigia literalmente `action Return(solucao)` e falhou na execução dirigida inicial. Essa expectativa conflitava com o requisito autorizado e foi substituída pela proibição do retorno automático; a comprovação comportamental é feita no SDK, sem depender só dessa busca de texto.

## Comandos e resultados finais

Raiz exclusiva: `X:/dev-tmp/Requirements-Whisper/sol-prova-confirmacao-20261115a`. Runner preservado junto às evidências. Forma efetiva do comando:

```powershell
& '<sdk>/lib/py3-windows-x86_64/python.exe' '<sdk>/renpy.py' '<raiz>/snapshot' test '<seletor>' --savedir '<raiz>/saves-<fase>-<seletor-seguro>' --hide-execution all --overwrite-screenshots
& '<sdk>/lib/py3-windows-x86_64/python.exe' '<sdk>/renpy.py' '<raiz>/snapshot' lint --savedir '<raiz>/saves-entrega-all'
python -m unittest tools.test_ajuda_desafios tools.test_favores
```

O runner define `RW_INSPECAO_DIR`, `RW_INSPECAO_FASE`, TEMP e TMP na raiz exclusiva. O unittest usa `PYTHONDONTWRITEBYTECODE=1`, `PYTHONIOENCODING=utf-8` e saída exclusiva no X. Cada execução SDK foi sequencial.

| Seletor | Resultado | O que verifica |
|---|---|---|
| `prova_confirmacao` | **8 PASS, 61 asserts**, 9,785 s | Duas questões reais; mouse/Enter; normal/maior; prévia/desfazer/confirmar; ajuda antes/depois da seleção; Enter repetido sem saída; hipótese alternativa após orientação; entrega e nota existentes; Escape; save/load; rollback; Mostra real |
| `favores_historias::folha_selecao_revisao_e_teclado` | **2 PASS, 8 asserts** | Folha direta compartilhada, normal/maior |
| `favores_historias::folha_escape_cancela_sem_aplicar` | **1 PASS, 1 assert** | Cancelamento da folha direta |
| `favores_historias::folha_save_load_exige_nova_confirmacao` | **1 PASS, 3 asserts** | Carga e reconfirmação na folha direta |
| `favores_historias::nota_da_optativa_independe_da_rota` | **3 PASS, 9 asserts** | Mesmos resultados de nota nas três rotas |
| `ajuda_desafios::prova_retorna_resposta_normal` | **1 PASS, 3 asserts** | Ajuda agora exige clique na resposta e confirmação |
| Python dirigido | **34 PASS**, 0,430 s | Aprendizagem/ajuda e núcleo dos favores |
| Lint final `entrega` | **saída 0, sem diagnósticos** | 417 menus, 570 imagens, 160 telas |

Total das execuções SDK finais selecionadas: **16 casos, 85 asserts, zero falhas**. Nenhuma descoberta global ou campanha inteira foi executada nesta tarefa. As transições foram desligadas pelos fixtures e as preferências foram restauradas ao final de cada caso.

## Save/load, cancelamento e limites

Carregar um save feito antes de pedir a orientação reconstrói a folha sem seleção local: a pessoa precisa escolher e confirmar novamente, como já informa o texto da folha. A orientação é visual/local; não foi criado registro persistente global nem alterado o cálculo da nota da optativa. Respostas já confirmadas continuam no estado existente do favor; o reparo não as apaga nem as reclassifica como desempenho autônomo de `aprendizagem`.

Escape/Voltar encerra o rascunho sem entregar nem gerar nota; a cena conserva seu registro existente de interrupção. Rollback da questão 2 reabre a questão 1 sem seleção e desfaz o registro posterior daquela resposta, conforme teste real do SDK. Não houve ensaio com saves reais ou validação exaustiva de toda combinação de save legado.

Mouse e teclado foram exercitados pelo sistema de testes do motor, incluindo foco explícito e eventos repetidos de Enter; isso não equivale a uma sessão humana de usabilidade. Nenhuma audição, inclusive das variantes off, foi realizada. Nenhum efeito novo de áudio, rede, geração em runtime ou mudança de animação foi acrescentado.

## Capturas e proveniência

Evidências duráveis: **`docs/validacao/evolucao-jogabilidade/sol/prova-confirmacao-20261115/`**. São 14 JPEG de 1440×810 derivados das PNG reais de 2880×1620: antes (questão 1 clicada, normal/maior), depois (seleção manual, hipótese manual, orientação das duas questões, orientação com seleção e Mostra direta, normal/maior). O conjunto ocupa aproximadamente **2,2 MB**, incluindo logs/manifestos/runner.

`capturas.json` registra os hashes originais e derivados; `proveniencia.json` registra base, commit de produto, SHA das fontes corrigidas, fontes tipográficas e assets representativos usados como searchpath somente de leitura. Os textos arquivados têm UTF-8/LF e remoção de espaços finais, com `.gitattributes` limitado a esta pasta para conservar os checksums após checkout. Digest inicial das 423 fontes: `96a7930f18bbb54d0d2bd687d97e852405c0a60a9b98dab29299457dcbb8b674`; digest final das 424 fontes: `6196d71b7773e4b2b03ad14ea0d4d57e050efd09205ff4b52e851161fe48c51c`.

Inspecionados visualmente nesta rodada: antes manual normal; depois manual normal; orientação 1 maior; orientação 2 maior; orientação 1 com seleção maior; Mostra direta maior. Nas amostras, recomendação e seleção são distinguíveis, a prévia aparece e o rodapé permanece acessível. O enunciado/documento usa rolagem quando o conteúdo excede a coluna; não foi alegada inspeção de todas as capturas ou de outra resolução.

**Aviso para atualização do HTML:** as novas provas corrigidas estão nessa pasta, em especial `entrega-prova_manual_selecao.jpg`, `entrega-prova_orientacao_1.jpg`, `entrega-prova_orientacao_2.jpg` e respectivas versões `_maior`. Após revisão/integração, Luna pode atualizar a demonstração da Prova; as imagens do defeito em `capturas-interacoes-extras` continuam preservadas e identificadas como anteriores. Nenhum HTML/manifesto do catálogo foi modificado por Sol.

## Retenção e fechamento

O runner registra retenção em `finally`. A raiz exclusiva nova ocupa cerca de **67,6 MB** e permanece retida para revisão independente: snapshot de fontes, caches do SDK, saves sintéticos primário e secundário e PNG originais citadas por hash. Dono: Sol/coordenação, revisão de retenção após o parecer desta tarefa. A evidência pequena já está preservada no repositório antes de qualquer limpeza posterior.

Nenhum SDK foi executado no checkout principal; os dois savedirs efetivos ficam no X. Nenhum asset foi copiado em GB; o searchpath de mídia aponta para os assets existentes da main somente para leitura. Não houve Docker, exclusão, retry ou contorno de limpeza recusada, nem toque nos resíduos antigos bloqueados. Não houve merge para a main, push ou remoção de worktree. Restam revisão independente e integração pela coordenação; não se declara aprovação humana visual/editorial ou audição.
