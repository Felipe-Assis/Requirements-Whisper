# Recuperação do inglês — continuidade visual

Data: 2026-11-09. Estado: **tradução parcial, sem revisão integral de nenhuma das três rotas**.

O material ignorado foi lido da base canônica, sem alterar os arquivos de origem. Foram encontrados 36 fontes `.rpy` (366.073 bytes) e 36 compilados `.rpyc`. Os compilados não foram copiados. Os fontes tinham 728 blocos narrativos e 625 pares `old`/`new`; **todos eram idênticos ao português/texto de origem**. Termos já em inglês no template do Ren’Py não contam como uma rota traduzida.

## Preservação e cobertura

`recuperacao-ingles-local.json`, nesta pasta, conserva o texto integral original de cada fonte, caminho relativo, tamanho, presença de BOM e SHA-256 dos bytes. O teste Python reconstrói esses bytes e confere o hash. É uma cópia recuperável versionada, inclusive das entradas órfãs. Antes dos ajustes foi feita também uma cópia descartável em `X:/dev-tmp/requirements-whisper/ingles-recuperado-original/`; ela pode ser removida após a integração, pois o snapshot versionado basta para recuperação.

O inventário real do Ren’Py 8.5.3, exportado pela suíte `localizacao`, permitiu classificar cada bloco original em `narrative_mapping` no snapshot:

| Destino | Blocos | Critério |
| --- | ---: | --- |
| ID válido preservado | 546 | Mesmo ID presente no roteiro atual |
| Reatribuído ao ID atual | 8 | Mesmo texto e falante, ignorando atributo legado; único correspondente na mesma cena |
| Arquivado fora do runtime | 142 | Sem correspondência exata; texto original preservado |
| Arquivado após revisão narrativa | 32 | Texto alterado ou removido desde `76dda90`; ID anterior preservado em `previous_current_id` |
| Total original | 728 | Todos têm destino explícito |

Há 554 blocos narrativos mantidos, ainda em português, e 37 fontes `.rpy` carregados. Os 625 pares de strings originais foram preservados. Novos conteúdos das rotas Startup/Corporativo, intermissões e documentos não estão cobertos pelo material recuperado. A contagem de entradas do inventário do motor inclui labels de teste; não constitui denominador editorial de conclusão de uma rota.

### Revisão narrativa posterior a `76dda90`

Foram arquivados 32 blocos que ainda repetiam falas antigas: um no café informal de Saúde, três no aniversário e 28 na avaliação final Saúde. As quatro trocas editoriais pontuais em Startup/Corporativo não tinham blocos no acervo recuperado. Os 28 da avaliação mudaram junto com a demonstração do projeto: elogios e garantias antigas não equivalem às novas falas condicionadas aos resultados observados.

Os registros correspondentes em `narrative_mapping` agora usam `arquivado_revisao_narrativa`, guardam o ID ativo anterior em `previous_current_id`, explicam o motivo em `reason` e deixam de ter `current_id`. A seção `files` conserva exatamente os mesmos fontes, bytes e hashes originais. Nenhuma fala foi traduzida ou atribuída a um ID novo por aproximação. Há 174 blocos arquivados no total.

O teste Python também compara texto e falante de cada placeholder narrativo ativo com o mesmo fonte atual, ignorando apenas atributos de expressão e a grafia de percentagem escapada. O caso SDK `localizacao.ingles_sem_ids_orfaos` verifica os IDs ingleses contra `renpy.game.script.translator.default_translates`; `localizacao.exportar_inventario` exporta os IDs atuais para `localizacao-ids.json` no savedir da execução. Os IDs antigos completos e seus fontes continuam consultáveis no snapshot.

`game/.gitignore` libera somente os fontes `.rpy` de `tl/english/`. Compilados, saves e caches continuam ignorados. Não foram criados aliases de imagens.

## Correções pelo contexto

- `scene_18_2_codificacao_final_b91b470f`: `developer_coding enthusiastic` → `developer_coding positive`. O roteiro atual mostra `positive` quando Joseph elogia a demonstração para a equipe. ID atual: `scene_18_2_codificacao_final_bd157128`.
- `scene_18_2_codificacao_final_7ffe433a`: `developer_test neutral` → `developer_test thinking`. O roteiro atual mostra `thinking` quando César recomenda revisão coletiva antes da entrega. ID atual: `scene_18_2_codificacao_final_6b52789d`.

Os dois casos estão entre as oito reatribuições; os IDs atuais foram obtidos do motor. A alteração não inventa expressões nem troca a identidade dos personagens. Os atributos históricos permanecem no snapshot original.

## Inglês adicionado

Primeiro lote de 35 pares de navegação em `game/tl/english/continuidade_ui.rpy`: 34 traduções distintas do original e “Português”, que conserva o nome do idioma. Há também `Fechar` → `Close` no fonte original do chat. Inclui preferências, acessibilidade e a indicação de edição parcial. É cobertura de UI, não uma tradução revisada da narrativa. Nomes próprios, tags e interpolações continuam preservados.

## Verificação

- `python -m unittest tools.test_localizacao`: 5 testes aprovados. A auditoria de atributos falhou inicialmente exatamente nos dois nomes inválidos; passou após as correções. O teste de duplicação de strings encontrou uma chave repetida no novo lote; passou após a consolidação no fonte do chat. O snapshot recupera os bytes originais e cada ID original tem um destino explícito.
- `game/tests/localizacao.rpy`: auditoria dos atributos dos ASTs ingleses, troca PT/EN sem alterar rota, registros, aprendizagem, inventário ou relógio, save/load e exportação dos IDs reais do motor.
- `capturas_texto_maior`: fala, escolha longa e documento nas duas opções de idioma. Conteúdo ainda em português sob English evidencia lacunas.
- As primeiras rodadas do SDK encontraram problemas na preparação dos testes: a fixture precisava concluir uma interação narrativa antes do ponto de save para formar o checkpoint; uma variável temporária era revertida ao sair da escolha. A preparação de save/load passou para um label narrativo com interação concluída; nomes de captura agora usam diretamente o parâmetro de idioma. A comparação integral de estado foi mantida.
- Execução final serial no SDK 8.5.3: `test localizacao --savedir X:/dev-tmp/requirements-whisper/continuidade-qa/localizacao-saves --report-detailed --overwrite-screenshots`. **5 casos, 11 assertions e 11 hooks aprovados; nenhuma falha**. Log em `X:/dev-tmp/requirements-whisper/continuidade-qa/localizacao4.stdout.txt`.
- Após a revisão narrativa, `python -m unittest tools.test_localizacao` passou nos 6 testes. O teste novo falhou primeiro com exatamente os 32 blocos antigos; passou após o arquivamento. Os 36 fontes originais continuam reconstruindo os mesmos bytes e SHA-256, e os pares de strings dos três arquivos editados permaneceram intactos.
- Nova execução SDK 8.5.3: **6 casos, 13 assertions e 13 hooks aprovados**, incluindo `ingles_sem_ids_orfaos`, troca de idioma, save/load e capturas. Log: `X:/dev-tmp/requirements-whisper/continuidade-qa/localizacao-ingles-revisao-final.stdout.txt`. O inventário em `ingles-revisao-final-saves/localizacao-ids.json`, na mesma pasta de QA, tem 5.544 IDs, incluindo testes. Os 554 IDs ativos existem e correspondem ao mesmo texto e falante; nenhum dos 32 IDs retirados permanece no motor. Os relatórios externos `ingles-auditoria-editorial-76dda90.json` e `ingles-revisao-final-resumo.json` registram a lista, os diffs e a conferência. O SDK foi liberado ao coordenador após a suíte.
- Seis capturas em `X:/dev-tmp/requirements-whisper/continuidade-qa/capturas/localizacao4/`, com `RW_INSPECAO_DIR` e `RW_INSPECAO_FASE=localizacao4`. Fala, escolha e documento foram inspecionados nas duas opções de idioma: texto legível, escolha e documento com rolagem, face visível. As mesmas falas e documentos ainda aparecem em português ao selecionar English; somente parte da navegação muda. As capturas são evidência manual desta rodada, sem aprovação automática como golden files.
- **Pendente de registro pelo coordenador:** `lint --compile` no checkout e na base principal. O SDK foi liberado após esta suíte; não houve instância gráfica concorrente iniciada por este worker.

A tradução e revisão editorial integral das três rotas continuam pendentes. Não há porcentagem de conclusão editorial: contar placeholders como inglês seria incorreto.
