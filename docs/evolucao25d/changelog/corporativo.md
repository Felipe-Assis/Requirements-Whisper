# Changelog do grupo corporativo

- Branch: `evolucao25d-corp`, criada de `bf52e0ae` (`evolucao25d-integracao`) em 23/12/2026. O código e a arte da base
  são os de `26e1753e`; `bf52e0ae` só acrescenta documentação.
- Mais novo no topo. Um commit não contém o próprio SHA: a linha mais nova diz "este commit" e recebe o SHA no seguinte.

## Entradas

| Data e hora (-03) | SHA | Cenas | Arquivos compartilhados tocados e o quê | Pendências |
|---|---|---|---|---|
| 2026-12-23 09:31 | este commit | co_ensaio (usado na co_15 e na co_18) | nenhum | a TV da fila cobre os rostos durante a atividade, como já era |
| 2026-12-23 09:31 | `34636172` | co_17 | nenhum | nenhuma; filme olhado |
| 2026-12-23 09:31 | `f3125029` | co_16 | nenhum | nenhuma; filme olhado |
| 2026-12-23 09:25 | `3c33a6de` | tempo livre (s1 a s8 e mentoria) | nenhum | nenhuma; 61 conversas gravadas e olhadas em foto |
| 2026-12-23 09:12 | `8ed67039` | co_18 | nenhum | nenhuma; fotos olhadas |
| 2026-12-23 09:12 | `3fa0f4db` | co_11 | nenhum | nenhuma; fotos olhadas |
| 2026-12-23 09:12 | `8c37c3b8` | co_09 | nenhum | nenhuma; fotos olhadas |
| 2026-12-23 09:12 | `bf14e6db` | apoio de todas: saves antigos, título menor no quadro e testes | game/ui/styles/camera25d.rpy (1 linha em cam25_corta: zera cam_ativo); game/tests/rostos_vivos.rpy (limites para ilha_*, Neusa e Paulo) | nenhuma; save antigo conferido em 3 cenas |
| 2026-12-23 04:52 | `901b843b` | co_15 | nenhum | nenhuma; filme olhado |
| 2026-12-23 04:52 | `350af1e3` | co_14 | nenhum | nenhuma; filme olhado |
| 2026-12-23 04:52 | `bfa0854a` | co_13 | nenhum | nenhuma; filme olhado |
| 2026-12-23 04:52 | `36c1fcfc` | co_10 | nenhum | nenhuma; filme olhado |
| 2026-12-23 04:52 | `2f88782c` | co_07 | nenhum | nenhuma; filme olhado |
| 2026-12-23 04:52 | `227917f1` | co_06 | nenhum | nenhuma; filme olhado |
| 2026-12-23 04:42 | `3e81b215` | co_04 | nenhum | nenhuma; filme olhado |
| 2026-12-23 04:42 | `d2806dae` | co_02 | nenhum | nenhuma; filme olhado |
| 2026-12-23 04:42 | `9acd9049` | apoio de todas | game/data/emotes_cabecas.json (regenerado: poses novas e a mediana de co_dev, co_legado e co_mentora); tools/cenarios/fusoes.py (corp_corte, corp_plano e im_mostrar_local contam como corte); tools/test_cgs.py (aceita cg_retirar com argumentos) | nenhuma; testes das ferramentas passam |
| 2026-12-23 04:02 | `de7c6de3` | merge da `main` (`dd2e5aac`): evolução integrada e saves antigos | nenhum conflito | conferir save antigo do grupo |
| 2026-12-23 03:01 | `57a53cc7` | merge da integração (`6b80c6bc`): correção das mãos duplicadas | nenhum conflito | rodar `fusoes.py` nas cenas do grupo |
| 2026-12-23 02:39 | `d4668991` | co_14 | nenhum | nenhuma; filme olhado |
| 2026-12-23 02:39 | `17ca47c6` | co_06 | nenhum | nenhuma; filme olhado |
| 2026-12-23 02:30 | `2e29763c` | co_15 | nenhum | nenhuma; filme olhado |
| 2026-12-23 02:30 | `86ec3d1f` | co_13 | nenhum | nenhuma; filme olhado |
| 2026-12-23 02:30 | `89220a5e` | co_11 | nenhum | nenhuma; filme olhado |
| 2026-12-23 02:30 | `b40a3c82` | co_10 | nenhum | nenhuma; filme olhado |
| 2026-12-23 02:30 | `5c0f16e5` | co_09 | nenhum | nenhuma; filme olhado |
| 2026-12-23 02:30 | `6e6d6fa4` | co_07 | nenhum | nenhuma; filme olhado |
| 2026-12-23 02:30 | `d9422f15` | co_04 | nenhum | nenhuma; filme olhado |
| 2026-12-23 02:30 | `baf086d1` | co_02 | nenhum | nenhuma; filme olhado |
| 2026-12-23 02:30 | `8d4ba76b` | apoio de todas: `corp_foco`, `corp_corte`, profundidade do móvel, central conforme a hora, rostos de Neusa e Paulo, testes | game/data/rostos.json (só entradas novas, de Neusa e Paulo) | suíte do grupo ainda não rodou |
| 2026-12-23 01:18 | `0539f9d7` | co_06 | nenhum | conferir o título Não funcional menor no quadro |
| 2026-12-23 01:18 | `63546ac6` | co_04 | nenhum | demais cenas |
| 2026-12-23 01:17 | `57a27637` | co_02; base visual do grupo: cenários próximos, poses à mesa, rostos, quadro sobre rodas e ferramenta de planos | `game/logic/audio_local.rpy` (2 linhas no início de `rw_audio_resolve`: a festa próxima usa o som da festa); `game/data/rostos.json` (só entradas novas) | demais cenas |
| 2026-12-23 00:25 | `573e12ac` | nenhuma: brainstorming de todas (`../corporativo.md`) e este changelog | nenhum | produzir as cenas |

## Rostos e movimento por cena

Rostos: todas as poses à mostra piscam e mexem a boca quando a pessoa fala (`game/data/rostos.json`). Movimento: câmera
2.5D com o fundo, as pessoas e o móvel em profundidades diferentes, sempre desligada antes de menu, tela ou artefato.

| Cena | Rostos | Movimento, no momento do texto |
|---|---|---|
| co_02 | sim | aproxima de Valéria nos tipos de manutenção; na mesa comprida, assenta na chegada, vai a Ingrid na RFC e a Jorge na reescrita de 2016; nos servidores, a câmera desliza pelo corredor até a Tia Neide |
| co_03 | sim | trocas de plano na cozinha e no quarto, feitas pelo grupo da Saúde, dono desses cenários |
| co_04 | sim | Valéria em "nove em trinta"; deriva lenta sobre a baia de Neusa durante as ligações; no arquivo, vai da pasta a Valéria e fecha em Jorge no "ninguém registrou" |
| co_06 | sim | entra de lado e assenta em Valéria; passeia pelo quadro enquanto Ingrid escreve; alterna Valéria e Ingrid nos desejos; deriva na janela à noite |
| co_07 | sim | passeia pela copa vazia; fecha no celular de Kauã; troca o foco entre os dois e desfoca o fundo na figueira |
| co_08 | sim | trocas de plano no quarto (grupo da Saúde) |
| co_09 | sim | percorre a janela até Valéria; troca o foco na discussão das exceções; passeia pelo quadro no fim do dia |
| co_10 | sim | percorre o bufê; assenta na mesa escolhida e troca o foco entre os dois; fecha em Jorge na pergunta da aposentadoria |
| co_11 | sim | passeio pelo andar; troca o foco entre Ingrid e Valéria; à noite, parte da janela e abre |
| co_12 | sim | troca de plano no quarto (grupo da Saúde) |
| co_13 | sim | fecha devagar em Jorge nos 14 relatórios; Valéria no tradutor; Kauã desapontado com o fundo desfocado; alterna Edson e Kauã na negociação |
| co_14 | sim | Kauã na ideia do bolo; aproximação longa em Jorge no anúncio; passa por Ingrid e Valéria no fator ônibus |
| co_15 | sim | assenta na mesa e vai a cada um que fala; Jorge no risco da carga; deriva no escritório à noite |
| co_16 | sim | passeia pelo quadro; fecha na tela quando o teste falha; Jorge nos três espaços |
| co_17 | sim | quadro, de Ingrid para Kauã; fecha em Kauã na senha de 2012; a trilha de auditoria corta para o plano dos monitores vazio; na central, vai de Paulo a Neusa e a Rosângela |
| co_18 | sim | roteiro lido na sala; servidores; troca rápida entre Kauã, Jorge e Ingrid na falha; acompanha Kauã andando; alterna os três na central e corta para a baia vazia no chamado reaberto; caneca de Jorge |
| co_ensaio | sim | aproxima de Jorge ou de Ingrid conforme o papel escolhido |
| tempo livre | sim | plano próprio em cada conversa, com aproximação em quem fala; as chegadas ao lugar usam a do mapa |

Paulo só pisca: a boca dele já foi desenhada aberta, ao telefone, e ele não tem fala com nome.

## Cenários originais

Nenhuma arte original foi apagada, e quase toda cena mantém o plano aberto de antes e ganha os novos. Onde um fundo de
antes não aparece mais naquela cena, ele segue em uso em outras. Escolha por cena:

- original e novos, alternados: co_02, co_04, co_06, co_07, co_10, co_13, co_14, co_15, co_17 e as conversas longas do
  tempo livre;
- original na abertura ou num trecho, com uma substituição: co_09, co_11, co_16, co_18 (tabela);
- só o original: aberturas do tempo livre e conversas curtas; um plano novo só: co_ensaio, que é curto.

| Cena | Fundo que saiu da cena | No lugar | Motivo |
|---|---|---|---|
| co_09 | Compasso aberto, à tarde | dois monitores e quadro | o texto da tarde se passa na mesa de Kauã; a manhã continua no plano aberto |
| co_11 | Compasso aberto, à noite | mesa da janela, à noite | continuidade: a inspeção segue na mesma mesa; a abertura continua no plano aberto |
| co_16 | Compasso aberto, de manhã | quadro sobre rodas | o texto fala do quadro da equipe; é a mesma câmera do plano aberto, com o quadro; a revisão da tarde continua no aberto |
| co_18 | corredor dos servidores | rack da Tia Neide | o texto cita o rack bege, que a arte do corredor não tem; o corredor continua na co_02 |

## Aprendizados

Só o que foi confirmado; o coordenador consolida em `docs/APRENDIZADOS.md`.

| Data | Contexto | O que aconteceu | Regra prática |
|---|---|---|---|
| 2026-12-23 | início do trabalho em paralelo | o worktree deste grupo não existia, e outros estavam em criação naquele minuto (`locked: initializing`) | antes de criar o que falta, veja `git worktree list` e se há `git worktree add` rodando; espere terminar e só então crie, da ponta da branch indicada |
| 2026-12-23 | rostos e poses pelo Codex | folhas pedidas em 1024x1536 ou 1024x1024 voltaram em 1254x1254, e o `recortar.py` esticou uma folha quadrada | redimensione o `out.png` ao tamanho da folha antes de recortar; folha quadrada entra num quadro 1024x1536 |
| 2026-12-23 | rostos de perfil (Neusa e Paulo) | o alinhamento do `recortar.py` falhou (0,71) e trocou pedaços do rosto; com ECC partindo da correlação de fase chegou a 0,99 | olhe a `conferencia-NN.png` mesmo quando o recorte termina sem erro |
| 2026-12-23 | troca de plano com a mesma pessoa | o `Dissolve` mostrava mãos e rosto em dobro no meio da transição | mude a pose sem `with`; entre planos com a mesma pessoa, um plano some antes de o outro entrar (`corp_corte`); `tools/test_corp_transicoes.py` acusa a fusão |
| 2026-12-23 | luz entre planos | plano próximo de pôr do sol às 14 h, entre dois planos abertos de céu azul | confira a janela do plano aberto daquela hora antes de escolher o próximo |
| 2026-12-23 | tempo livre | o mapa do interior usa as posições do plano aberto | cada conversa que corta para um plano próximo volta ao aberto antes de terminar |
| 2026-12-23 | pose sentada (cortada no quadril) no plano dos monitores | com a caixa de fala, ninguém via; na transição, sem a caixa, o corte aparecia flutuando acima da mesa | o móvel tem de cobrir o corte com pelo menos 20 px de folga, medido com a caixa escondida |
| 2026-12-23 | chegada andando | quem vinha da porta, menor e ao fundo, passava na frente de quem estava mais perto | `corp_chega(...) behind` as pessoas mais próximas |
| 2026-12-23 | ilustração (CG) que sai | o dissolve da saída misturava a pessoa pintada com o sprite dela | `cg_retirar(animar=False)` seguido de `corp_corte` ou da troca de plano |
| 2026-12-23 | câmera no mesmo instante do dissolve | quem já estava em cena dobrava, porque o quadro de antes tinha a câmera parada e o de depois já se movia; 69 casos nas cenas e conversas do grupo | primeiro o dissolve de quem entra ou sai, depois `cam25_sai`/`corp_foco`; confira com `tools/cenarios/fusoes.py` |
| 2026-12-23 | poses novas | os emotes ficavam sem a âncora da cabeça nas poses `mesa_*`, `ilha_*`, `quadro`, `celular` e `apoiado` | rode `tools/emotes_cabecas.py` ao acrescentar pose |
| 2026-12-23 | cartões de documento em cena (`co_cartao_chamado`, `co_cartao_auditoria`, `co_consulta_solicitante`, `vn_folha`) | cobriam o rosto de quem estava no plano, até de quem falava (co_09) | antes de mostrar um cartão, corte para um plano sem gente, tire as pessoas ou ponha quem fala fora dele: os cartões do Compasso ocupam x de 210 a 1710 até perto de y=450, e a folha, x de 630 a 1290 |
| 2026-12-23 | save antigo com plano novo | quando a linha do save muda de identidade, o Ren'Py volta à última fala que reconhece; e a pose `mesa_*` podia aparecer no fundo aberto, com o corte à mostra | `corp_save_antigo` (cenarios_corp.rpy) põe de pé quem tem pose sentada e está num fundo sem móvel; confira com `game/tests/compatibilidade_corp.rpy`, usando o autopiloto para o save ter histórico |
| 2026-12-23 | cópia do projeto só para comparar com a `main` | rodada sem `RW_INSPECAO_DIR`, a suíte comparou com as capturas de outra versão em `integracao-rotas/capturas/atual`, acusou 38 falhas falsas e deixou lá 70 arquivos `.new.png` e `.diff.png` (apagados); `audio_cenarios` tem o caminho fixo no teste e faz o mesmo em `audio-contextos` | defina `RW_INSPECAO_DIR` em todo comando que rode suítes e, para `audio_cenarios`, troque o caminho numa cópia; falha de `RenpyTestScreenshotError` fala da imagem guardada, não do jogo |
| 2026-12-23 | cena gravada isolada (co_16) | parou com `ui.interact called with non-empty widget/layer stack`; a causa estava antes no log: `TypeError` em `av_documento_tela`, porque o documento de arquitetura só existe depois da co_13. Na rota inteira não acontece | leia a primeira exceção do log, não a última do `traceback.txt`; ao pular para uma cena, rode antes a que entrega o que ela usa (`RW_CORP_CENAS=co_13_arquitetura,co_16_codificacao`) |
