# Verificação do atlas integral — 9 de novembro de 2026

Base do jogo: `c081680`, incorporada à main em `47163c3`. Esta entrega é documental; nenhum arquivo de `game/` foi alterado.

## Cobertura

O gerador enumerou 301 mídias rastreadas: 94 sprites/retratos, 46 fundos, 30 objetos/artefatos, 81 elementos de interface, 22 imagens de mapa, 27 áudios e um arquivo visual residual. Há 29 personagens, seis sem sprite associado, e seis arquivos dos três figurinos adicionais.

O atlas expõe 12 lugares, 22 pontos de interesse, 24 agendas, 89 arquivos narrativos, 71 screens, 276 declarações, 23 transforms e 15 registros de transição. Os registros de transição não representam 15 viagens distintas: incluem definições do motor, usos e as seis artes de transporte.

O guia editorial descreve 22 entradas da Saúde, 18 da Startup e 18 do Corporativo; são 21 cenas numeradas de Saúde mais a auxiliar 18_2. Reúne 15 mecânicas e 11 grupos de artefatos/documentos, além dos registros das rotas e 14 capturas reais da integração.

## Verificações executadas

- `python -m unittest discover -s tools -p test_full_catalog.py`: 11 testes passaram. Cobrem inventário rastreado, integridade, determinismo, caminhos, extração segura e detecção de dados desatualizados.
- `python tools/build_full_catalog.py --check`: inventário atualizado.
- `python tools/check_catalog_preservation.py`: 389 verificações, zero falhas e zero alterações para revisão.
- `node --check` nos scripts de interface e guia: sem erros de sintaxe.
- `git diff --check`: sem problemas de whitespace.
- Revisão independente do guia: fontes e arquivos referenciados existem; condições dos finais verificadas no código; propostas não apresentadas como entregues.

No navegador, em 1440 × 1000 e 390 × 844, foram exercitados: três histórias, seleção de rota/semana/lugar, atividades e pessoas, galeria, filtros sem resultado, limpeza, paginação, arquivo residual, figurinos de Emily e Jorge, dia/noite, cenas compartilhadas, fechamento por Esc e retorno de foco. Nenhum erro JavaScript, overflow horizontal da página ou imagem carregada quebrada foi encontrado. Todas as imagens renderizadas têm atributo alt. Movimento reduzido foi ativado na rodada móvel.

O navegador de teste não aceita navegação `file:`; a inspeção automatizada usou servidor HTTP restrito a 127.0.0.1, desligado ao final. O documento foi entregue para abertura direta no Firefox, com JS e imagens locais; não usa fetch, CDN, fontes remotas, telemetria ou backend.

O Firefox foi aberto no arquivo da pasta principal e sua janela confirmou o título “The Requirements Whisperer — Atlas integral”. A inspeção nativa adicional não estava disponível nesta sessão; a validação detalhada de interação foi a do navegador automatizado acima.

## Achados corrigidos durante a revisão

- A agenda de ajuda é indexada por personagem, não por ponto de interesse. A apresentação foi corrigida.
- Observações com valor `null` continuam sendo oportunidades válidas. A consulta verifica a presença da chave.
- Atividades usam pares de ícone/frase. A interface agora mostra a frase, sem serializar a tupla.
- Fontes do chat com configuração de backend são identificadas por caminho/linha, sem link direto no atlas.
- O digest textual normaliza quebras de linha LF/CRLF e BOM UTF-8, evitando um falso alerta após checkout no Windows. Hashes de mídia continuam usando os bytes originais.
- O notebook é descrito com suas três abas reais; pistas e mentoria são atribuídas às telas onde são mostradas.

## Auditoria de frontend e limites

O auditor estático da skill de design foi executado em modo estrito sobre toda a pasta do catálogo. A primeira rodada encontrou 51 apontamentos, incluindo páginas anteriores; a escolha de select nativo foi explicitada no contrato e na configuração da auditoria. Os apontamentos restantes sobre botões do atlas são falsos positivos do analisador: ele busca handlers inline e não reconhece os listeners e a delegação em `integral.js`. As ações foram exercitadas no navegador. Não se declarou que esse auditor teve saída global limpa, nem se reescreveram páginas históricas para acomodar sua heurística.

Referências estáticas não comprovam alcance em runtime. O inventário mantém 52 declarações com caminhos sem correspondência literal, sem substituir arquivos por aproximação; o mecanismo de resolução de imagens do Ren’Py pode aceitar esses caminhos. Há 72 mídias sem referência reconhecida, contando também testes; a consulta de referências de produção exclui testes e pode mostrar um total maior. Essas contagens não são prova de regressão.

Não houve novo playtest humano, teste externo do chat nem certificação de todos os saves antigos nesta entrega. Diversão, ritmo, duração e qualidade percebida continuam exigindo avaliação com jogadores. O atlas facilita essa revisão, mas não a substitui.
