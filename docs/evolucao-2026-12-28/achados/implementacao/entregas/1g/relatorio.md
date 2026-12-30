# 1G · P07 e P08

Orca ctx_ee248bc3d951, gpt-6.3-astra high solicitado e configurado. Branch evo/1g, base 834d1438. Sem texto ou ID novo.

[17 pares](pares.json) · [Medições](medidas.json) · [Encaixes](encaixes.patch) · [GranaGo](granago.jpg) · [Foto](foto.jpg)

Os 29 OGG estéreo a 48 kHz duram 8 s cada. São montagens dos sons locais do jogo, com posições e ganhos de fundo comuns por cena e a redução habitual durante a voz. As opções compartilham o trecho de hoje. Diferença abaixo de 0,001 dB nos 400 ms iniciais de cada par, pico máximo estimado de −2,17 dBTP após decodificar. Falta escuta humana.

## Por que a R12 pareceu abafada

A vibração proposta já chegava praticamente sem sinal acima de 4 kHz (−150 contra −53 dBFS no original), e o Enter e o clique do cordão tinham cerca de 10 e 7 dB a menos nessa faixa. A normalização por montagem levantou o fundo da vibração curta em até 5,29 dB na comparação, enquanto essas fontes já estavam a 48 kHz e a diferença acima de 4 kHz entre a reconstrução e o OGG da R12 ficou em até 1,2 dB nas janelas conferidas.

## Prontos para a coordenação

- **P07, 7f14f04d.** Em game/scripts/mechanics/oficina_trocado.rpy o papel de 492 ms substitui o clique só ao reinserir uma linha. Um único papel após excluir AL-18 e recuperar R$ 100, clique normal ao desfazer edição. A imagem compara fases6 e a bancada da base com Ações primeiro para o teste. As colunas e a aparência permanecem as da base, sob responsabilidade da 1D. WAV idêntico ao aprovado, +70.972 bytes, Wyzowl CC0-1.0.
- **P08, c5bf8b32.** Cinco game/audio/local/voice/*/suspiro.wav, −38.868 bytes. Mesmas tomadas brutas de Kauã, Júlio, paciente e Dona Célia, e a 02 de Malu. Fontes em ponto flutuante, corte de sobras, atenuação suave das pausas das quatro tomadas fracas e rampas curtas. De −68,83…−65 para −28,31…−25,16 dBFS RMS, a 1,5 dB da mediana das outras reações de cada pessoa. Bordas de 20 ms em −54,8 dBFS ou menos. Conferir ruído durante o gesto. Só Kauã tem deixa explícita para o suspiro. As outras montagens simulam a reação, inclusive Júlio, sem fala localizada na base. Origem, hashes e licenças em game/data/audio_local.json.

## Aguardar escolha do dono

**P07, 46ddbce9.** Quatro recortes em game/audio/local/sfx/ (+779.516 bytes), manifesto, volume opcional em game/logic/audio_local.rpy e um disparo em game/scripts/mechanics/jogo_foto.rpy. Aplicar junto de encaixes.patch só após escuta. Reconciliar com a 1C, que detém o roteiro. Nenhuma mudança nos índices de voz ou efeitos.

- De 4,43 s para 475 ms de vibração sem filtro, com fim no avanço. O patch testa B. Para A, B e C usar 0,5, 0,708 e 1,0 em rw_audio_sfx("cell_vibration_message", ...). Com resolução de 8.192 amostras, na mesma janela de 1 a 1,475 s, em mono, a margem sobre o fundo de 1.200 a 1.550 Hz é de 4,7 / 7,7 / 10,7 dB na festa e 20,4 / 23,4 / 26,4 dB na Saúde. De 52 a 66 Hz fica pelo menos 17,2 dB acima. O nome conserva a proteção contra aviso duplo. Mensagens de scene_10, scene_14, s04 da Saúde e co_14. Ligações preservadas.
- Em scene_1_quarto, teclado a partir de 861 ms da gravação, na entrada da frase. Avançar troca o teclado pela confirmação. A usa message_send.wav, B usa ui_confirm.wav na chave candidatura_enviada. O patch testa A. Busca de vagas intacta.
- Em scene_14, sai só a camada extra no canal sound. Obturador de 2,83 s para 134 ms na escolha da foto, cabo de 4,37 s para 168 ms só em lamp_jogada de game/logic/jogos_ludicos.rpy. O despacho cobre som. Clarão, foco e identificação visual da foto em P09 permanecem pendentes.

## Prova

Ren'Py 8.5.3 em cópia exclusiva com o patch, lint limpo. Passaram 11 casos audio_local, 19 audio_reacoes, 10 dispositivos, 24 oficina_trocado e 2 focais temporários de clique, arquivos, aviso duplo simulado, cabo, digitação e foto. A primeira sonda consultou o texto do botão, que não guarda o som. A sonda final registrou as chamadas de reprodução. Python passou em 87 testes test_audio*.py e 49 de tools/audio. git apply --check e git diff --check limpos. Cópia de jogo removida. A política automática bloqueou a limpeza de X:\dev-tmp\requirements-whisper\evolucao\1g (4.268.833 bytes, 24 arquivos auxiliares). Coordenação avisada para revisar em 30/12/2026.