# Conferência dos combinados · 31/12/2026

**Prioridade para a coordenação** — abrir uma tarefa para as conversas dos joguinhos e outra para a foto da equipe. Devolver à 2A o último objeto da mochila, as compras em Notas e o dia do celular. O plano já registra os votos. O risco está nas partes que ficaram entre entregas.

Das **147 caixas originais**, **42 têm solução na main e 9 perderam o objeto**. Restam **96**, incluindo o que já existe em branch e o que só pede conferência. A nova linha 289 está separada no fim. Não marquei o arquivo original.

## 1. Aprovado e sem dono efetivo

Não achei um código aprovado inteiro esquecido por todos os documentos. Abaixo distingo o trecho sem pedido específico do repasse genérico ou deixado em relatório. As buscas abrangem a main e as dez branches no rodapé. Cruzei funções, escritas de estado, chamadores, falas e pessoas com os pedidos. “Já” indica quando começar. Tempos são estimativas de trabalho, sem fila ou gravação.

### Dois trechos sem pedido específico

**P09, resposta 5 · foto da equipe · 1G com 2F, já, 45 min.** “Respostas na tela: Fazer os oito” (`votos.md:428`, `decisoes.md:169`, estudo `rodada-12/som-e-visual.md`, item 5). O plano 270–272 reparte bancadas, mochila, favores e mural. A foto do jogo da equipe ficou fora dessa divisão. O pedido Fotos trata da câmera C14. A 3D cuida do mural. A 1G registrou o som em `entregas/1g/relatorio.md:24`.

Em `logic/jogos_convivencia.rpy:385–392`, cada troca de índice ainda dispara `ui_focus`. Os títulos em 414–416 descrevem o grupo. Em `jogo_foto.rpy:110,175–185` há número ao percorrer, mas o resultado usa título, comentário e branco na tela inteira. Falta silenciar a tira, limitar o clarão à borda e confirmar “Foto 7 escolhida” com o índice real.

**C09 · lista de compras em Notas · 2A com 3F, já, 30–60 min.** “O celular: Aprovo” (`votos.md:255`). A lista consta de `decisoes.md:72`, do plano 300 e da tabela da R8 em `rodada-8/celular.md`. A entrega 2A, linha 93, diz que não encontrou a lista na história. Agora a 3F mostra a lista na geladeira em `scene_1_quarto.rpy:204` e Rafa volta a ela em `momentos_curtos.rpy:242`. O pedido da abertura não entrega a nota.

Conferi `cel_notas`, compras, geladeira, receitas da Sônia, feira, jantar e conta do Guto. Em `celular_agenda_notas.rpy:14–36` entram receitas e conta, sem compras. Só encontrei a definição de `rw_nota_guardar`. Ver também “Escrever em Notas” em `screens.rpy:523,1571` e `camera.rpy:319`. Abre uma lista de leitura em `celular_agenda_notas.rpy:149–176`. Aproveitar a lista que a história mostra, sem inventar produtos.

### Repasse incompleto com maior impacto · C15 e C17

“algum outro amigo q goste do joguinho e ser bom nele poderia desbloquear falas extras” (219), “Joguinho no trabalho: Pode, gastando a pausa” (270), “Os recordes e as conversas: Aprovo” (296), “O primo Léo: Pode ser assim” (299), “Fatos novos: Pode usar todos” (302), “A Joice e os jogos: Aprovo” (326). Ver `decisoes.md:78–80`, plano 307–312 e `entregas/2g/relatorio.md:33,38–41`.

A tarefa antiga da 2G cobre o conjunto. A linha 80 lista chamadas. O pedido `2c.md:11` especifica convites nas semanas 3, 4 e 5. Eles estão em `recados_semanais.rpy:42–80` e `conversas.rpy:59–61` na 2C. Há até a fala de Rafa sobre os 720 pontos. Falta atribuir as consequências a quem escreve as cenas.

| Entrega ainda necessária | O que conferi nas 11 versões |
|---|---|
| Rafa por nível, inclusive sem jogar. Descobrir que o 720 é do Léo. Revanche única na semana 7. | `data/joguinhos.rpy:15,52–53,125–131` fornece os dados. `scripts/mechanics/joguinhos.rpy:14–15,123–132,204–206,1037–1043` consulta o segredo e calcula a revanche. Nenhuma cena altera `louca_sabe_leo` para verdadeiro ou chama `jogos_fixar_revanche`. Revistos Rafa, Léo, primo, louça e recorde no Papo e nas cenas. |
| Revelar SOMBRA BOA e NO DOBRO. | Ivo e Joana têm apelidos em `data/joguinhos.rpy:89,93,97`. A tabela lê `jogos_segredo` em `scripts/mechanics/joguinhos.rpy:164–165`. Só o Corporativo o liga em `co_18_implantacao_avaliacao.rpy:427`. Preservar a TIA NEIDE. As alternativas em 412/414 esperam `jogos_conversas`, já reservado à 3C pela linha 276. |
| Joice, quatro escolhas e um retorno. | Comparei `rodada-10/joice-e-jogos.md:9–13` com semana 4 da Joice, chuva da 5, recados da 7 e `22_um_convite.rpy`. Pilha bonita, pombo na janela, cola secando, confissão no encontro e retorno da partida. Joice existe como dupla em `data/joguinhos.rpy:106,119`. A chamada de `jogos_partida` em `scripts/mechanics/joguinhos.rpy:1678–1681` é exemplo comentado. |
| Uma partida consome a pausa do trabalho. | Há suporte em `scripts/mechanics/joguinhos.rpy:1009,1661–1664`. O exemplo com `pausa=True` é comentário. `celular_home.rpy:866–867` abre sem argumento. Não encontrei a cena de trabalho que recebe o retorno e baixa a pausa. |

Reservar 5–8 h para 2G história, com 2C para a fila. Começar pelas falas e pelo consumo da pausa. Conferir os dez fatos da R9, inclusive comentários de César, Davi e Kauã. Testar depois sem jogar e no nível 5. Separar do acesso no epílogo, já no pedido 3D.

### Dois repasses da 2A sem fechamento

- **P09, resposta 6 · 45 min, já.** Mesmo voto da linha 428. O plano 271 dá a mochila à 2A. `entregas/2a/relatorio.md:101` remete a “1D ou 2B”. Em `logic/inventory.rpy:38–44,59–66` e `hud_faixa.rpy:258–269`, item e kit ainda seguem caminhos separados. Ver também `logic/audio_local.rpy:736,792`. Unir o aviso e pedir um som só quando a mesma aquisição completa o kit. A leitura não mede quantos sons se ouvem.
- **C16 · 1–2 h, já.** “O tempo de hoje embaixo da hora” (`votos.md:235`). A entrega 2A, linha 100, remete à 1C encerrada. `celular_home.rpy:13,97–115` conhece o dia no bloco livre ou aceita previsão uniforme. Não encontrei escrita de `cel_dia` nas cenas. Exemplo concreto em `st_16_codificacao.rpy:14`, terça da semana 6. Em `data/tempo.rpy:34,42–47`, segunda e terça divergem. Conferir antes do tempo livre. Corrigir também o tutorial antigo de Contatos em `tutorial_guiado.rpy:23–25`. Ligações recentes têm destino na 3E, ver `contacts_screen.rpy:217` e pedido 3E.

## 2. Caixas que podem sair da fila

Linhas de `achados/implementacao/encaixes.md` na main `f4266bb4`. Caminhos relativos a `game/`. Para facilitar a busca, uso o nome do arquivo nas cenas e nas telas de `scripts/mechanics/`. Os números após o nome do arquivo são linhas. A última tabela separa as baixas por mudança de regra.

### Chegadas, luz e cena

| Linhas | Evidência na main ou motivo da baixa |
|---|---|
| 7, 8 | A câmera usa o ambiente vivo, aguarda na primeira visita e oferece Pular na volta. `story/interiores/cenarios_novos.rpy:12,38–54` e `ui/styles/movimento_ambientes.rpy:103` (eee91a8b). |
| 9, 189 | O letreiro e os momentos já entraram. `story/interiores/cenarios_novos.rpy:15–16`, `lugar_titulo.rpy:45–57`, primeiro bando em `ui/styles/movimento_ambientes.rpy:363–365`. Suíte versionada `tests/evo_lugar_chegada.rpy`. Revisar folga de texto ao trocar a fonte. |
| 10 | A exclusão vem antes da regra geral em `progressive_download.txt:12,14`, na raiz. |
| 11 | Luz quente e sombra deslocada em cada folha em `02_prova.rpy:218–224` (22fe69c2). |
| 13 | “Consentimento” usa tamanho próprio e o diagrama subiu. `data/planos_startup.rpy:305–315` (d6fbbc81, 23609831). O ajuste foi no desenho projetado. |
| 16 | Projeção ligada conforme piso e solas, inclusive assentos. `data/sombra_planos.rpy:6–9,87–89` e `ui/styles/sombra_planos.rpy:161–196` (ed7f800f). A cobertura visual final fica em 40. |
| 60 | Mercado noturno recebe a chuva da tabela por rota, dia e hora. `data/movimento_ambientes.rpy:162`, `ui/styles/movimento_ambientes.rpy:343–344,446–447`, `data/tempo.rpy:31–33,44–47` (58f304eb). |
| 220 | Areia livre, passeio e barca. `story/interiores/cenarios_novos.rpy:108,117`, `22_um_convite.rpy:159–160`, `ui/styles/mar.rpy:204–212`, `story/intermissoes/corporativo/s02.rpy:208` (94c635af). Primeiro quadro da abertura na 3F, linha 218. |
| 221, 226 | Virada partilhada e inscrição opcional. `momentos_curtos.rpy:32`, `story/mar.rpy:26,51,197`, `09_foto_joice.rpy:119–121`. Fotos deve preservar `_foto_mar_joice`. |

### Encaixe 2, junção c0f7b70f

| Linhas | Evidência na main ou motivo da baixa |
|---|---|
| 232 | Otávio sentado atrás do plano da mesa. `st_02_reuniao_ciclo.rpy:29–31` e `data/planos_startup.rpy:70,172` (2fed50c0). |
| 233 | Borda da mesa e câmera sobre Lorena e Davi. `st_15_gestao.rpy:13,43–46` (901b18d9). |
| 234 | Otávio no lugar da bancada. `st_16b_duas_noites.rpy:64` e `data/planos_startup.rpy:112` (b923cb0d). |
| 235 | O artefato fica acima da mesa. `st_01_chegada.rpy:97,124` e `st_16_codificacao.rpy:34` (d4cb168d). Revisar no merge da 3A, que em `st_01_chegada.rpy:104` usa `artefato_tela`. |
| 236 | Tainá mais longe da mesa. `st_14_comemoracao.rpy:33` e posição “meio” em `data/planos_startup.rpy:39` (147eced9). |
| 237 | Calçada em planos diferentes para a conversa e a foto. `co_18_implantacao_avaliacao.rpy:338–347,439–447` (c2758948, 4769b47d). |
| 238 | Rayane de celular na mão, Michelle à mesa, Rosângela sentada. `story/intermissoes/convivencia.rpy:529`, `story/intermissoes/saude/s04.rpy:148–150` e `story/intermissoes/corporativo/s02.rpy:113–115` (f2ae32c1, f020c998, 0886fc33). |

### Telas, falas e salvamentos

| Linhas | Evidência na main ou motivo da baixa |
|---|---|
| 14, 32 | Sinais, retratos, revisão por fala e imagens antigas. `chat_screen.rpy:12–25,186`, `tests/evo_emotes.rpy:82–95` (21 sinais, 89 momentos), `game/images/evolucao/jogabilidade/emotes/` com 21 PNG. Encaixes 148 e 258 confirmam os patches em 8bbf15a0. |
| 19, 28 | Os cinco termos estão nas falas. `scene_3_reuniao_inicial.rpy:107` e `story/intermissoes/saude/s01.rpy:33,36`. Caderno da 2B em 29/199. |
| 20 | Bancada e cartão de homologação usam a amostra da cena. `co_16_codificacao.rpy:123–130,156–160` e `scripts/mechanics/co_cartao_chamado.rpy:48`. Não recolocar o PNG antigo. |
| 23 | Estilos comuns e ícones disponíveis. `ui/styles/produtos.rpy:224–229`, `ui/styles/icones.rpy:4–5,39`. A integração dos consumidores continua em 22. |
| 24 | Papel já aplicado uma vez ao repor linha. `scripts/mechanics/oficina_trocado.rpy:157` (7f14f04d e e8832861 no histórico). |
| 27, 198 | A pausa envolve a espera com o elenco em cena. `co_16b_incidente.rpy:173–179`. Termos da Saúde nas linhas 19/28 acima. |
| 30, 202 | “Limpar motivo” tem `selected False`. `scripts/mechanics/oficina_farol.rpy:177–182`. |
| 43 | Marca junto ao texto, foco e margem de seleção. `ui/styles/icones.rpy:39`, `ui/styles/produtos.rpy:224–229`, `camera.rpy:118–126,187–190`. Reavaliar medidas com D14. |
| 50 | Junções 820dd8b6 e f44a8d2a concluídas (plano 389). Ver `st_15_gestao.rpy:40–47` e `story/intermissoes/corporativo/s02.rpy:113–115`. Conferência de linhas citadas continua a cada mudança. |
| 51 | O HUD espera artefato ou pausa em `hud_faixa.rpy:179–186,683` (9cb53191). |
| 72 | `data/routes.rpy:38` fornece “Compasso no SGC” a `scripts/mechanics/entrega_projeto.rpy:25` e `scripts/mechanics/joice_previa.rpy:79`. No epílogo, `epilogo_vivo.rpy:30` e `data/finais.rpy:189` lembram o legado na primeira manhã. Manter SGC ali. |
| 83, 142 | Uma chamada depois das duas variantes das 3h52 em `co_18_implantacao_avaliacao.rpy:210–213`. Não duplicar. |
| 86 | Comparação inverte a variável local e conserva a escolha. `data/fases_startup.rpy:28–35`, `app_granago.rpy:126,137`. |
| 92 | “Prédio da equipe” em `data/finais.rpy:181`, `epilogo_vivo.rpy:24`, `data/mapa_cidade.rpy:51–52` (2f0e23d6). |
| 94 | As três falas preservam a energia ao lado do relógio em `story/intermissoes/saude/s01.rpy:15`, `story/intermissoes/startup/s01.rpy:18`, `story/intermissoes/corporativo/s01.rpy:19` (a51211af). |
| 155 | Confirmação mesmo sem foto, exclusão no alvo e resumo modal. `partidas.rpy:158–181,242`, `retomada_resumo.rpy:84–96` (b232232b, 1b3614be, 80ef2b45). JSON de Salvar rápido é outra pendência, plano 388. |
| 179 | Espaço inseparável em `chat_screen.rpy:55–56`, inclusive na 2B. |
| 167 | Posição de Vinícius e Robert medida após 1C e Encaixe. `tests/evo_emotes.rpy:167,211–212` exige `positive` nas duas. Ver `provas/1f-d/relatorio.md:15–17` e `mapa.tsv` IDs 19 e 88. |

### Baixar por mudança de regra ou etapa vencida

| Linhas | Evidência na main ou motivo da baixa |
|---|---|
| 36 | A referência a cinco ou três é da grade. A lista lê todos os automáticos e a saída. `partidas.rpy:98–102` e `logic/autosave_marcos.rpy:176–189`. Manter a limpeza da linha 87. |
| 68 | A revisão antiga da câmera foi sucedida por eeaf9c25 e pela junção e7d325a2. `logic/fotos.rpy:8–9,203–233` e `camera.rpy:29–41`. Até 24 fotos, com limite de seis PNG na contingência. Plataformas em 151. |
| 69 | O próprio pedido `1j-hora-do-ceu.md:3` cancelou a frente separada. `st_14_comemoracao.rpy:7–17` e `st_16b_duas_noites.rpy:194`. Restante em 48/58/59. |
| 138 | A e opção 1 já votadas, votos 492–512. A implementação está em 52/177. A base ainda é `gui.rpy:60–66`. |
| 165, 260 | As dez pontas consultadas contêm 8bbf15a0 por ancestralidade, com o Papo de `chat_screen.rpy:12–25`. Continuar a atualizar antes da integração. |
| 196, 242 | A lista positiva foi substituída pela de exceções. `ui/styles/movimento_ambientes.rpy:15–24,86–90`. Não ressuscitar `RW_MOVIMENTO_TELAS`. |
| 251 | A escolha já ocorreu. Votos 554–564 e 582–590. Na 3H, `lugar_titulo.rpy:32`, `23_robo.rpy:189–215`. Baixar a espera pelo voto, integrar a branch separadamente. |

## 3. Caixas que continuam

Itens na mesma linha de tabela compartilham a estimativa. Onde há código em branch, o tempo cobre a conferência ou o ajuste restante. Só baixar depois da junção.

### 2B, 2C e 2E · código nas branches

| Linhas | Responsável e estimativa | Início e trabalho restante |
|---|---|---|
| 29, 199, 140, 247 | 2B · 20 min | Integrar e conferir. Glossário em `notebook_paginas.rpy:270`, SGC em `notebook_paginas.rpy:27,51–59` e `app_compasso.rpy:146`. A visita extra sai das pendências em `logic/favores_mundo.rpy:588–590`. |
| 157, 183 | 2B · 1 h | Rever no último lote. “Para continuar”, lição e exceção em `notebook_paginas.rpy:138–147,338,389`. Repetir os dois acessos a Revisitar com Texto maior. Foto depende da 2C. |
| 64, 65, 259 | 2C · 30 min | Integrar. Perfis em `docs/personagens.md:16,28` e seguintes. Sinais em `recados_semanais.rpy:116–120`, `chat_screen.rpy:188–190`. Remetente dinâmico em `celular_home.rpy:56,149–150`. Preservar o canto da foto no encontro com 2B. |
| 79 | 2C · 2 h | Já. Conferir o retorno e a voz do elenco no restante do chat. Há IDs, fila e casos por semana em `recados_semanais.rpy:42–80,157–212,254`. A existência desses recados não comprova revisão integral de `chat_roteiros.rpy`. |
| 244 | 2C + 2B + Fotos · 1 h | Já no ensaio de integração. `logic/fotos.rpy:284–291` registra o envio. Ver a resposta para quem não consta de `FOTO_CHEGOU`. Em `chat_screen.rpy:108–109`, 2B espera caminho carregável e 2C aceita dicionário via `foto_imagem`. Manter ambos e a largura do grupo. |
| 139, 180, 245 | 2E · 30 min | Integrar. `apps_moldura.rpy:47–50` herda a fonte. `app_wiki.rpy:79` e `campeonato.rpy:142` tratam os horários. `music_player.rpy:5,36` entrega o tocador. Ver também `script.rpy:33`, `16_campeonato.rpy:116`, `18_conta_sopa.rpy:481` e `21_pagina_joice.rpy:114`. |
| 78, 143 | 2C + 2E · 45 min | Conferir eventos já nas branches. 2C em `scene_2_escritorio.rpy:147`, `st_01_chegada.rpy:175`, `co_01_chegada.rpy:185`, `co_04_preparacao.rpy:164`. 2E em `co_11_inspecao.rpy:185`. Fechar após juntar 3A e os favores. Conferir que adiantar o ícone não revela conteúdo. |
| 22, 145 | Integração 2A–F · 1 h | Depois de 2B e 2E. Uma moldura por aparelho, saída e foco, ícones da mochila e cenas. Repetir `evo_produtos` e `evo_celular` juntos. |

### Rotas e história

| Linhas | Responsável e estimativa | Início e trabalho restante |
|---|---|---|
| 70, 214, 71 | 3A · 45 min | Integrar o ajuste já escrito. Uma em dez em `st_18_lancamento.rpy:71,96,101`, depois `st_plantao.rpy:168,210`. Página aprovada na quinta em `st_17_testes_seguranca.rpy:201,303,332–336`. Conferir com `encontros_semana7.rpy:242,287` e abrir pelo ícone nas seis combinações após 2E. |
| 81, 141, 173 | 3A + 2B · 30 min | Cópia em casa em `st_rafa_cozinha.rpy:154`. Testes em `st_13_arquitetura.rpy:64` e `st_16_codificacao.rpy:97`. Resposta em main `tests/autopiloto.rpy:861–862`. Preservar a demonstração da 1D em `coworking_tela.rpy:115,128` na junção. |
| 82, 114 | Coordenação + especialista · 1 h | Já sobre os dois avisos P14, inclusive o das 212 pessoas. Leitura especializada antes de publicar. Não inferir aprovação de um teste de tela. |
| 80 | 2G história + 2C · 5–8 h | Já para texto e pausa. Integrar após a fila da 2C. Ver seção 1. A 3C cuida de Ingrid e Jorge, a 3D do epílogo. |
| 91 | 2C + 3C + texto · 1 h | Já. 2C traz as idades nas fichas. Checar falas, Bento e gírias. O visto de Ingrid já está às 23h12 após 23h10 em `co_18_implantacao_avaliacao.rpy:394,400,404`. Encaixe 276 ainda necessário. |
| 218, 219 | 3F + 3D · 45 min | 3F pronta para juntar. Mar em `scene_1_quarto.rpy:116`, motivos e um Enviar em `portal_vagas.rpy:391–427,581`, cozinha em `momentos_curtos.rpy:242–279`, retorno em `voltas_da_abertura.rpy:52–62`. Conferir chamada no final, apelido J19 e portal com a 2E. |

### 3D e entrega das rotas

| Linhas | Responsável e estimativa | Início e trabalho restante |
|---|---|---|
| 35, 73 | 3D · 1–2 h | Já. Unir local e arte de `desfecho.rpy:132,146` e tirar letras sob cartões em `scene_epilogo_conquistas_final.rpy:2–3`. |
| 84 | 3D · 1–2 h | Preparar já e fechar com as três rotas. Ler os IDs da 3A em `st_bastao.rpy:50`, da 3B em `bilhete_da_mesa.rpy:102` e da main em `bastao_corporativo.rpy:114`. Verificar ausência antes de indexar, inclusive `None` na linha 27. |
| 85 | 3D · 15 min | Já. Ativar `jogos_epilogo` antes da tabela em `epilogo_vivo.rpy` e provar acesso pelo quarto sem depender da Vó. |
| 153 | 3D + texto das rotas · 3 h | Planejar já. Fechar 24 resumos após a onda 3. Trocar o texto genérico de `retomada_resumo.rpy` por acontecimento, pendência e próximo passo, condicionados ao que se viu. |

### Fotos, aparelhos e acessibilidade

| Linhas | Responsável e estimativa | Início e trabalho restante |
|---|---|---|
| 38, 174 | Fotos + 2C + 2D · 1 h | Já. Quatro cenas em `08_campus_avesso.rpy:54`, `20_plaquinha.rpy:294`, `momentos_curtos.rpy:363`, `st_10_almoco.rpy:7`. Papel de parede em `celular_home.rpy:209`, atalhos em `screens.rpy:520,1568`. Conferir gasto real restrito além da ligação em `logic/fotos.rpy:88–110`, envio no Papo e tradução. Não reaplicar os patches inteiros. |
| 222 | Fotos · 2–4 h | Já, pedido `fotos.md`. Superar o filtro de rosto em `fotos_retorno.rpy:5`, fazer chegar muro e pijama, câmera real em `09_foto_joice.rpy:119`. Preservar a areia opcional. |
| 205 | Fotos · 20 min | Já em jogo aberto. Conferir carregar, voltar e pular com mapa. O caso do sinal só cobre a captura. |
| 52, 177 | D14 · 3–5 h | Inventário já. Aplicar após 2B e 2E, antes do guia. `gui.rpy:60–66`, telas, jogos, cartazes, bancadas e estilos próprios dos documentos e aplicativos. Repetir Texto maior. |
| 87, 200 | 1B · 30 min | Já. Chamada em `mensagens_recebidas.rpy:102` está pronta. Resta retirar o mapeamento em `logic/autosave_marcos.rpy:53–62` e conferir o argumento de `retomada_resumo.rpy:31–35` conforme o chamador. |
| 96, 184 | 1B + 2G · 1 h | Já. Decidir releitura das regras ao retomar. A 2B usa `selected_alt` em `notebook_screen.rpy:300,393,412`, falta conferir o resto do jogo em português. |
| 152 | Coordenação · 20 min | Já. Buscar o recibo de bancadas e `hud_modal` com a margem nova. Plano 388 confirma dez suítes, sem individualizar as duas. Só repetir se faltar evidência. |

### Encaixe, 1A, 1C e 1E

| Linhas | Responsável e estimativa | Início e trabalho restante |
|---|---|---|
| 15, 40 | 1E + Encaixe · 1–2 h | Já. Recalcular solas e testar após as novas poses. Rever âncoras de Startup, G1 e G3, apoio em roda, pés e mesa no terraço. A tabela vem de antes do Encaixe 2. |
| 18, 26, 197 | 1A + 1B · 30 min | Já. A pausa segura o corpo e os avisos em `logic/pausa_dramatica.rpy:32–47` e `hud_faixa.rpy:186`. `ui/styles/rostos_vivos.rpy:104–108` permite mexer o rosto de quem fala. Conferir o incidente e decidir se a exceção é intencional. Lista de telas em 196/242. |
| 243 | 1A · 45 min | Já. Fazer os planos antigos da rua respeitarem pausa em `ui/styles/cidade_viva.rpy:10`. Verificar a volta após os 9 s. |
| 48, 58, 59 | 1C + 1A · 1–2 h antes de estimar arte | Já. Terraço corrigido para 19h10 em `st_14_comemoracao.rpy:7`. Ver corte das 19h em `logic/state_time.rpy:28–38`. Conferir qual imagem aparece nas sextas secas antes de redesenhar. Em st_08, st_12, co_08 e co_12 aparece `ponto_noite_onibus`. Ver `data/backgrounds.rpy:38,41` e `cenas_saude.rpy:117–119`. A fala em `09_foto_joice.rpy:16–17,47–48` segue o café. |
| 54 | 1C · 45 min | Já. Conferir a lista das dez com as falas finais. A regra de hora em hora e o instante das 72 h estão em `story/intermissoes/corporativo/mentoria.rpy:175`. Isso só prova uma das dez. |
| 67 | 1D · 30 min | Já. Inspecionei `images/artifacts/st_app_gastos_beta.png` usado em `st_01_chegada.rpy:97–101`. Sem lixeira à esquerda, com lixeira na proposta à direita. Falta indicação clara de continuação. Quatro linhas já somam R$ 33,80. Não inventar outro gasto. |
| 159 | Encaixe · 2–4 h | Já para pés e emendas. A caixa opcional está em `screens.rpy:132–140`. Conferir borda e leitura após D14. |

### Texto e tradução

| Linhas | Responsável e estimativa | Início e trabalho restante |
|---|---|---|
| 93, 223, 252 | Texto · 3–5 h | Já nas áreas livres. Incluir os sete grupos da linha 93. “Optativa de verão” em `01_mostra.rpy:21` e `02_prova.rpy:19`. Uniformizar artigos de Joice e Guto em texto e chaves após as junções. Ver `data/favores_historias.rpy:53,142`. Preservar assinaturas. |
| 66, 101, 182 | Tradução · 1 h de triagem + horas de tradução | 1C já integrada. Conciliar TSV, quadro, mural e blocos copiados antes de contar. Há duas contagens históricas, 511 na linha 101 e 494 na 133. Não somar. |
| 100, 102, 144, 204 | Tradução · 1–2 h de inventário + horas de tradução | Já nos textos da main. Cruzar 538 dos jogos e a frase de Q, 0A, 0C, letreiros, leituras em voz de 1F, 252 da 2D e lista da 1B com o inglês atual. Deduplicar com C14, sandália e Rayane. |

### Guia e catálogo

| Linhas | Responsável e estimativa | Início e trabalho restante |
|---|---|---|
| 12, 34, 113, 246 | Guia · 2–4 h por atualização | Já conciliar curadoria da 1C e conferir página dos 17 lugares e estudos de letra. Incluir aviso no quarto, Papo, foto do grupo e mural após 2C e D14. Manter as quatro atualizações. |
| 74, 95 | Arte + catálogo · 30 min | Já. Identificar os dois planos de `docs/rotas/*-assets.json` como históricos. Examinar `docs/arte/catalogo-final-elenco-copa-2026-11-13/matriz-uso.json:248073` antes de atualizar a referência a `blusa.webp`. |
| 186 | Catálogo · 1–2 h | Após junções, regerar o catálogo. A revisão 6b8e6365 acertou o contrato da linha 283. Ainda há 23h30 em `docs/catalogo/data.js:12017,12161` e `map-manifest.json:6513` contra 0h–4h em `intermissoes_corporativo.rpy:102`. |

### Coordenação e validação

| Linhas | Responsável e estimativa | Início e trabalho restante |
|---|---|---|
| 75, 166 | Consistência · 2–4 h | Após junções. Repetir conferência e pranchas com outras escolhas. Procurar sinais, telas e chamadas antigas na versão conjunta. Reter pranchas e só então avaliar limpeza das imagens da primeira passada. |
| 163, 164, 176 | Integração · 15–30 min por junção | A cada frente. Conferir base, arquivos mudados dos dois lados, retorno a versões antigas e patches pré-1C. Aplicar só os trechos atuais. |
| 172 | Coordenação · 1–2 h | Já para conferir os quatro módulos no histórico dos testes Python. Repetir catálogo completo só no fechamento, no repositório principal. |
| 185 | Dono + coordenação · 5 min | Aguardar autorização específica para as duas pastas da 2B. Nada apagado. |
| 254 | 2E · 10 min se ocorrer | Sem repetição extra agora. Se a falha voltar em `pagina_joice`, registrar fundo e `cam_ativo`. |

### Web, dispositivos e voz

| Linhas | Responsável e estimativa | Início e trabalho restante |
|---|---|---|
| 41, 107, 210, 211 | Web · 2–4 h | Já medir após 1A, 1E e 2F. Ver carregamento frio em `atelie.rpy:140`, toque e tamanho. Confirmar uso de WAV e músicas antes de retirar qualquer arquivo. Repetir no pacote final com a decisão de voz. |
| 106, 108, 151, 154, 213 | Validação em aparelhos · 1–2 h por plataforma | Com versão empacotada e equipamento real. Ver movimento, luz, toque, jogos, câmera, legenda, enquadramento, tamanho e tempo de saves. Incluir celular, web, macOS, Linux e GPU sem efeito. |
| 115, 116, 203 | Voz PT + página · horas | Gravação suspensa. Só após pedido do dono retomar p4, p5, p6, pj, jo2, jo4 e tn4 e concluir página R11. Ao ligar a reprodução, respeitar `persistent.rw_voz_cenas`. |
| 209 | 4B–D · 1–2 h de estimativa | Dá para estimar com o material existente. Antes de 4C decidir com o dono como cabem as falas no pacote leve. Não iniciar gravações. |

### Adendo à lista

**289 · nova em ca49f429 · 3H, arte e tradução, 1–2 h mais tradução.** Depois da junção, rever o minuto das 19h com `logic/state_time.rpy:28–38`, atualizar README e esboço, conferir o uso de `robo_pingo_sentado.webp` e encaminhar 329 textos. Sons da ladeira, padaria, campo e cozinha já têm `pedidos/sons-lugares.md:5–16`.

**Lembretes sem caixa** — para conservar na próxima versão de `encaixes.md`.

- 120–134. A 2E já troca “Ideias da aula” por “Material de apoio” em `universidade.rpy:691` e `transferencia_reserva.rpy:136`. Verificar os dois testes animados por rota, rótulo desligado, emendas e tom laranja das folhas.
- 266–276. Preservar convite extra da 2B, fila e resposta adiada da 2C. Nathalia já diz “bem mais rápido” em `mapa_screen.rpy:1391` na 2C. Conferir corredor do Ivo, HUD sobre Valéria, figurinos da Nina e uniformes. Escolhas no tempo livre continuam com 3A e 3C após J05.
- 277–288. Manter revisão da resposta de erro de J05 sem pontuar o caso. Compartilhar `leitura.rpy` antes das rotas. No sábado usar balão com transcrição e ambiente. Conferir limpeza entre rotas do autopiloto, 33 textos novos e 10 retirados da J18, compatibilidade opcional e conflitos do ensaio 287. A mudança da arena está na J18 em `rede_arena.rpy:8–9`. O registro do plano sobre catálogo em c53635b8 substitui os números de falhas da linha 283 para o contrato.

## 4. Votos novos que mudam instruções antigas

| Texto anterior | O que vale |
|---|---|
| `andamento.md:127` e plano 351 ainda guardam E04. Plano 361, 365 e 425 trata texto fechado como liberação para gravar. | “Nao precisa ser as vozes em ingles” e situação em votos 659–661. E04 saiu, texto inglês segue. Voz PT parada até novo pedido. Direção aceita em 387 não libera retomada. A versão leve e a de PC continuam, votos 516–518. |
| G03 em decisões 15 proíbe novos personagens. J17 em 56 ainda espera o dono. `pedidos/3h.md:3` aponta para o primeiro `final.md`, que vetava comentar a vista. | Exceção da Ladeira em votos 554–564 e 582–592. Yasmin de coques, Samuel de tranças, A curva, quatro visitas e piada do Pingo. Usar a direção posterior. Não abrir o elenco em geral. |
| Decisões 165 ainda aponta nove sinais. Voto 424 menciona 41 momentos. | Preservar os existentes e extras (435). Aprovação dos 21 sinais em 484–490. O mapa de 89 falas não deve voltar a 41. D14 segue 492–512 e decisões 149, com exceção do SGC. |
| `andamento.md:141` e `pedidos/2c.md:59` aguardam a página da abertura e mar. Primeira proposta punha Rafa na praia. | Votos 532–544 e andamento 143. Rafa na cozinha, nome na areia só com Joice e opcional, onda na virada do mês. Preservar o contato opcional do Rafa. |
| Primeira proposta de convites e nomes fixos. Votos 622 e 635 ainda dizem que a página está aberta. | Votos 628–655 e decisões 58. Joice joga ou assiste, Rafa pode entrar, Sérgio conserta o placar, Joana vai ao cineclube. Até três convites. Nina de calça azul e uniforme 2. Conferir `story/gente/campeonato.rpy:19–22` e `caminho.rpy:76` na J19. Ao aplicar `gente-saude.md:8`, revisar o papel da 3F e os recados da 2C para respeitar o apelido escolhido. |
| Plano 30 exige pedido próprio de push. | Votos 393–394 e decisões 7 registram pedido por onda e excluem hooks. Encaminhar à coordenação. O despacho desta conferência proíbe push. Publicação e gasto seguem separados. |

**Também há estados antigos no plano.** As linhas 393, 397–398, 406–407 ainda anunciam patches, letreiro desligado, caixa em curso ou ícone por ligar. Ver linhas 9, 14, 38, 159 e 167 acima e `celular_home.rpy:37,866–867`. A linha 57 de `pedidos/2c.md` ainda pressupõe a 2A fora da main. O plano 305 cita 12 fotos na contingência, mas a implementação limita PNG a seis. A coordenação deve registrar a diferença.

## Recorte e método

- Base do relatório e das referências de linha em `main f4266bb4`. Atualizações conferidas até `c53635b8`, sem alteração no jogo. Comparei votos, decisões, andamento, encaixes, pedidos e plano de 29/12 com as definições, o uso nas cenas e os textos. Os endereços de documentos partem de `docs/evolucao-2026-12-28/` ou de `achados/implementacao/`.
- Pontas da primeira leitura em `evo/` — 2b `32e0da33`, 2c-saude `ac75bf1f`, 2e `c588ce6d`, 3a `dc04b553`, 3b `eb5f4a70`, 3c `0a7ac086`, 3f `ce816eb7`, 3h `2a646e1d`, j18 `1dbfb4ac`, gente-historia `222d139c`. Deltas até 2b `af883764`, 3a `3758fe23`, 3b `71fea6ef`, 3f `c7243167` e gente-historia `a3fbdab7`. Para 3D, Fotos e demais frentes fora desse conjunto, considerei o pedido escrito. Trabalho local sem commit pode estar mais adiantado.
- Conferência estática. Sem executar jogo, lint ou suítes. Referências a provas são registros anteriores. Nenhum arquivo do repositório alterado, nenhuma tradução nova, nenhum commit. Única saída em `X:/dev-tmp/requirements-whisper/evolucao/relatorios/confere.md`. Despacho `ctx_f39c4a88fdcd`, modelo configurado no Orca `gpt-6.3-astra`, esforço `high`.
