# Changelog dos temas restantes (IA na saúde, app de duas noites, cartaz da sopa e momentos curtos)

- Branch: `temas-restantes`, criada de `80b1ce68` (`evolucao25d-final`) em 23/12/2026, com `temas-ataque` (`cb27e820`)
  trazida pelo merge `1f53f8a2`.
- Proposta aprovada: `proposta-temas/index.html` e `minijogos.html`. Os cinco momentos curtos entraram depois, com aprovação
  repassada pela coordenação.
- Mais novo no topo. Um commit não contém o próprio SHA: a linha mais nova diz "este commit" e recebe o SHA no seguinte.

## Entradas

| Data e hora (-03) | SHA | Cenas | Arquivos compartilhados tocados e o quê | Pendências |
|---|---|---|---|---|
| 23/12/2026 17:31 | este commit | nenhuma | só este arquivo | revisão independente e leitura da área de saúde |
| 23/12/2026 17:28 | `2cf1d9d7` | nenhuma | `game/tests/presenca_elenco.rpy`: marca o momento de Rafa como visto | nenhuma |
| 23/12/2026 16:32 | `5d627499` | perguntas ao jogador e menus de resposta nas cenas novas; Joice convida e Guto se apresenta a quem não o conhece | `game/tests/cronologia_semanal.rpy` e `cenarios_novos.rpy`: estado inicial com os momentos novos | nenhuma |
| 23/12/2026 15:35 | `995b4314` | as três cenas, os três minijogos, os cinco momentos e as conversas opcionais | `script.rpy`, `intermissao_fluxo.rpy`, `st_16`, `scene_9`, `st_08`, `co_08`, `s05` a `s07`, `cenarios_novos.rpy`, epílogo, `favores_mundo.rpy`, `cgs.rpy`, `audio_local.rpy`, `autopiloto.rpy`, `tools/test_favores_avisos_sala.py`: chamadas e registros novos | nenhuma |
| 23/12/2026 15:06 | `bbd7f414` | nenhuma | ilustrações, poses e recortes, só arquivos novos | nenhuma |

## Onde fica cada coisa

- "Catorze resumos": `game/story/act5_implementacao/scene_17b_resumos_ia.rpy`, começo da semana 6 da Saúde. Minijogo "Fita e fio".
- "Programei em duas noites": `game/story/rota_startup/st_16b_duas_noites.rpy`, sexta da semana 6 da Startup. Minijogo "Passa o celular".
- Cartaz da sopa: `game/story/cartaz_sopa.rpy`, convite opcional no fim da semana 6 das três rotas. Minijogo "Recortes".
- Momentos curtos: `game/story/momentos_curtos.rpy`. Quatro são chamados por `im_ponto_parada`, antes do autosave; o de Rafa
  é chamado na noite em casa da semana 2 de cada rota. O das três mangas e o cartaz
  dependem de conhecer Joice, que todo jogo novo apresenta no quarto; um save antigo sem ela não os vê.
- Conversas opcionais: `game/story/intermissoes/temas_opcionais.rpy`.
- Minijogos: base em `game/logic/mj_base.rpy` e `game/scripts/mechanics/mj_base.rpy`; cada jogo tem o seu par de arquivos
  `mj_fio`, `mj_celular` e `mj_cartaz`.
- Conquistas: "O Fio da Meada" e "De Mão em Mão" na lista "Cenas"; "Dois Nomes no Cartaz" na lista do tempo livre das três
  rotas. Nenhuma entra nos 8 registros, no final nem na contagem do projeto.

## Fontes conferidas

- Resolução CFM nº 2.454/2026, lida inteira no PDF do CFM: a decisão final é do médico, o apoio de IA vai para o prontuário, o
  paciente é informado e pode recusar. A cena não cita o número da resolução.
- Contas pessoais e contas contratadas têm regras diferentes de uso do texto (OpenAI, Anthropic e Google). Da OpenAI e dos
  termos comerciais da Anthropic só foi lido o resumo da busca, não a página. Por isso a tela diz "depende da conta e do contrato".

**Um leitor da área de saúde precisa conferir:** se um resumo de grupo conta como apoio de IA a registrar no prontuário; quem
recebe o aviso de dado enviado para fora e quem aprova a ferramenta; o texto de aviso ao paciente; goma de 2 mg e adesivo
suspenso por alergia.

## Conferido

- No código de `5d627499`: lint limpa e 20 suítes do jogo, entre elas `temas_restantes` 38/38, `temas_restantes_save` 2/2,
  `intermissoes` 47/47 e `ponta_a_ponta` 8/8. `presenca_elenco` deu 31/32 e passou 32/32 com o ajuste de `2cf1d9d7`.
- Só em `995b4314`, antes dos menus novos: `cgs`, `conquistas_consulta`, `cinema_localidades` e `audio_direction`, sem falha.
- Piloto nas três rotas, dois percursos cada: seis chegadas ao epílogo, 8 de 8 registros, sem erro, com os cinco momentos.
- Testes de `tools/`: 732, com 2 pulados.
- `hud_faixa` falha em 3 de 8 casos, à espera de `im_abertura_cartao`. Os mesmos 3 falham em `80b1ce68`.
- Não conferido: leitura em voz alta, controle, web e celular; revisão independente do código.

## Lições

- `%` em fala e em opção de menu precisa ser `%%`. A lint não acusa: o jogo cai com `%d format` quando o menu abre.
- Ver só a captura com texto normal esconde corte: com texto maior, quatro rótulos da "Ficha" passavam da caixa.
- Objeto de sala (`FAVORES_OBJETOS`) usa a posição do centro, e o painel de leitura cobre o lado direito da cozinha.
- Trocar a pose junto com `dissolve`, ou mandar a câmera andar antes do `with`, mostra a pessoa dobrada. Rode
  `tools.test_fusoes` e `tools.test_transicoes_camera` antes de abrir o jogo.
- `tools/evolucao25d/capturar.py --help` abre o jogo: o argumento vira pasta de saída. Leia o arquivo antes de rodar.
- Parar à força um comando que segura vaga de jogo deixa a pasta `vaga-jogo-N` para trás. Depois de parar, confira as vagas.
- Suíte que passa por `im_ponto_parada` nas semanas 1, 3, 4, 5 ou 6 vê um momento curto antes da agenda: marque `momentos_vistos`.
- Personagem apresentado só em conteúdo opcional precisa de apresentação na cena nova (`chat_pessoa_conhecida`).
