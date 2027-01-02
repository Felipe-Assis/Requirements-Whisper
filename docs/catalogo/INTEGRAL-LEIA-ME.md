# Guia e atlas do jogo

Abra [integral.html](integral.html) em um navegador, mantendo `docs/catalogo` dentro da cópia completa do projeto. Não precisa instalar pacotes nem iniciar servidor. As imagens e os sons usam caminhos relativos para o repositório; o HTML não é um arquivo autônomo com todas as mídias embutidas.

As capturas do menu e das atividades acompanham a versão **2.0.3**. A abertura e as três rotas de oito semanas levam aos finais e às conquistas. O atlas também mostra onde encontrar cada personagem, como avançam os encontros com Joice e quando ficam disponíveis os favores. A seção de cobertura permite conferir as fontes do guia. Os [roteiros em Markdown](../roteiros/README.md) e o [guia de sistemas e recursos](../guia/README.md) complementam a consulta.

## Por onde entrar

| Página | Consulta |
| --- | --- |
| [Guia visual](guia.html) | A história em imagens: cenas das três rotas, cidade, elenco, Joice, favores, objetos, atividades e final |
| [Guia completo](integral.html) | Premissa, percursos cena a cena, finais e conquistas, elenco, mecânicas, jogos das cenas, ranking, favores, acervo de arte e som, cobertura e blueprint |
| [Cobertura](integral.html#cobertura) | Fonte de cada eixo, o que o guia enumera e os limites |
| [Linha do tempo](integral.html#linha-do-tempo) | Oito semanas por rota, cenas, ramos, Joice, atividades, artefatos, itens e janelas dos favores |
| [Galeria por lugar](integral.html#lugares) | Imagens por endereço, busca, filtros, ampliação e arquivo original |
| [Interações](interacoes.html) | Interfaces, atividades e escolhas, com capturas do motor e links para as fontes |
| [Navegação](navegacao.html) | Mapa, viagem, salas, objetos, horários, convites e exemplos documentais |
| [Histórias da cidade](sidequests.html) | Os vinte favores, janelas de etapas, custos, consequências e fichas individuais |
| [Audioteca](audio.html) | Trilhas completas, ambientes, vozes, objetos, avisos e alternativas preservadas |

O conteúdo atual vem primeiro. Nas páginas de navegação e favores, os exemplos operáveis, propostas e evidências anteriores ficam em **Demonstrações, propostas preservadas e evidências técnicas**. Cada exemplo conserva seu escopo; menções antigas a contagens ou pendências não definem o estado atual do jogo. `index.html`, `evolucao.html`, `oficinas.html` e os comparadores preservam referências e demonstrações de escopos anteriores.

## Usar a galeria

Escolha um lugar, procure por ambiente, objeto ou personagem e combine os filtros de tipo, luz e estado. **Limpar filtros** recupera a seleção vazia. **Mostrar mais imagens** amplia a lista. Os filtros ficam na URL quando o navegador permite; não representam um save.

Abra um cartão para ampliar a imagem, consultar ocorrências e seguir ao arquivo original. O diálogo fecha com **Fechar** ou Esc e devolve o foco ao cartão. Os controles funcionam por teclado, há foco visível e o layout se adapta à largura estreita. Áudio só começa após ação do usuário.

Uma referência no código não comprova que a imagem apareceu em todos os percursos. O selo de execução pertence à ocorrência identificada, com sua rota, semana, condição e evidência. Reserva, proposta, arquivo preservado e execução são estados diferentes. Um alias que reutiliza o mesmo PNG não é outro desenho; uma expressão não é uma roupa nova.

## Linha do tempo

A linha do tempo permite escolher a rota e mostrar ou ocultar as camadas de Joice, favores e atividades/recursos. As cenas seguem a campanha; a coluna paralela representa possibilidades na mesma semana, sem prometer que todas caibam no bloco. As etapas de favor mostram janela nominal, custo de atividade, energia e pré-requisitos. Viagens são custos separados. A rota selecionada permanece no parâmetro `rota` da URL; filtros da galeria preservam essa seleção.

O quadro de decisões distingue caminhos excludentes de configurações revisáveis numa oficina. Os marcadores levam às fichas e fontes. Disponibilidade nominal, aceite e conclusão são estados diferentes. O quadro de viabilidade demonstra que concluir os 20 favores numa campanha excede o calendário das três rotas, mesmo com variantes curtas. Ele separa limites de orçamento de uma agenda realizável e não afirma um máximo de aceites. A prova detalhada está em [alcance e ramificações](../roteiros/alcance-e-ramificacoes.md).

## Fontes e manutenção

As ilustrações do atlas, da linha do tempo e da página de interações usam a pasta `guia/`, criada pelo [gerador do guia visual](../../tools/guia/LEIA-ME.md). O gerador apaga as imagens que o guia deixou de usar. Depois de trocar os quadros de uma cena, rode `python tools/guia/montar.py --check`, que também confere as imagens citadas nessas páginas.

Os capítulos **Finais e conquistas**, **Acervo visual**, **Acervo sonoro** e **Cobertura** são texto editorial escrito a partir do código e dos relatórios; não têm gerador. Parte dos números vem de fontes que se podem recontar: conquistas em `game/data/routes.rpy`, `estado_startup.rpy` e `estado_corporativo.rpy`; arquivos com `git ls-files game/images` e `game/audio/local`; deixas em `game/data/audio_*_cues.json`; agendas em `intermissoes_*.rpy` e reencontros em `game/data/convivencia.rpy` (base do quadro **Onde encontrar cada pessoa**). Ao mudar uma dessas fontes, revise o capítulo correspondente à mão. As fichas do elenco ganharam o âncora `pessoa-<id>`, usada pelo quadro; os marcadores `npc-counts` continuam como estão. O áudio dos players aponta para `game/audio/local`; a prévia de transições vem de `amostras-audio/`.

Os 48 cartões de personagem (47 nomeados e a colega sem nome dos favores) incluem falas estáticas e quantidade de arquivos com fala. Os onze falantes episódicos ficam numa tabela separada. Os valores vêm de `docs/guia/falas-por-falante.csv`; `personagens.md` explica a unidade de contagem. Esses números somam alternativas, excluem narração e prompts por personagem e não representam uma partida.

Depois de atualizar as matrizes do guia, o trecho Python abaixo atualiza somente os blocos delimitados `npc-counts`, preservando o restante do HTML. Execute-o na raiz com Python UTF-8. Em PowerShell, use `$OutputEncoding = [System.Text.UTF8Encoding]::new($false)` antes de enviar o trecho por pipeline. Um novo personagem exige cartão e marcadores próprios; um falante episódico novo exige a linha correspondente e a revisão do total no título.

```python
import csv, html, re
from pathlib import Path

page = Path("docs/catalogo/integral.html")
text = page.read_text(encoding="utf-8")
rows = csv.DictReader(Path("docs/guia/falas-por-falante.csv")
                      .read_text(encoding="utf-8-sig").splitlines(), delimiter=";")
for row in rows:
    name = html.escape(row["nome"])
    count, files = row["blocos_say_estaticos"], row["arquivos_com_fala"]
    file_label = "arquivo com fala" if files == "1" else "arquivos com fala"
    if row["tipo"] == "Character":
        start = "<!-- npc-counts:" + row["falante"] + ":begin -->"
        end = "<!-- npc-counts:" + row["falante"] + ":end -->"
        content = (f'<p class="character-count"><strong>{count} falas estáticas</strong> · '
                   f'{files} {file_label}.<br><a href="../guia/personagens.md">'
                   f'Ficha e fontes de {name}</a> · '
                   '<a href="../guia/falas-por-falante.csv">Matriz de falas</a></p>')
        pattern = re.escape(start) + r".*?" + re.escape(end)
        text, changed = re.subn(pattern, lambda _: start + "\n" + content + "\n" + end,
                                text, flags=re.S)
        assert changed == 1, row["falante"]
    elif row["tipo"] == "nome_literal":
        name = html.escape(row["falante"].removeprefix("anonimo:"))
        pattern = re.escape(f'<tr><th scope="row">{name}</th>') + r"<td>\d+</td><td>\d+</td></tr>"
        content = f'<tr><th scope="row">{name}</th><td>{count}</td><td>{files}</td></tr>'
        text, changed = re.subn(pattern, lambda _: content, text)
        assert changed == 1, row["falante"]
page.write_text(text, encoding="utf-8")
```

Confira a sincronização dos cartões com `python tools/check_game_guide.py --check`. O comando apenas lê: compara os IDs, as contagens e a quantidade de arquivos de cada cartão ao CSV, além de conferir links, âncoras e codificação dos guias. Uma divergência retorna saída 1; não altera a fonte para esconder a diferença.

O texto expositivo vive em `integral.html`, `navegacao.html` e `sidequests.html`. Atualize-o quando o roteiro, as escolhas, os finais ou as regras mudarem. A linha do tempo usa `timeline-data.js`, `timeline.js` e `timeline.css`. Os dados são um índice editorial: ao mudar cenas, janelas, custos ou consequências, confira-os contra as cadeias de rota e `game/data/favores_historias.rpy`. Os geradores do inventário não atualizam esse índice automaticamente.

A galeria usa `localidades-data.js`, `localidades.js` e `localidades.css`; seus tokens vêm de `integral.css`. Preserve as referências para os roteiros, os dados e as regras do motor.

O inventário geral e o inventário por lugar têm geradores próprios. Na raiz do repositório:

```text
python tools/build_full_catalog.py
python tools/build_full_catalog.py --check
python tools/build_locality_catalog.py
python tools/check_locality_catalog.py
```

O gerador geral lê mídia rastreada, declarações, fontes, cabeçalhos e hashes sem importar nem executar Ren’Py. Ele também reconhece as declarações específicas de recursos ainda não commitados previstas no próprio gerador. `integral-data.js` e `integral-guide.js` continuam como apoio das apresentações anteriores; gerar os dados não atualiza automaticamente a interpretação narrativa do texto expositivo.

Para conferir os contratos do catálogo:

```text
python -m unittest discover -s tools -p test_full_catalog.py
python -m unittest discover -s tools -p test_catalog_occurrences.py
python -m unittest discover -s tools -p test_catalog_preservation.py
python tools/check_catalog_preservation.py
```

Use temporários e saves isolados no X: para verificações que criem saídas. Os testes do HTML não substituem lint, percursos no motor, save/load, rollback e inspeção audiovisual.

## Blueprint e limites

Para cada história, relacione objetivo, entrada, escolhas, condições de saída, estado persistente, consequências posteriores e recursos por cena. Para cada lugar, relacione endereço, sala, horário, pessoas e ações. Compare os mesmos campos entre rotas e favores antes de concluir que um trecho precisa de mais conteúdo.

O HTML não executa labels, não lê o save, não envia mensagens ao chat e não altera inventário ou conquistas. Oficinas e produtos usam exemplos fictícios; mostrar um documento não significa publicar um sistema real. Quantidade de arquivos, falas ou testes não mede duração, aprendizagem ou qualidade artística. O português é a edição principal; a tradução inglesa é parcial.

Procedência e resultados técnicos ficam nos [relatórios de validação](../validacao/) e na [verificação do catálogo](INTEGRAL-VERIFICACAO.md). Os manifestos históricos e o contrato de preservação conservam seus hashes originais: não os regenere para silenciar divergências do runtime.
