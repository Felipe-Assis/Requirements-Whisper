# Passada de encenação de visual novel

Data: 09/11/2026. Escopo pequeno aprovado: uma reação acompanhada de documento em cada rota. Não altera decisões, tempo, amizade, recompensas ou o que foi entregue.

## Acompanhamento

TodoWrite não está disponível. Registro equivalente:

- [completed] Ler as três cenas, direção visual e poses canônicas.
- [completed] Comparar três abordagens e escolher a encenação mais curta.
- [completed] Inserir três momentos de reação e folha, com testes visuais e de preservação.
- [completed] Rodar lint, suíte e capturas no SDK serial; corrigir o que a inspeção mostrou.

## Três opções consideradas

1. Emotes em várias falas, com símbolos e movimentos. Seria fácil de perceber, mas repetiria o mesmo efeito e desviaria a atenção do argumento.
2. **Uma reação curta com o documento já discutido, depois do feedback.** Escolhida: o olhar acompanha o objeto da conversa; um pensamento do protagonista liga a decisão ao trabalho. São três momentos, usando expressões originais e transição discreta.
3. Cutscene com câmera, som e pausa obrigatória. Traria presença, mas mudaria o ritmo e seria excessiva para uma revisão de requisitos.

A escolha é uma decisão desta implementação, não uma nova regra para todas as falas. Após o pedido explícito de experimentar um emote discreto, cada bloco também mostra um único sinal de releitura: três pequenos pontos desenhados em uma folha de 84×48 junto à pessoa à direita. Não depende de emoji, fonte colorida ou arte nova; desaparece junto com o trecho. As capturas finais confirmaram que o sinal permanece discreto, sem cobrir rosto ou documento.

## Direção e comportamento

A folha central usa os estilos compartilhados `doc_folha`, `doc_titulo`, `doc_texto` e `doc_meta`, vindos de `documento_styles.rpy` e `nb_*`. O papel claro e a tinta escura seguem DESIGN.md; não há novos tokens ou fonte. A largura deixa os personagens nas laterais e a caixa de diálogo abaixo. Texto maior aumenta os tamanhos sem diminuir o documento para caber.

Cada folha contém apenas um trecho já existente na cena, com origem escrita. Não simula uma tela de produto usando texto dentro de PNG. A folha acompanha uma fala/narração e é retirada antes da próxima pergunta; não abre um modal, não exige uma confirmação adicional e não mostra a solução antes de o jogador responder.

As expressões mudam com dissolve de 0,18 s, sujeito à preferência normal de transições do Ren'Py. Não há flash, tremor, zoom novo, som obrigatório ou animação em loop. As preferências de respiração e destaque de fala continuam nas primitivas existentes.

## Três pontos de uso

| Rota / cena | Momento | Trecho demonstrado | Reação |
| --- | --- | --- | --- |
| Saúde / `scene_7_avaliacao_requisitos` | Após classificar/revisar carga tabágica, antes do item 2 | Entrada e resultado do cálculo já descritos no item 1 | Emily e Daiana passam da leitura à confirmação; o protagonista percebe como conferir o que escreveu. |
| Startup / `st_11_inspecao` | Depois da nova versão do RF05, antes do RF08 | Confirmar remove e recalcula; cancelar mantém lista/total | Lorena acompanha as linhas e Tainá confirma; pensamento sobre o cancelamento também ser resultado. |
| Corporativo / `co_11_inspecao` | Após a resposta de Rosângela: o RF-03 ganha uma exceção para a rotina RN-07, que permanece | Descrição automática após 72 h e autor sistema na trilha | Ingrid sai da atenção séria para o acordo; o pensamento reconhece quem decide a regra. |

As três cenas eram limpas antes desta passada e não coincidem com os arquivos dos figurinos ou com a circulação/objetos alterados por outros agentes. Nenhum sprite novo substitui as expressões canônicas.

## Verificação

A suíte `reacoes_visuais` abre os três momentos, com fonte normal/maior e transições desligadas/ligadas conforme os casos. Confere presença e saída da folha e do sinal, nomes e preservação de hora, energia, amizade, aprendizagem e inventário. A suíte `inspecao_reacoes_visuais` gera as capturas reais para revisão, fora do repositório pelo helper `rw_insp.cap`.

Rodada final coordenada no motor: `reacoes_visuais` passou **6/6 casos e 48 asserções**; `inspecao_reacoes_visuais` passou **6/6 casos e 12 asserções**. Os logs estão em `X:/dev-tmp/Requirements-Whisper/evolucao-mundo/qa-root/`.

Conferência local: fora do novo `call`, cada uma das três cenas conserva todas as linhas não vazias do HEAD, incluindo falas, escolhas e comandos de estado. `git diff --check` passou. O guia do atlas foi enriquecido sem editar dados calculados; seu fechamento geral pertence à integração coordenada.

## Primeira rodada do motor

- `reacoes_visuais`: 6/6 casos e 36 asserções passaram.
- `inspecao_reacoes_visuais`: 6/6 capturas e seis asserções passaram.
- O título corporativo foi conferido: o RF-03 recebe a exceção para a rotina RN-07, que permanece; título, corpo e origem cabem em fonte maior.
- A inspeção inicial encontrou uma diferença na preparação: sprites mostrados primeiro por `renpy.show` direto recebiam outra pilha de transforms quando o helper reaplicava `at left_zoom/right_zoom` pelo comando `show`. As pessoas ficavam menores e o sinal se afastava da cabeça. Essa composição foi rejeitada antes do fechamento.
- Correção estreita autorizada pelo coordenador: o helper troca apenas expressão, preservando o posicionamento existente, e a preparação usa o mesmo caminho `config.show` da cena. A fixture ajusta o relógio para 14h, coerente com o fundo da tarde. Os testes exigem altura de 800–1000 px para os sprites 1024×1536 com zoom 0,6, tanto na apresentação quanto após a saída da folha. A rodada final passou com essas asserções e as capturas foram renovadas.

## Fechamento visual

As seis composições finais foram conferidas em 1920×1080: o coordenador revisou Saúde normal e Corporativo maior; este agente revisou Saúde maior, Startup normal/maior e Corporativo normal. Rostos e expressões permanecem na escala correta e nas laterais. Folha, origem e caixa de diálogo têm texto inteiro; o título RF-03 quebra em duas linhas sem cortar. No modo maior, a folha termina acima da moldura e não encobre o nome ou o diálogo.

O sinal de releitura aparece ao lado da pessoa à direita e sai junto da folha. Os testes também confirmam que ambos desaparecem ao retornar à cena, sem alterar hora, energia, amizade, aprendizagem ou inventário. As poses originais e a moldura do jogo foram preservadas. Esta é uma passada pontual em três momentos, não uma promessa de emotes ou documentos demonstrados em todas as falas.

Capturas duráveis: `docs/catalogo/capturas/evolucao13/reacao_saude.png`, `reacao_saude_maior.png`, `reacao_startup.png`, `reacao_startup_maior.png`, `reacao_corporativo.png` e `reacao_corporativo_maior.png`. Nenhum runtime foi alterado após a última rodada aprovada.
