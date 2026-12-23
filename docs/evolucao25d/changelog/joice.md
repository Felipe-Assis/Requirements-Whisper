# Changelog de `evolucao25d-joice`

Mais novo no topo: data e hora | SHA | o que mudou | arquivos compartilhados tocados.

| Quando (-03) | SHA | O que mudou | Compartilhados |
|---|---|---|---|
| 2026-12-23 11:35 | `7e1aaffb` | 18 planos novos (10 de Joice, 8 da encenação g1) declarados no manifesto de som, com os mesmos sons que já tocavam; `tools/audio/test_bindings.py` volta a passar | `game/data/audio_local.json` (só acréscimos) |
| 2026-12-23 10:49 | `a755dbc7` | retorno do dono: semana 4 com Joice sentada e de pé só no abraço; tapete, sofá e escrivaninha na escala dela e na mesma hora | `game/data/cenarios_g1.rpy` (`JOICE_LUGARES`, `joice_sentar`, `joice_enquadramento`, `joice_janela`); `game/logic/audio_local.rpy` (chuva no plano do sofá); `game/tests/g1_planos.rpy` |
| 2026-12-23 10:49 | `dae6b118` | retorno do dono: 17 poses e expressões refeitas a partir dos desenhos originais (abraço, notebook, laboratório, HD, escrivaninha e, do g1, café, mural, celular e tapete), com piscada e fala; planos próximos do tapete e do sofá | `game/data/rostos.json`, `game/data/emotes_cabecas.json` |
| 2026-12-23 09:35 | `dac32d12` | a selfie é um retrato de perto: o teste dos rostos aceita o rosto até a metade do sprite | `game/tests/rostos_vivos.rpy` |
| 2026-12-23 06:06 | `40237c9b` | merge de `evolucao25d-g1`: até `c1ad72b3` (últimas conferências) | os do grupo g1 |
| 2026-12-23 04:03 | `d44bc052` | merge da `main` com a integração. Conflito em `game/story/joice.rpy`: ficou o texto desta branch, e toda pose de Joice repete `at joice_enquadramento()`, que no campus devolve `campus_enquadramento()` | `game/data/cenarios_g1.rpy` (`joice_enquadramento` passa a conhecer o passeio) |
| 2026-12-23 03:52 | `679a2c06` | merge de `evolucao25d-g1`: até `a7fb02d5` (piso e folha do banco) | os do grupo g1 |
| 2026-12-23 03:32 | `31889768` | semana 6 volta a começar no tapete; a escrivaninha soma um plano | `game/tests/g1_planos.rpy` |
| 2026-12-23 03:25 | `4e2c03a5` | merge de `evolucao25d-g1`: até `bd47818a` (personagem sai antes do corte) | os do grupo g1 |
| 2026-12-23 03:23 | `7dcb0298` | preparo dos testes e da captura das visitas | `game/tests/favores.rpy` (a grade de selos passou de 15 para 18 lugares) |
| 2026-12-23 03:19 | `e066656f` | enquadramentos das três visitas, tela de comparar versões, selfie da abertura e nome próprio para o laboratório | nenhum |
| 2026-12-23 02:49 | `217568fe` | encontro opcional com Davi (Startup), César (Saúde) e Edson (Corporativo) | os três arquivos de rota da tabela de ganchos |
| 2026-12-23 02:49 | `1415bd4e` | favor "Final, agora vai" e planos novos na abertura e nas semanas 4 e 6 | `game/data/favores.rpy`, `favores_historias.rpy`, `favores_mundo.rpy`; `game/logic/audio_local.rpy`; `game/scripts/mechanics/hud_faixa.rpy`; `game/tests/audio_favores.rpy`, `autopiloto.rpy`, `favores.rpy`, `favores_campanha.rpy`, `favores_historias.rpy`, `g1_planos.rpy`; `tools/test_favores.py`; `docs/guia/audio.md`, `docs/guia/mecanicas.md`; `docs/roteiros/favores/README.md` |
| 2026-12-23 02:21 | `23d4db6a` | poses e planos novos, com piscada e fala | `game/data/rostos.json`, `game/data/emotes_cabecas.json` |
| 2026-12-23 02:20 | `4daf22cb` | proposta de participação nas rotas | nenhum |
| 2026-12-23 02:06 | `0d55ed2a` | plano em `joice.md` | nenhum |
| 2026-12-23 02:02 | `159eee07` | merge de `evolucao25d-g1` até `807c821f`: traz `9f217744`, `bc739b2b`, `61782bcd` e `dad99c07` | os do grupo g1 |
| 2026-12-23 01:40 | `e8a18bf5` (base) | branch criada de `evolucao25d-integracao` | nenhum |

## Planos por cena

O cenário original fica; o novo entra como mais um plano. Nenhum arquivo de arte original foi apagado.

| Cena | Planos | Por quê |
|---|---|---|
| Favor, `preparar` | mural, laboratório aberto (original), monitor de perto (novo) | cena longa: alterna |
| Favor, `retorno` | café (original), com a câmera chegando à mesa | cena de uma mesa só; um segundo cenário não acrescentava |
| Favor, `continuidade` | sala da casa (original), escrivaninha (nova) | a sala situa, a mesa aproxima |
| Semana 4 | mesa (original); sala do quadro só no abraço aceito | o dono prefere Joice sentada à mesa; o abraço pede gente em pé |
| Semana 3 em casa | sala com ela de pé (original), tapete de perto (novo) | **substituição** do enquadramento do tapete na sala inteira: a mesinha saía em miniatura. A sala continua abrindo a cena |
| Semana 5 em casa | sala na chuva (original) na chegada e na saída, sofá de perto (novo) | **substituição** do sofá na sala inteira, pelo mesmo motivo |
| Semana 6 em casa | sala (original) na chegada e na saída, tapete de perto (novo), escrivaninha a partir da escolha (nova) | o desenho na mão combina com "ela aponta uma costura", e a mesa, com guardar as versões |
| Abertura | caderno (original) e a selfie viva ao lado | **substituição:** a selfie entrou no lugar do retrato pequeno; os dois mostravam a mesma pessoa |
| Projeto Startup | coworking aberto e plano à mesa (originais) | cena longa: alterna |
| Projeto Saúde | calçada do café (arte que existia sem uso) | cena curta: um plano, com a câmera |
| Projeto Corporativo | café do térreo (original, dia e noite) | cena curta: um plano, com a câmera |

## Ganchos nos arquivos das rotas

Uma linha de `call` em cada um; nenhuma fala existente mudou.

| Arquivo | Linha | Onde |
|---|---|---|
| `game/story/rota_startup/st_16_codificacao.rpy` | 314 | depois do chat, antes do fim da semana 6 |
| `game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy` | 192 | depois dos dois finais da noite, antes do cartão da semana |
| `game/story/rota_corporativo/co_16_codificacao.rpy` | 239 | depois do tempo livre, antes do cartão da semana |

## Conferência no estado final

- Saves de `e6563980` abertos nesta versão: os sete de `compatibilidade_planos.rpy` e os seis encontros de `compatibilidade_joice.rpy`, com foto antes do menu, no menu e depois da escolha. Joice aparece no lugar da cena em todos.
- Rotas completas: `ponta_a_ponta`, piloto automático (`primeira` e `ultima`) e `favores_campanha` com os conjuntos `D` e `I`, nas três rotas. Os outros conjuntos não foram repetidos nesta branch.

Depois do retorno do dono: lint, 727 testes Python e as suítes `versoes_joice`, `g1_planos`, `joice`, `joice_percurso`, `rostos_vivos`,
`joice_cgs_figurinos`, `audio_favores`, `favores`, `favores_historias`, `camera25d`, `interiores_exploracao` e `ponta_a_ponta`, que joga as três rotas. Depois do manifesto de som: `audio_local`,
`audio_reacoes`, `audio_favores`, `audio_cenarios`, `versoes_joice`, `joice`, `g1_planos` e `tools/audio/test_bindings.py`. Os seis encontros salvos em
`aeac8f4a` e em `e6563980` abrem na versão nova; quem estava no tapete passa ao plano próximo. O piloto automático e a
`favores_campanha` não foram repetidos.

Os recortes `mesinha_*` e `braco_sofa_*` ficam no jogo sem uso novo: saves da versão anterior ainda os mostram ao abrir.

## Aprendizados

- Pose nova sai como edição do desenho original da própria personagem, mudando só o necessário. Desenhar do zero com outra personagem de referência de traço deu corpo mais magro, olhos maiores e menos detalhe.
- Pose nova só entra depois de vista lado a lado com a original, corpo inteiro e cabeça ampliada.
- Sentada num móvel do fundo, conferir a altura dela contra o móvel. Se o móvel fica pequeno, o plano precisa ser mais próximo; recortar o móvel na frente não resolve a escala.
- Na folha de rostos, a escolha automática de olhos e boca erra em cabeça inclinada; olhar as folhas de conferência e dar as caixas em `ajustes`.
- Procurar no jogo antes de pedir arte: o laboratório didático e a calçada do café já existiam e quase não apareciam.
- Na folha de rostos, busto grande precisa da caixa da cabeça em `folhas.json`; a medida automática pegou só o cabelo da selfie.
- Plano novo entra em `game/data/audio_local.json`. Ligar o som só em código toca certo, mas `tools/audio/test_bindings.py` reprova, e a descoberta em `tools` não roda essa pasta: chamar `python -m unittest discover -s tools/audio -p "test_bindings.py"` à parte.
- Foto de cena com câmera em movimento sai antes de a câmera chegar. Para conferir o enquadramento final, capturar com `--sem-transicoes`, também com `--texto-maior`.
- Contorno de olho justo em `expressoes.json`: com folga, a pálpebra fechada apaga a sobrancelha.
- Pose nova muda `game/data/emotes_cabecas.json`; rodar `tools/emotes_cabecas.py` junto com o recorte.
- Teste de encontro precisa de `joice_entrada_semana`; sem ele `joice_encontro` sai na primeira linha e o teste só estoura o tempo.
- Captura de várias visitas no mesmo processo precisa zerar `joice_projetos`: a segunda visita da mesma rota é pulada, como deve ser no jogo.
- Favor novo passa pelas telas de teste com grade fixa (`rw_favores_simbolos`), que quebram com "Grid overfull".
- Uma pose nova de perto (selfie) cai fora da regra do terço de cima em `rostos_vivos.rpy`; incluir o prefixo dela na lista.
- `favores_campanha` inteira passa de 30 minutos; rodar só os conjuntos do que mudou.
