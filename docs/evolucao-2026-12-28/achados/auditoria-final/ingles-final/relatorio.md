# Inglês final · evo/ingles
Orca ctx_6343faf226a0, GPT-6.3-Astra High conforme o despacho. Lotes auxiliares pelo Orca, Astra High. Somente arquivos locais.

- d0e4302d junta os lotes até c7fd9aec sobre 3eaad352. 3ec222fc recebe ed5f538b com as treze escolhas. 852e87e3 traz a main local. Conflitos em onze arquivos de tradução e no teste de abertura. Preservado o português da junção. Trinta e quatro blocos da 2A recuperados pelo inventário.
- Antes, tools.test_localizacao acusou 576 originais desatualizados e a pausa scene_1_quarto_a20cefa7 ainda ativa no mapa. O esqueleto isolado detectou 480 IDs sem par após a junção inicial, mais 121 com o texto alterado. A segunda coleta incluiu 13 escolhas novas. A suíte do Papo esperava uma frase fixa que o jogo já trocou por perguntas de cada contato.
- ad724531 corrige 117 formatos presentes nos 39 arquivos da lista de costura. A pergunta restante não existe mais. Zero chamadas diretas de _() seguidas de .format(). linhas_citadas.py --corrige sem mudança nos índices.
- 2ffbd4d61 integra telas, documentos e Papo. Os lotes auxiliares papo, dados, logica e telas entregaram 10.749 IDs. A verificação das strings agora distingue o colchete literal [[ da interpolação. A prova incremental passou com 6.625 blocos e 14.513 strings. Naquele ponto, o teste do mapa ainda apontava os IDs em tradução.
- 7adc1102f recebe db82d6938. b93e5bed2 conclui as cenas, as chamadas e o arquivo histórico. 8c2f2de03 recebe 4ce6f52e6. b82c71b41 ajusta Nara e Jorge e preserva no Papo os apelidos SOMBRA BOA, NO DOBRO e TIA NEIDE que aparecem no placar. 908f9741b marca e traduz os dois lançamentos de lanche do GranaGo. 1c4be04f08154018938922d15291d67619140346 recebe a main local f5e24c967 antes da conferência final. A última junção 3127bc0ab recebe 2efdbf4f7. A entrega 97b74a314af62e5b57f07b97a8c9c51a7cc27acb traduz a resposta do Sérgio sobre a luminária em favor_historia_catalogo_0d508657 e preserva a anterior, 5a1de41b, no histórico.
- Nenhum ID antigo introduzido no português. A fala da Bia usa st_05_entrevista_247e6a9c. Os quatro IDs de ligações e os dois de Nara e Jorge estão no inventário final. O mapa preserva o histórico de scene_1_quarto_a20cefa7, que era uma pausa e saiu do roteiro. 24 IDs com o mesmo texto e um único destino foram ligados de novo (religados.json). Os outros 462 blocos sem destino permanecem em archived_translations de docs/validacao/recuperacao-ingles-local.json, com CRLF e indentação de dois espaços.
- A lista arquivos.txt traz o escopo de jogo, recuperação e teste em relação a 2efdbf4f7. Sem mudança de layout, voz, saves ou da redação em português.

## Cobertura e repetição

- 100% dos blocos e das chaves do jogo coletados pelo SDK, descontados testes e common do motor. O motor exportou 11.135 originais. Fora de tests/ há 10.357 e todos têm tradução. A comparação dos textos de ids-finais.json com os originais dos blocos ativos deu zero diferenças, faltas ou órfãos (confere_final.py, diferencas-finais.json). Das 16.493 chaves coletadas do jogo, zero faltantes. Há 16.909 entradas no total, incluindo strings do motor e dinâmicas. A contagem mede a coleta e não garante toda combinação dinâmica nem toda tela em todas as resoluções.
- prova.log registra zero problemas no prova.py da 2A com prova-fonte.json e inventario.json. Das 109 chaves adicionais, 63 vêm de screens, 37 de continuidade_ui, 5 de common e 4 de scene_18. Dois textos com colchete literal foram conferidos pelo teste de marcadores do repositório, pois a heurística antiga do inventário os lia como interpolação. auditoria.log aponta três literais visuais sem tradução necessária (fx, portal.universiidade e PINGO). literais-nao-coletados.json, pendentes.tsv e erros.json sem pendências.
- Para repetir o levantamento a partir da raiz desta branch, execute no PowerShell

    $f = 'X:/dev-tmp/requirements-whisper/evolucao/ingles-final'
    python -X utf8 "$f/religar.py" "$f/fonte3"

  Sem --apply, o comando atualiza os inventários externos. Com --apply, recompõe os arquivos desta entrega a partir do esqueleto, dos lotes TSV, das entradas anteriores e de revisao.json. Antes de reaplicar depois de mudanças novas, preservar as revisões novas e obter outro esqueleto em cópia isolada. fonte3 parte da segunda coleta do SDK, atualizada com os seis IDs da junção, as duas chaves de lanche e a fala de Sérgio. O inventário final do motor confere os IDs. Nenhuma extração sobre o repositório.

## Validação

- tools.test_localizacao passou nos 12 casos (test-local.log e test-sergio.log). Os outros 86 módulos em python.json e py/ rodaram em paralelo, com reexecuções isoladas para destinos de saída e test_convivencia. 80 passaram. Houve dois skips nos módulos test_build_itch_web e test_cgs. Nos seis módulos restantes só houve FileNotFoundError de documentos ausentes da cópia enxuta. Nenhuma falha de asserção. git diff --check limpo no escopo.
- Ren’Py 8.5.3 em cópia isolada, fila vez.sh, timeout, pasta de saves própria e bloqueio de game/saves. lint.log sem diagnósticos. As linhas NativeCommandError dos logs são o PowerShell registrando avisos da fila em stderr. O resultado é o do processo e do resumo de cada suíte.
- piloto.log em b93e5bed2 com 61 casos, 100 asserções, zero falhas. suite.py agrupa localizacao e traducao_abertura, casos de idioma de outras 11 suítes, voz de cena e Papo desligada em inglês, robô no desktop e variante pequena, candidatura, cozinha e três conversas. As 43 capturas ficam em caps/piloto. Sem corte aparente nas confirmações jobs_*_maior e nas conversas chat_*_maior das três rotas, nem nas amostras do robô, documento, tópicos e checklist. A fala “Partida de teste.” sob os papéis da cozinha vem do cenário de teste em game/tests/evo_abertura.rpy. A tela de registro em caps/final/rastro_ingles_maior.png mostra Snack nas duas linhas e controles legíveis.
- A primeira rodada adicional em final.log passou no rastro e falhou em inventario_final por NameError da compreensão de lista dentro de python hide do próprio teste temporário. ingles_conferencia.rpy foi corrigido com iteração explícita, sem modificar o jogo.

- No SHA 97b74a314, reteste.log passou nos dois casos, incluindo o inventário do motor, os sete IDs atualizados e o rastro do GranaGo. lint-sergio.log limpo, código 0. prova-motor.log confirma zero problemas com --motor ids-finais.json. A fila devolveu 75 duas vezes antes de abrir o jogo. Nenhuma execução do motor excedeu o tempo.

## Encaixes para a coordenação

- Rodar na cópia completa os módulos de tools/ que precisam de docs/arte, docs/catalogo ou docs/validacao. São test_catalog_preservation, test_catalogo_extras_manifest, test_harmonizacao, test_interiores_integracao, test_revisao_rayane_italo e test_varal_serie. tools/test_full_catalog.py reservado à coordenação pelo despacho e não executado aqui.
- A coordenação junta evo/ingles, confere a versão integrada e mantém os registros de operação. Nenhuma pendência conhecida de tradução no escopo coletado. Sem push nem instalação.


## Limpeza bloqueada em 01/01/2027

A política de execução recusou o comando PowerShell de limpeza antes de iniciar, com a indicação “blocked by policy”. Não houve nova tentativa. Os processos terminaram, os caminhos abaixo não continham pontos de reanálise e conferi que permaneceram no disco. A coordenação deve revisar e remover somente estes descartáveis ao integrar.

- X:\dev-tmp\requirements-whisper\evolucao\ingles-final\projeto (cópia de teste de 2.373.489.558 bytes)
- X:\dev-tmp\requirements-whisper\evolucao\ingles-final\saves (29.032.043 bytes de testes)
- X:\dev-tmp\requirements-whisper\evolucao\ingles-final\esqueleto (pasta sem arquivos)
- X:\dev-tmp\requirements-whisper\evolucao\ingles-final\__pycache__
- X:\dev-tmp\requirements-whisper\evolucao\ingles-final\previa.jpg

Permanecem como evidência da entrega os inventários, lotes, ferramentas, capturas e logs nesta pasta. A branch e o worktree estão sob responsabilidade da coordenação até a integração. Git limpo, sem uso de Docker. Espaço livre medido às 04h17, 45,44 GiB no X e 68,22 GiB no C.
