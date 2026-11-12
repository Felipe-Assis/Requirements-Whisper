# Transições de música no Ren'Py

O canal `music` recebe a faixa nova e continua sendo a referência para
`get_playing()`, `get_pos()`, saves, agenda e comandos legados `stop music`.
Uma segunda faixa temporária, `rw_music_tail`, reproduz o trecho final da
faixa anterior, no mesmo mixer `music`. As preferências de volume, mute e
autovoicing do motor também se aplicam a esse canal.

## Integração

O diretor de áudio usa três funções de `game/logic/audio_crossfade.rpy`:

```python
rw_audio_music_play(music, transition=transition)
rw_audio_music_volume(gain * .44 if speaking else gain,
                      delay=.18 if speaking else .6)
rw_audio_music_stop(fadeout=.6)
```

`rw_audio_music_volume` atualiza ambos os canais. O duck de voz atua no
volume secundário; a saída da cauda usa o fadeout nativo de reprodução,
portanto a atualização de volume não substitui sua curva de encerramento.
Chamadas para ambientes e efeitos continuam usando seus próprios canais.

Não há substituição de funções do motor. Os `play music` já existentes
continuam válidos. Uma parada ou troca legada é percebida pela fila lógica
de `music` e limpa a cauda na próxima interação ou callback periódico.
Esse intervalo curto existe; para parar os dois canais na mesma chamada,
use `rw_audio_music_stop` nos pontos controlados pelo diretor.

## Sobreposição e limites

Para uma faixa simples, tocando em posição conhecida, o helper cria
`<from posição to posição+transição>anterior.ogg`, sem loop. Agenda esse
trecho e a nova música em canais separados, sem barreira de sincronização;
chama `renpy.music.pump()`; então pede o fadeout da cauda. O fade-in da
nova faixa e o fadeout da anterior ocorrem durante o mesmo intervalo.

`pump()` é necessário: `play` seguido diretamente de `stop` cancela a
entrada ainda não processada. A própria documentação pública apresenta
`play`, `pump`, `stop` como a forma de iniciar uma faixa e só então
aplicar seu fadeout. A cauda não fica apenas numa fila que será apagada.

Os dois `play` usam `synchro_start=False`: a sincronização do motor também
espera os fadeouts de outros canais. Na execução pelo SDK 8.5.3, com
ambientes ainda em transição, essa barreira mantinha a cauda pendente mesmo
após `pump`; o `stop` seguinte a removia antes de sua posição avançar.
O início sem essa barreira permite que o mesmo pump inicie ambos os canais,
sem esperar os ambientes. Não há garantia de alinhamento entre amostras.

Reabrir a mesma faixa lógica não reinicia sua posição nem sua transição.
Uma troca durante outra transição encerra a cauda anterior e usa a
transição sequencial nativa. Isso evita copiar uma música ainda em
fade-in como se já estivesse no volume completo e limita o uso a dois
canais; não há acúmulo de caudas.

A posição é uma leitura aproximada do decodificador. A cauda é reaberta
e pode começar alguns milissegundos antes ou depois do ponto audível
anterior. O carregamento, o seek e os buffers também afetam esse encontro.
Trata-se de sobreposição real de duas reproduções, sem promessa de
continuidade de fase ou de reprodução sem lacunas.

O helper reduz a transição ao tempo restante da faixa, com margem de
50 ms, para a cauda não atravessar o fim e reiniciar o trecho incorreto
na fronteira do loop. Se restarem menos de 60 ms úteis, usa a transição
sequencial. Especificadores de reprodução parcial na faixa anterior,
posição indisponível, duração desconhecida, canal pausado, skip e rollback
também usam essa alternativa. Nenhum offset é inventado nesses casos.
Mute pode tornar `get_pos()` indisponível; ambos os canais respeitam o mixer
mesmo quando ele está em zero.

O canal da cauda não tem loop. O SDK não o reconstrói a partir dos saves
como uma música contínua. O callback após carregar um save o encerra;
callbacks de interação e periódicos também o limpam ao entrar no menu,
durante skip/rollback, após uma troca/parada legada ou quando o intervalo
terminar. A nova música continua sujeita à restauração normal do motor.

## Fontes e verificação

Foi lido o SDK local **8.5.3**, em
`C:/Program Files (x86)/renpy-8.5.3-sdk/renpy/audio/`:

- `music.py`: `play`, `stop`, `get_pos`, `get_duration`, `get_loop`,
  `set_volume` e `pump`.
- `audio.py`: `split_filename`, `periodic`, `dequeue`, `fadeout`,
  `interact`, `pump` e `rollback`.

A [documentação pública de áudio](https://www.renpy.org/doc/html/audio.html)
consultada identifica-se como **8.5.4**. Ela descreve canais, trechos,
início sincronizado e volumes. A [documentação de `pump`](https://www.renpy.org/doc/html/audio.html#renpy.music.pump)
descreve o cancelamento e a sequência usada aqui. A implementação foi
conferida nas fontes locais 8.5.3, sem pressupor igualdade entre versões.

`python tools/test_audio_crossfade.py` verifica o contrato com um simulador
de filas: sobreposição, ordem do pump, preservação do canal canônico,
mesma faixa, duck nos dois canais, mute sem posição, limite de loop,
trechos parciais, pausas, mudanças rápidas, skip, rollback, load e menu.
O simulador não mede o áudio nem comprova qualidade sonora; lint e
execução pelo SDK, além de escuta/captura do mixer, são verificações
separadas de integração.

O caso `audio_direction::mesclagem_real_e_encerramento_da_cauda`, executado
no SDK **8.5.3.26051504**, aguarda uma posição real na faixa de origem,
verifica as duas faixas com posições avançando durante a transição e
confirma que a cauda termina. `get_playing()` sozinho não bastava para
preparar o teste: ele também pode devolver o nome de uma faixa enfileirada
que ainda não iniciou. Essa verificação observa a execução do mixer;
não substitui a escuta para julgar a qualidade da passagem.
