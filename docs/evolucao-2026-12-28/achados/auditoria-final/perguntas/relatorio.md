# As frases de quem joga no Papo

Branch `evo/perguntas`, já junta com `evo/junta` `1e1973ac`. Sem push. Modelo: Claude Opus 5.6, esforço high. Revisão: GPT-6.3-Astra, high.

**O que mudou.** As 454 conversas do Papo têm abertura, continuação e despedida novas. Antes, 407 abriam com pergunta; agora são 55. A saída fixa, igual em todas, virou 182 despedidas, e nenhum contato tem duas seguidas com "Preciso ir" ou "Tenho que ir". Os sete aceites de convite de jogo também foram reescritos. IDs, condições, pontos e liberações continuam iguais.

**Revisão.** Entraram as três tabelas do Papo e os três convites. Mudei o texto sugerido quando a resposta ficava solta ou repetia a da pessoa (Michelle, Nathalia, Jorge, Valéria, Joice e Rafa) e ampliei de três para cinco as despedidas dos colegas e da Joice, porque trocar só a frase deixava o rodízio curto.

**Tamanho.** 21.596 → 28.237 palavras (+30,8%). Por percurso, nos 908: quem continua, 16.872 → 22.626 (+34,1%); quem encerra, 13.996 → 18.846 (+34,7%). Nenhum percurso ficou menor. `tools/test_chat_roteiro.py` agora confere isso contra `tools/chat_percursos.json` e acusa o caso antigo do Rafa (33 contra 40).

**Provas**
- Texto final: lint limpo, `chat_roteiro` 14, `chat_contextual` 9, `evo_conversas` 7, `jogos_conversas` 65, `evo_curtir` 3 e três casos dos convites em `evo_mensagens`, sem falha. Rodaram com a base anterior mais o meu texto. Na árvore `1ac2ff1f` inteira rodaram só o lint e o `chat_roteiro` (14), também certos.
- Antes das correções da revisão, na junção `a41bd5d8`: `evo_celular` 114, `evo_mensagens` 55, `evo_papo_audio` 7 e `chat_presenca` 4, sem falha. Não repeti esse percurso longo, a pedido da coordenação.
- Python em `1ac2ff1f`: 79 módulos certos. Sete falham só por arquivo pesado de `docs` ausente nesta cópia: `test_catalog_preservation`, `test_catalogo_extras_manifest`, `test_harmonizacao`, `test_interiores_integracao`, `test_localizacao`, `test_revisao_rayane_italo`, `test_varal_serie`. `test_full_catalog` não rodou, por regra.
- Fotos: oito contatos, nos dois tamanhos de letra. Olhei as do texto maior e tudo cabe (`folha_final_maior_12.png` e `folha_final_maior_3.png`). A maior frase de quem joga caiu de 131 para 108 caracteres.

**Voz.** Nenhuma frase com áudio publicado mudou, nada a regravar. Os dois áudios do Papo (`papo_sa_s4_foto_2` e `papo_st_s4_foto`) são falas das cenas.

**Arquivos do jogo.** `game/data/chat_roteiros.rpy`, `game/data/recados_semanais.rpy`, `game/tests/chat_roteiro.rpy`, `game/tests/evo_mensagens.rpy`, `tools/test_chat_roteiro.py`, `tools/chat_percursos.json`.
**Commits.** `0d2f7a1b`, `afe8ff54`, `2653d4fe`, `f6e745ae`, `5adb457c` e as junções (última `1ac2ff1f`).

**Para outras frentes**
- Inglês: `textos-para-ingles.tsv`, 1.760 textos. `antes-depois.tsv` tem todas as trocas.
- Menus de cena com o mesmo defeito: `menus-estranhos.md`, com linhas conferidas em `1e1973ac`. Não apliquei nenhum. A tabela da revisão (`rev-perguntas/relatorio.md`) tem preferência onde divergir, mas as linhas dela são de antes dos cortes de cena.
- Testes `resposta_a_joice` e `parada_resumo` gravam várias fotos com o mesmo nome e falham sem `--overwrite-screenshots`. O defeito é anterior a esta frente.

**Sobra.** Cópia de teste e saves apagados. Ficam nesta pasta os scripts, logs e capturas, que a coordenação pode apagar depois da junção.
