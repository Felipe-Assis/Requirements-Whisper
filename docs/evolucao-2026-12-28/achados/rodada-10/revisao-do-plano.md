# Bloqueia

**Começar agora.** Plano:3,41,88–96 ainda pede o voto da R9, já registrado em `decisoes.md:7,76,108`. Em `votos.md:290–309` o dono aprovou os jogos com ajustes e pediu mais uma rodada antes da implementação, por isso a coordenação deve aguardar o próximo ok explícito e registrar se há parada ao fim de cada onda.

**Base incompleta para os agentes.** Plano:24,33,68,272 pressupõe que a nova pasta veja as referências locais, mas em `6326ff51` o Git ainda não traz a R9 de `votos.md:273–309` nem `docs/restricoes-e-decisoes.md:14–32`, citado por `CLAUDE.md:14`. Antes do despacho, a coordenação deve integrar a documentação autorizada na main, conferir `git show HEAD:docs/evolucao-2026-12-28/votos.md | Select-Object -Last 12` e `git ls-files --error-unmatch docs/restricoes-e-decisoes.md`, e criar o backup nesse ponto sem incluir mudanças alheias.

**Aceite que pode rodar zero suítes.** Plano:45–60,133,137 remete a `mapa-tecnico.md:203–219`, onde não existem as chaves 0A, 0B ou 0C e o laço aceita uma lista vazia. Usar as listas explícitas do lote abaixo, recusar chave desconhecida e exigir casos executados no relatório detalhado de `tests/global.rpy:1–4`.

**Variável ausente na 1C.** Plano:56,160 pede `revisao_percursos`, que lê `os.environ["RW_COBERTURA_DIR"]` e consolida 13 arquivos (`tests/revisao_percursos.rpy:33–36,148,161–166,310–315`). Definir `$env:RW_COBERTURA_DIR = Join-Path $qa 'cobertura'` em pasta inédita, executar a suíte inteira e conferir `alcance-consolidado.json`.

## Corrigir antes da etapa

Leitura estática da main local em 29/12/2026, com `model=gpt-6.3-astra effort=high` conforme o despacho do Orca. “Plano” é `docs/plans/2026-12-29-evolucao-implementacao.md`. Caminhos do jogo partem de `game/`, os das rodadas de `docs/evolucao-2026-12-28/` (`mapa-tecnico.md` em `achados/rodada-6/`) e os do SDK de `renpy/`. Em cada item, o diagnóstico foi verificado e o ajuste é recomendação. Não abri o jogo, o navegador ou a GPU.

### Onda 0

- **Contagem.** Plano:104,114–116,139 promete doze defeitos na 0, mas D7 e D12 dependem da bancada e da arte (`scripts/mechanics/oficina_trocado.rpy:287–290`, `story/rota_startup/st_16_codificacao.rpy:34`) e D10 das abas (`scripts/mechanics/notebook_screen.rpy:244–256`). Fechar nove verificações na 0, incluindo D3 se não reproduzir, mais duas correções de texto do tocador.
- **D5 aponta para a função errada.** Plano:137 e `mapa-tecnico.md:120` reservam `logic/intermissao.rpy:478–488`, que encerra o bloco, mas as falas estão em `story/intermissoes/saude/s01.rpy:15`, `startup/s01.rpy:18` e `corporativo/s01.rpy:19`. Reservar os três arquivos à 0B e dizer “No mapa, a energia aparece ao lado do relógio”, pois os dois ficam no mesmo topo (`scripts/mechanics/hud_faixa.rpy:524,547`, `intermissao_fluxo.rpy:49–53`).
- **D5 voltaria com H10.** Plano:158–159 aplicaria de novo “embaixo do relógio” em `achados/rodada-8/falas/inter-saude.jsonl:232`, `inter-startup.jsonl:73` e `inter-corporativo.jsonl:88`, nas mesmas três falas. A 0B já entrega a versão oral corrigida e a 1C registra as três chaves como resolvidas, com comparação do texto final.
- **D6 tem 49 referências em 20 arquivos de teste.** Plano:137 cita só `favores` para o menu de `story/favores/00_comum.rpy:200–216`, mas `tests/favores_joice_trio.rpy:62–63,178–180` e `tests/revisao_percursos.rpy:53` procuram “Aceitar este favor”. Manter essa parte do rótulo e acrescentar o título público traduzido de `logic/favores_mundo.rpy:163–170`, validar dois convites e uma surpresa e conferir os demais com `rg -n -F 'Aceitar este favor' game/tests`.
- **D1, D2 e D8 podem passar errados.** Plano:137 cita testes que aceitam qualquer pendência preenchida ou comparam a tela à própria fonte (`tests/evolucao_saude.rpy:106–110`, `tests/portal_vagas.rpy:166`), e o filtro do painel ignora `sa_` (`logic/avaliacao_projeto.rpy:78–85`, `logic/finais.rpy:31–36`). Testar ausência de “0 casos” também no próximo passo, usar `FINAIS_PREFIXOS[rota]` no painel com 21 decisões, subconjunto e nota invariável, e comparar o convite com `data/mapa_cidade.rpy:51,58`.
- **C03 tem leitores antigos.** Plano:124,135 deixa a tela para depois, mas `scripts/mechanics/chat_screen.rpy:185` desempacota pares, `logic/namoro.rpy:157–161,287–291` chama `chat_guardar` e `python/chat_backend.rpy:11–16` restaura a lista. Manter a assinatura e uma visão em pares até 2A, com uma única fonte de escrita, ID por entrega e teste de Joice, resposta pendente, releitura e amizade única (`logic/chat_roteiro.rpy:98–109`).
- **D4 tem dois gatilhos.** Plano:137 pede onze escolhas, mas `logic/autosave_marcos.rpy:5–7` desliga só o timer e o SDK força gravação em `exports/menuexports.py:169–170` e `exports/inputexports.py:54–55,196`. A 0C desliga `config.autosave_on_choice` e `config.autosave_on_input` e testa marco seguido de onze menus e entrada de texto, opção desligada, save manual e carregamento sem novo automático.
- **T04 e T05 dependem do mesmo slot.** Plano:129,137,155–156 precisa de mais que `autosave_nome`, limpo em `logic/autosave_marcos.rpy:32–45`, e a tela só lê imagem, data e nome (`screens.rpy:930–939`). A 0A grava contexto serializável via `config.save_json_callbacks` para manual e automático, 0C consome depois e 1B lê `FileJson` e `_ctime` do slot escolhido (SDK `common/00action_file.rpy:285–321`), com testes de duas rotas, contexto ausente, 71h59/72h, opção desligada e uma única exibição após carregar.
- **C09 e J14 ficaram sem endereço de escrita.** Plano:77,114,127,131,185,219 ora prevê três dados novos entre partidas, ora dois, e já existe `persistent.rw_finais` em `logic/finais.rpy:289–312`. Reservar à 0A a ordem persistente por ID de app e `default rw_bastao_avisos` em `logic/state_progress.rpy:2–12`, à 2A a aplicação da ordem e à 3D o teste de zerar cada novidade sem apagar álbum e preferências ou levar fotos de C14 a outra partida.
- **C11 e C16 precisam de exemplos de teste na 0A.** Plano:127,130 remete a `mapa-tecnico.md:41`, que restringe a wiki ao notebook, e `logic/state_time.rpy:7–25` só guarda hora e minuto. Usar `decisoes.md:70` para wiki móvel só de leitura e SGC exclusivo do notebook, e `achados/rodada-8/celular.md:180–189` para rota, semana e dia narrativo explícito, incluindo a chuva de `story/joice.rpy:335–338` e `story/act5_implementacao/scene_18_codificacao_implementacao.rpy:155–156`.
- **Versão do GranaGo.** Plano:18,125–126,216 e `decisoes.md:40` divergem sobre publicação, e `story/rota_startup/st_18_lancamento.rpy:28,94,99` põe aprovação na semana 8. Alinhar o registro à `achados/rodada-6/linha-do-tempo-produtos.md:27` e separar candidata original na 6, candidata efetiva após Rafa e liberação a 10% na 8, testando sem bancada (padrão A), A e B com recusa ou participação e com ou sem conserto quando possível.
- **D3 precisa da cena certa.** Plano:137 cita `g1_planos` e `planos_g2`, mas a captura de `tests/inspecao.rpy:118–136` usa uma preparação artificial e a Startup tem outra tela (`scripts/mechanics/learning_activities.rpy:578–580`). Abrir `story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy:123` e `story/rota_corporativo/co_15_gestao.rpy:50`, capturar antes e depois de preencher duas vagas em ambos os tamanhos, confirmar o botão inteiro e acionável por teclado e toque e repetir save e rollback de `tests/documentos.rpy:337–356`.

### Onda 1

- **H10 tem base aproveitável.** Plano:159 e `achados/rodada-8/ferramentas/confere_falas.py:5–16,28–32` permitem conferir 11 pares TSV/JSONL, e encontrei 4.554 chaves distintas, todas com o original na linha atual, mas 31 com repetição da mesma pessoa no mesmo arquivo (`story/rota_corporativo/co_17_testes_seguranca.rpy:301,304`). Criar primeiro o aplicador em modo de conferência usando arquivo, linha da base, locutor, texto e contexto do ramo, excluir `*-revisao.jsonl`, conciliar H01–H03, H13 e D5 antes de editar e parar se sobrar divergência ou ambiguidade.
- **Há uma falha anterior à reescrita.** Plano:159,266 pressupõe índices válidos, mas `py -3 -B -m unittest tools.test_linhas_citadas` falhou uma vez em `data/emotes_cenas.json:705`, que aponta para `story/act5_implementacao/scene_20_deploy_final.rpy:226` em vez de 224. A 1C corrige essa origem antes do lote, atualiza texto e posição dos índices (182 referências de voz e 76 de emotes nas linhas propostas), confere também `audio_sfx_cues.json` e roda `py -3 -B -m unittest tools.test_linhas_citadas tools.test_audio_npc_direction tools.test_emotes`, pois `tools/linhas_citadas.py:52–63` só corrige números.
- **Mais testes dependem do texto.** Plano:159–160 aponta dois arquivos, mas uma busca de trechos entre aspas de 24 ou mais caracteres que desaparecem com H10 encontrou 138 linhas candidatas em 46 arquivos, incluindo `tests/revisao_aprendizagem.rpy:123` e `story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:215`. A 1C deve conferir as esperas por lote e preservar as asserções de estado, sem trocar em massa as falas de preparação nem alterar `tests/compatibilidade_continuidade.rpy:106,113`, que gravam na base histórica 76dda90 conforme as linhas 1–2.
- **Inglês e save anterior.** Plano:24–26,159 dispensa conversão, mas `CLAUDE.md:15–16` pede conferência com save anterior e `tests/localizacao.rpy:82–103` exporta os IDs que permitem preservar as traduções. Antes das edições, guardar o inventário e slots sintéticos da base isolada, conferir miniatura e data sem metadados, preservar `id` e `from`, rodar `& $python $renpy $copia translate english`, revisar o diff em `tl/english/` e repetir `localizacao` e `traducao_abertura` em cópia atualizada.
- **O piloto depende da 1C já no primeiro dia.** Plano:150–153,158 e `mapa-tecnico.md:60` apontam para o Mercado, mas `story/interiores/cenarios_novos.rpy:47–50` só apresenta o endereço, a imagem é exibida em :1–18 com `what=` e só uma vez por período. A 1A fornece o efeito, a 1C encaixa a chamada antes da tela e a coordenação mede o mesmo horário com `cenario_chegada("mercado", forcar=True)`, movimento ligado e desligado, avanço, save e retorno.
- **Medir movimento exige habilitá-lo.** Plano:62,151–153 pede fluidez e imagem parada, mas `tests/global.rpy:19–24` e `tests/autopiloto.rpy:271–284` zeram transições, desativando `hud_movimento()` em `scripts/mechanics/hud_faixa.rpy:76–77`. Criar a suíte `evo_mercado` com transições 2 e 0, preferência ligada e desligada, comparar quadro estático com a base, inspecionar a sequência e registrar tempo por quadro, texturas recusadas e bytes do pacote antes/depois no desktop, navegador e aparelho real.
- **Web.** Plano:56,151 e `tools/build-itch-web.py:108–122` exigem arquivos novos rastreados, e o Node local não resolveu `playwright` por padrão em `tools/verificar-toque-web.cjs:2`. Verifiquei módulo, perfis e executável em cache para o comando abaixo, mas esse teste usa SwiftShader e perfis emulados (:230–238), portanto medir o aparelho físico separadamente e deixar a prova pendente se ele faltar.

```powershell
$env:RW_PLAYWRIGHT = "$env:LOCALAPPDATA\npm-cache\_npx\360550e4913b8759\node_modules\playwright"
node -e "const p=require(process.env.RW_PLAYWRIGHT); if(!require('fs').existsSync(p.chromium.executablePath())) process.exit(1)"
# Após o build e o servidor local do mapa técnico, linhas 243–252
node tools/verificar-toque-web.cjs http://127.0.0.1:8086/index.html (Join-Path $qa 'toque-web')
```

- **T02, T03, M06 e H03.** Plano:145–158 limita o teste sem rolagem ao texto normal e conta quatro pausas, mas `decisoes.md:84,116,160–166` exige cinco momentos, com doutoras e silêncio opcional da Bia, e há só um volume de voz em `screens.rpy:1133–1140`. Conferir as quatro páginas sem rolagem em ambos os tamanhos, testar voz de cena desligada e reação ligada de forma independente, e no incidente (`story/rota_corporativo/co_16b_incidente.rpy:171–176`) verificar pausa de pessoas, fundo e som, retorno e avanço.
- **J07 e J08 não podem alterar a história.** Plano:162 pede 71h59, 72h00 e 72h01, mas `logic/oficina_farol.rpy:28–30,45,141–161` usa horas e distingue a VPN 48213 da senha 48215, e `story/rota_corporativo/co_16_codificacao.rpy:91–114` mantém o defeito de fuso no relatório legado. Ensaiar 4319, 4320 e 4321 minutos no mesmo instante em Rio e Manaus, recusar só o primeiro na rotina correta e preservar a trilha e a evidência `rotina72` fora das três cópias do desafio (`tests/oficina_farol.rpy:49–61`).
- **D12 tem consumidores fora da bancada.** Plano:162,173 precisa cobrir `story/rota_startup/st_01_chegada.rpy:96`, `st_09_historias.rpy:123` e `st_16_codificacao.rpy:34`, pois `scripts/mechanics/coworking_tela.rpy:57–73` já calcula o resumo antes de chegar à referência ao PNG. A 1D entrega a representação da amostra em centavos (10.000, cancelar 10.000, confirmar AL-18 8.000, desfazer 10.000) e a imagem `co_sgc_legado.png` com Edson e VPN, e a 1C liga os consumidores de história, incluindo `story/rota_corporativo/co_01_chegada.rpy:87`, `co_04_preparacao.rpy:25` e `co_09_historias.rpy:26`.

- **Autopiloto e comparação de rota.** Plano:133,160,263 pede amizade e decisões intactas, mas o resumo do console em `tests/autopiloto.ps1:97–100` omite campos do JSON de `tests/autopiloto.rpy:688–707`. Usar os mesmos modos e sementes antes e depois e comparar por partida `Get-Content -Raw $json | ConvertFrom-Json | Select-Object rota,modo,final_rota,decisoes,amizade_equipe,interacoes,segundos | ConvertTo-Json -Depth 8`, usando leitura cronometrada para duração humana.

### Reservas que faltam

| Plano e frentes | Evidência | Dono recomendado |
|---|---|---|
| 34,135,137 · 0A e 0C | `logic/autosave_marcos.rpy:26–49`, `tests/autosave_marcos.rpy:9–58` | 0A escreve só o contrato em `logic/retomada.rpy` e teste novo. 0C recebe a integração depois e é dona dos dois arquivos de autosave. |
| 145–155,162 · 1A, 1B, 1D | `screens.rpy:314,1085–1092`, `logic/audio_local.rpy:208–227`, `ui/styles/produtos.rpy:2–112` | 1B tem os três arquivos, chat e atividades. 1A fornece a pausa, 1C indica o momento, 1D chama a pausa nas bancadas e recebe os estilos. |
| 158–163 · 1C e 1D | `tests/oficina_trocado.rpy:154,156` espera “Guardei”, H10 troca por “Deixei” em `achados/rodada-8/falas/startup-b.jsonl:164`. | 1D troca primeiro a espera por condição de estado ou trecho estável, sem perder a comprovação de pendência. 1C integra esse lote depois. |
| 76,148,162 · Sol e Opus da 1D | `logic/oficina_farol.rpy:120–162`, `scripts/mechanics/oficina_farol.rpy:41`, `tests/oficina_farol.rpy:49` | Sol fica com `logic/oficina_*.rpy` e testes de regra, Opus com `scripts/mechanics/oficina_*.rpy`, novo `teste_animado.rpy` e testes de tela separados. Incluir C07 no quadro da 1D. |
| 189–198 · 2B e 2F, 2C e 2G | `screens.rpy:485,1230,1879`, `script.rpy:32,38`, `story/rota_startup/rota_startup.rpy:33,40`, `story/rota_corporativo/rota_corporativo.rpy:34,41` | 2B encaixa a câmera nas duas barras e edita o Histórico. 2C reserva também `script.rpy` e as cenas existentes, exceto os arquivos novos de 2F e 2G. |
| 214,217 · 3B e 3E | `story/intermissoes/saude/s02.rpy:77–116`, `s03.rpy:77–103`, `story/act5_implementacao/scene_19_testes_seguranca.rpy:260–263` | 3B recebe `story/act1_*` a `act5_*` e `story/intermissoes/saude/`. 3E pede os encaixes a ela. Reservar também as intermissões de Startup e Corporativo a 3A e 3C. |
| 229–236 · 4B e 4D | `screens.rpy:833,1230` contém Sobre e Histórico. | 4B liga Repetir e integra primeiro. 4D recebe o arquivo depois para os créditos. |
| 23,26,270 · todas | `tests/localizacao.rpy:82–103` verifica o conjunto inteiro e `CLAUDE.md:16` exige o diff. | Cada frente entrega o texto e os IDs do seu fonte. A coordenação integra uma única extração por lote e consolida guias comuns, changelog e tabela do plano. |

## Pode esperar

- **2G e 3A.** Plano:196,216,259 exige nível 5 e versões A/B, mas `tests/autopiloto.ps1:7–27` só oferece rota, modo e mapa, e `tests/autopiloto.rpy:844–861` devolve pendência ou sai da bancada. Reservar o piloto a uma pessoa da integração, acrescentar casos dirigidos `test evo_jogos` e `test evo_plantao` e exigir no JSON os estados alcançados e o epílogo, além da rota sem jogar.
- **C17 já foi votado.** Plano:96,196 deve seguir `decisoes.md:76` e `votos.md:290–298`, inclusive Joice e a descoberta do Jorge na semana 8, que substitui `achados/rodada-9/jogos-na-historia.md:353`. Testar convite único por rota, semana e assunto sem ocupar `logic/chat_roteiro.rpy:98–109`, filtrar contatos como `scripts/mechanics/contacts_screen.rpy:113` e incluir o atalho no epílogo em `scripts/mechanics/epilogo_vivo.rpy:377–381`.
- **4A, 4B e 4C.** Plano:94–95,230,234–235,264 precisa distinguir aprovação do método e aprovação de timbre, excluir narração, jogador e falas com nome dinâmico e separar texto exibido dos trechos falados (`votos.md:275–289,294,309`, `vozes/blueprint/README.md:42–74`). Recontar o volume pelo manifesto elegível, impedir duas vozes junto à reação de `logic/audio_local.rpy:303–335`, conferir recibos com `py -3 -B confere.py --consistencia saida` na pasta do blueprint, ouvir todas as marcadas `ouvir` e não aceitar cena com `revisar`.
- **Excesso, na minha avaliação.** Plano:35–38,59,266 repete percursos completos por lote de texto, embora o piloto desligue gravação automática e transições e não prove as bancadas (`tests/autopiloto.rpy:271–284,844–861`). Manter lint, IDs, índices e testes afetados por lote, percorrer a rota sempre que mudar o fluxo e reservar as nove partidas para a versão integrada, registrando prova e pendência na tabela de Plano:276–302 sem outro relatório idêntico.

### Distribuição recomendada para a execução

O catálogo local do Orca listou GPT-6.3-Astra, GPT-6.2-Sol, GPT-6.1 Terra, Claude Opus 5.6 e Sonnet 5.6. São indicações para a próxima sessão, que deve conferir cotas e registrar o modelo efetivo. Cada revisão indicada é uma execução independente em leitura.

| Frentes do plano | Quem implementa ou diagnostica | Quem revisa |
|---|---|---|
| 0A, 0C e 1B · 114–137,155 | Astra High diagnostica a ordem de carregamento entre chat, marcos e resumo, inclusive `python/chat_backend.rpy:11–16`. Sol High escreve estado e save, Opus High compõe a tela. | Outro Sol High confere estado e retomada. Sonnet Medium revisa a lógica restante da tela. |
| 1A e 1D · 145–153,162 | Opus High dirige movimento e fluxo, Opus Medium monta bancadas, Sol High escreve a régua. Astra High mede o Mercado e integra pausa, câmera e áudio se houver queda de desempenho. | Sol High para M06, régua e evidência. Sonnet Medium para UI restante e coordenação para capturas. |
| 1C · 158–160 | Opus High decide texto e ramo. Sol Medium implementa aplicação e checagem em volume. Sonnet Medium trata tradução e ajuste visual pontual. | Outro Sonnet Medium confere contexto, testes e IDs. Sol High se houver mudança de estado salvo. |
| 2A–2G · 181–200 | Opus High faz telas e textos, Sol Medium regras dos jogos, Sol High persistência, fila e fotos. Astra High diagnostica JPEG e retomada web ou duplicação entre Papo e cenas. | Sol High independente para C03, C09, C14 e progresso salvo. Sonnet Medium para as demais regras e telas. |
| 3A–3E · 208–222 | Opus High nas rotas, Sol High em publicação e persistência. Astra High integra matriz de versões, falas e evidência do plantão. | Outro Sol High na matriz e em dados salvos. Sonnet ou Sol Medium no restante. |
| 4A–4D · 228–237 | Opus dirige a escuta, Sol High implementa o tocador, Sol Medium prepara pacotes. Astra High diagnostica concorrência de áudio, retomada e peso se necessário. | Outro Sol High no tocador, Sonnet Medium nos pacotes e dono na escuta. |

## Primeiro lote pronto para despachar

**Condição de partida.** Após o ok e a base documental conferida, a coordenação confere as cotas, anota `git rev-parse HEAD`, cria `git branch backup/antes-da-evolucao HEAD` uma vez, verifica o SHA em cada pasta Orca e guarda uma referência de `localizacao` e save sintético. O SDK 8.5.3, o volume X e o Pillow estavam disponíveis. Conferi os destinos locais dos links do plano e os nomes de todas as suítes nas declarações do jogo.

| Ordem | Despacho e escrita exclusiva | Prova exigida e revisão |
|---|---|---|
| Paralelo A · 0A inicial | Sol High em `evo-0a-estado`. Criar `logic/retomada.rpy`, `logic/conversas.rpy`, `tests/evo_retomada.rpy` e `tests/evo_conversas.rpy`. Adaptar `logic/chat_contexto.rpy` e `logic/chat_roteiro.rpy` para D11 e C03, reservar `logic/correspondencia.rpy` e `scripts/mechanics/mensagens_recebidas.rpy`. | Suítes novas homônimas, `chat_roteiro`, `chat_contextual`, `chat_presenca`, `correspondencia`, `autosave_marcos`, `retomada_interface`. Dois slots, histórico de Joice e grupo, entrega repetida, releitura nos dois aparelhos, salvar, carregar e voltar sem novo ponto. Outro Sol High. |
| Paralelo B · 0B | Sol Medium em `evo-0b-defeitos`. D1, D2, D5, D6, D8 e tocador em `logic/avaliacao_projeto.rpy`, `logic/evolucao_saude.rpy`, os três `story/intermissoes/*/s01.rpy` de rota, `story/favores/00_comum.rpy`, `scripts/mechanics/portal_vagas.rpy`, `data/music_player.rpy` e novo `tests/evo_defeitos.rpy`. | `evo_defeitos` antes e depois, `avaliacao_projeto`, `evolucao_saude`, `finais`, `intermissoes`, `favores`, `favores_joice_trio`, `portal_vagas`, `music_player`, `localizacao`. Sonnet Medium confere regressões e a coordenação vê capturas da energia, convite, portal e tocador. |
| Paralelo C · 0C inicial | Sol High em `evo-0c-marcos`. Reproduzir D3 em `tests/evo_quadro.rpy`, D4 em `tests/autosave_marcos.rpy` e corrigir D9 em `scripts/mechanics/learning_activities.rpy:27`. Mudar o quadro só se reproduzir. | `evo_quadro`, `atividades`, `documentos`, `evolucao_corporativo`, `g1_planos`, `planos_g2`, `oficina_farol`. Guardar resultado de D4 antes da correção. Outro Sol High revisa a entrega completa. |
| Paralelo D · diagnóstico | Astra High, leitura das três frentes, sem arquivos compartilhados. Conferir as gravações ao fim das semanas 1–7 em `scripts/mechanics/intermissao_fluxo.rpy:220–234`, semana 8 em `story/epilogue/scene_epilogo_conquistas_final.rpy:11` e o reset em `python/chat_backend.rpy:11–16`. | Entregar à coordenação a sequência de eventos e qualquer caso em que o slot, a conversa ou a tela de retomada se repita. A coordenação confronta o diagnóstico com os testes de A e C. |
| Depois de A | Coordenação integra A, depois B. C atualiza a base, liga `logic/autosave_marcos.rpy` ao contrato A e fecha D4. | `autosave_marcos`, `evo_retomada`, `retomada_interface`, `chat_contextual` e `rotas` na versão junta. Integrar C depois do Sol High independente. |

**Comandos para a execução futura.** Usar o preparo de `mapa-tecnico.md:187–199` em X, com uma cópia congelada por fila, até três filas, sem saves, cache ou compilados antigos. Antes de cada suíte, renovar os dois perfis apenas na cópia verificada (`docs/APRENDIZADOS.md:137–139`), redirecionar capturas fixas e registrar a limpeza em `finally`. O exemplo usa a fila A, com `$qa`, `$copia`, `$python` e `$renpy` preparados pelo mapa.

```powershell
$env:RW_COBERTURA_DIR = Join-Path $qa 'cobertura'
$env:RW_INSPECAO_DIR = Join-Path $qa 'capturas'
$savesLocais = Join-Path $copia 'game/saves'
if (Test-Path -LiteralPath $savesLocais) { throw 'A cópia já contém saves' }
$env:RENPY_PATH_TO_SAVES = Join-Path $qa 'perfil'
& $python $renpy $copia lint
if ($LASTEXITCODE) { throw 'Falha de lint' }
if (Test-Path -LiteralPath $savesLocais) {
    Move-Item -LiteralPath $savesLocais -Destination (Join-Path $qa 'perfil-lint') -ErrorAction Stop
}
$lista = 'evo_retomada','evo_conversas','chat_roteiro','chat_contextual','chat_presenca','correspondencia','autosave_marcos','retomada_interface'
if (!$lista.Count) { throw 'Fila vazia' }
foreach ($suite in $lista) {
    $perfil = Join-Path $qa ("perfil-" + [guid]::NewGuid().ToString('N'))
    $env:RENPY_PATH_TO_SAVES = $perfil
    $env:RW_INSPECAO_FASE = $suite
    New-Item -ItemType Directory -Path $perfil,(Join-Path $env:RW_INSPECAO_DIR $suite) -Force | Out-Null
    try {
        & $python $renpy $copia test $suite --savedir $perfil --report-detailed
        if ($LASTEXITCODE) { throw "Falhou $suite" }
    } finally {
        if (Test-Path -LiteralPath $savesLocais) {
            Move-Item -LiteralPath $savesLocais -Destination "${perfil}-local" -ErrorAction Stop
        }
    }
}
# Na versão integrada, em cópia limpa, depois das suítes
powershell -File (Join-Path $copia 'game/tests/autopiloto.ps1') -Saida $qa -Rotas saude,startup,corporativo -Modos primeira,ultima,aleatorio:3
if ($LASTEXITCODE) { throw 'Falha no autopiloto' }
```

**Saída do lote.** Exigir lint lido inteiro, suítes com casos executados, revisão independente e nove JSON com epílogo, rota e finais coerentes (`tests/autopiloto.ps1:88–100`). A onda 0 continua aberta até o segundo lote da 0A entregar `data/fases_produtos.rpy`, as três `data/fases_<rota>.rpy`, `story/rota_startup/estado_startup.rpy`, `data/apps_dispositivos.rpy`, `logic/movimento_ambientes.rpy`, `data/tempo.rpy` e o bastão em `logic/state_progress.rpy`, com os testes do Plano:120–133 e revisão por outro Sol High.
