# Voz, rodada 8

29/12/2026. O dono preferiu a **H** nas 17 falas e respondeu "Quase". Pediu mais força nas palavras de impacto ("Égua"), nas perguntas, nas exclamações e nos conectivos ("né", "hum"). Disse também que Michelle e Nathalia ficaram parecidas demais e que nenhuma voz da Vó serviu, porque tem de soar idosa.

Tudo foi gerado no computador, sem serviço pago e sem imitar ninguém. **A coordenação não ouve áudio.** O que está aqui são medidas e serve para comparar versões; quem aprova é o dono.

## Ênfase

O que foi testado, oito tomadas por variante:

| Tentativa | Resultado |
|---|---|
| `<\|style:shouting\|>` só no trecho de impacto, com ponto de exclamação | Funcionou. A voz sobe e continua sendo da mesma pessoa |
| `<\|prosody:pitch_high\|>` no trecho de impacto | A voz deixa de parecer a da pessoa. Fora |
| Emoção de surpresa ou dúvida no trecho do "né?" e da pergunta | Funcionou. O final sobe |
| Alongar letras ("Éééégua", "Huuum") | O modelo erra a palavra nas oito. Fora |

**Regra para gravar:** cada fala é dividida em trechos, e cada trecho repete o grupo inteiro de marcas, porque um grupo novo apaga o anterior. Os tipos estão em `ferramentas/falas8.py`: fala, fala rápida, impacto, pergunta ou apoio, grave.

São duas versões. **J** é a tomada mais equilibrada. **K** é outra tomada, a que mais realça o que foi pedido, com 2,5 dB a mais no trecho de impacto.

| Medida | H | J | K |
|---|---|---|---|
| Quanto a voz sobe no impacto (s1, s2, t3, t5, c3) | 4,6 semitons | 8,6 | 8,5 |
| Quanto o impacto fica mais forte que o resto | 1,0 dB | 1,8 | 3,3 |
| Quanto a voz sobe no "né?" final (t4, c3) | 2,0 semitons | 2,3 | 3,2 |
| Variação da entonação, todas as falas menos as da Michelle | 4,2 semitons | 4,6 | 4,8 |

O "Fechado!" do Edson (c5) ficou fora da primeira linha: a medida de altura erra nele, que é uma palavra só. O transcritor entendeu todas as falas. As poucas diferenças são de escrita ("para" e "pra", "VPN").

**Limite:** nas falas das ligações, que partem da gravação neutra do elenco, Rafa, Vinícius e César se afastam mais da referência quando falam com emoção (semelhança de 0,78 a 0,93). Vale ouvir se continuam sendo eles.

## Michelle e Nathalia

Semelhança medida entre as falas prontas das duas (média dos quatro pares, na entrevista):

| Versão | Michelle | Semelhança com a Nathalia | Tom da Michelle |
|---|---|---|---|
| H | Como era | 89% | 182 e 187 Hz |
| J | A mesma voz, dirigida para o grave | 86% | 170 e 184 Hz |
| K | Voz nova, criada por descrição | **70%** | 187 e 192 Hz |

A Nathalia fala entre 200 e 246 Hz. Dirigir para o grave quase não separa as duas, porque o timbre continua o mesmo. **Recomendação: a voz nova** (`referencias/michelle_nova.wav`): mulher de uns 50 anos, grave, firme e calma, como pede a ficha dela. O programa estima 42 anos na primeira fala e 32 na segunda, que é curta.

## Idade

Um modelo público que estima idade pela voz ([audeering](https://huggingface.co/audeering/wav2vec2-large-robust-24-ft-age-gender), licença só para uso não comercial) foi usado para comparar candidatas. Ele não prova idade.

**A Vó.** As três vozes recusadas soavam como 27, 40 e 45 anos, e a terceira parecia masculina. Trinta candidatas foram criadas por descrição no VoxCPM2: seis descrições, cinco tentativas cada. Ficaram as que soavam mais velhas, femininas e com as palavras certas. O Higgs usou cada uma como referência.

| Voz | Áudio do mamoeiro | Ligação, com filtro de telefone | Referência |
|---|---|---|---|
| Primeira | 63 | 56 | `referencias/vo_1.wav` |
| Segunda | 64 | 60 | `referencias/vo_2.wav` |
| Terceira | 61 | 54 | `referencias/vo_3.wav` |

**O resto do elenco mais velho soa jovem.** Dona Nair, 32; Neusa, 29; Dora, 29; Celina, 27; Jorge, que está para se aposentar, 36. Para o Jorge há um teste na ligação do bolso: `qa` é a voz de hoje (34 anos na estimativa) e `qb`, uma voz criada por descrição, com mais idade (52; `referencias/jorge_mais_velho.wav`). Se o dono aprovar, as outras seguem o mesmo caminho.

## Para gravar o jogo inteiro

1. Fechar os textos (H10 e H13).
2. Medir idade e semelhança entre **todas** as vozes do elenco antes de gravar em volume. Pares acima de 0,85 pedem ajuste.
3. Dividir cada fala em trechos com o tipo certo. Um agente propõe, outro confere uma amostra por pessoa.
4. Gerar seis tomadas ou mais por fala, medir e escolher pelo mesmo critério de `ferramentas/monta8.py`.
5. O dono ouve uma cena por rota antes do lote seguinte.

São cerca de 91.500 palavras, de 9 a 10 horas de áudio pela conta da coordenação (160 palavras por minuto).

## Fontes

[Marcas do Higgs](https://docs.boson.ai/models/higgs-tts/tags), [página do modelo](https://huggingface.co/bosonai/higgs-tts-3-4b), [receitas do VoxCPM2](https://voxcpm.readthedocs.io/en/latest/cookbook.html), [idade na voz](https://pubs.asha.org/doi/10.1044/2019_JSLHR-19-00099), [o que separa uma voz da outra](https://pmc.ncbi.nlm.nih.gov/articles/PMC5839701). A licença do Higgs é para pesquisa e uso sem fim comercial, com crédito visível à Boson AI. A revisão do modelo está fixada em `ferramentas/hig8.py`.

## Refazer

`falas8.py` grava a fila, `hig8.py` gera, `mede8.py` mede, `semelhanca.py` compara duas vozes, `monta8.py` escolhe e monta, `voz8.py` escreve a parte da página. As vozes novas vêm de `vo_desenho.py`, `michelle_desenho.py` e `jorge_desenho.py`. Higgs e VoxCPM2 não cabem juntos na placa de 16 GB.
