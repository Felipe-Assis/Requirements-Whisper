# Atlas integral do jogo

Abra `integral.html` no Firefox, mantendo a pasta `docs/catalogo` dentro da cópia completa do projeto. Não é necessário servidor, instalação de pacotes, conexão ou conta. O HTML referencia as imagens em `../../game/`; não é um único arquivo com todas as imagens embutidas.

## O que está reunido

- Jornada, decisões, pessoas, aprendizados e condições de encerramento das três rotas.
- Mapa com os lugares, pontos de interesse, agendas por semana e deslocamentos do código atual.
- Elenco completo, inclusive personagens sem sprite; todos os arquivos associados, retratos, expressões e figurinos adicionais.
- Cenários, variantes de iluminação, objetos, interfaces, artefatos visuais dos projetos e arquivos sem referência localizada.
- Mecânicas, persistência, documentos, mensagens, registros e capturas reais da validação.
- Roteiros, labels, screens, transformações, transições e sons com fontes consultáveis.
- Limites atuais e propostas futuras, separados do que está implementado.

`index.html` descreve o original de 2 de novembro; `evolucao.html` apresenta a integração; `oficinas.html` contém demonstrações documentais e propostas. As quatro páginas permanecem distintas para não reescrever o histórico.

## Atualizar e conferir

Na raiz da cópia completa:

```text
python tools/build_full_catalog.py
python tools/build_full_catalog.py --check
python -m unittest discover -s tools -p test_full_catalog.py
python tools/check_catalog_preservation.py
```

O gerador lê arquivos rastreados pelo Git, cabeçalhos e hashes de mídia, declarações e dados literais do código. Não importa nem executa código Ren’Py. Depois de adicionar arte, rastreie-a no Git antes de gerar novamente. Mantenha `integral-data.js` junto do HTML.

`integral-guide.js` é o guia editorial. Deve ser revisado quando decisões, diálogos, regras ou finais mudarem. A referência de fonte permite conferir a descrição; o gerador não comprova automaticamente que a interpretação narrativa continua correta.

## Limites de leitura

Referência literal, alias ou declaração não comprova alcance em runtime. Caminhos construídos dinamicamente podem não ser reconhecidos. Arquivo sem referência encontrada continua no acervo, sem ser anunciado como conteúdo jogável. Não se usa quantidade de arquivos ou tempo de execução de testes como duração do jogo.

O mapa exibe agendas de dados, não simula todas as flags de uma partida. Horários, abertura por semana, energia, desbloqueio de contato e decisões continuam sendo aplicados pelo jogo. O HTML não altera esses estados.

Uma pose não é roupa nova. Um alias que reutiliza o mesmo PNG não é outro desenho. Nesta edição há figurinos adicionais para Emily, Lorena e Jorge; os demais personagens não ganham figurino apenas por aparecerem no catálogo.

Não há teste novo do backend externo nem certificação de todos os saves antigos nesta entrega documental. As capturas existentes registram testes específicos descritos em `docs/validacao/`.

## Preservação

O contrato original e os manifests históricos permanecem intactos. Atualizar o atlas atual não deve substituir os hashes da referência original para esconder regressões. Mudanças no jogo exigem a revisão e validação próprias do runtime.

Resultados e limites da entrega: [verificação do atlas](INTEGRAL-VERIFICACAO.md).
