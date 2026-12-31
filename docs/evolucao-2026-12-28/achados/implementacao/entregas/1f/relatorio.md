# Sinais de personagem após a 1C e o Encaixe

O [mapa](mapa.json) já incorpora as 77 falas alteradas pela 1C. Os sinais e testes de cena estão ativos. Para conferir o índice, execute `py -3 -B docs/evolucao-2026-12-28/achados/implementacao/entregas/1f/aplicar.py` na raiz do projeto. O comando deve terminar sem indicar alterações.

O [patch dos testes](encaixe-testes.patch) agora contém **apenas o que depende da 2A**. Depois de juntar o celular e a 1F, confira com `git apply --check` e aplique o patch. Ele migra o teste de retratos para `chat_sinal`, troca `reflexao` por `pensamento` no teste de dispositivos e retira a conversão temporária de nomes do celular anterior. Rode `evo_emotes` e `dispositivos_emote` na versão conjunta.

## Histórico da revisão anterior à junção

GPT-6.3-Astra High pedido e confirmado pelo Orca. A base da 1F é `1352bf50`. Integrei a `main` local de `c22293fa` na `evo/1f` em `854adf90` antes dos ajustes. A ativação conjunta ainda depende da 1C, do Encaixe e do celular.

- O [mapa](mapa.json) tem 89 falas de cena e três respostas do celular. Conferi as trocas de desenho nos IDs 22, 32, 33, 43, 63, 65, 80, 86, 87 e 89 contra a lista da revisão. No 41 a lâmpada permanece sem anúncio em voz. Há 27 anúncios. Os textos de acessibilidade incluem “Faz uma pausa” e “Fica sob tensão”. Conferi o conteúdo lido pelo motor, sem sintetizar áudio.
- Nas capturas do momento 16, a nuvem de Tainá fica inteira à direita da plaquinha de releitura. As lâmpadas de Daiana (4) e Ingrid (22) ficam livres da folha. Conferi os três enquadramentos com texto padrão e maior. A folha entra na conta de obstáculos, e o motor procura espaço lateral quando ela está aberta.
- As nove artes de `game/images/evolucao/jogabilidade/emotes/` continuam idênticas às da R12. O motor reforça o contorno de tensão em cerca de 1,3 px ou 1,5 px, conforme o tamanho. Nas duas capturas do bandejão de dia, a diferença RGB em relação à entrega anterior se limitou ao símbolo. Mantive os tamanhos de 112 e 130 px, a opção sem movimento e a duração.
- Em `game/scripts/mechanics/reacoes_visuais.rpy`, o sinal de uma fala em `tl/` usa o arquivo e a linha originais que o Ren’Py recupera do ID com `renpy.get_translation_info()`. A fala em português mantém a busca por arquivo e texto. Troquei uma frase de Emily por inglês apenas na cópia e confirmei a interrogação. Preservar os IDs traduzidos e reaplicar o índice depois de mover falas.

## Entrega e provas

Os arquivos de entrega estão em `docs/evolucao-2026-12-28/achados/implementacao/entregas/1f/` e em `X:\dev-tmp\requirements-whisper\evolucao\provas\1f\`. A segunda pasta também guarda `revisao\comparacao.html` com as capturas novas, `revisao\evo_emotes\` com os PNGs e a comparação anterior com a R12 em `comparacao.html` e `medidas.json`.

Ren’Py 8.5.3 via `vez.sh`, em cópia exclusiva sem saves do jogador, com perfil separado por execução. A cópia recebeu o mapa, a versão anterior do patch dos testes, os três valores simulados do chat e o ajuste de inicialização para ignorar Shift externo. O primeiro ensaio da Saúde usava a bancada da cena anterior. Corrigi a montagem para o quadro visto na hora da releitura. A montagem central de Ingrid no teste antigo expôs um segundo caso. Se a folha ocupa os dois lados, o sinal agora pode aparecer acima dela.

Lint limpo. Passaram `evo_emotes` (28 casos e 139 asserções) e `emotes_personagens` (27 e 120). Só falhou o caso de medidas da suíte separada `evo_emotes_encaixe`, com as poses indicadas abaixo. A pasta `revisao` guarda 42 capturas e os resumos `resultado.txt` em cada subpasta.

O [teste do aplicador](test_aplicar.py) passou nos três casos. A falha simulada tanto na gravação do segundo temporário quanto na segunda substituição preservou os dois originais. O [aplicador](aplicar.py) prepara os arquivos no mesmo volume antes de trocar e restaura o primeiro se a segunda troca falhar. Erros de conferência identificam o arquivo e a fala ausente, duplicada ou excedente. Em cópia da 1C de `d71202ca`, conferi a lista de 77 textos, a aplicação e uma segunda execução sem mudanças. Também passaram os cinco testes de `tools.test_emotes` na cópia da 1F e `git apply --check` do patch na branch.

## Para a junção

1. Com a 1C estabilizada, atualizar a lista por ID se houver novas mudanças. Os textos originais no mapa foram preservados. Na raiz do projeto, executar o comando abaixo. Ele confere ID, arquivo, texto anterior, roteiro e índice. Com o resultado conferido, repetir com `--aplicar` para gravar `game/data/emotes.json` e `game/data/emotes_cenas.json`. Os testes de cena agora localizam a fala pelo ID do momento e pela origem atualizada, sem trechos fixos da 1C.

   ```powershell
   py -3 -B X:/dev-tmp/requirements-whisper/evolucao/provas/1f/aplicar.py --textos-1c X:/dev-tmp/requirements-whisper/evolucao/provas/rev-1f/textos-1c.json
   ```

2. No celular, ajustar as apresentações de `CHAT_EMOTES_ROTEIRO` em `chat_screen.rpy` para `developer_requirements → exclamacao`, `st_mentora → gota` e `st_mobile → exclamacao`. Os três ícones medem 56 px. Nenhuma alteração nos roteiros do chat ou nos JSON ativos da branch.
3. Aplicar `encaixe-testes.patch` e repetir as suítes com o chat real, as falas definitivas e as medidas do Encaixe. A suíte optativa `evo_emotes_encaixe` em `game/tests/evo_emotes.rpy` exige medida própria para as poses dos 89 momentos, inclusive as variantes de Joice. Manter a relação de poses por ID em dia quando mudar a encenação.

**Dependência do Encaixe.** A suíte rejeita nove poses sem medida própria. O momento 73 precisa de conferência visual depois da medição, pois a nuvem alcançava o rosto de Michelle. A medida padrão do personagem não satisfaz o teste.

| Momentos | Personagem | Poses a medir |
| --- | --- | --- |
| 12 e 73 | `doutora_1` | `telao neutral`, `telao serious` e `retorno` |
| 17 e 56 | `st_qualidade` | `thinking` |
| 27 e 29 | `joice` | `casual_preto_neutral` e `praia_neutral` na devolução da caneta, `praia_thinking` no passeio |
| 68 | `st_estudante` | `retorno_thinking` |
| 76 | `co_supervisora` | `retorno_positive` |

**Limpeza pela coordenação.** A revisão automática bloqueou por política a exclusão de `X:\dev-tmp\requirements-whisper\evolucao\1f-revisao-9a81` (2.147.839.161 bytes, sem processos ativos nem links). Também continua presente a pasta descartável da execução anterior, `X:\dev-tmp\requirements-whisper\evolucao\1f`, já informada à coordenação. Preservar a entrega separada em `provas\1f`.
