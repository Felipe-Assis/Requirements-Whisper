# Revisão do catálogo — 9 de novembro de 2026

O catálogo usa o jogo completo de 2 de novembro (`d6b9403`). Esta entrega documenta a base e planeja a integração; não modifica `game/` nem demonstra que as propostas já funcionam no motor.

## Evidência estática

- `python -B tools/check_catalog_preservation.py`: 217 verificações, zero falhas e zero alterações a revisar.
- `python -B tools/test_catalog_preservation.py -v`: oito testes passaram, incluindo introdução desviada, hover removido, asset ausente, manifesto alterado, callback de carregamento removido, oitava semana ausente e referência nova de mapa sem asset.
- `node --check docs/catalogo/catalogo.js`: sintaxe válida.
- Referências locais do HTML verificadas no disco; dados e imagens carregados sem serviço externo.
- Revisão independente conferiu rubrica, finais, epílogo, relógio, energia e regras das intermissões contra os arquivos originais.

O verificador não exige que o HEAD continue no commit original. Ausência de um contrato retorna erro; alteração de fonte ou arte pede revisão. Não há atualização automática para esconder uma divergência.

## Navegador

Revisão por Playwright em Chromium, com capturas inspecionadas: página inicial, mapa, versão estreita e plano de integração. A abertura direta por `file://` também foi exercitada; o HTML não depende do servidor local usado no início da revisão.

- 12 lugares × oito semanas × três rotas: 288 seleções, sem exceção JavaScript ou detalhe ausente.
- 29 fichas, busca com acentos, filtro de compartilhados, poses/aliases e fechamento por Escape.
- 32 fundos e filtro das seis transições; nenhuma imagem carregada com falha.
- Mochila, celular, contatos e conversa demonstrativa. Entrada semelhante a HTML aparece como texto, sem execução.
- Checklist guarda marcação no navegador; exporta JSON válido e permite desmarcar tudo.
- Preferência de movimento reduzido interrompe a respiração demonstrativa.
- Larguras 390, 768 e 1440: sem rolagem horizontal da página após correção. Tabela comparativa larga tem rolagem própria. Mochila modal conferida em 390 px.

## Correções feitas durante a revisão

1. Links dos relatórios passaram a apontar para `docs/recuperacao/`.
2. Removida a altura mínima que fazia o mapa ultrapassar a tela estreita.
3. A consulta não oferece “Estudar” quando a agenda não tem registro de estudo, inclusive na semana 8.
4. O filtro “Compartilhado / sem rota” inclui o Colega de República, presente nas três histórias.
5. As fixtures dos testes agora copiam os assets uma vez para o X: antes de criar links entre casos. Isso corrige a execução a partir da main no C:, pois o Windows não aceita hardlinks entre volumes. Os oito testes passaram novamente na main.

## Oficinas propostas

`oficinas.html` foi testado diretamente por `file://`, com capturas inspecionadas e sem exceções JavaScript. `node --check docs/catalogo/oficinas.js` passou.

- Saúde: selecionar a expressão e aplicar o caso produz o critério no documento; mudar o caso deixa a revisão pendente.
- Trocado: mover “Lançamentos” para a primeira posição reorganiza o telefone. Cancelar conserva R$ 100; confirmar retira somente Almoço e deixa R$ 80; desfazer restaura R$ 100. Transporte de mesmo valor permanece. Valor negativo é recusado; adicionar R$ 0,10 resulta em R$ 100,10. Escape cancela a confirmação.
- Farol: descrição só com espaços não muda estado ou histórico. A visão do solicitante oculta a nota interna. A rotina de 72 h registra autoria `sistema`, move o cartão para Resolvido e preserva o evento anterior. Texto semelhante a HTML permanece literal.
- Larguras 390, 768 e 1440 sem rolagem horizontal da página.

Esses resultados validam os exemplos HTML, não a implementação futura das oficinas no jogo. A visão pública demonstrativa não é uma implementação de autorização de servidor.

## Limites

Não foi executado playtest do Ren’Py nesta etapa nem chamado o backend de conversa. Demonstrações HTML são documentais; mockups de integração são propostas. Os 23 personagens visuais ainda não receberam figurinos adicionais por meio desta entrega. O plano exige conservar sua identidade e roupa atual, acrescentando variantes por dia, clima e ocasião.

O documento permanece junto dos assets reais no repositório. Para compartilhar a apresentação offline, manter a estrutura relativa de `docs/catalogo/` e `game/images/`.

## Entrega local

Catálogo e planos integrados na main da cópia completa. O diff preexistente do autor permaneceu idêntico, conferido por SHA-256 antes/depois da integração; `game/` não teve mudanças. Worktree e branch da apresentação removidos após confirmar que estavam limpos e integrados. O Firefox abriu o `docs/catalogo/index.html` da main, com o título do atlas confirmado na janela. Não houve push.
