# Atlas integral do jogo

Abra `integral.html` no Firefox, mantendo a pasta `docs/catalogo` dentro da cópia completa do projeto. Não é necessário servidor, instalação de pacotes, conexão ou conta. O HTML referencia as imagens em `../../game/`; não é um único arquivo com todas as imagens embutidas.

## O que está reunido

- Jornada, decisões, pessoas, aprendizados e condições de encerramento das três rotas.
- Mapa com os lugares, pontos de interesse, agendas por semana e deslocamentos do código atual.
- Elenco de 30 pessoas: 29 identidades anteriores e Joice, incluída nas três rotas; arquivos associados, retratos, expressões e roupas adicionais. As seis pessoas das mentorias têm 36 imagens; Joice tem cinco roupas em 18 arquivos.
- Matriz por pessoa e roupa: arquivos físicos, estados, conteúdo único por hash, uso narrativo estático e captura identificada. Aliases não contam como desenhos adicionais.
- Cenários, variantes de iluminação, objetos, interfaces, artefatos visuais dos projetos e arquivos sem referência localizada.
- Mecânicas, persistência, documentos, mensagens, registros e capturas reais da validação.
- Roteiros, labels, screens, transformações, transições e sons com fontes consultáveis.
- Limites atuais e propostas futuras, separados do que está implementado.
- Prévia opcional mostrada a Joice, com confirmação explícita, revisão e memória daquela cópia no notebook e telefone; sem aprovação ou publicação automática.
- Rotina de Joice, casa ficcional em quatro variantes, caderno de criação e ícone atual; três aulas aplicadas com aquisição de notas separada da operação real no projeto.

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

Além de `game/`, o inventário inclui o `icon.ico` rastreado na raiz. O gerador adapta as injeções declaradas de `JOICE_POIS`, `JOICE_ROTINA` e `UNIVERSIDADE_TEMAS` sem executar seus loops de init. A Casa de Joice acrescenta um lugar ao mapa; horários, convite e migração continuam sendo decisões do motor. O atlas não lê fotografias pessoais externas ao projeto.

`integral-guide.js` é o guia editorial. Deve ser revisado quando decisões, diálogos, regras ou finais mudarem. A referência de fonte permite conferir a descrição; o gerador não comprova automaticamente que a interpretação narrativa continua correta. O capítulo Estado da entrega separa implementação, cenários validados no motor, dependências externas e conceitos. Consulte também o [roteiro de apresentação da continuidade](CONTINUIDADE.md).

## Limites de leitura

Referência literal, alias ou declaração não comprova alcance em runtime. Caminhos construídos dinamicamente podem não ser reconhecidos. Arquivo sem referência encontrada continua no acervo, sem ser anunciado como conteúdo jogável. Não se usa quantidade de arquivos ou tempo de execução de testes como duração do jogo.

Para imagens, o caminho literal é resolvido primeiro em `game/` e depois em `game/images/`, na ordem do loader padrão do Ren’Py. Se os dois arquivos existem, prevalece o primeiro; não há procura por basename ou nome semelhante. O fallback não é aplicado a áudio. Idioma ativo, prefixos personalizados, `common/` e arquivos empacotados fora do checkout rastreado não são simulados.

O mapa exibe agendas de dados, não simula todas as flags de uma partida. Horários, abertura por semana, energia, desbloqueio de contato e decisões continuam sendo aplicados pelo jogo. O HTML não altera esses estados.

Uma pose não é roupa nova. Um alias que reutiliza o mesmo PNG não é outro desenho. Roupas adicionais são reconhecidas na pasta de figurinos e nos arquivos `characters/<id>/retorno_*`. O agrupamento usa atributos declarados e arquivos físicos; retratos não viram roupa. Arquivos com o mesmo SHA-256 continuam consultáveis por caminho, mas o número de conteúdos únicos aparece separado.

Para Joice, o prefixo físico agrupa campus, casa, passeio, chuva e celebração. Campus é a roupa de base; as outras quatro são adicionais. Estados acolhedor e riso permanecem na roupa do campus, sem virar conjuntos novos.

Uma referência de `show` num arquivo narrativo é evidência estática; não certifica o percurso. Capturas de `docs/catalogo/capturas*` e `docs/validacao/capturas/` são inventariadas. A associação individual exige ID da pessoa e atributo no nome da captura; sem isso, a matriz conserva “Sem captura associada”. Não se usa composição genérica como prova individual.

O contexto factual local tem contrato e testes próprios. Não há validação nova do backend externo; contexto não é acrescentado ao POST sem contrato comprovado. A recuperação técnica do inglês não significa tradução integral, e o protocolo de playtest ainda não gerou sessões humanas. As capturas registram cenários específicos descritos em `docs/validacao/`.

O inglês tem 554 blocos narrativos ativos, ainda em português, e 174 arquivados com origem preservada. Bia e Lorena têm 15 arquivos de harmonização integrados, com composições e contatos observados no motor; roupa revisada não conta como figurino adicional. As 28 capturas de continuidade são fixtures reproduzíveis, sem observação de jogadores. Ciclo e SHA-256 vêm do manifesto e só são associados quando o arquivo confere. A regressão integrada continua em curso.

## Preservação

O gerador não altera o contrato de preservação nem os manifests históricos. A revisão de mudanças deliberadas no runtime é conduzida separadamente. Atualizar o atlas atual não deve substituir os hashes da referência original para esconder regressões. Mudanças no jogo exigem a revisão e validação próprias do runtime.

Resultados e limites da entrega: [verificação do atlas](INTEGRAL-VERIFICACAO.md).

## Audioteca e novos looks de Joice

O capítulo Vozes e audioteca abre `audio.html`: 2.017 amostras e uma prévia de mixagem, com busca, filtros e paginação. Mantenha `audio-data.js`, `audio.js`, `audio.css` e `amostras-audio` ao lado do HTML para ouvir offline. Os recortes têm aproximadamente 41 MiB; masters/modelos continuam no X:. Para regenerar, rode `tools/audio/catalog.py` com o Python do Chatterbox. A conferência de cobertura fica em `docs/design/audio-html-verificacao.json`.

A grade da Joice inclui Casual preto (Base e Chiclete) e Praia (chinelos), além das cinco roupas do motor. Os conceitos produzidos continuam marcados como fora do jogo e não aumentam o inventário de runtime.

O casting delegado está concluído para as 59 pessoas. No filtro Lote, “59 referências escolhidas” reúne as identidades e “Reações com take indicado” reúne as 767 sugestões. As opções A/B e novas C permanecem como comparação. Há risada curta, risadinha, riso contido, risada aberta e suspiro com a mesma referência por pessoa.
