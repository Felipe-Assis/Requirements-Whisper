# Revisão pontual — títulos de documentos

Escopo `9f424a5..9905bdc` no trabalho Terra. O checkout avançou depois para `22fa2ef`, com mudanças posteriores apenas em dois documentos de revisão; esta análise usa o diff e as fontes do commit solicitado `9905bdc`, sem avaliar R29. Nenhuma fonte, índice, arquivo de teste ou evidência foi editado ou removido.

## Veredictos

- **SPEC: aprovado.** A correção do problema anterior está demonstrada para os dois materiais de Saúde, em português e inglês.
- **QUALIDADE: aprovado**, com ressalva menor sobre a preservação das novas capturas.

## Achados

- **Critical:** nenhum.
- **Important:** nenhum.
- **Minor — evidências visuais fora do commit:** `9905bdc` altera somente `artefatos_vivos.rpy`, `documentos_estudos.rpy` e `estudos_documentos.rpy`; as capturas específicas antes/depois estão em `X:/dev-tmp/Requirements-Whisper/terra-idiomas-20261115/`, não rastreadas nesse commit. As capturas anteriores de `docs/validacao/evolucao-jogabilidade/terra/estudos/` estão no Git, mas são da rodada anterior e não demonstram o resultado desta correção. Preservar as capturas de X ou registrar evidência durável se a coordenação exigir rastreabilidade posterior. Isso não invalida os resultados observados.

## Evidências

- `av_documento_conteudo` traduz o título inteiro antes de aplicar `partition(" · ")`; se não houver separador, usa o título inteiro. Origem e estado são traduzidos separadamente antes da concatenação. A alteração atua na apresentação, sem alterar objeto, IDs, estados de aprendizagem ou critérios; a partição continua com fallback para título sem separador.
- Examinei as capturas reais `antes/idioma_english_topicos_maior.png`, `depois/idioma_english_topicos_maior.png`, `depois/idioma_english_checklist.png` e `depois/idioma_pt_checklist_maior.png`. Antes, o cabeçalho e metadados permaneciam em português com itens em inglês; depois aparecem “Study topics”/“Testing checklist” e “Project notes · Reference material”, e a captura portuguesa mantém título, metadados, itens e botão em português. As imagens são de teste no motor, não inspeção de campanha integral.
- A regressão `documento_em_dois_idiomas` cruza duas cenas, dois idiomas e dois tamanhos: aguarda título, primeiro item e metadados, fecha por Esc e compara aprendizagem, registros, inventário, hora e energia. A tradução das três strings adicionais é rastreada. A suíte contém verificação de IDs órfãos das três cenas e o autor informa que passou.
- O autor relata 8 combinações passando, após 4 falhas EN antes da correção; `documentos_estudos` 17 casos/49 asserções; `documentos::checklist_outras_rotas` 4/12 e `documentos::anotacoes_na_cena` 9/18; lint limpo. Essas regressões cobrem outros consumidores, mas não provam todas as traduções ou todos os documentos em todas as línguas. Não repeti as suítes; `git diff --check 9f424a5 9905bdc` não apontou problemas.

## Limites

A integração ainda deve verificar a versão combinada da main, preservar as traduções rastreadas e as evidências pertinentes. Não há aprovação global de localização, audição ou campanha integral neste parecer.
