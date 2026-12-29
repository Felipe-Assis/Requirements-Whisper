# Voz, rodada 9

29/12/2026. O dono ouviu a rodada 8 e disse três coisas: o Edson e o Vinícius ao telefone pareciam mudar de pessoa, a Michelle nova soava humilde e pouco profissional, e os mais velhos precisam soar mais velhos. Pediu o blueprint, para gerar falas novas com as mesmas vozes, e depois pediu para conferir se as descrições das vozes batem com a documentação dos personagens.

Tudo foi gerado neste computador, sem custo e sem imitar ninguém. **A coordenação não ouve áudio.** Os números servem para comparar versões; quem aprova é o dono.

## Por que o timbre mudava

Na rodada 8, cada fala partia de outra gravação da mesma pessoa: a do elenco numa, uma tomada aprovada na outra. O Higgs copia a referência que recebe, inclusive o que ela tem de diferente. Duas referências dão duas vozes parecidas, não uma.

**Agora cada pessoa tem uma gravação só, a matriz.** Toda fala parte dela. O programa gera seis tomadas, recusa a que se afasta da matriz ou troca palavras e guarda um recibo. O passo a passo está em [vozes/blueprint](../../vozes/blueprint/README.md).

Semelhança entre falas da mesma pessoa, de 0 a 1. Média dos pares; entre parênteses, o pior par.

| Pessoa | Rodada 8 | Rodada 9 |
|---|---|---|
| Nathalia | 0,945 (0,945) | 0,956 (0,956) |
| Bia | 0,889 (0,883) | 0,901 (0,893) |
| Vinícius, na sala | 0,895 (0,888) | 0,934 (0,923) |
| Rosângela | 0,922 (0,903) | 0,925 (0,909) |
| Edson | 0,905 (0,905) | 0,945 (0,945) |
| Vinícius, sala e telefone | 0,841 (0,775) | 0,908 (0,865) |

Na linha da sala e telefone, a fala da sala passa antes pelo mesmo filtro da ligação. Sem isso a medida compara o filtro, não a voz.

**Só a matriz única não bastou.** Na primeira geração, as duas falas do Edson ficaram em 0,896, sem ganho. O "Fechado!" pedia euforia (`elation`), e em quatro das seis tomadas a voz subia para longe dele. Com graça (`amusement`), foi a 0,945. A regra que ficou: a emoção muda o quanto a pessoa se anima, não quem ela é. Se quase todas as tomadas são recusadas, a direção está errada.

Foram 53 falas de amostra. O conferente recusou quatro na primeira vez: uma era diferença de escrita do transcritor ("para os" e "pros") e três eram surpresa demais. Uma ficou abaixo do limite: "Sete? Como assim, sete?", da Lia, com 0,854 para um mínimo de 0,87, depois de 54 tomadas. Está na página assim, com aviso; na gravação final ela seria recusada, e o conserto é mudar o texto ou a voz da Lia. "Eu chamaria de teste", do Danilo, é curta demais para medir e precisa de ouvido.

**Recriar funciona.** Três falas (`c3`, `v1` e `s1`) geradas de novo, em outra execução, saíram idênticas byte a byte.

## As descrições batiam com os personagens?

Não todas. Sete das vozes que eu tinha descrito inventavam coisas que a história não diz, e foram refeitas a partir da ficha e geradas de novo.

| Pessoa | O que eu tinha pedido | O que a documentação diz |
|---|---|---|
| Dora | professora de artes aposentada, voz fina e trêmula | organiza a mostra; prática e firme |
| Celina | voz muito grave e enfumaçada, relaxada | projeta o filme; clara, precisa, humor discreto |
| Seu Ivo | resmungão, ex-fumante | fala com pausas, graça mansa, ternura; teve recaída |
| Dona Célia | idade trocada | 62 anos; perguntas curtas, ironia, firmeza |
| Danilo | tenor rápido | grave, frases curtas |
| Renato | médio-grave e calmo | médio-agudo, seco e rápido |
| Tomás | baixo profundo | médio, conciliador |

Depois, outra execução do GPT-6.2-Sol conferiu as 69 fichas com o roteiro, os votos e as fichas de arte: [auditoria-vozes.md](auditoria-vozes.md). Ela achou 38 erros em 31 pessoas. O que foi feito:

- **Corrigido na documentação:** Vinícius é de Campinas em todos os documentos que valem (dois ainda pediam sotaque carioca); Emily é médio-aguda e Guto é médio-grave, como nas vozes escolhidas; Kauã tem 24 anos, pela conta da própria fala; o gênero de quatro figurantes; e o sotaque da Dona Nair ganhou fonte.
- **Corrigido nas falas:** "Égua!" virou um trecho separado, para o impacto ficar só na palavra; a Vó deixou de soar contente ao contar a cobrança dobrada; a Lia pede com firmeza, não com carinho.
- **Mantido de propósito:** a raiva da Nathalia ao falar da falha, porque o dono já aprovou a fala assim.
- **Não mudou:** `docs/catalogo/audio-data.js` é o registro do casting de novembro. Ele credita uma voz do Antônio a "Malu" e pede sotaque carioca ao Vinícius. Vale como história, não como instrução.

**O que manda em quê:** os fatos estão em [personagens.md](../../../personagens.md); como a voz deve soar, nas [fichas](fichas-de-voz.md); qual gravação usar, no `elenco.json` do blueprint. Se discordarem, vale o primeiro. A idade escrita numa descrição de voz é ajuste de som e não entra na história.

## Vozes mais velhas

Cinco sementes por descrição no VoxCPM2, medidas e comparadas com quem divide cena. O Higgs rejuvenesce a referência, então cada matriz teve mais tomadas e ficou a mais velha entre as fiéis. A idade é a [estimativa de um programa](https://huggingface.co/audeering/wav2vec2-large-robust-24-ft-age-gender) e só serve para comparar.

| Pessoa | Voz do casting | Agora |
|---|---|---|
| Dona Nair | 32 | 50 |
| Neusa | 29 | 44 |
| Dora | 29 | 53 |
| Celina | 27 | 42 |
| Jorge | 36 | 52 |
| Seu Ademar | não medida aqui | 47 |
| Seu Ivo | não medida aqui | 63 |
| Dona Célia | não medida aqui | 44 |
| Otávio | não medida aqui | 45 |
| Vó | não medida aqui | 67 |

Todas subiram, mas Celina, Neusa, Dona Célia e Otávio ainda soam perto dos 45. Valéria tem 46 anos na ficha e soa como 30: é a voz do casting, que eu não troquei sem perguntar.

## Michelle

A primeira opção é a voz que o dono preferiu, agora com calma e firmeza no lugar da queixa. A segunda foi criada como médica e pesquisadora experiente.

| Opção | Idade estimada | Semelhança com a Nathalia |
|---|---|---|
| Primeira, mais calma | 40 | 0,715 |
| Segunda | 51 | 0,807 |

A primeira se separa mais da Nathalia; a segunda soa mais velha.

## Vozes parecidas

O Higgs aproxima as vozes femininas jovens. Medindo as matrizes de quem divide cena, 24 pares passam de 0,85, quase todos de mulheres jovens. Os maiores são Tainá e Valéria (0,946), Valéria e Ingrid (0,918), Bia e Rayane (0,913), Joseph e Mateus (0,901), Daiana e Dra. Nathalia (0,900), Tainá e Bia (0,897). A lista completa está em `ferramentas/pares9.json`. O ouvido do dono decide. Se duas se confundirem, o conserto é criar uma voz nova por descrição para uma delas.

## Quem ainda não tem matriz

**Cinquenta pessoas têm.** Faltam 19 figurantes, com 49 falas ao todo: pacientes, atendentes, visitantes e solicitantes que aparecem uma ou poucas vezes. Entram no começo da etapa de voz. Antes, falta saber se algum deles é a mesma pessoa em duas cenas; as fichas tratam cada um como uma pessoa diferente.

## Limites

- Medida não prova emoção, sotaque nem que a pessoa pareça de verdade.
- Fala curta e filtro de telefone derrubam a semelhança medida. Compare ligação com ligação.
- O Higgs Audio v3 é para pesquisa e uso sem fim comercial, com crédito visível à Boson AI.

Fontes: [marcas do Higgs](https://docs.boson.ai/models/higgs-tts/tags), [modelo](https://huggingface.co/bosonai/higgs-tts-3-4b), [guia do VoxCPM](https://voxcpm.readthedocs.io/en/latest/cookbook.html).
