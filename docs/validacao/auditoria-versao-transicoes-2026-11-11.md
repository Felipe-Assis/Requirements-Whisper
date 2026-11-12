# Auditoria de versão, branches e transições — 11/11/2026

## Resultado

**O pacote 1.7.0-cenas contém as seis imagens de transição e o mesmo código de mapa/intermissão do checkout canônico atual. Não foi encontrada uma branch canônica com essas alterações ainda por integrar.** Há condições explícitas que fazem uma passagem não ter imagem: preferência de transições desligada, mesmo POI, salas sem meio de deslocamento interno, pulo do tempo livre e trechos do roteiro que trocam o fundo diretamente.

Também existe outro clone, no caminho sem “Renpy Projects”, com uma campanha de laboratório 1.2 diferente. Seus 12 commits adicionais não estão no grafo canônico, mas não são uma implementação esquecida destas transições. Os dois projetos usam o mesmo diretório de saves: é um risco concreto de configuração compartilhada, embora a preferência realmente ativa na partida relatada não tenha sido lida.

Não foi reproduzido nesta auditoria um defeito de tela preta com transições ligadas e trajeto elegível. A causa do episódio específico continua em aberto sem o ponto exato da partida e suas preferências. Nenhuma ausência observada deve ser atribuída automaticamente a arte não integrada.

## Escopo e método

Base canônica: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`.

Pacote examinado: `X:/dev-tmp/requirements-whisper/entregas/1.7.0-cenas/TheRequirementsWhisperer-1.7.0-cenas-win.zip`, e extração já existente na pasta irmã com o mesmo nome sem `.zip`.

Leitura de refs/logs/worktrees, fontes, cabeçalhos do pacote e hashes dos arquivos. Nenhum fetch/pull, merge, checkout, SDK, jogo, limpeza, geração de arte ou modificação de runtime foi executado. Somente este documento é a saída da tarefa. Os testes anteriores citados em `docs/validacao/entrega-cenas-1.7.0.md` são evidência histórica, não testes repetidos aqui.

O trabalho ocorreu em paralelo: o HEAD canônico começou em `5aa191c702e89e04c20d2966b1ea769baefd2aaf` e avançou para `c9cad9eacc13c0bdae897d8a712e7ea26a35f69d` durante a leitura, por integração independente de áudio. A comparação de arquivos ocorreu em `2026-11-12T00:44:38.351995+00:00` (21h44 de 11/11 no horário de Brasília). As diferenças de áudio/versão abaixo são posteriores ao pacote, não desaparecimento das cenas.

## Git: o que está integrado em cada base

| Base/ref | Evidência | Conclusão |
| --- | --- | --- |
| Canônica, `main` | HEAD final observado `c9cad9e`; `git log --all --not main --oneline` vazio | Todas as refs locais e remotas já conhecidas deste clone estão contidas em main |
| `migracao-8.5.3` | `git rev-list --left-right --count main...migracao-8.5.3` = 87/0 no HEAD final | Nenhum commit desta branch falta na main |
| `refatoracao` | Mesmo comando = 91/0 | Nenhum commit desta branch falta na main |
| Worktree canônico de compatibilidade | `X:/dev-tmp/requirements-whisper/continuidade-compat-base`, detached `76dda90bfe5754729d14df89a082c3d9f3e327b3`; status limpo; `merge-base --is-ancestor ... main` =0 | Base antiga de compatibilidade, já ancestral; não contém alteração exclusiva pendente |
| `origin/main` conhecido localmente | `d6b9403`; main à frente por64commits no fim da leitura | Integração é local. Isso não comprova publicação remota; não foi feito fetch para consultar estado novo do servidor |
| Outro clone | `C:/Users/Felipe/Documents/GitHub/Requirements-Whisper`, main `3b6f34b80d9abf0cf77fcdb38fa5195de4265d3f`, versão `1.2-campanha` | Projeto divergente, layout com `script.rpy` e `scripts/` na raiz, não `game/story/` |
| Branches do outro clone | `campanha-completa=c934289`, `work/concluir-demo=989828a`; `git log --all --not main` também vazio nesse clone | Integração dessas branches já ocorreu na main **daquele clone**, não na base canônica |
| Worktree do outro clone | `X:/dev-tmp/requirements-whisper/campanha-completa/worktree`, branch `campanha-completa`, HEAD `c934289` | Pertence ao segundo repositório; não remover nem confundir com um worktree canônico |

A comparação dos grafos encontrados no começo da leitura trouxe 131 commits alcançáveis na base canônica e14 no outro clone, com apenas dois SHAs em comum: `90f4607` (inicial) e `c3ad023` (.gitignore). O commit de áudio posterior eleva o grafo canônico em mais um. Ausência de SHA entre histórias tão diferentes não equivale, por si só, à falta de uma funcionalidade equivalente.

### Commits importantes presentes na main canônica

- `ae69430`: adiciona arte do mapa/transições; é o último commit que altera os seis `game/images/bg/transicao_*.png`.
- `a11bd39` e `d6b9403`: implementação e conteúdo das intermissões/mapa.
- `62d115d`: integração de favores/HUD/cidade; altera também o fluxo de intermissão.
- `6423316`: áudio/ambientes e pacote Windows.
- `6b3ded6a3b545f9e52c7a9eab87440638e736edf`: integra 17 CGs, figurinos/interiores e suas inserções; está na main.
- `6abab77`: ajuste posterior só em `game/tests/gestos_figurinos.rpy`.
- `55a1197`, `b8c45d3`, `5aa191c`: catálogo/documentação de entrega, não outra implementação escondida de transições.
- `c9cad9e`: revisão de áudio/alarme e versão1.7.1-audio; posterior ao pacote1.7.0-cenas.

O autor Git registrado desses commits é `Felipe-Assis`. Isso identifica o autor gravado pelo Git, não permite atribuir cada trecho a uma pessoa/modelo/worker. Não foram usados trailers ou suposições para inferir autoria de agentes.

### Os 12 commits exclusivos encontrados no outro clone

| SHA | Autor Git | Escopo pelo assunto e arquivos |
| --- | --- | --- |
| `3b6f34b` | Felipe-Assis | Registra teste do Small-SFX autorizado |
| `432744e` | Felipe-Assis | Registra instalacao local dos sintetizadores de audio |
| `efdeb36` | Felipe-Assis | Documenta geracao local de audio para o jogo |
| `c934289` | Felipe-Assis | Registra validação e integração da campanha |
| `4a9981f` | Felipe-Assis | Adiciona campanha investigativa com consequências e portfólio |
| `1d9b2cf` | Felipe-Assis | Documenta revisão crítica e plano de evolução do jogo |
| `24c7844` | Felipe-Assis | Registra validação da demo e integração local |
| `989828a` | Felipe-Assis | Conclui jornada educacional e prepara demo Windows |
| `c7b9657` | Felipe-Assis | Planeja conclusão da versão demonstrável |
| `f5221f9` | Felipe-Assis | Registra validação e conclusão das melhorias |
| `dee2fa5` | Felipe-Assis | Melhora narrativa, acessibilidade e atividades de requisitos |
| `7c194a4` | Felipe-Assis | Versiona recursos existentes do jogo |

A inspeção de `4a9981f` e de `docs/IMPLEMENTACAO.md`/`docs/VALIDACAO-CAMPANHA.md` **no outro clone** confirma uma campanha separada: `lab_campaign`, estado `lab_*`, reservas de laboratório, Júlio/Carlos/Sabrina, portfólio e quatro finais. A entrada fica em `screens.rpy:328`; `scripts/lab_story.rpy:2` define o label. Seu `script.rpy:1-8` é uma cadeia curta da demo. Na base canônica, `game/script.rpy:1-57` mantém Saúde/Startup/Corporativo e o mapa de intermissões. Não foi feita auditoria de equivalência funcional completa entre os projetos, e **não se recomenda merge automático** de uma campanha sobre a outra.

O arquivo de laboratório daquele clone não invalida o inventário de cenários da base canônica: são conjuntos de arquivos diferentes. Os caminhos completos devem acompanhar qualquer pedido futuro de recuperação.

## Pacote: versão e comparação de bytes

- Nome e `config.version` do pacote: **1.7.0-cenas**, em `game/options.rpy:26`.
- Checkout após o commit de áudio: **1.7.1-audio**, no mesmo campo.
- `game/cache/build_info.json` do pacote registra nome, versão e build em **11/11/2026 22h35min17s UTC /19h35 Brasília**; o campo `info` está vazio, sem SHA de commit.
- ZIP: **1.101.765.542 bytes**; SHA-256 recalculado `8b1842744fc2903bf989439de3ce50327681f667bc32772fdad2bc027c956b73`, igual ao arquivo `.sha256` e à conferência de entrega.
- O ZIP foi aberto para leitura de14arquivos críticos; os bytes desses membros coincidem com a extração existente e com o checkout atual. Não houve nova extração/cópia.
- Comparação de todos os arquivos da pasta `game/` do pacote contra os caminhos correspondentes atuais: **2.159 iguais, 12 diferentes, 3 existentes só no pacote**; total2.174. O relatório original conferiu2.172arquivos de conteúdo e separou2metadados gerados, portanto a contagem não é contraditória.

| Diferença atual em relação ao pacote | Quantidade | Interpretação |
| --- | --- | --- |
| `game/options.rpy` e `.rpyc` | 2 | Atualização de versão/título posterior |
| `game/data/audio_local.json`, `game/logic/audio_local.rpy` e `.rpyc` | 3 | Revisão independente de áudio posterior |
| `game/story/act1_descoberta/scene_1_quarto.rpy` e `.rpyc`; `game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy` e `.rpyc` | 4 | Alterações posteriores do lote de áudio/alarme; não são ausência dos arquivos de transição |
| `game/cache/bytecode-312.rpyb`, `screens.rpyb`, `shaders.txt` | 3 | Caches locais diferentes; não devem ser usados isoladamente para concluir versão de uma cena |
| Só no pacote: `game/audio/local/sfx/alarm_clock.wav` | 1 | Formato antigo do alarme; checkout atual usa revisão OGG |
| Só no pacote: `game/cache/build_info.json` e `game/script_version.txt` | 2 | Metadados do distribuidor |

A análise compara arquivos que existem no pacote; não declara que todo arquivo de teste/cache/documentação do checkout deveria ser distribuído. Não foi reempacotado o jogo.

### Arquivos críticos idênticos: ZIP, extração e checkout

| Caminho | SHA-256 |
| --- | --- |
| `game/script.rpy` | `bf6c45faa90e89882cab89d5bb788b5c2c1932dfd9c9e3b00decfd3dcd0c2951` |
| `game/data/backgrounds.rpy` | `5689a114e85478a2583cfc1fcad1bb5f58a4003543921a151bdb25b792384b09` |
| `game/data/mapa_cidade.rpy` | `97acf1bf767fa5b7857b97408d621961953805c5d2f5e167b44a4b8f966feafa` |
| `game/logic/intermissao.rpy` | `d831a1537033a0444535ade9bf3bd7034a7ff259e90d42f0cad563685d30c2b2` |
| `game/scripts/mechanics/intermissao_fluxo.rpy` | `3b6fb0fe405e2e4930eb2307463d3026e98f5c2132cf4bef01e3c428da72c9af` |
| `game/scripts/mechanics/mapa_screen.rpy` | `7d076438af87451f29c2bfa5c7c08d9ac29f2919d63acf5b5484bb134314e796` |
| `game/data/cgs.rpy` | `d46b313e6dd7a26fb7d3d583eeb15d8dccfae1396382965ec3bedd28c10e5837` |
| `game/scripts/mechanics/cgs.rpy` | `6a181932169564393dda3643513049a4886a36867211c932aad739b936d3a91c` |
| `game/images/bg/transicao_onibus.png` | `1867ca98b46a9a1512d7b3512ddf3b82432b9aed6538a7bffc33b3ec6a1dc6a8` |
| `game/images/bg/transicao_metro.png` | `fdcf2026a9d50d3ef3f6f0836f61ebbce0138c4cbbaca080c0fddaf24b961193` |
| `game/images/bg/transicao_calcada.png` | `e5205f5f9d9d23eeb457db9dc37061e7890702381c4ebc4b5e58dc45d2eedeaa` |
| `game/images/bg/transicao_campus.png` | `9754346fc89d5c3da94af417552fcdd0a30b86d20541e225a2d014624900de71` |
| `game/images/bg/transicao_escada.png` | `b833e103e4866ef26b610a86b0699d70e765a8736efe2c1ecd7a860d876ea442` |
| `game/images/bg/transicao_elevador.png` | `9db96a467cc5adeb5a4178b339815797a81b463fa9fb37e1a30bf58d617a79d7` |

Também foram comparados os compilados correspondentes de `script`, `mapa_cidade`, `intermissao`, `intermissao_fluxo` e `mapa_screen`: todos iguais entre pacote extraído e checkout. Isso afasta a hipótese específica de ter distribuído uma cópia diferente desses compilados; não substitui uma execução do percurso problemático.

## Rastreio de exibição das transições

As imagens `transicao_*.png` **não têm alias `image bg` próprio**. São caminhos construídos e adicionados por uma screen; procurá-las apenas em comandos `scene bg` não verifica sua integração.

1. A ação/visita chama `im_deslocar`: `game/scripts/mechanics/intermissao_fluxo.rpy:93,108,113-125`; favores também chamam em `favores_interacao.rpy:14`.
2. `game/logic/intermissao.rpy:433-448` determina origem/destino e meio: mesmo POI/sem origem dá meioNone; mesmo prédio usa `MAPA_LUGARES[lugar]["interno"]`; lugares diferentes usam trajetos/bairros.
3. `im_deslocamento_info` retornaNone se já está no POI (`:473-474`). `_im_desl_info` monta `images/bg/transicao_<meio>.png` em `:517`, flag `tela` em `:524` e duração em `:530`.
4. `im_trajeto_telas`, `intermissao_fluxo.rpy:140-156`, inicia áudio, depois mostra marcador no mapa se mudar lugar e mostra `im_transicao` se houver meio. Com preferência desligada, usa `cartao=True`.
5. `game/scripts/mechanics/mapa_screen.rpy:340-344`: se o arquivo é carregável, `Transform(...fit="cover")`; senão usa o alias de fallback em `MAPA_MEIOS`, via `im_bg_disp` (`:37-38`). Se nem alias existir, este ajudante devolve `Solid("#26313a")`.
6. `screen im_transicao`, `:809-849`, desenha PNG no ramo normal, adiciona faixa de texto inferior e timer. O ramo cartão desenha `Solid("#101820")` e texto, deliberadamente sem imagem.
7. Ao terminar, `im_pagar_deslocamento` atualiza local/relógio; `im_mostrar_local`, `game/logic/intermissao.rpy:887-892`, chama `renpy.scene()` e `renpy.show(("bg",bg))` para o destino. A screen de trajeto já retornou: essa troca não apaga uma transição que ainda devesse estar em exibição.

`MAPA_CIDADE["pasta_transicoes"]` fica em `game/data/mapa_cidade.rpy:27-28`; `MAPA_MEIOS` tem os seis meios em `:129-141`. Os seis arquivos existem no pacote com os hashes acima. Os fallbacks conhecidos também estão declarados em `game/data/backgrounds.rpy`.

### Condições em que a imagem aparece ou deixa de aparecer

| Situação | Comportamento do código | Classificação |
| --- | --- | --- |
| Transições ligadas + meio definido | Marcador se muda lugar, depois PNG/fallback; duração1–2s conforme trajeto | Fluxo ilustrado implementado |
| “Transições: desligadas” | Só cartão textual de1s se houver meio; não mostra PNG | Comportamento explícito: `intermissao.rpy:450-453`, `intermissao_fluxo.rpy:151-153`, `mapa_screen.rpy:816-823` |
| Clique, Enter ou Espaço durante trajeto | Retorno imediato das screens de marcador/transição | Pulo explícito em `mapa_screen.rpy:790-806,841-849`; cliques rápidos podem tornar a imagem imperceptível, mas isso não foi reproduzido |
| Mesmo POI | `im_deslocamento_info` retornaNone | Sem deslocamento, correto pelo modelo atual |
| Outra sala no Prédio da equipe/Instituto/República ou outro prédio com `interno=None` | MeioNone, sem screen de meio; destino substitui o fundo | Configuração explícita em `mapa_cidade.rpy:47-64`; não falta de PNG |
| Salas diferentes da Torre | Meio interno `elevador` | Deve usar `transicao_elevador.png`, `mapa_cidade.rpy:79-81` |
| Salas diferentes do casarão | Meio interno `escada` | Deve usar `transicao_escada.png`, `mapa_cidade.rpy:65-67` |
| Tempo livre pulado | `persistent.im_pular` encerra o bloco antes do mapa; opção Pular na abertura faz o mesmo | `intermissao_fluxo.rpy:33-43`; `agenda_semanal.rpy:138-145` também evita a noite. Não deve ser confundido com defeito de renderização |
| Ação indisponível/gate falha | `im_preparar`/validação pode retornarNone antes de deslocar | `intermissao_fluxo.rpy:85-87,106-107`; sem ação, não há viagem |
| “Movimento dos personagens: não” | Não é consultado por `im_transicoes_ligadas` | Desliga transform de personagens e dissolve de CG; não deve ser apresentado como controle do PNG do trajeto. `screens.rpy:935-937`, `cgs.rpy:31-34` |
| Mudança de capítulo/viagem do roteiro principal | Troca por `scene bg ... with fade/dissolve` ou tela preta conforme a cena | Não chama automaticamente `im_deslocar`; é outro fluxo, descrito abaixo |

### Roteiro principal: integração parcial deliberada das imagens de viagem

O início chama `scene_1_quarto`, que termina em tela preta e salta para `scene_2_escritorio` (`game/story/act1_descoberta/scene_1_quarto.rpy:166-172`). Saúde mostra diretamente exterior/interior em `scene_2_escritorio.rpy:8,15`; não chama a screen ilustrada do trajeto. `game/script.rpy:4-15` esclarece esse salto: a linha comentada `call scene_2_escritorio` **não significa cena perdida**, porque ela já foi atingida pelo jump da abertura. Startup/Corporativo seguem para suas próprias cadeias.

Exemplos concretos com percurso próprio:

- `scene_4_retorno_casa.rpy:8-20`: `bg transito_noite` e depois quarto; não usa `transicao_onibus`.
- `scene_5_preparacao_entrevista.rpy:12,25,35`: quarto, `transito_manha`, escritório; sem chamada a `im_deslocar`.
- `scene_21_avaliacao_final.rpy:35-50`: `transito_tarde`, fachada Instituto e sala das médicas; são três fundos explícitos, não o sistema de trajeto do mapa.
- `rota_startup/st_18_lancamento.rpy:138-145`: `transito_tarde` e auditório; também não usa o novo PNG do ônibus.
- `scripts/mechanics/agenda_semanal.rpy:129-156`: noite opcional começa diretamente na sala de estudo com fade; sem viagem ilustrada de entrada.

Isso é uma **lacuna de uniformidade**, se a expectativa for “toda viagem deve exibir as seis imagens novas”. Não há hook global que transforme toda mudança de cenário em cena de deslocamento. Uma decisão futura precisa separar corte de capítulo, ida a pé, trajeto real e mudança de sala, mantendo horários/custos já existentes. Esta auditoria não altera esse comportamento.

## Hooks, show/hide e possíveis interferências

- `ui/styles/fala_destaque.rpy:77-91` intercepta `config.show` para acrescentar foco/respiração somente a tags de personagens com posição explícita. A screen adiciona diretamente o fundo de trajeto; esse hook não o esconde.
- `scripts/mechanics/cgs.rpy:10,65,77-88` usa camada própria e limpa CG ao trocar label. Não limpa a screen de transição nem a camada master inteira. Uma CG esquecida é protegida pelo callback, não convertida em fundo preto do trajeto.
- No pacote, os hooks de áudio (`game/logic/audio_local.rpy`, funções `rw_audio_transport`/`rw_audio_transport_stop`) manipulam canais/estado de áudio, não `scene/show/hide` do PNG. A revisão1.7.1 tem mudanças de música/voz, mas o chamador de telas de transporte continua com hash idêntico.
- A screen de deslocamento é modal/zorder50; a de trajeto modal/zorder60. Seus próprios botões transparentes recebem pulo, mas não têm fundo opaco. O cartão, por outro lado, tem `Solid` escuro por decisão explícita.
- Foram encontrados vários `scene black` ao final de semanas/cenas; eles pertencem ao roteiro. Sem saber em qual passagem o jogador estava, não se pode atribuir toda tela preta a falha da imagem de transição.

## Risco de preferências e saves entre clones

O valor **idêntico** `config.save_directory = "TheRequirementsWhisperer-1751340603"` aparece em:

- base canônica e pacote1.7.0: `game/options.rpy:152`;
- outro clone1.2-campanha: `options.rpy:149`.

Isso configura o mesmo namespace de saves/persistent para o mesmo usuário. Uma preferência de transições desligada pode continuar ao trocar executável/versão; instalar outro ZIP não garante preferências novas. É uma colisão de configuração comprovada pelo código, **não evidência de que um save concreto já foi corrompido ou de que a pessoa estava jogando o clone errado**. Nenhum save/persistent foi apagado, resetado ou desserializado nesta auditoria.

## Achados acionáveis e limites

| Prioridade | Achado | Próxima verificação ou decisão |
| --- | --- | --- |
| Alta | Causa específica do relato ainda não identificada | Registrar label/rota/local de origem/destino e o estado de “Transições” na partida. Um percurso elegível com opção ligada e sem pulo que continue sem imagem exige reprodução no motor pelo coordenador |
| Alta | Preferência única controla tanto dissolve quanto as cenas ilustradas do mapa | O código confirma esse acoplamento. Decidir se a intenção do produto é desligar a ilustração também; não presumir que “sem animação” deveria significar “sem cena” |
| Alta | Dois projetos distintos usam o mesmo diretório de saves | Rever namespace somente com plano de compatibilidade/migração; não apagar saves e não renomear silenciosamente durante esta tarefa |
| Média | As seis imagens novas só são chamadas pelo sistema de intermissão | Selecionar quais viagens lineares precisam adotá-las; não tentar resolver com merge de outra branch |
| Média | Existem12commits exclusivos no clone alternativo, de escopo diferente | Se o usuário quiser recuperar a campanha laboratório, comparar essa funcionalidade separadamente e declarar o caminho; não importar por coincidência de nome do repositório |
| Baixa | Metadados do build não guardam SHA do commit | Em entrega futura, registrar SHA e revisão de arquivos no relatório de pacote. A evidência desta entrega foi reconstruída por comparação de bytes |
| Não confirmado | PNG ausente/fora de branch no pacote1.7.0 | A comparação contradiz essa hipótese para os seis PNGs e as fontes centrais examinadas |
| Não confirmado | Hook de personagem/CG/áudio esconde a transição | Não foi encontrado esse comportamento no caminho lido; só reprodução do episódio pode confirmar outra interferência |

Verificações desta tarefa: refs e ancestralidade local, identidade dos dois clones, hash do ZIP,14membros críticos do ZIP contra a extração, todos os2.174arquivos de `game/` extraídos contra o checkout e5compilados centrais adicionais. Nenhum SDK foi executado e nenhuma preferência real da partida foi observada. O relatório não afirma que o jogador está equivocado; delimita o que a evidência já exclui e onde a reprodução deve começar.
