# Evolução 2.5D: registro para a integração

Mais novo no topo. Nada aqui está na `main` nem foi enviado (sem push). Base: `main` em `e6563980`.
Cada agente registra o detalhe em `docs/evolucao25d/changelog/<grupo>.md`, na própria branch.

## Eventos

- 2026-12-24 20:50 | Junção final na branch `juncao-cenas` (sobre `155ab0ce`, sem push, `main` intacta): beijo no ponto e roupas das tintas (`ad2184dc`, merge `3db05c19`), terceira revisão dos diálogos (`b40ea333`, merge `726ba7e6`), listas fora dos rostos (`efed084c`, merge `55b97db9`) e falas da sopa e do cartaz (`c4b949d1`, merge `b327372b`). Conflitos só em `20_plaquinha.rpy`, num teste e nos dados gerados, que foram regerados.
  - Correções: "continuar" e "encerrar" têm resposta própria nos 47 contatos, e a despedida encerra a conversa até ela ser aberta de novo; os fundos do ponto de ônibus ganharam ligação de som; "sala do campus" sai destacada; o passo final do guia voltou a ter uma frase só; cada captura de `sopa_com_e_sem_joice` tem o seu nome.
  - Validação: lint limpo; 759 testes Python (2 pulados) e 49 de `tools/audio`; 240 suítes do motor, com a `favores_campanha` inteira (33 partidas e `jantar_da_campanha_ao_retorno`); autopiloto 15 de 15. A partida com `--safe-mode` ficou com outro agente.
  - Na primeira passada, 19 suítes falharam. Três pediam correção: `tutorial_guiado` (o texto do guia), `finais_telas` e `gestos_figurinos_joice` (testes anteriores às tintas e à pose nova). Uma pedia só a pasta de saída. Duas dependem de saves antigos. As outras 13 passaram na repetição; quatro pararam em telas abertas pelo controle ligado ao PC, e as demais são atribuídas à perda de foco da janela ou à carga. Por isso `game/tests/global.rpy` agora ignora controle e foco em teste. `favores_historias` caiu uma vez com 0xC0000374 antes do primeiro caso e passou nas sete repetições; causa não encontrada.
  - Fora do escopo, por dependerem de saves antigos: `temas_restantes_save` e o caso `save_original_defaults_e_continuidade` de `preservacao_integracao`. `check_locality_catalog.py` e `check_catalog_preservation.py` acusam o mesmo que na `main`.

- 2026-12-24 18:05 | Junção na branch `juncao-cenas` (base `61231319`, sem push, `main` intacta): `sopa-opcional` (`935fea32`, merge `b868f32d`) e `destaque-ajuste` (`5eca3cfe`, merge `a071cc0b`), sem conflito; `dialogos-ajuste` ficou de fora. Ajuste `348a621e`: "Na entrada da república", fala nova da sopa, passa a ganhar destaque. Lint limpo; 756 testes Python e 49 de `tools/audio` passaram; 42 suítes do motor passaram (`favores_campanha` só com os conjuntos A, J e K); autopiloto 15 de 15 e uma partida com `--safe-mode`. Capturas do motor precisam de `--overwrite-screenshots`: `sopa_com_e_sem_joice` usa o mesmo nome de imagem em casos diferentes. `presenca_elenco` estourou a espera de 5 s com a máquina ocupada e passou na repetição.

- 2026-12-24 | Claude Code | Promovido `f7dc74fe` para a main local, sem push. Em andamento: cenas opcionais (sopa e cartaz), correções de diálogo, destaque de nomes e nova revisão de texto.

- 2026-12-24 | Revisão final de perdas (`fe997d87..6f1bcdea`): sem perda em merge nem teste afrouxado; um link e dois trechos desatualizados nos guias devolvidos à junção. A página `novidades` removida em `8f557da9` é recuperável de `ddb6b8ab`.

- 2026-12-24 11:58 | Guia visual commitado (`2b2e2ae0`) e traduções repetidas removidas (`6f1bcdea`); iniciada a revisão final de perdas (Sonnet, só leitura) em paralelo à bateria.

- 2026-12-24 | Decisão do dono: sem compromisso com saves antigos; as três suítes de compatibilidade ficam fora do escopo.

- 2026-12-24 | As quatro suítes dadas como dependentes de arquivo externo serão rodadas de verdade: uma só precisava de `docs/` na cópia; três precisam de saves gerados nas versões antigas.

- 2026-12-24 | `visual-final` pronta (`5cc5710f`): contraplano da cabeceira, olhos do colega, pose da Aline, nove reações, rótulos da rede. Junção e bateria completa pedidas. Uma execução `--enable-all` sobrescreveu saídas antigas em `audio-contextos`, `favores-piloto-20261114` e `integracao-rotas/capturas` e apagou 8 `copa_*` .new/.diff (temporários).

- 2026-12-24 | Temas dos favores prontos (`2ecc731d`): 10 versões em 5 famílias; geração em lote duplo foi 47,7% mais rápida; 145 testes Python e 82 casos do motor. Junção pedida.

- 2026-12-24 | Dono liberou o PC: até quatro janelas de jogo na validação.

- 2026-12-24 | Temas dos favores pedidos (Astra): lugar na chegada, tema na atividade, agitada no clímax; cinco famílias novas a partir das faixas `favor_*`.

- 2026-12-24 | Identidade musical instalada (`d4cf08e9`): 21 loops em sete temas; 56 OGG e 11 MP3 antigos mantidos com uso definido; 144 testes Python e 39 casos do motor passaram. Junção pedida.

- 2026-12-24 | Dono viu rótulos sobrepostos no mapa da rede com texto maior (passo a passo, sala 2). Correção pedida em `visual-final`.

- 2026-12-24 | Dono apontou a pose `faixa` da Aline (braços contradizem o texto). Refazer em `visual-final`, com varredura de outras poses de ação.

- 2026-12-24 | Dono aprovou as amostras: temas novos como centrais, antigas com usos específicos (nenhuma apagada). Iniciada a instalação (Astra, `audio-identidade`).

- 2026-12-24 | Disco: removidos 27 worktrees já contidos em `evolucao-total`, sem alterações nem links (branches mantidas); X: de 3,9 para 148 GB livres. `rev1212-main-e4b7` (81 GB, cópias de teste de 12/12) em mudança para `D:\\dev-tmp-arquivo\\`.

- 2026-12-24 | Áudio pronto (`373421d4`): alarme, sons de gestos, vozes (66 bancos) e amostras de leitmotiv, abertas para o dono aprovar. Intermediários em `audio-identidade/` não apagados (bloqueio de política do worker).

- 2026-12-24 09:35 | Teste `jogos_convivencia` falhou por tempo às 09:15 e travou uma janela na tela de erro; processo encerrado. Falta saber se a falha é do teste ou do jogo.

- 2026-12-24 | Checklist Astra concluído (relatório em `revisao-regressao/`). Iniciados: áudio (Astra; correções e amostras de leitmotiv para aprovação) e `visual-final` (Sonnet; contraplano da cabeceira, emotes, um rosto). Guias com links quebrados devolvidos à junção.

- 2026-12-24 | Junção em `8f557da9` com o encontro/finais; corrigido um relógio que voltava de 14h para 10h20 em `st_16b_duas_noites`. Dois defeitos visuais no convite devolvidos ao implementador.

- 2026-12-24 | Dono: identidade de áudio por cena/personagem conforme a importância; leitmotiv em versões calma, média e agitada; referências de bossa e jazz; contrastes como 8-bit no hacking. Enviado ao revisor Astra.

- 2026-12-24 09:05 | Testado: GPT-6.3-Astra no Codex ouve áudio embrulhado em MP4 (acertou 4 bipes descendentes e o chiado); `.wav` direto falha. Revisor instruído a ouvir trilhas e interjeições, propor músicas com brainstorming e reaproveitar os emotes existentes.

- 2026-12-24 09:00 | Dono acrescentou ao checklist: sons e trilhas (pode gerar novas), uma interjeição por NPC e emotes sobre a cabeça; revisão do checklist passa ao GPT-6.3-Astra.
- 2026-12-24 | Revisão lote 3 (Sol): 7 achados no encontro/finais (4 P2, 3 P3), enviados ao implementador.

- 2026-12-24 | Encontro, namoro, ranking, finais e retrospectiva prontos (`47cb96e4`). 10 de afinidade passa a ser alcançável na semana 4 (acréscimo de 0,5 em quatro tipos de interação, uma vez cada). Enviado à junção; página aberta para o dono.

- 2026-12-24 08:53 | Dono liberou quantos agentes forem necessários. Revisão do encontro/finais (lote 3, Sol) iniciada em paralelo, sobre `16901fdf`.

- 2026-12-24 | Checklist do dono (7 itens) enviado a um agente Sol. Já confirmado: a vista do quarto com cabeceira em primeiro plano está no projeto sem cena que a use. Guias passam a receber as novidades no lugar certo, sem página de changelog.

- 2026-12-24 | Celular retirado da ilustração da abertura (`5c717aa3`). Capturas da abertura no guia ainda mostram o quarto antigo: recapturar na atualização final do guia.

- 2026-12-24 | Cenários `5f5f580d` juntados (conjunto `520b2872`). Fala do celular ficou sem lugar para combinar com a tela; pedido tirar o celular da ilustração `t1`.

- 2026-12-24 | Cenários concluídos (`5f5f580d`): mesas em todas as variações, abertura e mesa da noite refeitas no quarto novo, fachadas. 752 testes Python passam. Página aberta para o dono. Falta só o encontro/finais.

- 2026-12-24 | Junção em `f8c21e23` (cidade viva, cenas da Joice, cenários até `5794206e`, guia, correções de saves). As 10 falas divergentes eram reescritas posteriores. Decisão: `romance-finais` entra antes da bateria final, numa leva só, para validar uma vez.

- 2026-12-24 08:15 | Máquina parada de ~02h às 08h12 (relógio do sistema saltou; sem registro de queda). Trabalho íntegro e commitado. Três agentes retomados.

- 2026-12-24 | Auditoria de regressão (Sol, sobre `fe997d87`): 49 merges comparados, 36 de 39 branches contidas, nenhum binário descartado nem arquivo zerado. Perdida só a contagem de telas dos minijogos no autopiloto; guia ainda fora; 10 de 121 falas com redação diferente a conferir.

- 2026-12-24 | Dono: saves antigos com flags ausentes não precisam de tratamento. Sai o achado P3; os outros três (retorno, imagem, relógio) só com correção mínima.

- 2026-12-24 | Revisão lote 2 (Sol): 4 problemas com saves antigos (1 P1, 2 P2, 1 P3), enviados à junção. A pedido do dono, auditoria de regressão da integração iniciada (Codex Sol, `revisao-regressao/`).

- 2026-12-24 | Dono ainda vê o quarto antigo. Fundo da manhã correto, mas a ilustração da abertura (`cgs/t1.png`) tem outra disposição. Enviado a `cenarios-correcao`, junto com a busca por outras artes do quarto.

- 2026-12-24 01:30 | Queda de luz às 01h23 cortou a junção dentro de `cenarios-correcao` (índice corrompido, 136 arquivos zerados). Nada único perdido; worktree voltou a `0d318780`. Demais worktrees, checkout principal e objetos do git sem arquivo zerado. Três agentes retomados. Uso: Claude 43%, Codex 81% de saldo semanal.

- 2026-12-23 22:30 | Dono viu quarto antigo nos testes: era a janela de `cenarios-correcao`, anterior a `8f0ec4fd`; a junção tem o quarto novo (hash conferido). Cenários vai juntar a base antes de entregar.
- 2026-12-23 | Cenas da Joice e sofá prontas (`95852842`), enviadas à junção; página aberta.

- 2026-12-23 | Cidade viva fase 2 pronta (`d88b90c5`): 16 cenas com trajeto, fachada ou corredor; relógio, câmera e sumiço de Lucas corrigidos. Enviada à junção; página aberta para o dono.

- 2026-12-23 22:12 | Dono: a queda foi falta de luz. Passam a valer duas janelas de jogo. Conferido: quatro agentes rodando.

- 2026-12-23 22:10 | Terceira queda do PC hoje (19h32, 20h32, 21h42; Kernel-Power 41, sem tela azul nem WHEA). Trabalho íntegro. Passa a valer uma única janela de jogo na máquina; quatro agentes retomados.

- 2026-12-23 | Junção em `6d2dab9b`: 4 correções da revisão, queda do motor (causa: desenho sem placa de vídeo, 4/4 quedas antes e 0/4 depois), quarto e rostos. Lint e 743 testes Python passam. Abertas: `cgs_favores_sete` (tempo, já na base) e 4 que dependem de arquivos ou saves externos.

- 2026-12-23 21:17 | PC reiniciou de novo. Worktrees íntegros (sem lock, merge pela metade ou arquivo vazio), três vagas órfãs liberadas, cinco agentes retomados (rostos já concluído e juntado).

- 2026-12-23 | Dono: encontro libera com 10 de afinidade com Joice, em qualquer semana, e depende muito dos favores e interações anteriores. Spec atualizada e enviada a `romance-finais`; medir antes se 10 é alcançável.

- 2026-12-23 | Dono: conferir as mesas em todas as variações, não só à noite. Enviado a `cenarios-correcao`.

- 2026-12-23 | Dono: itens da feira (noite) ainda na borda da mesa. Enviado a `cenarios-correcao`, com teste de base dentro do polígono do tampo para todas as mesas.

- 2026-12-23 | Rostos concluídos (`1f20ea92`): 517 poses com boca vistas ampliadas; 244 peças refeitas, retocadas ou aparadas (128 bocas com defeito real). 32 peças com falha mínima de queixo ficaram. Enviado à junção.

- 2026-12-23 | Dono: Joice ainda baixa no sofá (semana 5); subir para assentar. Enviado a `joice-composicao`.

- 2026-12-23 20:35 | Sessão anterior caiu. Três vagas de jogo órfãs liberadas; seis agentes retomados. Regra de testes: uma vaga por agente, só suítes afetadas; bateria completa uma vez, no conjunto final.

- 2026-12-23 | Dono: resumo final como retrospectiva lúdica, animada e ilustrada, com ícones das conquistas. Acrescentado a `romance-finais`.

- 2026-12-23 | Dono pediu encontro/namoro com Joice e finais múltiplos com ranking D–S+, a meu critério. Spec em `romance-finais/spec.md`; agente Opus High em `romance-finais`. Decisão minha: namoro não conta no ranking. Proposta: promover o pacote atual antes e este numa segunda leva.

- 2026-12-23 | Dono restringiu: corrigir só onde Joice parece flertar com outro NPC; sozinha com o jogador, o flerte fica.

- 2026-12-23 | Dono avaliou `novidades.html`: resto bom; corrigir Joice com olhar romântico no cartaz (NPC + jogador primeiro, jogador a chama), posição no sofá, composições que parecem flerte. Cozinha com Joseph já trocada no jogo; o guia mostrava arte antiga. Agente `joice-composicao`.

- 2026-12-23 | Rostos, segunda passada: 21 das 33 poses não confirmadas tinham defeito (a primeira auditoria falhou nelas). 178 poses apontadas por busca ainda por rever ampliadas; enviado ao revisor.

- 2026-12-23 | Guia visual `novidades.html` (`guia-visual` `8c221480`, 665 imagens, ~34 MB), aberto para o dono. Regerar após as junções (`tools/guia/novidades.py`). Links das gravações apontam para X: — trocar ou remover antes da limpeza.

- 2026-12-23 | Quarto da manhã refeito igual ao da noite (`telas-corrigidas` `8f0ec4fd`), aberto para o dono; enviado à junção. Quarto anterior guardado como `bg quarto_manha_cabeceira`.

- 2026-12-23 | Revisão independente (ctx_bb02fae03686): 1 P1 (laboratório consome a entrada ao cancelar), 3 P2 (lanterna sem desistir, ateliê grava ao exibir, borracha conta cor apagada), 1 excesso. Enviados à junção; re-revisar só o que mudar.

- 2026-12-23 | Astra (ctx_f9ef63a05d9e): queda do motor é leitura fora da superfície ao reduzir o notebook do quarto (jogador comum também passa). Mitigação `optimize_bounds=False` enviada à junção; não reproduzida ao vivo.

- 2026-12-23 | Dono pediu o HTML visual atualizado em paralelo. Agente Sonnet em `guia-visual` (sobre `b994f1ae`); regerar após as últimas junções.

- 2026-12-23 | Relatório parcial da junção (`b994f1ae`): 112/121 diálogos, 7 achados do mapa, lint e 743 testes; suíte completa em andamento, com falhas abertas. Queda do motor (3x, `librenpython.dll`) enviada ao Astra; 31 poses sem confirmação voltaram ao revisor de rostos.

- 2026-12-23 19:14 | Junção geral em `b994f1ae` (limpa). Revisão independente iniciada (Codex `gpt-6.2-sol` medium, diff `dd2e5aac..b994f1ae`).

- 2026-12-23 | Dono: objetos de cena ficam separados (profundidade e destaque); sombra não precisa ser perfeita. Priorizar assentamento, inclinação e escala.

- 2026-12-23 | Dono: itens flutuando na mesa da feira (Praça das Palmeiras, semana 7). Enviado a `cenarios-correcao`; vale como critério para todas as mesas com itens colados.

- 2026-12-23 | Astra (ctx_dff20f2bc674) entregou `gerador-imagem` (`5a4a1d02`): pedido literal, coerência espacial, candidatas, validação do PNG. Images 2.6 confirmado no Codex; variante não identificável sem API paga. Juntar depois de `cenarios-correcao` e da correção do quarto.

- 2026-12-23 | Codex CLI atualizado de 0.179.0 para 0.180.0 (autorizado). Sobra `AppData\Local\nvm\v22.21.1\node_modules\@openai\.codex-MesVYzAM` presa por processo antigo; apagar quando os agentes Codex encerrarem.

- 2026-12-23 | **Dono aprovou a alteração das bocas.** Pediu Astra para o script de imagem (worker Codex `gpt-6.3-astra` medium, `gerador-imagem`) e seguir com posições, sombras etc. (`cenarios-correcao`).

- 2026-12-23 | `cidade-viva` fase 1 (`6d4f77d8`): 45 planos e `cidade_trajeto`. Fase 2 (inserir nas cenas) iniciada sobre `4798c5c9`.

- 2026-12-23 | Auditoria de cenários: 24 defeitos (10 altos). Correção disparada (`cenarios-correcao`). Atualização do Codex CLI agendada para quando não houver geração. Imagens consomem o limite semanal do Codex (17% usado); créditos extras estão ativados e só entram depois do limite.

- 2026-12-23 | **Dono aprovou os lábios** como estão (sem mais cor).

- 2026-12-23 | Dono aprovou refazer o quarto da manhã com a disposição da noite, e pediu o modelo de imagem mais novo (Images 2.6, anunciado em 04/11, disponível no Codex; nomes de API Sunburst/Flare, pagos, não usados). `gerar_codex.py` passa a acionar com `gpt-6.2-sol`.

- 2026-12-23 | Rostos revisados (`rostos-revisao` `0daacd5b`, `252bba58`): 181 peças corrigidas em 37 personagens, nenhuma removida. Enviado à junção. Dono decide se quer mais cor de lábio em alguém.

- 2026-12-23 | Quarto corrigido (`telas-corrigidas` `f7815556`), enviado à junção (mover a lâmpada da st_14). Minha ressalva ao dono: a cabeceira vista por trás pode parecer pé de cama; o quarto de dia e o da noite têm disposições diferentes.

- 2026-12-23 | Dono: "parecem erros básicos" nas imagens. `gerar_codex.py` usa o `image_gen` embutido do Codex 0.179.0; metadado dos PNGs diz só `gpt-image`, sem versão. Auditoria visual de todos os cenários disparada (`cenarios-auditoria/`).

- 2026-12-23 | Dono: cabeceira do quarto fora de perspectiva (e notebook com cara de adesivo). Enviado a `telas-corrigidas`; juntar o commit novo em `evolucao-total`.

- 2026-12-23 | Auditoria de mapa e horários (Codex `gpt-6.2-sol` medium, ctx_6bff86def7a5): 7 achados (2 duplicações de presença, 2 status no mapa, 1 celular, 2 deslocamento/relógio), nenhuma duplicação em agenda fixa. Enviados à junção; repetir o script no commit final.

- 2026-12-23 | Dono tem reset do Claude até 25/12: sem modo economia. `cidade-viva` passou do Codex (parado) para Claude Opus High; `mapa-tempo` segue no Codex.

- 2026-12-23 | Dono: verificar transições, deslocamentos (ônibus, metrô, trânsito), fachadas, interior de prédios, contexto das cenas, mapa (status e lugar), ninguém em dois lugares, horários. **Item da revisão final.** Workers Codex `gpt-6.2-sol` medium: `mapa-tempo` (ctx_6bff86def7a5) e `cidade-viva` (ctx_ab2a182ab66d). Claude em Economia (47% semanal, 113 h para renovar); Codex normal (85%).

- 2026-12-23 | `joice-jogador` pronta (`3841f548`, `1f720e26`): escolhas em todas as cenas de Joice e nos 8 contatos sem resposta. Todas as partes de cena entregues à junção; faltam `rostos-revisao`, diálogos, validação e revisão independente.

- 2026-12-23 | Fatos de saúde conferidos (`revisao-cenas/saude-fatos.md`): três ajustes enviados à junção. Seguem sem revisor humano: registro em prontuário e goma (médico); quem aprova e quem é avisado (proteção de dados).

- 2026-12-23 | Dono: batom de Joice some na boca aberta; revisar rostos de todos os personagens. Agente dedicado (`rostos-revisao`). A promoção para a `main` espera esta revisão.

- 2026-12-23 | `temas-restantes` pronta (`cd9c4d9d`), enviada à junção. Conferência de fatos de saúde disparada (`revisao-cenas/saude-fatos.md`); falta revisor humano de saúde. Revisão independente de código ainda por fazer sobre o conjunto. Falta: `joice-jogador`.

- 2026-12-23 | `ext-historia` com o almoço de Sônia (`e193e9cc`, `03ce9fdb`), semana 5, no caminho principal. Enviada à junção. Faltam: `joice-jogador`, `temas-restantes`.

- 2026-12-23 | `ext-favores` refeita (`913466bd`, `85c6b124`): jogador no centro, escolha em todas as 9 etapas; Joice 319 falas contra 253 da segunda. Enviada à junção, com o ponto do menu cobrindo rostos.

- 2026-12-23 | `joice-portfolio` pronta (`d232d3e5`, `05351c73`): sete encontros, ateliê, três fases da lojinha. Enviada à junção geral. Assinatura aparece em três desenhos; faixa das tulipas foi ao gerador (já informado ao dono).

- 2026-12-23 | **Primeira junção concluída**: `evolucao25d-final` em `fcbe0cea` (lint, 732 testes, suítes como instalação nova, saves antigos, autopiloto 6 de 6; corrigido travamento em save antigo com rosto). Junção geral iniciada (`evolucao-total`).

- 2026-12-23 | Revisão do opcional: 138 itens (23 confundem) em `revisao-cenas/opcionais.md`. Parte de Joice disparada já (`joice-jogador`); resto na junção. Conflito a resolver: cartaz falso (`temas-restantes` semana 5 x `jogo-rede` semana 7).

- 2026-12-23 | Revisão de startup e corporativo: 60 pontos (11 confundem) em `revisao-cenas/startup-corporativo.md`. Tempo livre que leva para casa antes de cena no trabalho aparece também na Saúde: uma correção em `intermissao_fluxo.rpy` na junção.

- 2026-12-23 | Revisão da Saúde: 55 achados (7 confundem, 28 estranham, 20 polimento) em `revisao-cenas/saude.md`. Almoço de Sônia e apresentação de Guto enviados aos autores; os 43 da base entram na junção.

- 2026-12-23 | Dono: toda cena precisa justificar a presença do jogador, e os NPCs falam com ele ([player_name]); o jogador não tem rosto.

- 2026-12-23 | Dono: nos favores novos só Joice interage; o jogador tem de ser o centro, com escolha de resposta. Correção pedida (`ext-favores`) e critério somado à revisão de cenas, portfólio e temas restantes.

- 2026-12-23 | Dono pediu revisão de todas as cenas (transições, contexto, narração). Três revisores só de leitura (`revisao-cenas/`); aplicar na junção e conferir no jogo.

- 2026-12-23 | `ext-favores` pronta para junção (`5027ce9a`, sobre `52d16feb`): três favores com Joice, grade 21 lugares. Declarações de imagem duplicadas com `ext-celular` (ficar com uma). Os três lotes de extensão estão prontos.

- 2026-12-23 | `jogos-ludicos` (`672481ae`, `3a77542f`): contorno com duas soluções na Sombra.

- 2026-12-23 | `telas-corrigidas` (`7f08dd61`): notebook do coworking de costas, vira só quando mostra conteúdo. Três celulares no suporte seguem de tela para nós (aparelhos de teste, sem ninguém usando). Refazer catálogo na junção.

- 2026-12-23 | `ext-historia` pronta para junção (`1b7a0381`). Na junção: não deixar voltar `joice_visita_joseph`/`joice_visita_kaua` em cgs.rpy; rodar `tools/linhas_citadas.py --corrige`. Falhas de outras bases: planos_startup, audio_cenarios, três em tools/. Mesa noturna do coworking enviada a `telas-corrigidas`.

- 2026-12-23 | **Dono autorizou: integrar, validar tudo junto e promover** para a `main` (local). Push ainda não autorizado. Preservar as mudanças não commitadas do dono no checkout principal.

- 2026-12-23 | Dono: seguir orquestrando e implementando. Segunda solução na Sombra pedida (recomendação). Próximo: fechar a junção da primeira leva e juntar as branches prontas.

- 2026-12-23 | **Aprovado pelo dono:** versões novas do abraço e do tapete (`joice-detalhes`).

- 2026-12-23 | `joice-detalhes` (`d656357d`, `93621bef`): abraço em meio-termo com a blusa original e tapete em plano aberto (vale também para a semana 3); limite em compatibilidade_joice de 0,40 para 0,35. Mostrado ao dono.
- 2026-12-23 | `jogos-ludicos` pronta para junção (`0eface6b`): Shiu!, Lâmpada e Sombra. Sem revisão independente; ideia em aberto (contorno com duas soluções na Sombra); notebook no peitoril do epílogo é defeito anterior, a corrigir na junção.
- 2026-12-23 | `ext-celular` (`7c6cd5d8`): sa_s6 movida para `scene_18`, toda partida da Saúde com Joice conhecida passa. Pronta para junção.

- 2026-12-23 | Dono: versões atuais do abraço e do tapete boas e sugestões aceitas; ajuste fino em `joice-detalhes`, a mostrar antes de juntar.

- 2026-12-23 | **Aprovados os cinco momentos curtos em todas as rotas** (somados a `temas-restantes`). Reenviados ao dono os detalhes do abraço e do tapete de Joice.

- 2026-12-23 | Implementação das três cenas de tema restantes disparada (`temas-restantes`): IA na saúde, vibe coder com Vinícius, cartaz de Joice e Guto. Cinco momentos curtos continuam sem OK.

- 2026-12-23 | **Aprovado pelo dono:** Vinícius de Campinas e as cinco mudanças de `diversidade.md` (inclui Dona Nair de Feira de Santana; Jorge e Mateus adiados). Aplicar na junção, junto com os 121 ajustes de diálogo.
- 2026-12-23 | `jogo-rede` pronta para junção (`b068945a`, principal `f8945a9e`): "Feche a saída" com convite na semana 7; 80–96 fps no desktop; web sem medição; ao juntar com Rafa acordado, rodar `tools/emotes_cabecas.py`.

- 2026-12-23 | Astra entregou `dialogos/diversidade.md`: cinco intervenções só de texto; sugere Vinícius (Campinas) e Dona Nair (Feira de Santana) e adiar Jorge e Mateus. Aguarda o dono.

- 2026-12-23 | Desafio "A volta de Caio" no protótipo do portfólio (substitui a visita de 18 combinações); indo para o Ren'Py. Medição da pintura autorizada como quarta janela, uma vez.

- 2026-12-23 | Robô: aprovado desafio final mais difícil (truques novos, opcional, conquista própria).

- 2026-12-23 | Sotaques: proposta (Vinícius SP, Jorge MG, Mateus RS, Dona Nair BA) aguarda OK; Astra validando a diversidade do elenco (`dialogos/diversidade.md`, ctx_4f8a1e6088eb).

- 2026-12-23 | Astra (Medium, ctx_f7bd9cb50477) entregou 59 fichas e 121 ajustes de diálogo (`dialogos/`); fichas copiadas para `docs/personagens.md`. Aplicar os ajustes depois da junção, casando pelo texto original; rodar testes (8 avisos), ver caixa de fala e emojis.

- 2026-12-23 | Cozinha da semana 7 (saúde): Joice com Sônia (receita dela; fogão de Joice quebrado, cozinha da república). Ideia para depois: interação de Joice com Dora.

- 2026-12-23 | Dono: Ingrid mostrando o tablet fica como era (revertido em `telas-corrigidas`); demais correções de tela aprovadas. Semana 7: Joice sai de startup e corporativo (jogador interage); na saúde Joice fica, trocando Joseph por uma mulher de poucas falas (a confirmar). Robô: voltar a regras + teste único.

- 2026-12-23 | `telas-corrigidas` pronta para junção (`21891297`, `eeccac6a`): 15 imagens, cinco casos; `planos_startup` e `figurinos_expressoes` já falhavam na base; refazer o catálogo na junção.

- 2026-12-23 | `joice-semana7.html` aberta ao dono (tirar Joice dos três encontros da semana 7); aguardando decisão por cena. Joice seguiria a feminina com mais falas (355 x 271).

- 2026-12-23 | `jogos-convivencia` pronta para junção (`5ffe7532`, `6c28ee67`): tapa certo, lanterna (casa de Joice à noite) e foto nas três rotas. Sobreposição esperada com `jogos-ludicos`; falha antiga `corp_save_carregado::classificacao`; save no meio de `co_07` depende dos .rpyc antigos.

- 2026-12-23 | Protótipo do portfólio com seis jogos (ateliê, bilhetes, painel, robô sem texto livre) aberto ao dono; implementação Ren'Py em `joice-portfolio` sem commit e sem lint ainda.

- 2026-12-23 | Revisão de diálogos e doc de personalidades com GPT-6.3-Astra (Medium, worker Orca, `dialogos/`). Regras do dono: jogo no Rio; mensagens escritas de celular podem ter emoji e abreviações. Ajustes aplicados depois, pela sessão; conferir no Ren'Py se o emoji aparece.

- 2026-12-23 | Dono: diálogos dos minijogos precisam soar naturais (ex.: "o café bebeu o resto"). Repassado ao portfólio; fazer a mesma revisão de texto em todas as falas novas na junção final.

- 2026-12-23 | `ext-celular` pronta para junção (`8a0fea52`): 12 contatos de Joice, 4 por rota; sa_s6 sendo movida para ponto comum. Falhas preexistentes em celular_feedback (3) e emotes_personagens (5) repassadas à junção. Sem revisão independente.

- 2026-12-23 | `portfolio-joice.html` aberta ao dono (arco semanas 3 a 8, quatro minijogos); implementação em `joice-portfolio` em andamento.

- 2026-12-23 | Ilustração de Kauã refeita (`cb27e820`): monitor e celular de costas, brilho no rosto. `co_qualidade mesa_neutral` (Ingrid) somada à correção das telas.

- 2026-12-23 | Dono confirmou: a autora dos desenhos sabe e concorda com o uso no jogo (pendência de autorização resolvida; assinatura mantida).

- 2026-12-23 | Dono: ilustrações de Joice (j6, j9) ficam como estão; os outros discutíveis a critério da sessão: corrigir os cinco restantes.

- 2026-12-23 | Nova frente `joice-portfolio`: portfólio de Joice com os desenhos reais enviados pelo dono (só recortes da obra, sem perfil da rede), arco semanal, pagamento simulado. Proposta em `portfolio-joice.html`. Pendente: confirmar autorização da autora antes de publicar.

- 2026-12-23 | Auditoria de telas: 2 casos claros (consultório da saúde, cgs/s6) e 5 discutíveis (Bia, Ingrid, janela da startup, cgs/j6 e j9). Correção dos 7 em `telas-corrigidas`.

- 2026-12-23 | Dono: tela virada para o lado errado na ilustração de Kauã (co_16b). Correção pedida, auditoria do jogo todo disparada e regra repassada aos agentes de arte.

- 2026-12-23 | `temas-ataque` corrigida (`96f9411d`): aviso "Adequado" não cobre mais o cartão do chamado; toca `hud_faixa.rpy` (compartilhado, conferir na junção).

- 2026-12-23 | `temas-ataque` pronta para junção (`45b427dc`, `dfcdf38c`): cena co_16b com "Porta fechada, luz acesa" e conversas nas outras rotas; 3 de 10 imagens. Sem revisão independente; 1 teste `test_joice` de tools falha nessa base (conferir na junção).

- 2026-12-23 | Progressão da sala 1 aplicada no protótipo; implementação do "Feche a saída" disparada (`jogo-rede`), convite no fim da semana 7, alerta só depois do registro na sala 3.

- 2026-12-23 | **Aprovados: tapa certo, lanterna e foto.** Implementação em `jogos-convivencia`. Dono sugere reaproveitar uma ideia com Joice em outro momento (qual: a confirmar).

- 2026-12-23 | **Jogo de rede aprovado** ("ficou ótimo"), com ajuste: segundos passos liberados em sequência (E-mail, SMS, App, Chave, por força). Depois do ajuste, implementar no fim da semana 7 (sugestão, sem objeção até aqui).

- 2026-12-23 | Jogo de rede no visual A+C ("Feche a saída", `jogo-rede.html`; anterior em `jogo-rede-v1.html`) e os seis minijogos de convivência jogáveis abertos ao dono; aguardam decisão.

- 2026-12-23 | Prévias das três estéticas do jogo de rede abertas ao dono (`previas-estetica.html`); recomendação: mundo da A com o robô da B. Joice final em `9b744d12` repassada à junção.

- 2026-12-23 | **Protótipo do jogo de rede pronto e aberto ao dono** ("Vaga-lume na rede", `proposta-temas\\jogo-rede.html`); aguarda cinco decisões. Riscos: desempenho na web não medido; falta pose preocupada do Rafa.

- 2026-12-23 | **Aprovados: Shiu!, A lâmpada que apagou e Sombra na tela**; protótipo das outras três. Disparada a implementação: `ext-favores`, `ext-historia`, `ext-celular`, `jogos-ludicos`, `temas-ataque` (base `evolucao25d-final`; briefing em `X:\\dev-tmp\\requirements-whisper\\brief-implementacao.md`).

- 2026-12-23 | **Pedido do dono:** três formas de boca (fechada, com dentes, aberta) e meio-piscar em todas as poses relevantes. Piloto e lote com o agente de arte (`evo-masculino\staging-bocas`).

- 2026-12-23 | **Seis minijogos lúdicos propostos** (`proposta-temas\mais-minijogos.html`, três jogáveis); aguardam escolha do dono. Junção com Joice em `a755dbc7` pedida.

- 2026-12-23 | **Cobertura de rosto vivo em `evolucao25d-final`:** 415 de 423 poses declaradas. Faltam Rafa (2, pose bocejando), Joice rindo (2) e animais (4); retratos e pessoas pintadas em ilustrações são estáticos. Rafa, riso de Joice e retratos pedidos ao agente de arte.

- 2026-12-23 | **Ideia do dono:** minijogo de defesa dentro da rede, inspirado no hacking do NieR:Automata (identidade própria), para apresentar as camadas de segurança. Protótipo para aprovação em `proposta-temas\jogo-rede.html`.

- 2026-12-23 | **Minijogos:** dono aprova todos os quatro e 10 imagens; pede contexto, critério de aceite e fim claros (avaliar com personas) e mais jogos lúdicos em outras cenas, sem substituir os didáticos. Em andamento.

- 2026-12-23 | **Temas novos aprovados pelo dono:** cena por rota e conversas nas outras; vibe coder = Vinícius; cartaz de Joice e Guto com crédito de arte por IA; 7 imagens; começar pelo ataque com Kauã, depois da junção. Lorena sai (ou quase) da cena do vibe coder. Minijogos em brainstorming (`proposta-temas\minijogos.html`), aguardam aprovação.

- 2026-12-23 | Feedback das poses de Joice: manter a sentada junto da em pé, corrigir a mesinha do tapete, refazer a pose de braços abertos fiel à original. Em correção.

- 2026-12-23 | **Joice entregue** em `aeac8f4a`: favor novo em três etapas, três visitas a projetos, 11 imagens; entrega em `evo-joice\entrega`. Todos os sete grupos entregues; repassado à junção. Pendem `favores_campanha` completa e o guia visual ("Quinze favores").

- 2026-12-23 | Proposta dos temas novos aberta para o dono (`proposta-temas\index.html`); aguarda aprovação.

- 2026-12-23 | **Corporativo entregue** em `62ffd1e3` (já com `dd2e5aac`): webp e folhas em `evo-corp\entrega`, 50 imagens, autopiloto até o epílogo em 5 variações. Repassado à junção. Falta só a Joice.

- 2026-12-23 | **Plano de Joice e homens fechado** (`evo-masculino\plano.md`): 372 falas novas, 3 favores, 3 encontros, 12 mensagens. Arte em geração na staging; implementação depois da junção. Atenção: favores passam de 16 para 19 e a grade tem 18 lugares.

- 2026-12-23 | **g3 entregue** em `4160997f` (já com `dd2e5aac`): webps e antes/depois em `evo-g3\entrega`, 29 imagens. 19 de 23 suítes passam; 4 falham também na main. Repassado à junção. `cg_transicao` ainda pode fundir poses.

- 2026-12-23 | **Temas novos (segurança, IA, vibe coder):** pedido do dono, só entram depois de aprovação de uma proposta em HTML (`X:\dev-tmp\requirements-whisper\proposta-temas\`). Kauã também ganha presença.

- 2026-12-23 | Junção antecipada iniciada: branch `evolucao25d-final` (`evo-final-wt`), com saúde, startup, g1 e g2; corp, g3 e joice conforme chegam.

- 2026-12-23 | **Decisão do dono:** Joice passa a ser a mulher com mais presença do jogo (falas e cenas), ainda como sidequest; ganham presença Danilo, Joseph, Vinícius, Bento e Guto. Preferir pares Joice + um deles. Repassado ao planejamento.

- 2026-12-23 | **Pedido do dono: equilíbrio do elenco.** Mais destaque aos homens, sem reduzir as mulheres. Falas na main: F 54% x M 46% (campus/favores 63/37, startup 55/45). Planejamento em andamento (`X:\dev-tmp\requirements-whisper\evo-masculino\plano.md`); implementação depois da junção, sobre a base integrada.

- 2026-12-23 | **Pergunta do dono: horários e condições.** Na junção, validar matriz lugar × manhã/tarde/noite/chuva/ocupado, nas cenas e nas visitas: cada plano novo tem a variante certa ou volta ao original do mesmo horário; nenhuma pessoa flutua, muda de escala ou fica com luz de dia à noite. Corrigir o que faltar.

- 2026-12-23 | **Startup entregue** em `1ef042a0` (já com `dd2e5aac`): `evo-startup\entrega\index.html`, 30 imagens, 5 percursos até o epílogo, 61 saves antigos abrem. **Para a junção:** (1) `cam25_sai` antes de `with` (pessoa dobrada) aparece em corp, saúde, g1, g2 e g3; detectar com `tools\test_transicoes_startup.py`; (2) repetir testes que falharam entre 08:24 e 08:46 (disputa de vaga). Não rodados: texto maior na rota inteira, `compatibilidade_planos`.

- 2026-12-23 | **g2 entregue** em `5d6d51ee` (branch `evolucao25d-g2`, já com `dd2e5aac`): 47 webps e 14 folhas em `evo-g2\entrega`. Lint limpo, suítes do grupo passam, 12 saves antigos abrem. Revisor deve olhar as expectativas mudadas em `corpos_favores` (pose de Dora e Iara) e o limite de rosto sentado em `rostos_vivos`. Compartilhados: `camera25d.rpy`, `rostos.json`, `convivencia.rpy`, `fusoes.py`. Não rodadas: `compatibilidade_planos`, `evolucao_favores_*`, `audio_favores`, suíte completa, autopiloto.

- 2026-12-23 | **Saúde entregue** em `8a5f7a5c` (branch `evolucao25d-saude`, já com `dd2e5aac`): 38 filmes em `evo-saude\entrega`. Lint limpo, 727 testes Python, autopiloto até o epílogo, 36 suítes. Na junção: ela toca trechos de casa em co_03/08/12 e st_03/12/15 (conferir com corp e startup); `campus_noite` gerado e não usado (fundo é do g1). Pendem `colega_jantar` e `gestos_figurinos` paradas no menu de contato (não rodadas na base).

- 2026-12-23 | **g1 entregue** em `c1ad72b3` (já com `eca00260`): 26 webps em `evo-g1\entrega`. Na junção, conferir `at joice_enquadramento()` em `story/joice.rpy`; pendem cabelo de Helena cortado ao carregar save antigo, algumas suítes não rodadas e parte das versões com texto maior e sem transições.

- 2026-12-23 04:03 | **Primeira junção na `main` local**: até `eca00260`, mais o registro `dd2e5aac`. Sem push. Lint limpo. Produtores avisados para trazer a `main`. Worktrees e branches já contidos em remoção.

- 2026-12-23 | Revisão independente da integração (Sonnet): sem bloqueio para partida nova; 1 achado médio e 4 baixos (saves antigos, áudio, celular no quarto) em correção antes da `main`. Arte antiga sem uso continua no build (mantida de propósito).

- 2026-12-23 | Integração concluída em `6b80c6bc` (lint limpo, 727 testes Python, autopiloto sem erro; detalhe em `changelog/integracao.md`). Depois de `26e1753e`, só `6864db7e` muda o jogo. Revisão independente (Sonnet) iniciada.

- 2026-12-23 | Aprovado pelo dono: Joice participa dos três projetos (encontros opcionais), preferindo interação com um colega homem da equipe. Fica na branch `evolucao25d-joice`, em arquivos próprios, com ganchos mínimos nas rotas (entra na junção depois das rotas).

- 2026-12-23 | Pedido do dono: manter os cenários originais como perspectiva alternativa; substituir só onde incompatível, com o motivo anotado no registro do grupo. Vale daqui para frente: nada já feito é revertido. Onde se pensava substituir, avaliar as duas perspectivas, conforme a direção de arte e o tamanho da cena (não é obrigatório).

- 2026-12-23 | Novo pedido do dono: destaque para Joice (cenas enriquecidas e favor opcional de TI), branch `evolucao25d-joice` (`evo-joice-wt`, Opus 5.6 High); Joice saiu do g1. Na junção, entra depois do g1.
- 2026-12-23 | Entrega pedida: página HTML no padrão do guia visual (`docs/catalogo/guia.html`) com todas as cenas e poses novas (Emily, demais e Joice), antes e depois, com animações e explicação de onde cada uma aparece.

- 2026-12-23 | Pedido do dono: ao fim das tarefas, orquestrar sempre a junção dos worktrees e a validação do conjunto, seguida da limpeza dos worktrees já contidos.

- 2026-12-23 | Critério de aceite dos seis grupos: cada cena composta para aproveitar movimento, foco e paralaxe (rotas e favores), rostos vivos também nas poses novas, tabela por cena no registro do grupo e um webp animado por cena.

- 2026-12-23 | Decisão do dono: avisos de item e conquista ficam como estão (cobrem o rosto só por instantes); ajustar apenas cena pontual em que atrapalhar de verdade.

- 2026-12-23 | Inventário e varredura de defeitos prontos em `X:\dev-tmp\requirements-whisper\evo-side-plano\plano.md`; enviados aos seis produtores. Pendente de decisão do dono: avisos que cobrem o rosto.

- 2026-12-23 00:17 | Branches `evolucao25d-{saude,startup,corp,g1,g2,g3}` sendo criadas a partir de `evolucao25d-integracao`, uma por agente (Opus 5.6 High).
- 2026-12-23 00:17 | `evolucao25d-integracao` em `26e1753e`, verificação em andamento (Opus 5.6 High).
- 2026-12-22 | Arte da primeira rodada retirada na integração (`a2b8234b`).
- 2026-12-22 | Seis junções feitas na integração, até `444aec0d`.
- 2026-12-22 | Nove cenas principais aprovadas pelo dono; pedida a extensão às sidequests e demais cenas.

## Branches

| Branch (worktree em `X:\dev-tmp\requirements-whisper\`) | Conteúdo | Situação |
| --- | --- | --- |
| `evolucao25d-integracao` (`evo-integracao-wt`) | rostos + cinco famílias aprovadas | verificando |
| `evolucao25d-g1` (`evo-g1-wt`) | favores de campus, Joice, sala de estudo à noite | produzindo |
| `evolucao25d-g2` (`evo-g2-wt`) | favores externos, interiores e cidade | produzindo |
| `evolucao25d-g3` (`evo-g3-wt`) | favores internos | produzindo |
| `evolucao25d-saude` (`evo-saude-wt`) | rota Saúde, quarto e república | produzindo |
| `evolucao25d-startup` (`evo-startup-wt`) | rota Startup | produzindo |
| `evolucao25d-corp` (`evo-corp-wt`) | rota Corporativo | produzindo |

Já contidas na integração (apagar depois que ela entrar na `main`): `evolucao25d-rostos`, `-profundidade`,
`-prof-escritorios`, `-prof-casa`, `-prof-cafes`, `-prof-reuniao`. `evolucao25d` e `-cenarios` são etapas
anteriores; conferir com `git merge-base --is-ancestor` antes de apagar.

## Aprendizados a levar para `docs/APRENDIZADOS.md` na junção

- Mudança tímida de profundidade foi rejeitada pelo dono: tem de ser perceptível, e a técnica varia por cena.
- Fundo com móvel pintado e personagem em pé por cima parece "em cima da mesa": testar todos os usos do fundo,
  não só a cena aprovada.
- Figurante sem falas segue o traço do elenco; comparar lado a lado antes de aceitar.
- Algumas suítes gravam por padrão em `integracao-rotas\capturas\atual`: redirecionar antes de rodar.
- Reinício do computador corrompeu o índice de um worktree (`bad signature`): guardar o índice, apagá-lo e
  rodar `git reset`, que preserva os arquivos; conferir arquivos zerados. Commit a cada cena pronta.

- Esmaecer entre duas poses diferentes da mesma personagem mostra mãos duplicadas por um instante (visto pelo
  dono em Valéria): trocar a pose de uma vez e deixar a transição para fundo, plano e câmera.

## Ordem de junção

1. `evolucao25d-integracao`.
2. Saúde, Startup e Corporativo.
3. g1, g2 e g3.
4. Revisão independente, lint, testes e as três rotas sobre o conjunto.
5. `main`, com as linhas no `CHANGELOG.md` da raiz.

## Validação de consistência (depois da junção, pedida pelo dono)

Entre os trabalhos:
- o mesmo lugar e horário igual em todas as cenas, favores e rotas (móveis, luz, cores, figurantes);
- escala e altura de cada personagem coerentes entre cenas e planos;
- uma só convenção de câmera (duração, intensidade, quando volta), sem sequência repetida em cenas vizinhas;
- registros e transforms duplicados ou com o mesmo nome e valores diferentes; transições desligadas.

Entre os recursos gerados:
- poses novas contra o desenho original da personagem: rosto, cabelo, roupa, acessórios, traço e mãos;
- fundos e camadas: estilo, perspectiva, luz do horário, bordas do recorte;
- figurantes no traço do elenco; rostos registrados em toda pose nova, sem marca no queixo;
- arquivos órfãos, repetidos ou da primeira rodada.

## Arquivos com risco de conflito

`camera25d.rpy`, `cenario_frente.rpy`, `backgrounds.rpy`, `vida_transforms.rpy`, `rostos.json`,
`emotes_cabecas.json`, `00_comum.rpy`, `game/tests/rostos_vivos.rpy` e `docs/APRENDIZADOS.md`.
