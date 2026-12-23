# Changelog das telas viradas para quem as usa

Branch `telas-corrigidas`, criada de `evolucao25d-final` em `fb84b92c`. Artes em `21891297`.

## O que mudou

| Arte | Antes | Agora |
|---|---|---|
| `evolucao/interiores/saude_atendimento_dia` e `_noite` | monitor e teclado para o lado do paciente | costas do monitor para nós e teclado do lado da cadeira da médica |
| `cgs/s6` | notebook com a tela para o jogador | tampa para nós, tela para as doutoras e Emily |
| `st_estudante/sentada` | tela do celular para o jogador | verso do celular, no tom da pose `thinking` |
| `co_qualidade`: `neutral`, `mesa_neutral`, `mesa_thinking`, `mesa_serious`, `portrait`; `co_qualidade_retorno`, `_positive`, `_thinking` | lista do tablet para o jogador enquanto ela escreve | verso do tablet; nas poses de mesa a ponta da caneta passa por trás dele |
| `planos/startup_janela_meio`, `_tarde_meio` e `_noite_meio` | tela do celular no suporte para o jogador | verso do celular, com a luz de cada horário |

- O consultório e a `s6` foram editados com `tools/arte/gerar_codex.py`, e só a área do aparelho entrou na arte original.
  Tablet e celulares foram repintados direto no desenho. Fora dessas áreas os PNG são iguais aos anteriores.
- As três poses de colete não estavam na auditoria; tinham o mesmo defeito.
- `serious`, `thinking`, `quadro` e `ilha_*` de Ingrid já mostravam o verso do tablet e não mudaram.
- `cgs/j6_campus`, `cgs/j9_casa` e `cgs/j9_casa_noite` ficaram como estavam, por decisão do dono. `co_16b` está em outra branch.

## Arquivos compartilhados

Nenhum código, JSON ou texto do jogo mudou, só as 15 imagens. `rostos.json` e `emotes_cabecas.json` continuam valendo: a área
trocada não encosta nos recortes de olhos e boca.

## Conferido

- No jogo, com o piloto: `im_saude_s3` e `s4_observar_ambulatorio`, `scene_21`, `st_05`, `st_16`, `co_06` e as conversas
  com Ingrid das semanas 2, 3 e 4.
- Lint limpo. Passaram `rostos_vivos`, `cgs`, `emotes_cabecas.py --check` e os testes Python de CGs, figurinos, emotes,
  harmonização, interiores, catálogo e histórias.
- `planos_startup` (limite de posição, linha 14) e `figurinos_expressoes` (espera de 5 s na `st_03`) falham igual com as
  imagens de `fb84b92c`.

## Sem verificar

- No jogo: `mesa_serious`, o retrato de Ingrid e o plano noturno da janela da startup. Foram vistos só na folha de antes e depois.
- Piloto completo das três rotas: não rodou, porque nenhum caminho mudou.
- O catálogo (`docs/catalogo/integral-data.js`) guarda o hash das artes antigas. Refazer uma vez, depois da junção.
  `check_catalog_preservation.py` passa a listar mais três artes de Ingrid para revisão, sem falha.

## Aprendizados

Data | contexto | o que aconteceu | regra prática
---|---|---|---
2026-12-23 | capturas | `saude_capturas` ignorou `RW_SA_CENAS` e fotografou a cena padrão: o `parameter` do teste fica gravado no `.rpyc` | apagar `game/tests/saude_capturas.rpyc` antes de trocar a lista de cenas
2026-12-23 | arte | os dedos que seguram um aparelho pela borda servem para a frente e para o verso | para virar tablet ou celular na mão, repintar só o aparelho; rosto e mãos ficam intactos
