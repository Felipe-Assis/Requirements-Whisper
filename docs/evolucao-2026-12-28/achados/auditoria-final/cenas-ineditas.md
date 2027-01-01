# Cenas inéditas nas 21 partidas do lote 59

**Das 363 cenas, 361 têm caminho no jogo e prova de percurso.** As duas restantes preservam os formulários antigos para o caso de as telas devolverem respostas inválidas. Não encontrei cena perdida.

Nas 11 rodadas, as 33 partidas com efeitos terminaram no epílogo sem alertas de luz, sombra, imagem, áudio, relógio ou conteúdo genérico. O piloto chegou a 287 cenas que não apareciam nas 21 partidas iniciais. As 74 visitadas apenas em suíte estão no fim deste relatório, com o caminho para cada uma.

Grupo | Total | Piloto novo | Só em suíte
--- | --- | --- | ---
A · Com cobertura anterior | 301 | 233 | 68
B · Com cobertura acrescentada | 60 | 54 | 6
C · Formulários antigos | 2 | 0 | 0

A cada rodada, as três rotas partiram da mesma lista. Conferi a diferença de cada JSON e descontei as cenas repetidas entre rotas. As rodadas encontraram, na ordem, **112, 55, 44, 31, 28, 11, 3, 2, 1, 0 e 0** cenas novas. As sementes foram de 51 a 61, uma por rodada. A décima e a décima primeira esgotaram as novidades desta série. Isso não prova que outras escolhas sejam impossíveis.

Das 861 cenas de game/story, 363 ficaram fora das 21 partidas. Conferi a diferença com o campo cenas_visitadas de cada JSON. Uma cena aqui equivale a um label. Uma entrada no label confirma a visita e não garante todas as respostas possíveis.

* **A · 301** já tinham suíte que percorre a cena até o retorno. A tabela aponta o teste ou o percurso. Considerei o código das suítes e os recibos disponíveis nos lotes da evolução. Montar uma pose, prever imagem ou parar na primeira fala não bastou.
* **B · 60** têm caminho no jogo e não encontrei prova anterior de percurso integral. Agora todas têm prova de percurso até o retorno.
* **C · 2** são alternativas defensivas de compatibilidade. Não encontrei conteúdo perdido nem apoio interno sem chamador entre as 363.

## Portal de vagas

- scene_1_quarto_curriculo_legado recebe o retorno inválido do currículo. O portal valida a opção em portal_vagas.rpy, linhas 677 e 690, e só chama o formulário antigo em scene_1_quarto.rpy, linha 260, se a resposta for inválida.
- scene_1_quarto_vaga_legado exige retorno fora das três vagas em scene_1_quarto.rpy, linha 74. A confirmação do portal devolve uma das rotas em portal_vagas.rpy, linhas 554 e 700 a 710. A alternativa fica na linha 279 de scene_1_quarto.rpy.

Os dois labels ficam preservados para compatibilidade. Não há botão para produzir esses retornos em uma partida nova.

## Provas

Cada rNN-rota remete ao JSON da partida nesta pasta. A tabela identifica uma partida que entrou na cena, quando houve. O arquivo rodadas.tsv contabiliza as novidades uma vez por rodada na ordem Saúde, Startup e Corporativo. No lote 28, os percursos identificados por letra estão na pasta de cobertura do lote. Na bateria evo_gente desta cópia, prova-gente.log e prova-gente.labels registram os 100 casos e as entradas reais. Em convivência, rw_cv_encontro executa a ação do mapa e espera a volta. Em Startup, evo_tempo_livre enumera os labels opcionais. No Corporativo, a matriz de evo_tempo_livre_corporativo só cobre conversas, ajuda, observação e mentoria.

## O que a nova suíte jogou

O piloto busca ações no mapa aberto e só oferece a preferência dentro de im_opcoes. Não reserva a tarde de uma semana futura nem simula a resposta de quem só aparece depois de uma missão. evo_ineditas monta o passado necessário e verifica a entrada no label e o retorno ao fim da ação. Foram 21 casos, 70 verificações, todos passaram.

- **copa_consultar e copa_outra_voz** dependem da consulta extra do interior da mesa, não listada entre as ações do mapa. A consulta precisa de uma etapa vivida. Na semana 7, com o acordo da semana 3 e sem a conferência, o trio está ausente e deixa o bilhete. consulta_sem_o_trio segue a leitura e fecha o site.
- **namoro_palmeiras e namoro_brinde** dependem do namoro já em curso ao visitar Joice na semana 7 ou 8. Escolher passar tempo com ela não garante afinidade e namoro a tempo. namoro_antes_do_passeio completa os dois encontros.
- **gente_opiniao_italo** só é oferecida na conversa dos primos no bandejão da semana 7. É preciso ter conhecido os dois, estar livre de compromissos de mentoria e ter passado pelo encontro anterior.
- **gente_opiniao_joana e gente_opiniao_ademar** exigem também a etapa conferir da copa, antes de ver Joana no cinema ou Ademar depois da galeria. **gente_opiniao_nara** é possível quando Nara está disponível. O caso usa a janela do portfólio e escolhe a pergunta antes de parar para conversar. Os quatro casos opiniao conferem a marca da resposta e a memória da visita.
- **convivencia_aline_galeria e convivencia_aline_orla** exigem ter preparado o voluntariado ou ouvido o retorno, respectivamente. Aline precisa estar livre da oficina. O encontro na galeria tem janela nas semanas 6 e 7 e o da orla ocorre na 8. **convivencia_ademar_galeria** depende da sessão do cineclube e de Ademar estar livre na 7 ou na 8. passeio_depois_do_compromisso termina os favores antes da visita e também exercita Lia depois do jantar e três pessoas de mentoria depois dos compromissos.
- **im_saude_fio_developer_*_3** exige duas conversas anteriores com a mesma pessoa. terceira_conversa começa na primeira semana e percorre as três ações para cada colega. **im_corporativo_s7_descansar_cafe e im_corporativo_s7_descansar_aterro** disputam o mesmo descanso. descanso_bloqueia_o_outro_local confirma que o piloto não seleciona a segunda opção depois de usar a primeira.

## Execução e encaixes

- game/tests/autopiloto.rpy em cccb417a9. RW_AUTOPILOTO_MAPA=ineditas com RW_AUTOPILOTO_INEDITAS apontando para sem-visita.txt ou uma lista simples. Os alvos saem da preferência assim que o callback os registra. Cada relatório traz cenas_pendentes. Para repetir uma partida, reconstrua a lista da rodada descontando de sem-visita.txt as cenas visitadas nos JSON das rodadas anteriores, o modo rota:aleatorio:semente de rodadas.tsv e RW_AUTOPILOTO_EFEITOS=1. A primeira entrada é a saída de cenas_sem_visita.py sobre os 21 JSON do lote 59. Ajustei as prioridades nas duas primeiras rodadas. A partir da terceira usei o código de cccb417a9.
- game/tests/ineditas.rpy em f90158411. Ren’Py 8.5.3, lint limpo. As frases de fim dos testes só existem na suíte. Nenhum texto do jogo para extrair. Roteiro, saves, luz, sombra, movimento e arquivos das três frentes preservados. Sem alteração de arte ou encaixe pedido.
- Python em paralelo, python.tsv. 83 módulos passaram. Todos os erros nos seis restantes foram FileNotFoundError nesta cópia enxuta. Faltaram docs/arte em test_harmonizacao, test_interiores_integracao, test_revisao_rayane_italo e test_varal_serie, e docs/catalogo em test_catalog_preservation e test_catalogo_extras_manifest. Dois módulos com pastas fixas de temporários, test_audio_music_install e test_catalog_occurrences, rodaram em cópias com destino local isolado. A coordenação roda os seis na main e reserva para si test_full_catalog por conta da criação de repositório de teste.
- Execução no worktree evo/ineditas, dispatch ctx_b90070c4ac0a. Modelo solicitado e informado pelo Orca GPT-6.3-Astra High. Revisão e integração na principal pela coordenação.

## Conferência da versão conjunta

A versão 68fc82833 inclui evo/junta em 38ff13f4e. O lint do Ren’Py 8.5.3 ficou limpo e evo_ineditas passou nos 21 casos, com 70 verificações. Na partida de controle da Saúde, sem definir RW_AUTOPILOTO_MAPA nem a lista de alvos, a semente 33 selecionou automaticamente o modo aleatório. O piloto repetiu as dez escolhas de mapa na mesma ordem, as 158 escolhas registradas e as 216 cenas visitadas do lote 59. O resultado da rota também coincidiu e a partida terminou sem alertas. O JSON normal-junta.json não inclui o campo de cenas pendentes. Esse controle não entra nas 33 partidas com efeitos.

## Tabela das 363 cenas

Cena | Grupo | Quem cobre
--- | --- | ---
`abertura_atalho` | A | evo_abertura · os_dois_caminhos_chegam_iguais
`scene_1_quarto_curriculo_legado` | C | Legado defensivo · ver análise do portal
`scene_1_quarto_vaga_legado` | C | Legado defensivo · ver análise do portal
`scene_17b_teste_contado` | A | evo_ligacoes_percurso · percurso (ultima) + r01-saude
`scene_18_2_codificacao_final` | A | evo_ligacoes_percurso · percurso (ultima) + r01-saude
`curta_estagio` | A | evo_final · h05_do_filme_ao_coracao
`curta_estagio_escolha` | A | evo_final · h05_do_filme_ao_coracao
`finais_pose_feliz` | A | finais_telas · desfecho_e_quadros (cheio)
`creditos_finais` | B | r01-corporativo
`empresas_caso` | A | evo_final · j04_caso_inteiro
`empresas_regra_escrever` | A | evo_final · j04_caso_inteiro
`favor_historia_acesso` | A | evo_gente · prova-gente.labels + r03-saude
`favor_historia_mostra` | A | revisao_percursos · saude-A + r02-corporativo
`favor_historia_mostra_cena` | A | revisao_percursos · saude-A + r02-corporativo
`favor_historia_prova` | A | revisao_percursos · saude-A + r01-startup
`favor_historia_prova_cena` | A | revisao_percursos · saude-A + r01-startup
`favor_historia_concurso_joice` | A | revisao_percursos · saude-D + r01-startup
`favor_historia_concurso_joice_cena` | A | revisao_percursos · saude-D + r01-startup
`favor_historia_feira` | A | revisao_percursos · startup-B + r02-startup
`favor_historia_feira_cena` | A | revisao_percursos · startup-B + r02-startup
`favor_cineclube_sombras` | A | revisao_percursos · corporativo-C + r06-corporativo
`favor_historia_cineclube` | A | revisao_percursos · corporativo-C + r01-saude
`favor_historia_cineclube_cena` | A | revisao_percursos · corporativo-C + r01-saude
`favor_historia_varal_chuva` | A | revisao_percursos · startup-B + r01-corporativo
`favor_historia_varal_chuva_cena` | A | revisao_percursos · startup-B + r01-corporativo
`favor_historia_campus_avesso` | A | revisao_percursos · saude-D + r01-saude
`favor_historia_campus_avesso_cena` | A | revisao_percursos · saude-D + r01-saude
`favor_historia_foto_joice` | A | revisao_percursos · startup-E + r01-saude
`favor_historia_foto_joice_cena` | A | revisao_percursos · startup-E + r01-saude
`favor_jardim_escolher_nome` | A | revisao_percursos · startup-G + r01-saude
`favor_jardim_joice` | A | revisao_percursos · startup-G + r01-saude
`favor_jardim_joice_cena` | A | revisao_percursos · startup-G + r01-saude
`foto_joice_camera` | A | revisao_percursos · startup-E + evo_fotos + r01-saude
`foto_joice_camera_tirar` | A | revisao_percursos · startup-E + evo_fotos + r01-saude
`favor_historia_portfolio` | A | revisao_percursos · startup-B + r01-corporativo
`favor_historia_catalogo` | A | revisao_percursos · startup-B + r01-corporativo
`favor_historia_academia` | A | revisao_percursos · startup-B + r01-corporativo
`favor_historia_voluntariado` | A | revisao_percursos · corporativo-C + r01-startup
`favor_historia_animais` | A | revisao_percursos · corporativo-C + r01-corporativo
`favor_historia_animais_cena` | A | revisao_percursos · corporativo-C + r01-corporativo
`g2_passeio_na_rua` | A | revisao_percursos · corporativo-C + r03-saude
`copa_consultar` | B | evo_ineditas
`copa_encontro_conferir` | A | revisao_percursos · corporativo-F + r04-corporativo
`copa_encontro_remarcar` | A | revisao_percursos · corporativo-F + r05-saude
`copa_encontro_retorno` | A | revisao_percursos · corporativo-F + r05-saude
`copa_outra_voz` | B | evo_ineditas
`copa_visita_publica` | A | campeonato · mapa_varal_e_consulta_publica
`favor_historia_versoes_joice` | A | revisao_percursos · saude-H + r01-saude
`favor_historia_versoes_joice_cena` | A | revisao_percursos · saude-H + r01-saude
`favor_versoes_joice_conferir` | A | revisao_percursos · saude-H + r04-saude
`favor_versoes_joice_recados` | A | revisao_percursos · saude-H + r04-saude
`favor_versoes_joice_recuperar` | A | revisao_percursos · saude-H + r01-saude
`favor_conta_sopa_caminho` | A | revisao_percursos · corporativo-I + r04-saude
`favor_conta_sopa_chamar` | A | revisao_percursos · corporativo-I + r01-startup
`favor_conta_sopa_chamar_joice` | A | revisao_percursos · corporativo-I + r01-startup
`favor_conta_sopa_conferir` | A | revisao_percursos · corporativo-I + r04-saude
`favor_conta_sopa_procurar` | A | revisao_percursos · corporativo-I + r01-saude
`favor_conta_sopa_regras` | A | revisao_percursos · corporativo-I + r04-saude
`favor_historia_conta_sopa` | A | revisao_percursos · corporativo-I + r01-saude
`favor_historia_conta_sopa_cena` | A | revisao_percursos · corporativo-I + r01-saude
`favor_camisas_chamar` | A | revisao_percursos · corporativo-I + r04-saude
`favor_camisas_conferir` | A | revisao_percursos · corporativo-I + r04-saude
`favor_camisas_procurar` | A | revisao_percursos · corporativo-I + r01-corporativo
`favor_camisas_quem_costura` | A | revisao_percursos · corporativo-I + r01-corporativo
`favor_camisas_sobra` | A | revisao_percursos · corporativo-I + r05-saude
`favor_historia_camisas` | A | revisao_percursos · corporativo-I + r01-corporativo
`favor_historia_camisas_cena` | A | revisao_percursos · corporativo-I + r01-corporativo
`favor_historia_plaquinha` | A | revisao_percursos · corporativo-I + r01-saude
`favor_historia_plaquinha_cena` | A | revisao_percursos · corporativo-I + r01-saude
`favor_plaquinha_coleira` | A | revisao_percursos · corporativo-I + r01-startup
`favor_plaquinha_conferir` | A | revisao_percursos · corporativo-I + r04-corporativo
`favor_plaquinha_folheto` | A | revisao_percursos · corporativo-I + r04-corporativo
`favor_plaquinha_procurar` | A | revisao_percursos · corporativo-I + r01-saude
`favor_historia_pagina_joice` | A | revisao_percursos · saude-J + r01-corporativo
`favor_historia_pagina_joice_cena` | A | revisao_percursos · saude-J + r01-corporativo
`pagina_joice_abrir` | A | revisao_percursos · saude-J + r05-corporativo
`pagina_joice_bilhetes` | A | revisao_percursos · saude-J + r05-corporativo
`pagina_joice_cor` | A | revisao_percursos · saude-J + r05-corporativo
`pagina_joice_jogo` | A | revisao_percursos · saude-J + r01-corporativo
`pagina_joice_olhos` | A | revisao_percursos · saude-J + r02-startup
`pagina_joice_painel` | A | revisao_percursos · saude-J + r05-corporativo
`pagina_joice_robo` | A | revisao_percursos · saude-J + r05-corporativo
`pagina_joice_sombra` | A | revisao_percursos · saude-J + r01-corporativo
`pagina_joice_tulipas` | A | revisao_percursos · saude-J + r05-corporativo
`encontro_adiar` | A | namoro · segundo_encontro_antes_do_desfecho / recusar_a_ultima_ocasiao_encerra
`encontro_atividade` | A | namoro_lugares · do_lugar_ao_sim + r05-corporativo
`encontro_chegada` | A | namoro_lugares · do_lugar_ao_sim + r05-corporativo
`encontro_joice` | A | namoro · segundo_encontro_antes_do_desfecho / recusar_a_ultima_ocasiao_encerra + r05-corporativo
`encontro_ligacao` | A | namoro_ponto · cada_resposta_e_quem_liga + r05-corporativo
`encontro_lugar` | A | namoro_lugares · do_lugar_ao_sim + r05-corporativo
`encontro_oferecer` | A | namoro · segundo_encontro_antes_do_desfecho / recusar_a_ultima_ocasiao_encerra + r05-corporativo
`encontro_ponto` | A | namoro_ponto · cada_resposta_e_quem_liga + r05-corporativo
`encontro_repara` | A | namoro_lugares · do_lugar_ao_sim + r05-corporativo
`encontro_responder` | A | namoro · segundo_encontro_antes_do_desfecho / recusar_a_ultima_ocasiao_encerra + r05-corporativo
`encontro_sim` | A | namoro_lugares · do_lugar_ao_sim + r05-corporativo
`namoro_apoio_entrega` | A | namoro · momentos_de_casal / namoro_iniciado_na_semana_7_recebe_apoio
`namoro_bom_dia` | A | namoro · momentos_de_casal / namoro_iniciado_na_semana_7_recebe_apoio
`namoro_brinde` | B | evo_ineditas
`namoro_equipe` | A | namoro · momentos_de_casal / namoro_iniciado_na_semana_7_recebe_apoio
`namoro_fim_de_semana` | A | namoro · momentos_de_casal / namoro_iniciado_na_semana_7_recebe_apoio
`namoro_palmeiras` | B | evo_ineditas
`favor_historia_robo` | A | evo_robo + evo_ladeira · missao_na_ultima_semana + r01-corporativo
`favor_robo_laje` | A | evo_robo + evo_ladeira · missao_na_ultima_semana + r03-saude
`favor_robo_laje_vista` | A | evo_robo + evo_ladeira · missao_na_ultima_semana + r03-saude
`favor_robo_largo` | A | evo_robo + evo_ladeira · missao_na_ultima_semana + r03-saude
`favor_robo_largo_jogo` | A | evo_robo + evo_ladeira · missao_na_ultima_semana + r03-saude
`favor_robo_mural` | A | evo_robo + evo_ladeira · missao_na_ultima_semana + r04-corporativo
`favor_robo_sala` | A | evo_robo + evo_ladeira · missao_na_ultima_semana + r01-corporativo
`favor_robo_sala_jogo` | A | evo_robo + evo_ladeira · missao_na_ultima_semana + r01-saude
`favor_robo_turno` | A | evo_robo + evo_ladeira · missao_na_ultima_semana + r03-saude
`foto_aviso` | A | evo_camera · bloqueios
`foto_mostra_co_dev` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_co_legado` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_co_mentora` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_co_qualidade` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_developer_ai` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_developer_coding` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_developer_management` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_developer_project` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_developer_quality` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_developer_requirements` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_developer_security` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_developer_test` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_joice` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_npc_roommate` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_st_ceo` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_st_estudante` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_st_mentora` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_st_mobile` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_st_qualidade` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_mostra_st_techlead` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_responde_co_dev` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_responde_developer_coding` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_retorno` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`foto_retorno_fim` | A | evo_fotos · cada_pessoa_repara_numa_coisa
`gente_caminho_ademar` | A | evo_gente · prova-gente.labels + r01-saude
`gente_caminho_dora` | A | evo_gente · prova-gente.labels + r01-corporativo
`gente_caminho_iara` | A | evo_gente · prova-gente.labels
`gente_caminho_italo` | A | evo_gente · prova-gente.labels + r03-startup
`gente_caminho_nair` | A | evo_gente · prova-gente.labels
`gente_caminho_nara` | A | evo_gente · prova-gente.labels + r01-startup
`gente_caminho_sergio` | A | evo_gente · prova-gente.labels + r01-corporativo
`convivencia_sergio_placar` | A | evo_gente · prova-gente.labels + r07-saude
`gente_convite` | A | evo_gente · prova-gente.labels + r05-saude
`gente_convite_joice` | A | evo_gente · prova-gente.labels + r05-saude
`gente_jogo_despedida` | A | evo_gente · prova-gente.labels + r04-corporativo
`gente_jogo_lance` | A | evo_gente · prova-gente.labels + r04-corporativo
`gente_jogo_momento` | A | evo_gente · prova-gente.labels + r05-saude
`gente_recado_jogo` | A | evo_gente · prova-gente.labels + r05-saude
`convivencia_academia_turma` | A | evo_gente · prova-gente.labels
`convivencia_ademar_quadro` | A | evo_gente · prova-gente.labels + r06-corporativo
`convivencia_ivo_amendoeira` | A | evo_gente · prova-gente.labels + r03-saude
`convivencia_joana_livro` | A | evo_gente · prova-gente.labels + r04-startup
`convivencia_joana_sessao` | A | evo_gente · prova-gente.labels + r04-startup
`convivencia_nara_janela_1` | A | evo_gente · prova-gente.labels + r06-saude
`convivencia_nara_janela_2` | A | evo_gente · prova-gente.labels
`convivencia_nara_janela_3` | A | evo_gente · prova-gente.labels + r06-saude
`convivencia_nina_titulo` | A | evo_gente · prova-gente.labels + r06-saude
`convivencia_primos_bandejao` | A | evo_gente · prova-gente.labels
`convivencia_sergio_moldura` | A | evo_gente · prova-gente.labels + r01-corporativo
`gente_joana_na_sala` | A | evo_gente · prova-gente.labels
`gente_nara_pedido` | A | evo_gente · prova-gente.labels + r06-saude
`gente_opiniao_ademar` | B | r05-corporativo + evo_ineditas
`gente_opiniao_italo` | B | evo_ineditas
`gente_opiniao_ivo` | A | evo_gente · prova-gente.labels + r02-saude
`gente_opiniao_joana` | B | evo_ineditas
`gente_opiniao_nara` | B | r06-saude + evo_ineditas
`gente_opiniao_nina` | A | evo_gente · prova-gente.labels + r06-saude
`gente_parada` | A | evo_gente · prova-gente.labels + r01-corporativo
`gente_retomada` | A | evo_gente · prova-gente.labels
`convivencia_ademar_padaria` | A | evo_gente · prova-gente.labels + r01-saude
`convivencia_dora_padaria` | A | evo_gente · prova-gente.labels + r01-corporativo
`convivencia_rafa_padaria` | A | evo_gente · prova-gente.labels
`gente_recado_catalogo_duvida` | A | evo_gente · prova-gente.labels
`gente_recado_catalogo_medidas` | A | evo_gente · prova-gente.labels
`gente_recado_ficha` | A | evo_gente · prova-gente.labels
`gente_recado_recebido` | A | evo_gente · prova-gente.labels
`gente_recado_receita_guto` | A | evo_gente · prova-gente.labels + r02-startup
`gente_recado_receita_nair` | A | evo_gente · prova-gente.labels
`gente_recado_zine_nara` | A | evo_gente · prova-gente.labels
`gente_recado_zine_sergio` | A | evo_gente · prova-gente.labels + r07-corporativo
`ladeira_desafio` | A | evo_voltas · brincadeiras / parar / desafios + r03-saude
`ladeira_despedida` | A | evo_voltas · brincadeiras / parar / desafios + r03-saude
`ladeira_encontro_co_solicitante` | A | evo_ladeira · encontro_acontece_uma_vez / pingo_no_pombo + r02-corporativo
`ladeira_encontro_npc_roommate` | A | evo_ladeira · encontro_acontece_uma_vez / pingo_no_pombo
`ladeira_pingo_no_pombo` | A | evo_ladeira · encontro_acontece_uma_vez / pingo_no_pombo + r03-saude
`ladeira_pular` | A | evo_voltas · brincadeiras / parar / desafios + r03-saude
`ladeira_volta_1` | A | evo_voltas · brincadeiras / parar / desafios + r03-saude
`ladeira_volta_2` | A | evo_voltas · brincadeiras / parar / desafios
`ladeira_volta_3` | A | evo_voltas · brincadeiras / parar / desafios
`ladeira_volta_4` | A | evo_voltas · brincadeiras / parar / desafios
`convivencia_ademar_galeria` | B | r06-corporativo + evo_ineditas
`convivencia_aline_galeria` | B | r08-saude + evo_ineditas
`convivencia_aline_orla` | B | r07-startup + evo_ineditas
`convivencia_antonio_cafe` | A | convivencia · rw_cv_encontro + r01-saude
`convivencia_antonio_orla` | A | convivencia · rw_cv_encontro + r01-saude
`convivencia_bento_aterro` | A | convivencia · rw_cv_encontro + r01-corporativo
`convivencia_celia_galeria` | B | r03-saude + evo_ineditas
`convivencia_celina_praca` | A | convivencia · rw_cv_encontro + r01-saude
`convivencia_danilo_cafe_reabertura` | A | convivencia · rw_cv_encontro
`convivencia_dora_feira` | B | r01-corporativo
`convivencia_guto_praca` | A | convivencia · rw_cv_encontro + r08-corporativo
`convivencia_helena_cafe` | B | r02-corporativo
`convivencia_iara_cine` | B | r01-corporativo
`convivencia_italo_cafe` | B | r03-startup + evo_ineditas
`convivencia_ivo_praca` | B | r02-saude
`convivencia_joana_cafe` | B | r03-startup + evo_ineditas
`convivencia_lia_praca` | B | r04-saude + evo_ineditas
`convivencia_nair_galeria` | A | convivencia · rw_cv_encontro + r09-startup
`convivencia_nara_aterro` | A | convivencia · rw_cv_encontro + r01-startup
`convivencia_nina_cafe` | A | convivencia · rw_cv_encontro + r06-saude
`convivencia_nina_cine` | A | convivencia · rw_cv_encontro + r06-saude
`convivencia_rayane_orla` | B | r02-startup
`convivencia_rosangela_praca` | A | cidade_compasso · passeio_da_supervisora + r02-corporativo
`convivencia_sergio_feira` | A | convivencia · rw_cv_encontro + r01-saude
`im_corporativo_mentoria_2` | A | evo_tempo_livre_corporativo · responde + r02-corporativo
`im_corporativo_mentoria_3` | A | evo_tempo_livre_corporativo · responde + r02-corporativo
`im_corporativo_mentoria_4` | A | evo_tempo_livre_corporativo · responde + r02-corporativo
`im_corporativo_mentoria_5` | A | evo_tempo_livre_corporativo · responde + r04-corporativo
`im_corporativo_s1_ajudar_co_dev` | A | evo_tempo_livre_corporativo · responde + r02-corporativo
`im_corporativo_s1_conversar_co_mentora` | A | evo_tempo_livre_corporativo · responde + r02-corporativo
`im_corporativo_s1_conversar_co_supervisora` | A | evo_tempo_livre_corporativo · responde + r01-corporativo
`im_corporativo_s1_descansar_cafe` | B | r03-corporativo
`im_corporativo_s1_descansar_refeitorio` | B | r04-corporativo
`im_corporativo_s1_observar_central` | A | evo_tempo_livre_corporativo · responde + r01-corporativo
`im_corporativo_s2_conversar_co_dev` | A | evo_tempo_livre_corporativo · responde + r01-corporativo
`im_corporativo_s2_conversar_co_mentora` | A | evo_tempo_livre_corporativo · responde + r01-corporativo
`im_corporativo_s2_descansar_aterro` | B | r01-corporativo
`im_corporativo_s2_descansar_refeitorio` | B | r02-corporativo
`im_corporativo_s3_conversar_co_dev` | A | evo_tempo_livre_corporativo · responde + r03-corporativo
`im_corporativo_s3_conversar_co_mentora` | A | evo_tempo_livre_corporativo · responde + r01-corporativo
`im_corporativo_s3_conversar_co_supervisora` | A | evo_tempo_livre_corporativo · responde + r02-corporativo
`im_corporativo_s3_estudar_arquivo` | B | r02-corporativo
`im_corporativo_s3_observar_central` | A | evo_tempo_livre_corporativo · responde + r03-corporativo
`im_corporativo_s4_conversar_co_dev` | A | evo_tempo_livre_corporativo · responde + r04-corporativo
`im_corporativo_s4_conversar_co_mentora` | A | evo_tempo_livre_corporativo · responde + r02-corporativo
`im_corporativo_s4_descansar_refeitorio` | B | r01-corporativo
`im_corporativo_s4_observar_central` | A | evo_tempo_livre_corporativo · responde + r03-corporativo
`im_corporativo_s5_ajudar_co_qualidade` | A | evo_tempo_livre_corporativo · responde + r03-corporativo
`im_corporativo_s5_conversar_co_dev` | A | evo_tempo_livre_corporativo · responde + r01-corporativo
`im_corporativo_s5_conversar_co_legado` | A | evo_tempo_livre_corporativo · responde + r03-corporativo
`im_corporativo_s5_conversar_co_qualidade` | A | evo_tempo_livre_corporativo · responde + r01-corporativo
`im_corporativo_s5_conversar_co_solicitante` | A | evo_tempo_livre_corporativo · responde + r01-corporativo
`im_corporativo_s5_conversar_co_supervisora` | A | evo_tempo_livre_corporativo · responde + r01-corporativo
`im_corporativo_s5_descansar_aterro` | B | r04-corporativo
`im_corporativo_s5_descansar_refeitorio` | B | r03-corporativo
`im_corporativo_s5_estudar_arquivo` | B | r02-corporativo
`im_corporativo_s6_ajudar_co_qualidade` | A | evo_tempo_livre_corporativo · responde + r03-corporativo
`im_corporativo_s6_conversar_co_qualidade` | A | evo_tempo_livre_corporativo · responde + r03-corporativo
`im_corporativo_s6_conversar_co_solicitante` | A | evo_tempo_livre_corporativo · responde + r04-corporativo
`im_corporativo_s6_conversar_co_supervisora` | A | evo_tempo_livre_corporativo · responde + r04-corporativo
`im_corporativo_s6_descansar_aterro` | B | r02-corporativo
`im_corporativo_s6_estudar_arquivo` | B | r03-corporativo
`im_corporativo_s7_ajudar_co_qualidade` | A | evo_tempo_livre_corporativo · responde + r02-corporativo
`im_corporativo_s7_conversar_co_dev` | A | evo_tempo_livre_corporativo · responde + r02-corporativo
`im_corporativo_s7_conversar_co_qualidade` | A | evo_tempo_livre_corporativo · responde + r02-corporativo
`im_corporativo_s7_descansar_aterro` | B | r04-corporativo + evo_ineditas
`im_corporativo_s7_descansar_cafe` | B | r05-corporativo + evo_ineditas
`im_corporativo_s7_descansar_refeitorio` | B | r01-corporativo
`im_corporativo_s7_estudar_arquivo` | B | r01-corporativo
`im_corporativo_s7_observar_central` | A | evo_tempo_livre_corporativo · responde + r03-corporativo
`im_corporativo_s8_conversar_co_dev` | A | evo_tempo_livre_corporativo · responde + r01-corporativo
`im_corporativo_s8_descansar_cafe` | B | r02-corporativo
`im_corporativo_s8_observar_central` | A | evo_tempo_livre_corporativo · responde + r01-corporativo
`im_saude_fio_developer_ai_3` | B | r04-saude + evo_ineditas
`im_saude_fio_developer_management_3` | B | r04-saude + evo_ineditas
`im_saude_fio_developer_project_3` | B | r04-saude + evo_ineditas
`im_saude_fio_developer_quality_3` | B | r04-saude + evo_ineditas
`im_saude_fio_developer_security_3` | B | r04-saude + evo_ineditas
`im_saude_fio_developer_test_2` | B | r02-saude
`im_saude_fio_developer_test_3` | A | gestos_figurinos_retornos · encontro_real + r02-saude
`im_saude_mentoria_2` | A | gestos_figurinos_npcs · encontro_posterior_roupa_de_retorno + r02-saude
`im_saude_mentoria_3` | A | mentoria_saude_sonia + r02-saude
`im_saude_mentoria_4` | B | r02-saude
`im_saude_mentoria_5` | A | gestos_figurinos_npcs · encontro_posterior_roupa_de_retorno + r03-saude
`im_saude_retorno_celia` | A | evo_saude · retorno_na_recepcao + r03-saude
`im_saude_retorno_ivo` | A | evo_saude · retorno_na_recepcao + r02-saude
`im_saude_s1_estudar_sala_reunioes` | B | r01-saude
`im_saude_s2_ajudar_developer_coding` | B | r01-saude
`im_saude_s2_estudar_sala_reunioes` | B | r01-saude
`im_saude_s3_estudar_sala_reunioes` | B | r02-saude
`im_saude_s3_observar_ambulatorio` | B | r02-saude
`im_saude_s4_estudar_sala_reunioes` | B | r02-saude
`im_saude_ajudar_developer_coding` | B | r02-saude
`im_saude_s5_estudar_sala_reunioes` | B | r01-saude
`im_saude_ajudar_developer_security` | B | r02-saude
`im_saude_s6_estudar_sala_reunioes` | B | r02-saude
`im_saude_s6_observar_ambulatorio` | B | r03-saude
`im_saude_s7_ajudar_developer_test` | B | r01-saude
`im_saude_s7_conversar_developer_security` | B | r02-saude
`im_saude_s7_conversar_doutora_1` | B | r01-saude
`im_saude_s7_ensaio` | A | temas_ataque · conversas_opcionais + r02-saude
`im_saude_s8_observar_ambulatorio` | B | r01-saude
`im_startup_mentoria_3` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r03-startup
`im_startup_mentoria_4` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r03-startup
`im_startup_mentoria_5` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r04-startup
`im_startup_retorno_italo` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r03-startup
`im_startup_descansar_cafe` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s1_ajudar_st_mobile` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s1_conversar_st_ceo` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s1_conversar_st_mentora` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s1_conversar_st_mobile` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s2_ajudar_st_techlead` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s2_conversar_st_qualidade` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s2_conversar_st_techlead` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s2_estudar_sala_vidro` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r03-startup
`im_startup_s2_observar_bandejao` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s3_conversar_st_estudante` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s3_conversar_st_mobile` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s3_observar_bandejao` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r03-startup
`im_startup_s4_conversar_st_estudante` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s4_conversar_st_mentora` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s4_conversar_st_qualidade` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s4_observar_bandejao` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r03-startup
`im_startup_s5_ajudar_st_techlead` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r03-startup
`im_startup_s5_conversar_st_qualidade` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s5_estudar_sala_vidro` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s5_observar_bandejao` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s6_ajudar_st_ceo` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r05-startup
`im_startup_s6_ajudar_st_techlead` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r03-startup
`im_startup_s6_conversar_st_estudante` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s6_conversar_st_techlead` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s6_estudar_sala_vidro` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s6_observar_cafe` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s7_ajudar_st_ceo` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r05-startup
`im_startup_s7_ajudar_st_mobile` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r04-startup
`im_startup_s7_conversar_st_ceo` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s7_conversar_st_estudante` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r03-startup
`im_startup_s8_ajudar_st_ceo` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s8_conversar_st_ceo` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s8_conversar_st_estudante` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r03-startup
`im_startup_s8_conversar_st_mentora` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r02-startup
`im_startup_s8_conversar_st_mobile` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s8_conversar_st_qualidade` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s8_conversar_st_techlead` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r01-startup
`im_startup_s8_observar_bandejao` | A | evo_tempo_livre · toda_cena_tem_escolha_e_toda_opcao_volta + r03-startup
`im_corporativo_s5_robo_da_fila` | A | temas_restantes + evo_tempo_livre_corporativo + r01-corporativo
`im_startup_s7_conselho` | A | temas_restantes + evo_tempo_livre + r03-startup
`jogos_papo_partida` | A | jogos_conversas · joice_frescobol_e_depois + r01-startup
`jogos_papo_ingrid` | A | jogos_conversas · papos_uma_vez + r02-corporativo
`jogos_papo_ivo` | A | jogos_conversas · papos_uma_vez + r02-saude
`jogos_papo_joana` | A | jogos_conversas · papos_uma_vez + r03-startup
`jogos_papo_michelle` | A | jogos_conversas · papos_uma_vez + r01-saude
`louca_segunda_corporativo` | A | jogos_conversas · pausa_do_trabalho
`louca_segunda_saude` | A | jogos_conversas · pausa_do_trabalho
`louca_segunda_startup` | A | jogos_conversas · pausa_do_trabalho
`louca_nivel_1` | A | jogos_conversas · cozinha_por_nivel
`louca_nivel_2` | A | jogos_conversas · cozinha_por_nivel
`louca_nivel_3` | A | jogos_conversas · cozinha_por_nivel
`louca_nivel_4` | A | jogos_conversas · cozinha_por_nivel
`louca_nivel_5` | A | jogos_conversas · cozinha_por_nivel
`jogos_papo_davi` | A | jogos_conversas · recados_guardados
`jogos_recado_ivo` | A | jogos_conversas · recados_guardados
`jogos_recado_joana` | A | jogos_conversas · recados_guardados
`joice_semana_6` | A | joice_percurso · oito_encontros_nas_tres_rotas + r01-saude
`joice_tintas` | A | joice_tintas + r04-saude
`joice_tintas_mesa` | A | joice_tintas + r05-corporativo
`ligacao_rafa_s5_subiu` | A | evo_ligacoes · agora_nao_em_todas + r01-corporativo
`mar_joice` | A | evo_mar · mar_teste_joice
`co_16b_contencao` | A | evo_ligacoes_percurso · percurso (ultima) + r01-corporativo
`st_16b_teste_contado` | A | evo_ligacoes_percurso · percurso (ultima) + r01-startup
`ligacao_de_volta` | A | evo_ligacoes · recentes_e_ligar_de_volta + r01-corporativo
`vo_conversa_corporativo_dia` | B | r01-corporativo

## As 74 cenas que só as suítes alcançaram nesta verificação

Uma pessoa pode chegar a todas elas. As partidas automáticas não tentaram cada combinação de escolhas, horários e visitas anteriores. A tabela indica como abrir cada cena. Os nomes das suítes estão na tabela geral.

### Cobertura acrescentada nesta entrega (6)

Cena | Como chegar
--- | ---
`copa_consultar` | Ter feito pelo menos uma etapa da copa. Entrar na mesa do Aterro e consultar o quadro depois da conversa ou do bilhete.
`copa_outra_voz` | Visitar a mesa depois de participar da copa quando a pessoa que daria a notícia está fora. Por exemplo, combinar na semana 3, deixar passar a conferência e voltar na semana 7.
`gente_opiniao_italo` | Na semana 7 da Startup, encontrar os primos no bandejão e pedir a opinião de Ítalo sobre a tela do total do mês.
`gente_opiniao_joana` | Depois de conferir as inscrições da copa, encontrar Joana livre na Startup e pedir sua opinião sobre o aviso.
`namoro_brinde` | Já estar namorando Joice ao encontrá-la no tempo livre da semana 8.
`namoro_palmeiras` | Já estar namorando Joice no passeio da semana 7.

### Cobertura anterior (68)

Cena | Como chegar
--- | ---
`abertura_atalho` | Já ter visto a abertura neste aparelho e escolher “Ir direto ao currículo” na próxima partida.
`convivencia_academia_turma` | Da semana 6 à 8, voltar à academia depois do retorno do favor e de um passeio anterior com Antônio na orla ou no café.
`convivencia_danilo_cafe_reabertura` | Ver Danilo no café antes de haver assunto sobre a copa. Voltar em outro intervalo depois do retorno do favor, com a segunda versão das regras publicada.
`convivencia_nara_janela_2` | Encontrar Nara na galeria na semana 6 ou 7, depois de ter conversado sobre a primeira janela em semana anterior.
`convivencia_primos_bandejao` | Na Startup, conhecer Ítalo e Rayane e, antes da semana 7, ver Ítalo no café ou Rayane na orla. Encontrar os dois livres no bandejão na semana 7.
`convivencia_rafa_padaria` | Procurar Rafa na padaria a partir da semana 4, em um intervalo em que ele não tenha assunto na cozinha nem esteja em outro passeio.
`copa_visita_publica` | Da semana 3 à 8, entrar na mesa da copa e usar o botão de conversa ou de leitura de recados no interior.
`curta_estagio` | No quarto do epílogo, abrir o filme com as lembranças do estágio.
`curta_estagio_escolha` | Ver o filme com pelo menos uma lembrança e chegar à escolha da imagem que vai ficar no quarto.
`empresas_caso` | Concluir pelo menos duas rotas no mesmo aparelho e abrir o caso das empresas no quarto do epílogo.
`empresas_regra_escrever` | Abrir o caso das empresas depois de concluir duas rotas e avançar pela leitura do registro até a redação da regra.
`encontro_adiar` | Ter afinidade suficiente para convidar Joice e escolher “Deixar para outra hora”.
`finais_pose_feliz` | Chegar à despedida da equipe com convite para ficar ou renovação do estágio.
`foto_aviso` | Tentar abrir a câmera pela primeira vez num local com aviso falado de restrição, por exemplo diante da médica com uma ficha protegida.
`foto_mostra_co_dev` | Depois de conhecer Kauã, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu. Escolher uma foto em que essa pessoa não aparece.
`foto_mostra_co_legado` | Depois de conhecer Jorge, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_co_mentora` | Depois de conhecer Valéria, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_co_qualidade` | Depois de conhecer Ingrid, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_developer_ai` | Depois de conhecer Lucas, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_developer_coding` | Depois de conhecer Joseph, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu. Escolher uma foto em que essa pessoa não aparece.
`foto_mostra_developer_management` | Depois de conhecer Robert, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_developer_project` | Depois de conhecer Heitor, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_developer_quality` | Depois de conhecer Daiana, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_developer_requirements` | Depois de conhecer Emily, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_developer_security` | Depois de conhecer Mateus, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_developer_test` | Depois de conhecer César, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_joice` | Depois de conhecer Joice, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu. Escolher uma foto em que essa pessoa não aparece.
`foto_mostra_npc_roommate` | Depois de conhecer Rafa, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu. Escolher uma foto em que essa pessoa não aparece.
`foto_mostra_st_ceo` | Depois de conhecer Vinícius, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_st_estudante` | Depois de conhecer Bia, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_st_mentora` | Depois de conhecer Tainá, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_st_mobile` | Depois de conhecer Davi, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu. Escolher uma foto em que essa pessoa não aparece.
`foto_mostra_st_qualidade` | Depois de conhecer Lorena, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_mostra_st_techlead` | Depois de conhecer Otávio, abrir o álbum na presença dessa pessoa e mostrar uma foto que ela ainda não viu.
`foto_responde_co_dev` | Mostrar uma foto a Kauã e avançar até as opções de resposta.
`foto_responde_developer_coding` | Mostrar uma foto a Joseph e avançar até as opções de resposta.
`foto_retorno` | Abrir uma foto guardada e mostrá-la a uma pessoa já conhecida e presente que ainda não a tenha visto.
`foto_retorno_fim` | Mostrar uma foto permitida a alguém presente e concluir a conversa sobre a imagem.
`gente_caminho_iara` | Depois de conhecer Iara e preparar o varal, passar a pé de dia por Botafogo, Laranjeiras ou Centro, com Iara livre e sem outro encontro de trajeto naquela semana.
`gente_caminho_nair` | Depois de conhecer Nair, passar a pé pelo Centro ou por Laranjeiras em outra semana, com ela livre e sem outro encontro de trajeto naquela semana.
`gente_joana_na_sala` | Na Startup, encontrar Joana no cinema nas semanas 6 a 8 e perguntar “Posso assistir com você?”.
`gente_recado_catalogo_duvida` | Preparar o catálogo e conversar com Joana na Startup ou com Dora nas demais rotas.
`gente_recado_catalogo_medidas` | Ouvir a dúvida de Joana ou Dora sobre o catálogo e depois conversar com Sérgio.
`gente_recado_ficha` | Na Saúde, pedir a opinião de Ivo sobre a ficha, pedir licença para levar a ideia e depois falar com Heitor.
`gente_recado_recebido` | Conferir a copa e concluir o retorno da academia no formato de pedido. Depois, encontrar Danilo.
`gente_recado_receita_nair` | Escolher a receita na feira, ouvir Guto sobre ela e depois encontrar Nair.
`gente_recado_zine_nara` | Ouvir o recado de Sérgio sobre o zine e voltar a falar com Nara.
`gente_retomada` | Depois de um passeio, deixar surgir um novo assunto e procurar a pessoa livre no lugar do último encontro.
`jogos_papo_davi` | Na Startup, entre as semanas 5 e 7, chegar ao fim da semana com espaço para uma mensagem de jogo e sem outro recado de Davi naquela semana.
`jogos_recado_ivo` | Na Saúde, ter o contato de Ivo e visitá-lo na praça antes da semana 5. Deixar espaço para o recado de manhã entre as semanas 5 e 7.
`jogos_recado_joana` | Na Startup, ter o contato de Joana e visitá-la no café antes da semana 5. Deixar espaço para o recado de manhã entre as semanas 5 e 7.
`ladeira_encontro_npc_roommate` | Visitar o largo de dia na semana 6, quando Rafa estiver livre e ainda não tiver aparecido nesse passeio.
`ladeira_volta_2` | Depois do retorno do favor do robô e da primeira volta, ir ao largo com Aline em semana posterior, antes da 8.
`ladeira_volta_3` | Depois da segunda volta, voltar ao largo com Aline em outra semana, ainda antes da 8.
`ladeira_volta_4` | Voltar ao largo com Aline em outra semana depois da terceira visita. Na semana 8 basta ter feito uma volta anterior em outra semana.
`louca_nivel_1` | Jogar Cabe Mais Um até o nível 1. A partir da semana 4, conversar com Rafa na cozinha sobre esse nível.
`louca_nivel_2` | Jogar Cabe Mais Um até o nível 2. A partir da semana 4, conversar com Rafa na cozinha sobre esse nível.
`louca_nivel_3` | Jogar Cabe Mais Um até o nível 3. A partir da semana 5, conversar com Rafa na cozinha sobre esse nível.
`louca_nivel_4` | Jogar Cabe Mais Um até o nível 4. A partir da semana 6, conversar com Rafa na cozinha sobre esse nível. Fazer isso antes da volta do Léo.
`louca_nivel_5` | Jogar Cabe Mais Um até o nível 5. A partir da semana 6, conversar com Rafa na cozinha sobre esse nível. Fazer isso antes da volta do Léo.
`louca_segunda_corporativo` | Já ter jogado Cabe Mais Um e fazer a pausa do trabalho na semana 5 para ouvir Kauã.
`louca_segunda_saude` | Já ter jogado Cabe Mais Um e fazer a pausa do trabalho na semana 5 para ouvir César.
`louca_segunda_startup` | Já ter jogado Cabe Mais Um e fazer a pausa do trabalho na semana 6 para ouvir Davi.
`mar_joice` | A partir da semana 5, ir à orla com Joice no passeio de fotos ou no encontro, sem chuva e antes de ver a cena na areia.
`namoro_apoio_entrega` | Estar namorando Joice na semana 7 ou começar a namorar no encontro dessa semana, antes da entrega.
`namoro_bom_dia` | Chegar ao fim de semana namorando Joice, com espaço para receber o primeiro bom-dia e sem a prioridade do apoio à entrega.
`namoro_equipe` | Chegar a outro fim de semana namorando Joice quando o bom-dia e o apoio à entrega não ocuparem a conversa.
`namoro_fim_de_semana` | Estar namorando Joice ao chegar ao fim de semana sem novo encontro marcado, ou começar o namoro no encontro da semana 7.
