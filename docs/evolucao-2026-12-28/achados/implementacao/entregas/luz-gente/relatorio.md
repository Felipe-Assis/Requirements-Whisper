# Luz do lugar e sombra das pessoas em todas as cenas (P01, P02)

Frente `evo/luz-gente`, sobre `996c51bd` de `evo/junta`. Modelo `claude-opus-5-6`, esforço high.

## O que mudou

- **P01, luz do lugar.** 302 fundos com luz: 263 em força forte e 39 em suave, onde a forte escurece a pessoa. Os outros 62 ficam sem, com motivo escrito. Direção e cor saem da arte.
- **P02, sombra projetada.** 206 fundos com sombra, 56 fortes e 150 suaves, sempre do lado oposto ao da luz. Os 158 sem sombra têm motivo escrito.
- **Gente posta em cena por Python** passa por `config.show` e recebe a mesma luz. Com isso ganha também o destaque de quem fala e a respiração.
- **Tabela.** `game/tests/luz.tsv` tem uma linha por fundo.

## Correções da revisão

| Pedido | O que foi feito |
|---|---|
| Laje com raio negativo | Os pés encostam na mureta, então a sombra agora corre pelo piso, rente a ela. Nenhum plano usa raio para cima, e o teste proíbe. |
| Os dois Joões | Entraram no filtro de luz. O apoio foi medido nos três desenhos, e `sombra_projetar` aceita recorte menor que a folha padrão. `trio_corre` não mudou. |
| Celina e Kauã | Plateia e sala dos servidores têm sombra suave no piso. O móvel da frente passa por cima dela. |
| Escada dourada | A sombra cai para baixo e para a direita, como a da bicicleta. O leque das sombras pintadas abre no meio do largo: escada, birosca e largo recebem a luz da esquerda; a janela, da direita. As camadas de piso e de sombra são as mesmas em `evo/ar-ladeira` (mesmos hashes). |
| Teste cego | Ele agora reconhece gente pelo arquivo do desenho, e não pelo filtro. |

**Achados a mais na mesma busca:** Nair, Dora e Iara apareciam sem luz na calçada do trajeto, que a tabela dava como vazia. Os pés também apareciam sem sombra embaixo da mesa redonda do Compasso (quatro horas do dia) e da mesa do arquivo. Tudo corrigido. Os outros planos com móvel foram vistos um a um: ele cobre os pés.

## Os dois cuidados da prancha

- **Rosto nas peles mais escuras.** 193 rostos de Nina, Guto, Samuel e Joana medidos em luz baixa. Os piores eram o apagão (−3,1 de claridade L*) e o cinema (−1,7). Uma primeira correção levou a −2,0 e −1,0. O tom final é mais neutro ainda e foi conferido a olho, sem nova medição. As outras noites ficam em até −1,7.
- **Largo dourado sem sombra.** Faltava mesmo: a cor era quase a do piso. Foi escurecida, junto com a de outros pisos escuros. No jogo ninguém fica de pé no largo aberto; o trio da prancha é montagem.

## Prova

Rodadas em `c6195b56`, todas pelo `vez.sh`.

- **Teste-guarda** (`evo_luz_lugares`): com o código revisado (`e1de2329`) falha 2 de 2 e aponta a laje e os Joões. Com o corrigido passa 2 de 2.
- **Três rotas** no autopiloto, primeira escolha: todas chegam ao epílogo, sem erro. Nos registros, 662 de 662 pessoas com luz. Antes da frente eram 61 de 639.
- **22 suítes passam:** evo_luz 3, evo_sombra_fluxo 2, escritorios_profundidade 2, planos_g2 35, planos_startup 7, favores_joice_trio 121, evo_ladeira 55, ar_ladeira 10, evolucao25d_corp 3, evolucao25d_g3 29, evo_gente 100, evo_final 111, localidades_finais 11, direcao_cena 14, nomes_fundo 7, evolucao_favores_06_10 49, arte_luz_da_hora 8, evo_lugares 27, evo_interiores 8, evo_monitores 32, evo_luz_lugares 2 e evo_cenas 20.
- **evo_cenas** falhou uma vez no confete da foto final da Startup, que não tem pessoa iluminada. Passou inteira na repetição e na base.
- **camera25d falha em 25 casos, e a falha é anterior:** em `996c51bd`, sem a frente, são os mesmos 25 casos. O teste exige quadros idênticos. Antes da junção com `evo/junta` ele passava.
- **Python:** sobre `e1de2329`, 86 módulos e 79 sem falha. Nos outros 7 faltam arquivos de `docs/arte`, `docs/catalogo` ou `docs/validacao`. A revisão viu que `test_localizacao` também falha na base por órfãos do roteiro. Depois das correções repeti `test_sombra_solas` e `test_fala_dinamica`, que passam.
- **Lint:** limpo. Os avisos são dos meus arquivos de prova, que só existem na cópia.
- **Custo:** no navegador, cerca de 1 a 1,5 ms por quadro. No desktop, 1,6 a 4,5 ms. Medido antes das correções.

## Arquivos

`game/data/`: `luz_planos`, `sombra_planos`, `sombra_solas`, `escritorios_profundidade`, `cenarios_g1`, `favores_historias`, `planos_g2`. `game/logic/`: `celina_cena`, `convivencia`, `gente_cidade`. `game/ui/styles/`: `fala_destaque`, `luz_planos`, `sombra_planos`. `game/story/`: `epilogue/tres_empresas`, `favores/05, 09, 18, 20, 22`, `gente/campeonato` e `encontros`, `interiores/ladeira`, `rota_startup/st_tunel`. `game/tests/`: `evo_luz.rpy`, `luz.tsv`. `tools/sombra_solas.py`.

Textos novos para o jogador: nenhum.

## Encaixes para as outras frentes

- Fundo novo exige linha em `game/tests/luz.tsv`; sem ela o teste falha.
- Gente mostrada em Python usa `config.show`, não `renpy.show`.
- Figura nova sem fala entra em `FALA_TAGS` (`fala_destaque.rpy`).
- A cor da sombra precisa ser mais escura que o piso.

## Pendências

- No navegador o nome da placa vem como "WebKit WebGL". A regra leve não reconhece ali um renderizador por software. Já era assim e não mudei.
- `favores_campanha` não foi concluída na base nova: tem 33 casos de cerca de 170 s e passa do limite de 20 minutos. `favores_historias_fluxo` também passou do limite depois de dezenas de casos sem falha. `evo_tempo` estourou a espera de 600 s no caso do relógio, com a máquina cheia, e não foi repetida. As três ficam para a rodada da integração.
- Na primeira execução de `favores_campanha`, em 01/01, sobrescrevi os JSON `saude-A` a `saude-E` da pasta de cobertura de outra frente. A coordenação confirmou que não houve prejuízo.
- `test_full_catalog` fica com a coordenação, como combinado.

## Texto pronto para os registros

**APRENDIZADOS:**

- `renpy.show` em Python não recebe a luz do lugar. Usar `config.show`.
- Teste que usa o mesmo filtro do código não vê quem falta no filtro. Identificar gente pelo arquivo.
- Sombra da cor do piso some. Conferir na captura, não na tabela.
- Posição com número quebrado é lida como fração da tela. Usar inteiro.
- Fotos velhas em `RW_INSPECAO_DIR` dão falsa falha. Usar uma pasta por suíte e `RW_COBERTURA_DIR` próprio.
