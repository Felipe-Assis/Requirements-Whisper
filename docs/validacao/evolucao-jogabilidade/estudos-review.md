# Revisão independente — materiais finais da Saúde

Escopo: `b6d2a0f..4a21144` (commits `df02065` e `4a21144`), branch `Felipe-Assis/jogabilidade-terra`, HEAD `4a21144a0d614684b220068280bffd3714e4f8f0`. Revisão somente leitura, separada da revisão do catálogo e da correção de Sônia. Não houve edição das fontes, contrato, IDs, nem limpeza de arquivos.

## Veredictos

- **SPEC: aprovado para o lote**, com ressalva menor de apresentação em inglês abaixo. As listas, desbloqueios e preservação das decisões atendem ao escopo examinado.
- **QUALIDADE: aprovado com ressalva menor.** A interface é legível nas capturas examinadas; os títulos dos novos documentos não acompanham as traduções inglesas já fornecidas.

## Achados

- **Critical:** nenhum.
- **Important:** nenhum.
- **Minor — títulos em inglês:** `game/logic/correspondencia.rpy:53-54` fornece os títulos completos como chaves traduzíveis e `game/tl/english/estudos_documentos.rpy` fornece as traduções, mas `game/scripts/mechanics/artefatos_vivos.rpy:3-4` separa o título após ` · ` antes de exibi-lo. Nas cinco capturas o botão diz “Continue” e os itens aparecem em inglês, enquanto o cabeçalho permanece “Tópicos de estudo” ou “Checklist de testes”; a metainformação também está em português. A captura demonstra mistura de idioma, e a separação da chave completa explica o desencaixe dos títulos. Corrigir e testar o título real no idioma inglês na integração; não confundir isso com aprovação global de tradução.
- **Minor — save legado antes de um marco:** dentro de uma lista antiga, antes da criação de qualquer marco subsequente, não é possível inferir com segurança que o material foi lido. O motor pode retomar em documento ou fala, e a reabertura fica disponível quando a cena efetivamente estabelece o marco. A limitação é declarada pelo autor e não justifica conceder crédito retroativo.

## Evidências

- `sa_material_estudos` cria cinco tópicos e oito itens na tela `av_documento_tela` já existente; abre cada documento antes do quiz ou checklist, sem chamar decisões, registrar resultados ou conceder aprendizagem. O diff preserva menus, dicas e critérios. A fixture de conquistas apenas fecha o documento adicional antes de exercer as escolhas reais; conserva asserções de conquista e estado.
- Em `notebook_documentos`, a flag nova libera imediatamente o documento. A busca em todo `game/` confirma que `acertos_quiz` é criado depois da lista da cena 17 e `testes_realizados` depois da lista da cena 19; portanto `hasattr` testa existência de estado historicamente alcançado, inclusive quando o valor é zero ou lista vazia. `anotacoes_tecnicas` é acrescentado ao final da cena 17, e `saude_reg_testes` é registrado após o exercício da cena 19. Esses fatos permitem reabertura sem antecipar os materiais nas rotas normais. As duas cenas antigas foram examinadas como fontes do caso legado, não como build histórica integral.
- As sete ações selecionadas nas cenas 17 e 21 mantêm os IDs explícitos; os blocos de tradução correspondentes preservam a marcação itálica. As falas de listas removidas foram migradas para strings rastreadas, com seus conteúdos individuais. O inventário de Startup e Corporativo distingue falas curtas contextualizadas e opções de exercício; o lote não altera seus menus.
- Examinei as cinco capturas em `docs/validacao/evolucao-jogabilidade/terra/estudos/`: tópicos e checklist em tamanhos normal e maior, além do checklist maior após rolagem. As linhas visíveis e o botão são legíveis; a captura rolada mostra os itens finais e a mensagem de limite. Os cinco hashes JPEG conferem com o manifesto. São imagens com conteúdo em inglês; não substituem verificação de todas as combinações de idiomas, tamanhos e dispositivos.
- A fixture de 12 saves em falas removidas aceita retomada em `say` ou `av_documento_tela`, fecha o documento se necessário, chega à escolha e reabre o documento; compara aprendizagem, registros, inventário, hora, energia e minutos com JSON externo antes e depois da navegação. Os dois estados entre cenas verificam a presença do item e ausência de antecipação do checklist. A flexibilidade da tela não remove asserções de estado. Relato do autor: 12 cargas/72 asserções e 2/6, documentos 9/41, conquistas 2/14, localização e áudio dirigidos e lint sem diagnósticos. Não repeti suítes nem fiz audição; `git diff --check b6d2a0f 4a21144` ficou limpo.

## Limites para integração

Revalidar o cabeçalho em inglês e o material na build integrada. Os 14 saves são sintéticos; somente as duas cenas foram temporariamente restauradas de `b6d2a0f`, com o restante atual, e não demonstram compatibilidade de toda versão antiga ou campanha integral. Localização global, audição humana, matriz de acessibilidade integral e revisão de Sônia permanecem fora deste parecer.
