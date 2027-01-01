# Relatório · pendências pequenas · 31/12/2026

Branch `evo/pendencias`, com `evo/junta` (`1e1973ac`) já dentro, no commit `0259c5aa`. Modelo `claude-opus-5-6`, esforço high.

## O que mudou

| Commit | Mudança |
|---|---|
| `155535d9` | "Onde eu parei" conta o que aconteceu na história, o que ficou no meio e o que vem. Pendência da agenda continua na frente. O save não mudou |
| `2e6af74a` | O bilhete da mesa virou uma tela só. O Corporativo já usa; Saúde e Startup estão nos encaixes |
| `d9144b04` | O notebook lê a lista de aplicativos do celular. No Corporativo, a terceira fileira saía da janela e agora cabe, com Texto maior também |
| `5af24bf3` | "da Joice" e "do Guto" em 27 lugares. "desenho de Joice" ficou |
| `b1bcfea0`, `d0cd781e` | Menos chuva, papel picado e poeira na versão do navegador, com um teste que acusa se a troca parar de valer |
| `88ad9869` | Conserto de um teste do notebook que acusava letra errada sem haver: 14 falhas que já vinham da base |

P09, C09, C16, C15, C17, o aviso de item com kit e o toque da chamada já estavam feitos. A prova de cada um está em `inventario.md`.

**Muda na tela sem ter sido pedido à parte:** Contas, Portal e Vagas ganharam no notebook os ícones do celular. No Corporativo, Wiki e Portal ficam com o mesmo ícone de livro.

## Dois defeitos que não achei

- **Aviso sobre a Valéria em `co_05`:** ele fica em cima do quadro, longe do rosto, com as duas letras.
- **Clique perdido em `fim_da_semana`:** 63 rodadas do mesmo caminho e mais 21 da suíte, sem falha. A causa antiga continua desconhecida.

## Provas

- Lint limpo. Nenhuma cena perdeu palavra (123237 antes e depois).
- Passaram: `evo_retomada` 19, `evo_partidas` 39, `evo_celular` 114, `evo_notebook` 67, `evo_notebook_rotas` 7, `evo_aplicativos` 76, `evo_corporativo` 46, `evo_movimento` 4, `evo_cenas` 14, `evo_interiores` 8, `retomada_interface` 4, `pagina_joice` 49, `joice` 11, `versoes_joice` 26, `favores_historias` 13, `favores_integracao` 31, `conteudos_localidades`, `interiores_exploracao` e `finais`.
- `evo_cenas` travou uma vez em `Initializing sw renderer` e passou na repetição.
- Com os encaixes numa cópia: `epilogo_vivo` 10, `evo_lancamento` e `evo_saude` 105. As 4 falhas de `evo_saude` (`leitura_tela`) também estavam na base. `evo/junta` já trouxe um conserto (`ef1011cc`), que não conferi.
- Depois da última junção repeti: lint, `evo_retomada`, `evo_movimento`, `evo_notebook`, `notebook_acoes`, `evo_corporativo`, `pagina_joice`, `joice`, `favores_historias` e `versoes_joice`, todos sem falha. Na primeira vez, `evo_notebook` parou no meio com o aviso do motor "Possible infinite loop" ao voltar ao menu principal; repetido na mesma árvore, fechou 67 de 67. As demais suítes da lista rodaram antes dessa junção.
- Testes Python: 79 de 86 módulos. Os outros 7 param em arquivos de `docs/arte`, `docs/catalogo` e `docs/validacao`, que não vêm no worktree: `catalog_preservation`, `catalogo_extras_manifest`, `harmonizacao`, `interiores_integracao`, `localizacao`, `revisao_rayane_italo`, `varal_serie`. `test_full_catalog` não rodou, como pedido. O autopiloto também não.

**Lição para os aprendizados:** o Ren'Py refaz o objeto da fonte a cada começo de jogo. Teste que compara fonte com `!=` acusa erro do segundo caso em diante; compare `.map`.

## Capturas

Antes em `capturas/antes`, depois em `capturas/depois`, e ao lado dos esboços em `capturas/esboco-parei.jpg` e `capturas/esboco-mesa.jpg`.

As de `bilhete_saude`, `bilhete_startup` e `epilogo_*` são da cópia com os encaixes, e não da branch.

- **"Onde eu parei":** mesmo quadro e mesmas três linhas do esboço. O título segue o que o save guarda ("Fim da semana 2", e não "Semana 3, segunda, 9h"), e os rótulos "Por último" e "Não mostrar mais ao voltar" em botão já eram do jogo.
- **Mesa:** tem Correio e os aplicativos, que o esboço não tinha, e não tem o botão "Abrir o registro". Isso já era assim na branch.

## Falta

- Encaixes em 12 arquivos que `evo/relogio`, `evo/abertos` ou `evo/acabamento` ainda editam: `encaixes.md`, com o programa `encaixes.py`.
- Duas perguntas ao dono, no fim do mesmo arquivo: o notebook do epílogo e a voz nos joguinhos.
- Inglês dos textos novos: `textos-novos.md`.
