# Cobertura de suítes — em execução

Base conjunta 3eaad352, com main 656cad1b já contida. GPT-6.3-Astra High pedido e configurado pelo Orca, ctx_8f30e7a829ad. Sem mudança em telas, história, imagens ou traduções.

## Inventário

O arquivo classes.tsv traz as 258 linhas de faltam.txt e identifica mapa_presenca como adicional. Foram classificadas 186 de comportamento na lista, 43 de captura, 4 de medição, 24 dependentes de outra versão e 1 agregadora sem casos próprios (global). As três exclusões do brief continuam indicadas. Os casos de salvamento e abertura em outro processo da mesma versão entram como comportamento. Mantive no lote os testes que também fazem capturas e verificam regras. O alvo é de 187 suítes incluindo mapa_presenca.

## Verificação

Em andamento na cópia descartável projeto, sem saves locais, com perfis por tentativa. Recibos em recibos/<suíte>.<tentativa>.txt. A última linha registra o código de saída e a duração com a espera. Arquivo sem essa linha indica execução pendente. C14 segue o voto de 01/01 sobre foto sem a caixa.

Python em recibos/python, 80 de 87 módulos passaram. Não executei test_full_catalog por instrução de segurança. test_catalogo_extras_manifest, test_catalog_preservation, test_harmonizacao, test_interiores_integracao, test_revisao_rayane_italo e test_varal_serie dependem de docs/arte ou docs/catalogo ausentes neste worktree. Coordenação repete na cópia principal. Em test_localizacao há duas falhas prévias de sincronização. O inventário dos órfãos aponta scene_1_quarto_a20cefa7 sem bloco ativo. Os comentários das traduções também divergem do roteiro, por exemplo scene_1_quarto_824b7f29. A extração conjunta e a revisão dos IDs ficam com a coordenação. Nenhum texto novo para tradução.

O motor informa casos e pulados em rela??o a todo o cat?logo expandido de par?metros. Em resumo.tsv a coluna passaram ? a quantidade aprovada na su?te selecionada. Passaram as tr?s rotas de cgs_final com RW_CGS_FINAL=1, mapa_presenca, cgs_ganchos, ponta_a_ponta, joice_percurso e evolucao_corporativo. A primeira execu??o de audio_favores_percursos parou na inicializa??o do SDK, sem executar casos. A de favores_campanha bateu o limite de 1200 segundos na combina??o Sa?de/E ap?s terminar Sa?de/A?D. Repeti??es pendentes.
