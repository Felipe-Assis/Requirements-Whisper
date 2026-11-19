# Partidas do piloto do campus

Os três saves são do ensaio técnico do [protocolo de playtest](playtest.md). A rota é Startup e o ponto de partida é a fala de Davi sobre a versão antiga, em `st_16_codificacao`, na terça-feira da semana 6. Avançar uma fala leva à oficina ou, no slot PRE, à opção de reler a pergunta da aula antes de abrir a bancada.

## Revisão do jogo

- Git `f176523c732d47670e7e6cf86f579ddb1247a4d9`, compilado com Ren’Py `8.5.3.26051504` para Windows.
- `TheRequirementsWhisperer-1.8.0-trilhas-win.zip` · SHA-256 `d66d44dcc75a72b342f29aa3cac7d087241cab39dfc2dca314282e7222a52024`.

## Slots e SHA-256

| ID | Arquivo | Estado no início da oficina | SHA-256 |
| --- | --- | --- | --- |
| S-OF-AUS | `1-1-LT1.save` | Caderno sem a folha de critério. | `062f7690fa7fcd6fba6ede867c023d4f7077abd13313c37ffb65f08ce8778d00` |
| S-OF-GUA | `1-2-LT1.save` | Folha de critério da semana 3 guardada no caderno. | `ba758f925c80447987f8d4e1999b39c5a1742b279685186de588d81dd557d799` |
| S-OF-PRE | `1-3-LT1.save` | Mesma folha, com a ideia “Comparar os dados antes e depois” preparada para uso. A opção de reler aparece antes de abrir a bancada. | `a52f45cc4bc923aa9c7b47dfdac4e607d5c6766d71a274c91b2510dfb5ba6608` |

GUA e PRE têm o registro extra `universidade_startup_criterio`, criado ao guardar a folha. A ideia ainda está sem aplicação registrada nos dois slots.

## Como carregar no Windows

O kit está em `X:/Releases/Requirements-Whisper/candidatos/estudo-campus-20261119/`. Extraia o ZIP Windows do kit. Use esse pacote para o ensaio, pois recompilar a mesma revisão do zero pode fazer o Ren’Py voltar a uma fala anterior.

Use uma pasta nova e separada de seus saves pessoais. Nela, crie `TheRequirementsWhisperer-1751340603` e copie os três `.save` de `saves/` do kit para essa subpasta. Na janela do PowerShell em que for abrir `TheRequirementsWhisperer.exe` extraído, defina `$env:RENPY_PATH_TO_SAVES` com o caminho da pasta nova, um nível acima dos arquivos `.save`.

```powershell
$env:RENPY_PATH_TO_SAVES = 'X:\caminho\da\pasta-isolada'
& 'X:\caminho\do\jogo-extraido\TheRequirementsWhisperer.exe'
```

No menu inicial, abra **Carregar**, página **1**. Os slots 1, 2 e 3 levam os nomes da tabela. Se o Ren’Py perguntar sobre a origem do save, confira o SHA-256 e confirme a carga do arquivo. Na pergunta seguinte, escolha **Não** para manter a confiança limitada àquela carga.

## O que os três slots mantêm em comum

A campanha é percorrida desde `start` pelo mesmo piloto automático, com as mesmas escolhas de trabalho e tempo livre. A folha é preparada no checkpoint de quinta-feira da semana 3 por meio das funções da aula, mantendo agenda, presença e custo de tempo e energia iguais. O ensaio isola o efeito da folha. A passagem contínua pela aula faz parte de outra etapa do protocolo.

A personagem sintética é Ana. A carga começa às 10h40 com energia 10, afinidade 5 com a mentora e Lorena e 6 com Davi e Otávio. Inventário, agenda, decisões, textos, planos, registros de trabalho e pistas são iguais nos três saves.

Na oficina, o cartão é “Excluir gasto com confirmação”, com testes primeiro e PR pequeno. A bancada começa na versão antiga, com o defeito em **Abrir**, sem ensaios registrados e com quatro linhas fictícias que totalizam R$ 100,00. O almoço duplicado tem IDs `AL-17` e `AL-18`. O transporte `TR-09` tem o mesmo preço e pertence a outra compra.

## Verificação

Cada slot foi carregado pela ação **Carregar** do Ren’Py em uma cópia limpa do candidato, sem `game/tests`, em sessões isoladas. Os três retomaram a mesma fala na pilha de produção `start → rota_startup → st_16_codificacao` e abriram a mesma bancada. Só PRE mostrou a opção de releitura. Os 280 roteiros compilados do ZIP têm o mesmo SHA-256 dos arquivos correspondentes na cópia usada para a carga.

O gerador fica em `game/tests/playtest_campus.rpy` e usa o piloto automático do projeto. Para gerar novamente, defina `RW_PLAYTEST_CAMPUS` com um dos IDs da tabela e `RENPY_PATH_TO_SAVES` com uma pasta isolada, depois abra a cópia de desenvolvimento que tem os mesmos roteiros de produção compilados. Repita o comando em um novo processo para cada ID.
