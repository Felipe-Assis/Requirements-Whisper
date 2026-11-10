# Rayane: pele clara

Os seis sprites de Rayane receberam pele clara, em tom natural de marfim-pêssego. O cabelo loiro escuro ondulado, os traços do rosto, as três expressões, a pose, o celular, os brincos e os dois figurinos foram preservados.

Arquivos adotados: `game/images/characters/st_npc_rayane/{neutral,positive,thinking,retorno_neutral,retorno_positive,retorno_thinking}.png`.

As edições foram feitas no `image_gen` integrado, uma por estado. O estado `neutral` foi a referência de tom para os outros cinco. Duas passagens adicionais no próprio `image_gen` corrigiram a transparência e as margens do primeiro estado. Os PNGs foram copiados sem recorte, escala, reencodificação ou alteração posterior do alpha.

A versão loira anterior e seu manifesto completo estão em `referencias-rayane-pele-2026-11-10/`. Os seis hashes do arquivo correspondem ao manifesto anterior. As referências originais de `previous_asset` foram mantidas; a versão intermediária tem campos próprios no manifesto ativo.

Prompts completos, entradas, saídas, hashes e decisões de adoção: `rayane-italo-revisao-2026-11-10.json`. O histórico anterior foi preservado e as seis gerações loiras anteriores passaram a não adotadas. Os seis novos sprites são os adotados.

Verificação visual: pele clara homogênea em rosto, pescoço, braços, mãos e tornozelos; cabelo, expressões, roupas, celular e pose conferidos nas seis saídas. Todos os PNGs são RGBA, 1024 × 1536, com mais de 1 milhão de pixels totalmente transparentes e margens sólidas de pelo menos 9 pixels. A inspeção no motor e a atualização do atlas são realizadas na integração.

Verificações executadas:

- `python -m unittest tools.test_revisao_rayane_italo`: 3 testes passaram.
- `python -m unittest tools.test_figurinos tools.test_figurinos_expressoes tools.test_harmonizacao`: 15 testes passaram.
- Os seis PNGs arquivados correspondem aos hashes do manifesto anterior.

Nenhum código de jogo, versão ou sprite de Ítalo foi alterado nesta etapa.

## Integração

Na integração, o coordenador conferiu as seis imagens e repetiu os 18 testes Python acima. A suíte `revisao_arte_nov10` passou no Ren’Py 8.5.3: três casos, três asserções e sete hooks, em 5,770 segundos. A [composição de Rayane no cenário](../validacao/capturas/rayane-pele-clara/comparacao_rayane_maior.png) foi inspecionada: pele clara nas duas roupas, fundo visível ao redor das silhuetas, sem corte de rosto. O horário dessa fixture não representa uma visita normal na cronologia do jogo.

A preservação estática passou em 508 verificações. A edição é identificada como `1.4.2-arte`, para distingui-la do pacote anterior; apenas a arte e o identificador de versão mudaram no runtime. As [sidequests](../plans/2026-11-10-sidequests-cidade-campus.md) e a [apresentação das propostas](../catalogo/sidequests.html) não acrescentam missões ao jogo.
