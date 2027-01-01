# Guia visual: preparo da atualização final

Branch `evo/perguntas`. Modelo: Claude Opus 5.6, esforço alto; quatro subagentes do mesmo modelo propuseram textos, e eu revisei e apliquei.

**Estado**: pronto para juntar em `8764be41`, com a `evo/junta` até `78b92024`. Falta só `evo/ar-ladeira` entrar; as fotos ficam para a versão final.

Commits: `0f472e59` (textos, entradas, clipes e fotos), `bf9f1acb` (dois objetos), `dba3f73b` (quadro da senha), `fd3aa717` (idioma), `c6c62726` (prints antigos e três clipes) e `2eac8f8e` (Aterro, luz e lugares em movimento).

## O que mudou no texto

- Todas as citações do guia foram comparadas com o roteiro por `tools/guia/citacoes.py`. Hoje ela acusa **0** escolhas, **0** trechos e **0** falas de print desatualizados. Antes: 41 escolhas e 222 falas de print.
- Revisão dos textos: 20 trechos da GranaGo, 11 do Corporativo, 48 da Saúde, 9 dos favores, 2 da abertura, 2 do final e 1 do movimento.
- `aplica_falas.py`: as duas frases de energia citadas lá foram atualizadas.
- `mundo.json` veio do jogo de hoje (padaria, favor do robô, Vó, ilustrações novas), com o nome de Rafa no lugar do nome interno.

## O que entrou

- **Atividades (18)**: encontros pelo caminho; celular por dentro; recados; ligações; câmera e álbum; aplicativos da cidade; produtos das três empresas; espiar as outras vagas; joguinhos; ser o robô; brincadeiras da ladeira; jogar na Copa; teste animado; palavra que se explica; imagem da semana; Preferências com "Só o texto"; vozes; jogar em português ou inglês (10.357 falas nos dois idiomas, vozes só em português).
- **Favor** O robô sou eu. **Joice**: o vestido na areia.
- **Somados a entradas que já existiam**: Papo e curtidas, mesa do notebook, frases guardadas, exceção de um registro, Onde eu parei, Carregar e Salvar, duas bancadas, mapa no celular, comparação das vagas, curta e mural do final, bilhete dias depois e o caso da Bia.
- **Cidade**: padaria no mapa e o largo da Rua da Ladeira dentro de Pontes (19 lugares).
- **Elenco**: Vó, Yasmin e Samuel (50 pessoas).
- **O que se move**: chegada com letreiro, sinais, janeiro apagado pela onda, a tarde no largo, o Aterro com mar, barca e bondinho, e a luz e a sombra das pessoas.

## O que saiu, e por quê

O quadro da regra da senha (`corporativo-co_16b_incidente-6`) foi refeito com a pergunta atual, a pedido da coordenação: imagem, miniatura, fatos e a frase lida no `guia.html`. Conferi a imagem. É a única foto publicada agora.

Nenhuma entrada, nenhum quadro e nenhum clipe saiu: comparei os ids e a ordem dos quadros antes e depois.

- Saiu um objeto: o "Cartão de consulta do Compasso" (`artifacts/co_farol_consulta`). O jogo não usa mais essa arte; a cena mostra o cartão montado na hora.
- Um objeto foi trocado: o expositor vazio de Nara pela banca das gravuras, que é a que aparece hoje.
- As frases trocadas citavam falas ou fatos que mudaram no roteiro.

## Fotos da versão final

São 165 prints avulsos, além das campanhas, dos favores e dos clipes. Rode na raiz, depois de juntar a ladeira, nesta ordem:

```bash
cd <worktree com a versão final e com docs/catalogo no disco>
export PYTHONUTF8=1 VEZ_ESPERA=1500
python tools/guia/citacoes.py
python tools/guia/capturar.py --saida X:/dev-tmp/requirements-whisper/guia-visual-final --paralelos 2 --limite 14400 --vez X:/dev-tmp/requirements-whisper/evolucao/vez.sh
python tools/guia/suites.py --capturas X:/dev-tmp/requirements-whisper/guia-visual-final --paralelos 2 --limite 7200 --vez X:/dev-tmp/requirements-whisper/evolucao/vez.sh
python tools/guia/recasar.py --capturas X:/dev-tmp/requirements-whisper/guia-visual-final --folha X:/dev-tmp/requirements-whisper/guia-visual-final/recasar   # olhe as folhas antes de seguir
python tools/guia/recasar.py --capturas X:/dev-tmp/requirements-whisper/guia-visual-final --folha X:/dev-tmp/requirements-whisper/guia-visual-final/recasar --grava
python tools/guia/montar.py --capturas X:/dev-tmp/requirements-whisper/guia-visual-final
python tools/guia/filmar.py --saida X:/dev-tmp/requirements-whisper/guia-visual-final-clipes --ffmpeg <ffmpeg.exe> --vez X:/dev-tmp/requirements-whisper/evolucao/vez.sh
python tools/guia/montar.py
python tools/guia/montar.py --check
```

- `suites.py` não repete a suíte que já entregou todos os prints e diz o nome dos que faltaram.
- `filmar.py` agora dá erro quando o clipe sai parado. O limite de tempo inclui a espera na fila. `<ffmpeg.exe>`: não há ffmpeg no PATH. No ensaio usei `C:/Program Files/DownloadHelper CoApp/ffmpeg.exe`.
- Não remonte a página antes das fotos: na abertura, o celular passou a vir antes do notebook, e as imagens antigas ficariam trocadas.
- Olhe as folhas de `recasar` antes de montar: os quadros das campanhas mudam de número a cada captura.
- Nove prints que ainda vinham de capturas antigas do catálogo (quarto, portal, registros, agenda, cineclube, aula, prova e formulário da Copa) passaram a sair das suítes; sem isso ficariam com a letra antiga.
- Os clipes novos são `movimento-cidade-5`, `movimento-rostos-3`, `movimento-lugares-1` a `movimento-lugares-4`.

Cada print vai para `X:/dev-tmp/requirements-whisper/guia-visual-final/suites/<nome>.png`:

| Suíte | Prints |
|---|---|
| `guia_fotos` | `quarto_contraplano`, `sair_confirmar`, `ladeira_largo`, `idioma_ingles` |
| `temas_restantes` | `cartaz_2_inicio`, `cartaz_3_montado`, `cartaz_5_cozinha`, `celular_2_vinicius`, `celular_3_davi_ve_tudo`, `celular_5_pronto`, `fio_3_tapada`, `fio_6_ligado`, `fio_8_resumo`, `momento_1_mangas`, `momento_2_rafa`, `momento_3_pudim_b`, `momento_5_aviso` |
| `temas_ataque` | `porta_1_ordem` |
| `pagina_joice` | `pagina_bilhetes`, `pagina_olhos`, `pagina_sombra` |
| `abertura_joice` | `joice_abertura` |
| `namoro::convite_pelo_celular` | `nm_chat_marcado`, `nm_chat_pode`, `nm_convite` |
| `namoro::celular_de_quem_namora` | `nm_contatos` |
| `namoro::momentos_de_casal` | `nm_casal_saude_bom_dia`, `nm_casal_saude_rafa` |
| `namoro_lugares::do_lugar_ao_sim` | `nm_atividade_orla`, `nm_onibus_orla`, `nm_deixa_orla`, `nm_ligacao_menu_orla`, `nm_onibus`, `nm_beijo` |
| `joice_tintas::mistura_com_o_mouse_e_responde` | `ti_cor_maior`, `ti_mensagem`, `ti_tigela`, `ti_tigela_maior` |
| `looks_do_encontro::da_chegada_ao_beijo` | `lk_lembranca_amarelo`, `lk_lembranca_azul`, `lk_lembranca_marrom`, `lk_lembranca_preto`, `lk_lembranca_rosa`, `lk_lembranca_vermelho` |
| `finais_telas::desfecho_e_quadros` | `fin_saude_cheio_1`, `fin_saude_cheio_2`, `fin_saude_cheio_3`, `fin_saude_cheio_4`, `fin_saude_cheio_6`, `fin_saude_cheio_album`, `fin_saude_cheio_cena` |
| `jogos_convivencia` | `joice-1-convite-True`, `joice-3-apagao`, `joice-4-vela`, `joice-5-desenho`, `lanterna-1-comeco-False`, `lanterna-3-fosforos-False`, `tapa-1-comeco-False`, `tapa-3-bilhete-False`, `tapa-7-fim-False` |
| `jogos_ludicos` | `lampada_2_testa`, `lampada_3_achou`, `lampada_7_fim`, `sombra_10_ademar`, `sombra_1_abre`, `sombra_8_banca_pronta` |
| `dispositivos_capturas::abertura` | `portal_lista`, `vagas_comparar` |
| `evo_notebook::paginas_nas_tres_rotas_com_texto_maior` | `notebook_registros` |
| `inspecao_integracao::objetos_do_quarto` | `quarto_notebook`, `quarto_celular` |
| `catalogo_interacoes_capturas::agenda_reserva_sem_presenca` | `agenda_disponivel` |
| `catalogo_extras_capturas::universidade_aula_saude` | `universidade_interacao_saude` |
| `catalogo_extras_capturas::campeonato_formulario` | `campeonato_formulario_entrada` |
| `catalogo_extras_capturas::cinema_sessao_completa` | `cinema_quadro_primeiro` |
| `catalogo_extras_capturas::prova_questoes` | `prova_questao_1_entrada` |
| `evo_final::joice_no_banco_da_praca` | `final_joice_2` |
| `evo_final::j04_caso_inteiro` | `final_bia` |
| `evo_final.noite::h05_do_filme_ao_coracao` | `final_curta`, `final_mural` |
| `evo_final.noite::h08_caneca_e_bilhete` | `final_bilhete` |
| `evo_final.noite::j14_dias_depois` | `final_mesa` |
| `evo_partidas` | `salvos_automaticos`, `partida_parei`, `partida_carregar`, `partida_salvar` |
| `evo_preferencias::paginas_cabem_sem_rolagem` | `prefs_texto`, `prefs_som`, `prefs_imagem` |
| `evo_telas::palavra_abre_guarda_e_nao_avanca` | `palavra_fala`, `palavra_aberta` |
| `evo_caixa` | `so_texto` |
| `evo_celular::inicio_capturas` | `celular_inicio`, `celular_arrumar`, `celular_avisos` |
| `evo_celular::papel_de_parede_e_save` | `celular_papel` |
| `evo_celular::papo_e_contatos` | `celular_papo` |
| `evo_celular::primeira_conversa` | `celular_assunto` |
| `evo_celular::agenda_e_notas` | `celular_agenda`, `celular_notas` |
| `evo_celular::mapa_no_trabalho` | `celular_mapa` |
| `evo_curtir::teclado_e_dois_aparelhos` | `celular_curtir` |
| `evo_mensagens::foto_da_camera_no_papo` | `celular_foto` |
| `evo_mensagens::ler_agora` | `recado_aviso`, `recado_conversa` |
| `evo_ligacoes::vo_no_papo` | `recado_vo` |
| `evo_ligacoes::atender_em_todas` | `ligacao_toca`, `ligacao_faixa` |
| `evo_ligacoes::recentes_e_ligar_de_volta` | `ligacao_recentes` |
| `evo_ligacoes::cozinha_granago` | `vaga_granago` |
| `evo_ligacoes::cozinha_startup` | `vaga_byebyefumo`, `vaga_compasso` |
| `evo_notebook::mesa_abre_primeiro_e_reabre_onde_estava` | `notebook_mesa` |
| `evo_notebook::frases_guardadas_com_nota` | `notebook_palavras` |
| `evo_notebook::excecao_so_aparece_depois_de_encontrada` | `notebook_excecao` |
| `evo_camera::salvar_voltar_e_recomecar` | `camera_visor`, `camera_legenda` |
| `evo_camera::limite` | `camera_album` |
| `evo_camera::app` | `camera_mostrar` |
| `evo_aplicativos::copa_no_celular` | `app_copa` |
| `evo_aplicativos::contas_no_celular_lanca_valor` | `app_contas` |
| `evo_aplicativos::portal_do_aluno` | `app_portal` |
| `evo_aplicativos::joice_nas_quatro_fases` | `app_joice` |
| `evo_aplicativos::tocador_por_musica` | `app_tocador` |
| `evo_aplicativos::wiki_cresce_com_a_historia` | `app_wiki` |
| `evo_produtos_capturas::doze` | `produto_granago`, `produto_byebyefumo`, `produto_compasso` |
| `evo_produtos_capturas::outras` | `produto_sgc` |
| `evo_jogos_capturas_frescobol` | `jogo_app`, `jogo_frescobol`, `jogo_recordes` |
| `evo_jogos_capturas_pombo` | `jogo_pombo` |
| `evo_jogos_capturas_louca` | `jogo_louca` |
| `evo_robo::capturas` | `robo_sala`, `robo_escolhe`, `robo_largo`, `robo_fim` |
| `evo_voltas::brincadeiras` | `ladeira_tres`, `ladeira_placar`, `ladeira_pombo` |
| `evo_ladeira::capturas` | `favor_robo_sala`, `favor_robo_largo`, `favor_robo_janela`, `favor_robo_laje`, `favor_robo_pingo`, `favor_robo_mural` |
| `evo_gente::encontro_novo` | `encontro_ademar`, `encontro_rafa` |
| `evo_gente::caminho_cena` | `encontro_caminho` |
| `evo_gente::pedido` | `sabado_pedido` |
| `evo_gente::placar` | `sabado_placar` |
| `evo_gente::jogo_com_movimento` | `sabado_bola`, `sabado_cartao` |
| `evo_mar::vestido` | `areia_menu`, `areia_onda` |
| `evo_bancadas.compasso::regua_e_convite` | `bancada_limite` |
| `evo_bancadas.granago::versao_anterior_mostra_a_perda_na_abertura` | `bancada_exclusao` |
| `teste_animado` | `teste_palpite`, `teste_mostra`, `teste_fazer`, `teste_decide` |
| `voz_cena::opcoes` | `voz_som` |
| `voz_cena::corte_e_mixagem` | `voz_fala` |
| `ultima_imagem::cartao` | `semana_imagem` |

## Texto que depende da ladeira

`evo/abertos` e `evo/luz-gente` já entraram na versão conjunta, e os clipes e textos delas estão no guia. De `evo/ar-ladeira` não falta texto: o clipe do largo já mostra vento nas folhas, no varal e na pipa. Só as fotos e o clipe da ladeira têm de ser tirados depois dela.

## Como foi conferido

- `citacoes.py`: 0 pendências, repetido depois da última junção.
- `montar.py`, numa cópia, com prints falsos do tamanho certo: 691 prints entram, e a página monta com os seis clipes novos. Vi no navegador o mapa, o elenco e as seções novas.
- Ids e títulos comparados com `83092f41`: nenhum saiu, 28 entraram.
- `tools.test_aplica_falas` passa. Não rodei o lint: não mudei nenhum arquivo de `game/`.
- **Ensaio das fotos**: rodei 30 das 77 suítes, só para provar o comando, e joguei as imagens fora. As que ajustei ou converti passaram. As demais não foram abertas agora: se um print faltar, `suites.py` diz o nome, e basta repetir o comando.
- **Ensaio dos clipes**: gravei os seis novos e olhei folhas com quadros do começo ao fim, com medida do que se mexe nos três de lugares.

O ensaio achou três defeitos que iriam para a versão final:

| Defeito | Correção |
|---|---|
| Os clipes do largo e do Aterro saíam parados: o jogo para os lugares vivos quando há tela aberta, e o gravador abria duas | As telas do gravador não contam mais |
| O letreiro do Instituto não gravava, e Mateus aparecia no quarto | Cada clipe abre no lugar certo |
| O print do quarto falhava, e avisos cobriam cenas da ladeira | Espera fixa; avisos desligados nessas suítes |

Os outros clipes de lugares vivos também podiam sair parados. A correção vale para todos na gravação final.

**Sobras**: apaguei as cópias do jogo, os ensaios e as folhas, e conferi. Ficam nesta pasta o relatório, `fotos.tsv` (os 165 prints, com a suíte e o arquivo de origem) e `propostas/`.


## Dúvidas para quem conferir as fotos

- **Corporativo**: no quadro 01079 de co_16, o cartão pode depender do que a pessoa testou. Se mostrar outro estado, use: "Na homologação, o cartão do 48213, com linha do tempo, atendente e botão de reabrir." O anexo de perfis (semanas 5, 7 e 8) não é citado.
- **Saúde**: horas de scene_4 quadro 1 e scene_9 quadro 4.
- **GranaGo**: o texto segue o caminho de quem acerta; o suco do bandejão (st_08) e a fila (st_17) são do tempo livre. A frase de ajuda e o café no túnel (st_18) não são citados.
- **Preferências do jogo**: ainda mostram "English (parcial)" e "As três rotas ainda não foram revisadas em inglês." (`game/scripts/mechanics/menus.rpy:196-198`). O guia diz que os textos em inglês estão completos. É texto do jogo; não mexi.
- **Número 10.357**: contei os blocos de tradução de fala. Se entrar fala nova antes da versão final, atualize em `atividades.json`, `atividade-idioma`.
- `docs/guia/perguntas-e-respostas.csv` ainda traz a pergunta antiga da senha. Não é do guia visual e não mexi.
