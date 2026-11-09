# Compatibilidade de saves da base 76dda90

Verificação executada em série no SDK Ren’Py 8.5.3.26051504: **base, 4 casos e 10 asserções passaram; atual, 4 casos e 46 asserções passaram**. Os stderr finais ficaram vazios. Estes resultados pertencem somente às duas suítes de compatibilidade; não declaram aprovação da suíte global.

## Origem e isolamento

Base: `76dda90bfe5754729d14df89a082c3d9f3e327b3`, checkout detached em `X:/dev-tmp/requirements-whisper/continuidade-compat-base`. Atual: worktree `continuidade-visual`, incluindo alterações não commitadas. O único arquivo acrescentado à base é uma cópia byte a byte de `game/tests/compatibilidade_continuidade.rpy`; não foram copiados defaults ou módulos novos de runtime.

Os saves e snapshots JSON usam `X:/dev-tmp/requirements-whisper/continuidade-qa/compat-saves`. O SDK pode criar cópias em `game/saves`; a limpeza será limitada aos slots próprios `compat76-*`. Não se usa o perfil ou um save real do jogador.

## Casos preparados

- Mapa real da intermissão da semana 3, nas três rotas. O harness prepara valores antigos conhecidos e chama `im_intermissao(3)`. A abertura e o mapa são os produtivos, sem substituir telas ou o motor de tempo livre.
- Fala existente da Saúde, durante o estudo na sala de reuniões, depois do custo e antes da recompensa. O save preservou `_im_conteudo_acao` na pilha. Houve repetição de duas falas na atualização, detalhada abaixo. Continuar deve consumir somente os 60 minutos já previstos, conceder um registro extra uma única vez e voltar ao interior.
- Comparação exata do estado exportado na base: rota, nome, hora/minuto, energia, inventário, registros, primeira tentativa das decisões, escritas pendentes, planejamento, contatos/amizades, pistas, mentoria e registro/minutos/local da intermissão.
- Defaults novos devem nascer vazios, sem amizade ou fatos atribuídos a Joice. Não devem surgir noites anteriores ao save. Como o save já passou pela abertura da semana 3, o primeiro aviso legado de Joice ocorrerá na abertura seguinte, semana 4, para um encontro a partir da semana 5.
- Encerrar a intermissão deve voltar à continuação, sem retroceder o relógio. Recarregar depois de completar a ação deve manter custo e recompensa únicos.

## Repetição

Executar em série com SDK Ren’Py 8.5.3 já instalado, ANGLE, áudio dummy e `Start-Process -WindowStyle Hidden`, usando o mesmo `--savedir` isolado. Primeiro selecionar `test compatibilidade_base` no checkout antigo, depois `test compatibilidade_continuidade` no atual. Não usar `--enable-all`. Ambas as suítes ficam desabilitadas na execução global comum, pois dependem da ordem e dos arquivos externos.

O arquivo de teste precisa existir nas duas versões porque a preparação é um label de teste na pilha externa. O ponto salvo e os retornos internos da ação são labels e telas produtivos. Não há bypass da confiança/assinatura do motor.

## Limites

São saves reais emitidos pelo motor antigo a partir de estados preparados, não partidas completas jogadas da abertura até a semana 3. Isso verifica serialização, defaults e retomada nos pontos escolhidos; não prova todos os checkpoints das oito semanas, rollback arbitrário entre versões ou compatibilidade com qualquer versão anterior a 76dda90. Dados artificiais têm prefixo `rw_compat_` e não representam notas do jogador.

A inspeção estática confirmou sintaxe Python dos helpers, igualdade das duas cópias e existência literal da fala-alvo. A rodada final da base incluiu carregar seu próprio save: retomou a fala exata e manteve o snapshot.

## Resultado e evidências

| Processo | Resultado | Tempo do runner | Log final |
| --- | --- | --- | --- |
| `compatibilidade_base` em 76dda90 | 4 casos / 10 asserções passaram | 8,823 s | `compat-base9.stdout.txt` |
| `compatibilidade_continuidade` no atual | 4 casos / 46 asserções passaram | 12,292 s | `compat-atual2.stdout.txt` |

Evidências pequenas versionadas em `docs/validacao/evidencias-compatibilidade`: logs finais, snapshots de dados ficcionais, identidades compiladas, amostra de 12 falas canônicas antes do merge e manifesto com hashes. Não inclui saves binários nem `.rpyc`.

Evidências completas de QA em `X:/dev-tmp/requirements-whisper/continuidade-qa/compat-evidencias`: quatro saves antigos, um save regravado no atual, quatro snapshots JSON, harness idêntico utilizado, logs finais e de diagnóstico, dois compilados da cena e `identidades-compiladas.json`. `manifest.json` registra tamanho e SHA-256 de cada arquivo. Nenhuma foto privada de Joice, chave de assinatura ou perfil persistente foi incluído.

As tentativas iniciais corrigiram a fixture de seleção de estudo: o alvo ficava fora do viewport e um ID detectável não comprovava visibilidade. O harness final ajusta a rolagem do viewport e clica o botão produtivo. Não substitui a ação, não chama custo/recompensa manualmente e não muda runtime. Outra expectativa corrigida foi a fala exata após a atualização; a limitação observada permanece explícita.

## Repetição de duas falas e identidade dos compilados

O save `compat76-fala_saude-LT1.save` foi gravado em `game/story/intermissoes/saude/s03.rpy:57`, dentro de `im_saude_s3_estudar_sala_reunioes`: “Você estuda e me explica? Uma hora. Eu pago o café.” O self-load na base volta à linha 57. No atual, volta à primeira fala do mesmo label, linha 55; portanto, repete as linhas 55 e 56 antes de chegar à fala salva. Não há escolha, cobrança ou recompensa entre essas três falas.

O fonte dessa cena é byte-idêntico nas duas árvores: SHA-256 `635d7adf543f13b54b65c4bc0fd43e0fffe9ef537d244a2f137040c95627c8ef`. O slot 1 dos `.rpyc`, inspecionado com `struct`, `zlib` e `pickletools.genops` sem executar pickle, contém identidades distintas:

| Árvore | Linha | name_version | name_serial |
| --- | --- | --- | --- |
| Base temporária recém-compilada | 55 | 1185082018 | 7407 |
| Base temporária recém-compilada | 57 | 1185082018 | 7409 |
| Worktree atual | 55 | 1184314669 | 7565 |
| Worktree atual | 57 | 1184314669 | 7567 |
| Canônico local, leitura somente | 57 | 1183470180 | 4512 |

SHA-256 do compilado base: `ec362ed0f6da360f8c8e475f51d3943da4165b41ea6edb0584df5ef8069293ca`; atual: `c310297fcc6114b97ef4eb631a58dbca01bdaa41d5cab38bad7fdd366cd5e9bc`; canônico: `ad0bd9afc6a15e33664b2ebe867258dc65325cbc1f97f039556599feddafdf2c`.

O algoritmo do SDK em `renpy/rollback.py:948–963` recua até encontrar um checkpoint cujo identificador exista no script carregado. Em `renpy/script.py:536–573`, nomes novos dependem do tempo e de um serial, enquanto `merge_names` usa `difflib.SequenceMatcher` sobre `diff_info` para herdar identidades antigas. Essa diferença dos compilados explica o fallback observado. Não há salto de migração de Joice ou agenda responsável por essas duas falas. Os hashes e a leitura do algoritmo sustentam esta explicação; não se modificou runtime para ocultar o replay.

Esta base temporária foi compilada do zero: suas identidades não representam necessariamente os saves que o jogador criou no checkout canônico. A prova é válida para estados e retomada nos pontos testados, com esse limite de linhagem compilada.

## Empacotamento com menor risco para saves existentes

Recomendação: após integrar os fontes, executar o build no checkout canônico, preservando os `.rpyc` já existentes. Não substituí-los pelos compilados do worktree e não apagá-los antes do build. Foram encontrados 216 compilados na árvore canônica; `old-game` não existia na inspeção.

O SDK `renpy/script.py:862–889` tenta herdar nomes primeiro de `old-game`, depois do `.rpyc` local. `load_appropriate_file`, linhas 1043–1069, reaproveita o compilado quando o digest do fonte coincide e recompila quando necessário, ainda passando pelo merge dos nomes. Para falas, `Say.diff_info` em `renpy/ast.py:866–867` compara tipo, falante e texto; mudanças de atributos de expressão, por si, não exigem nova identidade da fala. Texto alterado, removido ou reordenado pode perder correspondência; não há promessa de compatibilidade universal.

Existe o comando oficial de launcher `update_old_game` (`launcher/game/distribute.rpy:1836–1880`), que recompila e guarda uma linhagem em `old-game`. Não foi executado: fazê-lo sem preservar antes os compilados anteriores pode registrar a versão errada como origem. Para esta entrega, manter os compilados canônicos é a intervenção mínima; uma cópia de segurança e seus hashes antes do merge/build permitem auditoria. Nenhum compilado canônico foi copiado, apagado ou alterado nesta investigação.

## Backups e limpeza

`--savedir` isola os slots, mas não os backups automáticos de fontes. O SDK chama `path_to_saves(gamedir, "backups")` em `renpy/script.py:212`; `renpy.py:173–174` respeita `RENPY_PATH_TO_SAVES`. Nas próximas rodadas, definir a variável apenas no processo para um diretório no X:, além de usar `--savedir`. A partir da tentativa base6, esta verificação usou `X:/dev-tmp/requirements-whisper/continuidade-qa/compat-profile`; os backups passaram a ficar sob esse diretório. `tools/build-windows.ps1` já define essa variável para o stage de build, que depende de TEMP apontar ao X:.

A política da ferramenta rejeitou a limpeza ampla solicitada: `git clean -fdx` no checkout próprio `X:/dev-tmp/requirements-whisper/continuidade-compat-base` e `Remove-Item -LiteralPath ... -Recurse -Force` no backup automático próprio `C:/Users/Felipe/AppData/Roaming/RenPy/backups/continuidade-compat-base`. A rejeição informou apenas `blocked by policy`; essas operações não foram executadas nem contornadas.

Somente o fonte temporário `game/tests/compatibilidade_continuidade.rpy` da base foi removido por edição pontual, depois de preservar a cópia em evidências. `git status --porcelain` da base está vazio e `git merge-base --is-ancestor HEAD main` retornou 0. Os ignorados gerados pelo SDK permanecem nesse checkout para remoção pelo coordenador/dono; o backup próprio no C: também permanece identificado. Não foram removidos backups preexistentes nem arquivos de outros trabalhos. Os slots próprios `compat76-*` que o SDK também copiou para `game/saves` do atual ficam para a limpeza serial do coordenador, sem disputar o SDK da próxima frente.


## Hashes dos saves antigos

| Arquivo | SHA-256 |
| --- | --- |
| `compat76-fala_saude-LT1.save` | `8e09461d542e0b9640b1eb267c418edebbe323293fb6e99daeb1f46748dba2c1` |
| `compat76-mapa_corporativo-LT1.save` | `01ce1c59806fa1cb75e296b612f2476823eef4cec38515028f3816f3fe78c36b` |
| `compat76-mapa_saude-LT1.save` | `3471376fcae29565ec6bc52053227a48b667df91a1a1987b1910bc8592a0394f` |
| `compat76-mapa_startup-LT1.save` | `505f63b5dceb357387477878ccc1e654dd738843ffa0d1aabca44eaf8b7132c3` |

Harness final SHA-256: `467780969fa0295f744c67187232b6ecde21b8638750f2fc34c3a770f5806f32`.

Amostra canônica antes do merge: `evidencias-compatibilidade/canonical-statements-before-merge.json`, 12 falas com texto/falante/IDs e hashes dos quatro fontes e compilados. A comparação posterior ao merge e build canônicos foi executada e está descrita abaixo.

## Integração e build canônico

Após o merge do commit `8625fd8` em `main`, o coordenador concluiu o build canônico em 09/11/2026 às 22:53 UTC, com lint limpo e validação do ZIP. SHA-256 do pacote informado pelo coordenador: `ba4ae34dae2eef956b65c69c8822456c560432554f5574bdc56583434c714e79`.

A leitura estática posterior dos compilados canônicos confirmou **12/12 identificadores preservados**, com o mesmo falante e texto. Não foi necessário executar outra instância do SDK. A comparação usa o arquivo, o falante e o texto para encontrar cada fala; compara `name_version`, `name_serial` e `explicit_name`, sem presumir identidade apenas pela linha.

| Fonte canônico | Linhas antes/depois | name_version preservado | name_serial preservados |
| --- | --- | --- | --- |
| `game/story/intermissoes/saude/s03.rpy` | 55, 56, 57 | 1183470180 | 4510, 4511, 4512 |
| `game/story/act1_descoberta/scene_1_quarto.rpy` | 14, 17, 24 | 1984938946 | 1329, 1332, 1336 |
| `game/story/rota_startup/st_01_chegada.rpy` | 10, 11, 12 | 1183470235 | 9145, 9146, 9147 |
| `game/story/rota_corporativo/co_01_chegada.rpy` | 13, 14, 17 | 1183470202 | 6644, 6645, 6647 |

Evidências versionadas: `canonical-statements-before-merge.json`, `canonical-statements-after-merge.json` e `canonical-statements-comparison.json`, dentro de `evidencias-compatibilidade`, com hashes no manifesto atualizado. Os snapshots também conservam hashes dos fontes e compilados inspecionados.

Isso confirma, nessa amostra, o benefício de manter a linhagem dos compilados canônicos durante a recompilação. A repetição observada na prova base recém-compilada → worktree permanece documentada; ela não foi reproduzida com um save real do jogador no pacote final, nem esta leitura estática promete ausência de fallback em todas as falas editadas. Nenhum save do jogador foi usado e nenhum `.rpyc` do worktree foi copiado para a base canônica.
