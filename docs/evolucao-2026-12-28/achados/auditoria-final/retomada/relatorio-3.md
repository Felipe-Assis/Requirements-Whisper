# Relatório · "Onde eu parei", terceira rodada · 01/01/2027

Branch `evo/pendencias`, commit `65579994`, a partir de `evo/junta` `996c51bd`. Junta sem conflito com a `evo/junta` mais nova (`1e85f495`), que não está aqui. Modelo `claude-opus-5-6`, esforço high.

## O que você pediu

1. **Semana 5, Startup e Corporativo:** saíram do mapa.
2. **Fala depois de 72 horas:** o convite da semana, já gravado, aparece só no fim da semana anterior e enquanto a cena que abre a semana ainda não cumpriu a tarefa. No resto da semana, a mentora dá as boas-vindas e aponta as anotações. Na 6 do Corporativo são sempre as boas-vindas.
3. **Saúde 7:** frase trocada.

## O que achei percorrendo as semanas

- **Corporativo, semana 2:** às 11h você passa uma hora ouvindo a central, e o painel seguia pedindo "Ouvir o atendimento" até o fim da tarde. Tirei do mapa também.
- **O painel lia o passo errado.** Ao carregar, o motor volta um passo antes da fala salva. O painel olhava os registros desse passo. Salvando logo depois da anotação da semana 3 da Startup, ele ainda pedia "Escrever com a equipe o que o app tem que fazer." Agora as frases vão prontas dentro do save. Um save feito antes desta versão mostra o texto geral, sem a história da semana.

## Gravar

Nenhuma palavra com voz publicada mudou. IDs e textos em `textos-novos.md`.

- Três falas novas, ainda sem voz: Emily, Tainá e Valéria. Até gravar, aparecem só escritas.
- **Regravar** `semana_24afd18a`, da Valéria: "Vamos mexer no código do legado. Devagar e sem perder histórico." O painel não a usa mais, mas **a virada para a semana 6 ainda mostra essa frase**. Sugestão: "Nesta semana vamos mexer na camada entre o Compasso e o SGC. Devagar e sem perder histórico."

## Como percorri

Joguei as três rotas inteiras, sempre com a primeira escolha, gravando um save a cada cena e a cada troca do painel. Depois carreguei os 237 saves com a mesma ação de carregar do jogo, com e sem 72 horas. Os 237 mostraram o que valia na hora de salvar, e nenhum trouxe fala antes das 72 horas. Li contra as cenas todos os trechos em que a frase da semana fica na tela. Começo, meio e fim das 24 semanas: `tabela-24-semanas.md`.

Não percorri os caminhos das outras escolhas.

## Provas

- **Falhavam antes:** semana 5 nas duas rotas, semana 2 do Corporativo, "legado" na fala da 6 e a frase da Saúde 7. O convite repetido no meio da semana aparece nos registros das três rotas de antes (`painel/antes`).
- **Agora:** lint limpo; `evo_retomada` 33, `evo_partidas` 39, `autosave_marcos` 10 e `evo_d4` 13, sem falha.
- Numa rodada anterior, `fim_da_setima` e `quarto_depois_dos_finais` estouraram o tempo de 45 s. Passaram sozinhos e na suíte final. A causa não está provada.
- Python: 79 de 86 módulos. Os outros 7 são os de sempre, por arquivos de `docs/` que não vêm no worktree. `test_full_catalog` não rodou, como pedido.
- Nenhuma linha de cena mudou.
