# Consultar conquistas e favores

## Acesso no jogo

**Mochila → Notebook → Conquistas.** A aba mostra título, descrição e origem das conquistas já obtidas na rota desta partida. “Projeto” e “Tempo livre” distinguem os catálogos existentes. Não é necessário chegar ao epílogo para consultar.

Conquistas ainda não obtidas ficam ocultas: a tela não revela seus nomes, descrições, condições ou quantidade. Quando não há nenhuma, informa que elas aparecerão conforme a história avança. A apresentação esclarece que são lembranças da partida, não uma certificação de competência.

**Mochila → Notebook → Favores.** Mostra somente favores explicitamente aceitos. Abrir a aba não aceita um convite. O componente `favores_lista` é responsável pelos cartões, símbolos, estado escrito e resumo; o notebook apenas oferece o acesso. Um aceite não comprova conclusão do favor.

Fechar pelo botão, **Esc** ou **N** preserva o contrato anterior: dentro da Mochila aberta como menu, retorna do menu; quando o notebook é mostrado diretamente, oculta a tela. Page Up/Page Down, roda do mouse e barra vertical percorrem o conteúdo. Ao trocar de aba, a rolagem volta ao topo e o documento/mensagem abertos deixam de ocupar a consulta.

## Estado e autoria

`game/scripts/mechanics/conquistas_consulta.rpy` lê `route_achievements()`, `conquistas_extra()` e `achievement_unlocked()`. As cenas existentes continuam concedendo conquistas por flags ou itens do inventário. A consulta filtra a rota atual e elimina IDs repetidos entre catálogos. Não grava uma segunda lista, não migra saves, não usa `persistent` e não cria desbloqueios globais.

Sem vaga escolhida, a consulta não apresenta a rota padrão Saúde como uma escolha do jogador. O reconhecimento de saves antigos reutiliza `notebook_projeto_escolhido()`. Recarregar ou retroceder a partida faz a consulta refletir os flags e itens daquele momento; uma conquista de um estado posterior não fica em cache.

As conquistas futuras descritas em `conquistas-cidade-proposta.md` continuam propostas. Esta aba não as concede nem transforma os quatorze roteiros documentais em missões jogáveis.

## Composição e verificação

O notebook mantém os estilos `nb_*`, cores, contraste e foco já usados na agenda e no resumo. As seis entradas de navegação ficam em duas linhas para preservar espaço para “Mensagens · N não lidas”. Botões das abas acompanham o texto maior de 34 px. O conteúdo usa viewport de 500 px no tamanho normal e 470 px com texto maior; cabeçalho, navegação e fechamento ficam fora da rolagem.

Verificação unitária executada: `python -m unittest tools.test_conquistas_consulta tools.test_notebook_inicial -v` — **11 testes passaram**. Cobertura: itens e flags existentes, três rotas, ocultação de spoilers, consulta antes da vaga, deduplicação, ausência de mutação e atualização conforme o estado atual. `git diff --check` sem erros no momento da entrega do componente.

A rodada integrada `test conquistas_consulta --report-detailed --overwrite-screenshots`, no SDK Ren’Py 8.5.3, passou **4 casos, 26 asserções e 9 hooks**, em 17,603 s. Cobriu ambas as abas vazias e preenchidas, fonte normal/maior, abertura por `Show` e Mochila/`ShowMenu`, Page Down e fechamento por Esc/N. O estado de inventário, flags, favores, aprendizagem, registros, rota, relógio e energia permaneceu igual antes e depois da consulta.

O caso preenchido obteve a Medalha de Estudo respondendo à cena real de estudo e aceitou a ajuda na cena real da semana 3 de Joice. Não houve concessão artificial em save de autor. Saves, backups e logs do processo ficaram isolados no X:, com renderer ANGLE e áudio dummy; não foi usado Docker.

Oito capturas reais de 1920×1080 foram inspecionadas e preservadas em `docs/validacao/capturas/conquistas-notebook/`: `notebook_conquistas_vazio`, `notebook_conquistas_obtida`, `notebook_favores_vazio` e `notebook_favores_aceito`, cada uma também com sufixo `_maior`. Cabeçalho, abas, botão de fechamento, cartão e rodapé permaneceram legíveis, sem cortes. As consultas não acrescentam estado para save/load; o teste unitário cobre atualização após troca de estado, e o harness próprio de Favores verifica save/load e rollback do aceite.

A revisão automática bloqueou a limpeza da pasta `X:/dev-tmp/requirements-whisper/conquistas-consulta-qa` com a mensagem “blocked by policy”, sem justificativa adicional. O coordenador recebeu o caminho para remover os temporários após a integração; as capturas necessárias já foram preservadas no repositório.
