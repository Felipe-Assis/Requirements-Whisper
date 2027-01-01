# Escolhas das cenas: de ficha para conversa

Claude Opus 5.6, esforço alto. Branch `evo/perguntas`, já com a `evo/junta` de `b13ee8b5`; HEAD `013725b4`.

## O que mudou
- **222 escolhas reescritas** e uma resposta do Bento, sem áudio, ajustada à pergunta nova.
  - 83 são da lista `menus-estranhos.md`, com a tabela "Menus que não entraram no diff" valendo onde as duas divergiam (`3c9e551d`).
  - 139 vieram da varredura das cenas de história, pelo mesmo defeito (`7b8d0042`).
- Em `convivencia.rpy`, li as 50 em sequência para não trocar um cacoete por outro. Há pergunta, comentário, palpite e convite; "E…" abre 5 delas e nenhuma outra abertura passa de 3.
- Teste do celular (`b5e89897`): ele agora mede a área de respostas menos os botões. A sobra é de 77 px, ou 84 com Texto maior, igual com uma ou duas linhas; os limites são 82 e 90. A checagem de não rolar continua. Com 30 px vazios a mais, ou com a área esticada, o teste falha.
- Os testes que clicavam nas escolhas antigas acompanham o texto novo (`a7ece361`).
- `cenas_cafes` já esperava uma fala que não existe mais ("Hora de voltar"). Atualizei (`e9b6561b`).

## O que ficou como estava
- Opções didáticas com resposta certa. Nenhum menu da regra J05 foi tocado.
- Opções que são ação, e não fala ("Só observar e anotar", encontros da semana 7, favores).
- Três que a revisão mandou manter em `convivencia.rpy` (174, 315 e 510). Outras duas, 365 e 480, ganharam só um jeito mais falado.

## Prova
- Lint limpo.
- 20 suítes do Ren'Py sem falha: 19 dos menus mudados e do Papo, sobre `459569bf`, e a `evo_celular` inteira (114 de 114), sobre `996c51bd`. Nessa segunda base repeti também oito das 19.
- Sobre a base final, `b13ee8b5`: lint limpo, `jogos_conversas` 65 de 65 e `joice_celular` 35 de 35. São as suítes dos arquivos que os dois lados mudaram.
- Python: 79 módulos OK sobre `996c51bd`. Os 7 que falham já falhavam: faltam arquivos de `docs/` neste worktree. Sobre a base final repeti os cinco ligados aos menus, todos OK.
- **Falha antiga:** `prof_reuniao_capturas`, desligada por padrão, para no clique "Peço que contem a última vez", texto trocado em `b3ca9259`. Acertei nela dois cliques mais adiante (`a7ece361`, `e1663794`), que por isso não foram exercitados.

Fotos de oito dos menus mais longos, nos dois tamanhos de letra (`folha.png` e `folha_maior.png`): os textos cabem. Com Texto maior, o café da Saúde tem cinco opções e usa a rolagem do menu.

Não rodei percurso longo nem `test_full_catalog`. `planos_carregado` (`compatibilidade_planos.rpy`) precisa de um save antigo e também não rodou; só conferi que o texto do clique existe no menu.

## Para o inglês
- `menus-textos-para-ingles.tsv`: os 223 textos novos.
- `menus-traducoes-sem-par.tsv`: 48 traduções da Saúde cujo texto em português mudou. Até serem refeitas, essas escolhas aparecem em português no jogo em inglês. Não mexi em `game/tl`.

## Tabela
`menus-antes-depois.tsv`, com arquivo, linha, antes e depois.

## Correção de um recado anterior
No merge_ready do Papo escrevi 41 saídas próprias do assunto e 54 do rodízio. O certo é 40 e 55.

## Treze trocas da revisão do Astra (`4195184e`)
Parti da `evo/junta` em `e9644413`. As duas de `convivencia.rpy` ficaram com o texto sugerido; nas outras onze usei uma frase mais curta ou que casa melhor com a resposta da cena. Nenhuma fala de personagem mudou. `menus-antes-depois.tsv`, `menus-textos-para-ingles.tsv` e `menus-traducoes-sem-par.tsv` já têm os textos finais.

- Em `presenca_elenco.rpy`, a opção e o `papo_responder` mudaram juntos.
- Nenhum dos menus está na lista da regra J05. Onde a diferença entre opções passou de 1,35, foi em conversa: as duas de `convivencia.rpy` chegam perto de 2, porque a opção vizinha é muito curta ou muito longa.
- Lint limpo. `cenas_cafes` 3, `evo_quadro` 4, `convivencia` 34 e `presenca_elenco` 32, sem falha. Oito módulos Python ligados aos menus OK. O piloto não cita nenhum dos textos.
- Fotos dos seis menus com as opções mais longas, com e sem Texto maior: `folha_treze.png`. Cabem.
- `compatibilidade_planos.rpy` teve o clique atualizado e não rodou, porque precisa de um save antigo.
