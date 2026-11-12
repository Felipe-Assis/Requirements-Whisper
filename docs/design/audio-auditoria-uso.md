# Uso real do áudio e primeira correção

11/11/2026. Revisão motivada pelo teste do autor: som genérico, pouca mudança entre cenas, poucas interjeições e alarme estranho. Três workers revisaram [vozes](audio-auditoria-vozes.md), [música/ambientes](audio-auditoria-ambientes.md) e [efeitos/UI](audio-auditoria-efeitos.md). Esses relatórios descrevem o diagnóstico anterior às correções abaixo.

## Pasta e versão

A integração está em `C:\Users\Felipe\Documents\GitHub\Renpy Projects\Requirements-Whisper`. Esta revisão é `1.7.1-audio`, na main local. A pasta `C:\Users\Felipe\Documents\GitHub\Requirements-Whisper` é outra cópia, versão `1.2-campanha`, e não foi atualizada.

Os ZIPs 1.6.1-audio e 1.7.0-cenas são entregas anteriores. Esta revisão foi testada diretamente no projeto do Ren’Py; não foi gerado outro ZIP neste trabalho.

## Diagnóstico

**A instalação existia, mas o aproveitamento era baixo.** Passar no lint e chegar ao epílogo sem arquivo ausente não demonstrava variedade nem qualidade artística.

- O banco tinha 767 células vocais. A inspeção estática encontrou somente 39 gatilhos em todo o roteiro, alcançando 34 células. Algumas palavras gravadas como “Certo” eram usadas sobre “Entendi/Combinado”.
- A escolha de música dependia sobretudo do fundo. Trabalho, discussão técnica e conversa muitas vezes recebiam o mesmo tema da rota. O contexto guardado de uma subrotina também impedia o tema específico do demo day.
- Havia 73 efeitos e 56 avisos de UI instalados, mas a auditoria identificou ligação estática para somente 17 caminhos de efeitos e 25 de UI. Esses números não incluem cada clique genérico como um evento artístico diferente.
- O alarme gerado tinha 82,4% da energia espectral acima de 6 kHz; a variante 02 chegava a 97,94%. O original tinha pico dominante em 1,951 kHz. Isso fundamenta trocar o candidato agudo, sem afirmar escuta que não ocorreu.

## Correções executadas

- 55 deixas explícitas em `game/data/audio_voice_cues.json`, com personagem, texto, gesto, fonte e motivo. Incluem concordância, percepção, dúvida, risadas e suspiros em momentos específicos. Não há sorteio de emoção por pontuação nem um “Hum” obrigatório por intervalo.
- O reconhecimento genérico de Entendi/Combinado deixa de tocar a palavra Certo. Deixas dirigidas podem usar um gesto de concordância antes da fala, conforme o contexto registrado.
- O intervalo entre gestos passa a ser por pessoa. O canal nativo respeita o avanço do texto e pode substituir a voz anterior; outra pessoa não perde sua reação por uma trava global. O teste cobre duas respostas vocais consecutivas.
- Falantes escritos com nome literal recebem a identidade vocal correspondente quando há nome conhecido. As 59 referências permanecem distintas; a existência da referência não cria nova cena nem nova fala.
- O statement atual restaura a fase da campanha após retornar de um helper. Escritório da Saúde usa tema de trabalho; consulta/entrevista usa escuta; cenas técnicas selecionadas usam estudo. O demo day recebe apresentação pelo fundo real; festa recebe ambiente de encontro.
- Chuva/projetor também reduzem volume durante uma voz. Prova, projeção, roda e abrigo após chuva mantêm as condições de silêncio/ambiente já previstas.
- O alarme gerado foi retirado do runtime. O bip original foi escolhido novamente, com volume relativo 0,55 e parada com fade nas duas cenas. O instalador reproduz essa escolha, registra o hash e mantém os masters gerados fora do jogo.

## Comparação de execução

Mesma estratégia automática `primeira` nas três rotas, com saves separados. As contagens abaixo são solicitações de voz pelo canal nativo registradas no runtime. Não são uma audição humana nem segundos de leitura natural.

| Rota | Gestos antes | Gestos depois | Resultado |
| --- | ---: | ---: | --- |
| Saúde | 5 | 11 | Epílogo, sem erros ou áudio ausente |
| Startup | 5 | 10 | Epílogo, sem erros ou áudio ausente |
| Corporativo | 3 | 10 | Epílogo, sem erros ou áudio ausente |

O polling de `get_playing` registra também caminhos efetivamente ativos por canal, com intervalo do callback periódico. São segundos amostrados numa execução acelerada, não duração exata da escuta do jogador. Eles ajudam a distinguir intenção de seleção e reprodução observada. Exemplos: em Saúde, a amostra se divide entre escuta (22,3 s), escritório (15,8 s) e estudo (10,1 s); antes escuta dominava (32,0 s). Na Startup, o tema cotidiano caiu de 37,6 s para 15,9 s e estudo apareceu com 20,2 s. Tempos absolutos de execuções diferentes não são equivalentes a exposição de uma partida normal.

Evidências comparáveis estão em `docs/validacao/audio-auditoria/{baseline,revisado}`. Dez casos específicos do motor passaram, com 25 asserções. Quatro percursos completos de favores (prova, cineclube, varal e portfólio) passaram, com oito asserções. São 78 testes de regras em Python. Isso não cobre todas as escolhas das 49 etapas nem atesta escuta das 767 células. O lint precisa ser consultado no relatório preservado; avisos de outros testes não equivalem a falha de áudio.

O lint atual do SDK 8.5.3 terminou limpo, sem erros ou avisos. A audioteca abriu no Chromium sem erro JavaScript ou âncora pendente. São 992 arquivos de runtime: 991 correspondem às tomadas da audioteca e um é o alarme original preservado; a geração aguda continua como alternativa de audição, sem selo de instalada. A comparação automática de três rotas foi concluída antes da remoção de uma guarda redundante de voz ativa; não houve supressão por essa guarda nesses percursos. O comportamento de avanço entre duas vozes foi verificado depois num teste específico no motor.

## O que ainda precisa melhorar

Esta é uma primeira correção de aproveitamento, não o encerramento da direção sonora. Dez ou onze gestos num percurso longo ainda são discretos. É necessário continuar marcando momentos expressivos por personagem, incluindo conversas dinâmicas de exploração, em vez de simplesmente tocar todo o banco. Partes do elenco pertencem a outra campanha; outras são pontas com nome literal. Nenhuma contagem de “59 identidades instaladas” comprova presença vocal de 59 pessoas nesta campanha.

Há 87 cenários mapeados, mas esse número não significa 87 músicas ou ambientes perceptivamente diferentes. Continuidade entre salas relacionadas pode ser correta. O problema é manter a mesma combinação também quando atividade, intenção e intensidade mudam.

| Próximo trabalho | Recurso existente a aproveitar | Geração adicional justificada |
| --- | --- | --- |
| Foco técnico da Startup | Estudo, tema Startup e pausas | Variante enxuta do motivo da Startup, diferenciando trabalho da conversa social; ACE-Step com a referência musical já gerada |
| Foco/prazo corporativo | CAB, arquivo, servidores e plantão nos seus lugares | Variante de tensão contida, sem usar alarmes ou dramatização hospitalar; ACE-Step |
| Celebrações e entregas | Ambiente `office_gathering`, aplauso quando motivado, epílogo reflexivo | Celebração contida por rota e resolução de resultado misto; não aplicar fanfarra a entrega incompleta |
| Vozes mais presentes | 767 gestos existentes, mantendo a referência individual | Novas células somente para emoção concreta ausente: inspiração curta, surpresa não lexical ou riso sem humor, com teste semântico; Qwen Base/Chatterbox conforme o gesto |
| UI, quests e documentos | Já existem sons para destino, lugar novo, documento, revisar atividade e entrega | Primeiro ligar ao resultado real da ação, sem tocar em getters/redraw; só produzir novo áudio onde timbre/gesto atual falhar |

Não foi necessário gerar outro lote para as correções desta revisão. A prioridade seguinte de produção é contraste musical por atividade, com audição conjunta de música, ambiente, voz e efeitos. Os sinais e os prompts não permitem afirmar que uma faixa é artisticamente aprovada. O feedback do autor sobre o alarme e a monotonia foi considerado evidência perceptiva concreta nesta revisão.

Após o pedido de mais identidade por prédio e situação, o próximo lote foi detalhado em [Trilhas por lugar e situação](audio-trilhas-lugares-situacoes.md): oito variantes de foco, tensão e celebração, ainda não geradas. Há 36 trilhas prontas; o lote levaria a 44 se aprovado na audição e integrado. A organização combina tema do lugar, variação pela situação e ambiente do cômodo, sem exigir uma composição independente para cada uma das 87 imagens.
