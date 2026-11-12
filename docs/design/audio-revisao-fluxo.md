# Revisão do fluxo e direção de áudio

Revisão de produção de 11/11/2026. Abrange as três rotas, intermissões, Joice, 14 favores, mapa, travessias, objetos e HUD. Esta entrega localiza inserções e produz alternativas. Depois dela, arquivos selecionados foram integrados ao Ren’Py. O estado atual e as lacunas de uso estão em [auditoria de uso e primeira correção](audio-auditoria-uso.md); a tabela histórica abaixo não comprova que todas as suas sugestões foram implementadas.

## Acompanhamento

TodoWrite não está disponível nesta sessão; acompanhamento equivalente:

1. **Concluído:** registrar fontes e reconhecer o fluxo.
2. **Concluído:** cruzar cenas, eventos e falas com o pacote; avaliar continuidade e lacunas.
3. **Concluído:** gerar complementos, alternativas de EQ, gestos curtos e prévia.
4. **Concluído:** fechar mapa e evidências; atualizar âncoras após mudanças paralelas.
5. **Concluído:** conferência final; entrega registrada somente com os arquivos desta revisão na main local.

## Onde consultar e ouvir

- [Mapa de inserções: 595 linhas](audio-insercoes-fluxo.csv): arquivo, linha capturada, label/função, gatilho, condição, áudio, destino proposto e orientação.
- [Resumo do mapa](audio-insercoes-resumo.json) e [fontes por SHA-256](audio-revisao-fontes.json).
- [Plano completo dos 72 complementos](audio-revisao-entrega.json), dividido em [12 gerações](audio-complementos-jobs.json) e [60 derivações](audio-ajustes-mix.json).
- [Conferência de mix e espectro](audio-revisao-mix-resumo.json).
- [Índice de audição](X:/audio-local/producao/requirements-whisper-20261111/revisao-fluxo-20261111/AUDICAO.md).
- [Prévia de transições, 38 segundos](X:/audio-local/producao/requirements-whisper-20261111/revisao-fluxo-20261111/audicao/previa_transicoes.wav).

Pasta dos complementos: `X:\audio-local\producao\requirements-whisper-20261111\revisao-fluxo-20261111`.

As linhas de entrada de cenário e de substituição de `play` antigo são alternativas: não executar ambas. O mapa é uma análise estática, não uma prova de alcance de todos os caminhos. Condições narrativas prevalecem sobre o nome da imagem.

## Fluxo conferido

```mermaid
flowchart TD
    A[Quarto e escritório: abertura comum] --> B{Escolha de rota}
    B --> C[Saúde]
    B --> D[Startup]
    B --> E[Corporativo]
    C --> F[Epílogo comum]
    D --> F
    E --> F
    C <--> G[Intermissões e agenda]
    D <--> G
    E <--> G
    G <--> H[Mapa e deslocamento]
    H <--> I[Joice e favores por etapa]
```

`game/script.rpy` seleciona a rota após a abertura. `scene_1_quarto` salta para `scene_2_escritorio`, que retorna: a chamada comentada da segunda cena não é uma lacuna. `scene_18_2_codificacao_final` tem chamada condicional na cena 18 da Saúde; não é órfã.

O levantamento localizou 150 entradas estáticas de cenário, três dinâmicas, 177 chamadas legadas de música/efeito, quatro candidatos vocais explícitos, 16 pontos centrais e 49 etapas dos 14 favores. Os 26 caminhos literais antigos de áudio existem. Os problemas abaixo são de direção e continuidade.

## Lacunas e correções recomendadas

| Prioridade | Evidência atual | Recomendação |
| --- | --- | --- |
| Alta | `game/data/mapa_cidade.rpy`, `MAPA_MEIOS`: metrô usa ônibus; elevador usa reunião. | Usar o meio real; não prolongar freio de ônibus dentro da sala de destino. |
| Alta | Ambientes e efeitos compartilham `sound`; não há canal próprio de ambiente registrado. | Criar canal de ambiente vinculado ao mixer de efeitos. Cliques e portas não podem cortar o fundo contínuo. |
| Alta | Favores herdam a música de tempo livre; os 16 scripts não selecionam diretamente música/ambiente. | Resolver contexto na entrada real das 49 etapas; não impor um único tema. |
| Alta | `favor_op_fechar` restaura contatos/personagens, mas o jogador permanece no novo POI. | Resolver áudio do local físico atual ao sair da conversa. |
| Alta | Varal começa depois da chuva forte; roda de cineclube não é projeção. | Pós-chuva no abrigo; projetor só em projeção real e autorizada. Prova e projeção pedem pausa musical. |
| Média | `agenda_noite` guarda/restaura faixa, sem escolher tema noturno na entrada. | Selecionar campus noturno e depois a atividade; reserva não significa presença. |
| Média | Três intermissões usam a mesma faixa relaxada de escritório. | Preservar identidade por rota/local; permitir silêncio. |
| Média | Startup encerra música; outras rotas podem chegar tocando ao epílogo, que não seleciona faixa. | Selecionar explicitamente a variação reflexiva no epílogo. Pendência não recebe vitória triunfal. |
| Média | Há `play music` repetido da mesma faixa em cenas consecutivas. | Continuar reprodução quando faixa e contexto não mudam. |
| Média | `im_trajeto_telas` toca transporte apenas com transições visuais habilitadas. | Separar movimento reduzido de áudio habilitado, respeitando preferências. |
| Média | Gestos físicos de mochila/notebook e câmera eram longos para UI. | Usar recortes curtos na interface; preservar os originais para ações narrativas completas. |

Os aliases de escritório são compartilhados. Migrar por contexto/chamada: remapear globalmente para Saúde afetaria outras rotas. `set_volume` ajusta ganho do canal; não é evidência de que o volume do jogador seja ignorado.

A revisão visual paralela acrescentou envelopes de limpeza a quatro favores. As âncoras foram atualizadas para os corpos `_cena`. Em Campus ao Avesso, etapa `evento`, o roteiro muda a imagem para praça, embora o POI ainda seja `campus_sala`: prevalece o ambiente externo. O jardim de Joice usa imagem dinâmica, hora e clima; resolver esse contexto sem miado obrigatório do gato deitado.

## Direção por situação

| Situação | Música e ambiente | Efeitos e condições |
| --- | --- | --- |
| Abertura/casa | Doméstico leve; versão mais quieta à noite. | Despertador, celular, mochila e porta no gesto real. |
| Saúde | `saude_escuta`: esparso e acolhedor; escritório baixo. | Documentos e teclado; sem alarme hospitalar para erro de software. |
| Startup | Eletrônico leve; `startup_apresentacao` na apresentação efetiva. | Aplauso pequeno só onde descrito, sem fanfarra por avanço. |
| Corporativo | Contido; `corporativo_plantao` no trabalho tardio. | Servidor/ar condicionado discretos; telefone quando toca. |
| Campus/noite | Social diurno ou campus noturno. | Conversa ininteligível baixa; estudo mais vazio. |
| Mostra | Campus discreto. | Risada pequena na piada do guarda-chuva; não aplauso genérico. |
| Prova | Estudo na preparação; sem música na prova. | Papel e caneta; sem tique-taque contínuo ou acerto por resposta. |
| Concurso de Joice | Joice; ateliê/Salão do Mercado conforme etapa. | Tecido, bancada e papel; não celebrar resultado antecipadamente. |
| Feira | Feira leve. | Barraca/sacolas, sem multidão cobrindo fala. |
| Jantar | República acolhedora. | Louça/cozinha na ação, não em toda conversa. |
| Cineclube | Foyer ou sala conforme presença. | Roda sem projetor; curta/comentada só com projeção autorizada. |
| Varal | Tema de varal e `after_rain_shelter`. | Pingos residuais, papel/tecido e vento leve após temporal. |
| Campus ao Avesso | Campus na preparação, praça no passeio. | Obturador só em captura autorizada; seleção não tira outra foto. |
| Retratos/jardim de Joice | Joice discreto; exterior conforme hora/clima. | Recusa ou revisão de foto sem disparo de câmera. |
| Portfólio | Galeria/corredor ou bancada. | Folhas/pasta quando manipuladas; sem vernissage permanente. |
| Catálogo | Galeria/balcão/bancada. | Livro/página/digitação conforme material; preservar leitura. |
| Academia | Recepção ou estúdio conforme etapa. | Treino só se realizado; conversar não aciona exercício. |
| Voluntariado | Pontes/plantão ou sala de fazer. | Materiais reais; Rosa/Davi citados por mensagem não ganham voz presencial. |
| Animais | Plantão do Pátio Animal; passeio só se escolhido. | Pingo dormindo não late em loop; Jujuba em foto não late presencialmente. Sem adoção concluída por simples favor. |
| Mapa/travessia | Mapa herda local físico; viagem resolve meio/destino. | Hover opcional baixo; partida/chegada sem jingles sobrepostos. Distinguir escada, rua, ônibus, metrô e elevador. |
| Epílogo | `epilogo_reflexivo`. | Aviso de conquista apenas no resultado real; pendência sem aprovação sonora. |

## Vozes e personagens

O casting cobre os 59 personagens dos dois elencos, inclusive os ainda não integrados. Seis referências escolhidas continuam fixas e distintas: Joice = `st_mentora B`; Emily = `developer_requirements B`; Tainá = `st_mentora A`; Valéria = `co_mentora A`; Jorge = `co_legado B`; Seu Ivo = `saude_npc_ivo A`. As outras 53 identidades foram definidas por direção delegada; três receberam tomada C. As decisões estão em audio-casting-direcao-final.md.

Há quatro candidatos explícitos de “Ah”: Emily na intermissão Saúde s03; Jorge no café co07; Tainá em st04 e st14. Conferir intenção e usar poucos pontos espaçados. Não adicionar “sim” a uma fala ambígua ou risada a um desconforto automaticamente.

Qwen Base atende palavras/interjeições com referência fixa; Chatterbox atende risada/suspiro curto. Histórico, skip, autoavanço e retorno de tela não devem repetir reações indevidamente. Novos candidatos seguem português brasileiro do Rio, carioca discreto, com contraste de timbre/ritmo. As vozes atuais não foram alteradas.

## HUD, objetos e eventos

- Aceitar/concluir favor: substituir os sons genéricos em `favor_aceitar`/`favor_concluir`; não somar outro à HUD. Atualização somente quando `favor_retornar` retorna `True`.
- Contato/item: uma reprodução na mudança real de estado. Favor que dá item não precisa de três confirmações simultâneas.
- Energia: som na perda/recuperação efetiva, nunca no redraw da HUD; evitar alerta ameaçador para variação cotidiana.
- Mochila/notebook: abertura e fechamento reais, por botão, atalho ou Esc. Trocar aba não reabre o aparelho.
- Examinar item: som do material. Papel serve para documento, não para qualquer objeto.
- Mensagem: `notebook_mensagens` é consulta; `notebook_ler_mensagem` marca leitura. Identificar a mudança que disponibiliza a mensagem antes de usar `message_new`.
- Cursor/botão: hover opcional baixo, clique na ativação válida. Botão desabilitado, arrastar ou salvar não recebem quest concluída.

## Mixagem e recursos produzidos

São **72 complementos**, além dos 528 originais: quatro variações musicais por ACE-Step cover, dois ambientes e seis efeitos por Small-SFX, 51 alternativas de EQ (34 ambientes/17 efeitos) e nove gestos curtos derivados. A prévia de audição é separada desse total.

As variações musicais partem das faixas originais com fonte/hash registrados; a continuidade melódica exige escuta. Efeitos: duas tomadas de aplauso pequeno, telefone suave e risada de pequeno grupo. Ambientes: encontro informal de escritório e abrigo após chuva.

As alternativas tratam excesso mensurado abaixo de 30 Hz: passa-altas de 25 Hz em transportes/servidores, 30 Hz em exteriores, 45 Hz em interiores e 60 Hz em tecido/UI, conforme receita. Preservar graves úteis de transporte. Não houve EQ indiscriminada nas músicas nem sobrescrita dos originais/referências vocais.

| Camada | Alvo inicial dos complementos | Uso |
| --- | --- | --- |
| Música calma/escuta/plantão/epílogo | −24 LUFS | Baixa sob leitura/voz. |
| Apresentação Startup | −21 LUFS | Energia maior sem cobrir reação. |
| Ambiente | −28 LUFS | Contínuo discreto. |
| Efeito físico EQ | −22 LUFS quando mensurável | Objeto/distância; pico prevalece. |
| Aplauso/risada/telefone | −24/−24/−23 LUFS | Pontual; liberar próxima fala. |
| UI curta | Ajuste por pico, sem LUFS abaixo de 400 ms | Nove gestos de cerca de 90–160 ms. |

Alvo de arquivo não é volume final de cena. Começar com música em torno de −24 a −28 LUFS e ambiente em −28 a −32 LUFS durante voz. Reduzir aproximadamente 6 dB na música e 3 dB no ambiente, ataque de 150–250 ms e retorno de 500–800 ms. Respeitar mixers do jogador; não reduzir tudo a cada clique.

Mudança de sala: saída de ambiente de 300–600 ms, entrada de 600–1200 ms; música com 1–2 s quando couber. Mesma faixa/contexto continua. Silêncio intencional prevalece. Conferir soma das camadas e sobreposição, não apenas arquivos isolados.

Prévia: escritório/Saúde em 0–12 s; Emily perto de 6 s; ônibus a partir de 10,5 s; abrigo após chuva a partir de 20,5 s; saída final suave. Fades de 1,5 s e redução durante voz. Demonstra mix; não é playthrough nem aprovação artística.

## Ordem de integração no jogo

1. Registrar canal de ambiente no padrão existente, vinculado aos efeitos. Definir um responsável pela seleção de contexto para evitar duplicação.
2. Copiar tomadas aprovadas para os destinos do CSV e registrar aliases na biblioteca existente. Modelos/produção ficam fora do jogo.
3. Migrar `im_trajeto_telas`, `im_deslocar`, `im_mostrar_local` e `agenda_noite`; conferir lugar/hora/retorno de favor. Abrir mapa não é viajar.
4. Migrar cenas por rota/etapa. Aplicar silêncio na prova/projeção, pós-chuva, passeio recusado e seleção explícita no epílogo.
5. Substituir avisos nos helpers de estado; depois sonorizar abertura/fechamento de telas. Getter/redraw não dispara evento.
6. Inserir poucas reações escolhidas; conferir emoção, sotaque e contraste. Usar as 59 referências já definidas no casting delegado.
7. Conferir no Ren’Py as três rotas, noite, retorno ao mapa, favores aceitos/recusados/repetidos, load/rollback, skip/auto, volumes zero e transições reduzidas.

## Verificação e limites

Os 31 testes de ferramentas passaram. A conferência completa encontrou 72 complementos e 528 arquivos originais, sem falhas técnicas. O maior pico estimado dos complementos foi −1,75 dBTP (oversampling 4×); a prévia ficou em −4,54 dBTP. Não há journals de masterização pendentes. Nas 51 alternativas de EQ, a mediana da fração de energia abaixo de 30 Hz caiu de 49,4% para 0,065%, medida por Welch nos masters sem compressão. Essa medida justifica o corte, mas não substitui a escuta do timbre. Continuidade matemática da emenda não garante continuidade musical ou de textura.

As 308 fontes capturadas incluem mudanças locais. O manifesto registra HEAD inicial/reconferido e os hashes alterados em paralelo. As âncoras foram atualizadas para esse estado; alterações futuras podem deslocá-las. Os gatilhos propostos ainda exigem implementação e teste no motor. Timbre, emoção, musicalidade e fidelidade dos sons exigem escuta humana.

A captura das fontes e os scripts de análise desta revisão foram preservados em `revisao-fluxo-20261111/provenance/revisao`, fora do repositório. As 595 âncoras foram reconferidas nessa captura; todos os áudios apontados existem. Não houve mudança nas fontes entre a última reconferência e essa validação.

A remoção de `X:\dev-tmp\Requirements-Whisper\audio-fluxo-revisao` foi recusada pela revisão automática com “blocked by policy”. A pasta temporária foi preservada; não foi tentado outro método de exclusão.

## Atualização do casting completo

O elenco de 59 pessoas tem referências fixadas e 1.534 takes de voz produzidos, com 767 indicações de reação e alternativas. A audioteca reúne 2.017 amostras mais a prévia. Os quatro pontos vocais explícitos do mapa original continuam sendo um piloto de inserção, não uma marcação automática de todas as falas dos novos bancos. A direção completa consta em [audio-casting-direcao-final.md](audio-casting-direcao-final.md).
