# Paisagem sonora: lugar, atividade e acontecimento

Brainstorming e varredura de 11/11/2026, incorporando os pedidos do autor durante a execução. O objetivo é tornar o áudio mais expressivo sem preencher cada fala com um efeito ou mudar a música a cada clique. A direção parte do texto completo, do ramo e do que acontece depois.

## Camadas que contam coisas diferentes

| Camada | O que comunica | Regra prática |
| --- | --- | --- |
| Motivo do lugar | Onde estamos e a identidade da rota | Salas relacionadas podem conservar a música; cozinha, arquivo, terraço, consultório e galeria preservam seus espaços |
| Arranjo da atividade | Atenção, trabalho, reflexão ou convívio | Requisitos, escrita, planejamento, inspeção e oficinas usam o foco da própria rota; ao sair, retomam o contexto anterior |
| Situação dramática | Problema real, alívio ou silêncio | Tensão em ramo operacional, sem assustar por um erro didático. Celebração não comprova entrega completa |
| Ambiente | Tamanho da sala, distância, clima e ocupação | Vozes de fundo indistintas em locais coletivos; ar-condicionado sozinho quando a cena pede silêncio; chuva somente quando presente |
| Ação física | O gesto que acaba de acontecer | Passos, papel, tecido, caneca, notebook e câmera por âncora explícita, sem efeito numa mera menção ou lembrança |
| Gesto vocal | Uma pessoa reage à outra | Identidade fixa por personagem; concordância, dúvida, percepção e riso escolhidos no contexto, ocasionalmente |
| Sinal de interface | Uma operação foi aceita, terminou ou mudou | Curto, idempotente e distinguível. Reconstruir tela ou carregar save não concede outra recompensa sonora |
| Passagem | Encerramento/chegada e mudança de atenção | Fade ou sobreposição motivados; fim do dia só depois de contatos e preparativos, sem alterar o relógio |

## Decisões executadas nesta entrega

Há 44 faixas musicais. As oito novas variantes preservam os motivos das três rotas: foco e celebração na Saúde; foco, tensão e celebração na Startup e no Corporativo. Os arquivos completos estão na audioteca. A direção por atividade evita uma música genérica “tarefa séria” que apague a identidade dos lugares.

Nas seis cenas de classificação/inspeção, o trecho social, o exercício e a devolutiva têm limites explícitos. Os helpers de escrita, planejamento, ambiguidade, rastreabilidade e oficinas usam escopo dinâmico salvo pelo Ren’Py. Assim, uma escrita retomada em casa recebe foco e devolve a música de casa ao retornar; um modal não vira uma conclusão.

O anúncio da aposentadoria de Jorge mantém o fundo decorado, mas retira a música e a conversa coletiva, deixando o leito de ar-condicionado. O bolo retoma a celebração. No terraço, a mesma faixa baixa às 20h40 para falar sobre descanso. O demo day muda para reflexão no resultado: aplausos não equivalem a aprovação de tudo.

O canal principal continua sendo `music`. A mesclagem usa uma cauda temporária no mesmo mixer, recursos nativos de play/pump/fade e duck dos dois canais; condições sem posição segura conservam a transição sequencial. O teste no SDK distingue faixa solicitada de sobreposição realmente ativa. Não se promete sincronismo sample a sample na reconstrução da cauda.

## Fechar um favor e encerrar um dia

Concluir favor recebe um sinal musical de 1,08 segundo, contido e sem aplauso. Usa o mesmo mutador idempotente que já registra a conclusão: não corta o tema do local nem aprova a rota inteira. O sinal anterior permanece na produção/audioteca; a entrega do runtime foi substituída com metadados e hash.

Encerrar o dia recebe um sinal descendente de 1,2 segundo. Seis âncoras ocorrem após apagar a luz ou fechar os preparativos; música e ambiente saem em fade. Não há ronco, respiração inventada, vitória nem cobrança de energia/minutos pelo áudio. Duas chegadas específicas reutilizam o aviso de chegada existente; deslocamentos do mapa já têm seu som e não recebem outro passo por inferência.

Esses dois sinais foram sintetizados de forma reproduzível, com tons baixos/médios e ataques macios. São efeitos curtos, não duas novas trilhas em loop. A produção e os parâmetros estão em `audio-transicoes-jobs.json`.

## O que o banco existente já permite

Sessenta ambientes selecionados cobrem escritório, salas coletivas, café, refeição, campus, galeria, cidade, noite e clima. `office_gathering` já oferece o encontro da equipe; `escritorio_noite` serve ao silêncio sem vozes/teclado. Há transporte em canal próprio e efeitos de passos por piso. Primeiro corrigimos os lugares e os acontecimentos que os acionam.

As 106 deixas de voz e 28 ações físicas reaproveitam os takes existentes. Não foi necessário criar outra identidade vocal nem novos objetos para essa distribuição. Não se usa toda célula do banco só para aumentar uma porcentagem: uma risada aberta não cabe numa conversa delicada, e uma inspiração precisa de gravação própria em vez de renomear um suspiro.

## Critérios para gerar mais

- Uma atividade ainda soa indistinta após selecionar o arranjo correto: gerar variante do motivo existente com menos melodia, outra instrumentação ou pulso; comparar junto da fala, não apenas pelo prompt.
- Um ambiente coletivo não transmite ocupação: gerar murmúrio distante específico, sem palavras inteligíveis e sem um evento chamativo que se repita no loop. Não aplicar isso ao silêncio de uma sala fechada.
- O texto pede gesto ausente, como inspiração curta ou riso sem humor: produzir esse gesto na referência do personagem e testar a semântica. Não substituir por susto/risada incompatível.
- Uma conclusão concreta merece resolução musical diferente: produzir vinheta curta do motivo da rota; verificar resultado misto e intimidade antes de usar acorde de vitória.

Nesta varredura, os complementos necessários foram as oito variantes musicais e os dois sinais curtos. O próximo lote depende de uma lacuna perceptiva identificada no contexto. Quantidade de arquivos, distância espectral e testes sem erro não equivalem a aprovação artística por escuta.

## Referências e evidências

Detalhes por [atividade/quest](audio-varredura-quests-tarefas.md), [sono/deslocamento](audio-varredura-transicoes.md), [gestos e objetos](audio-npcs-direcao-uso.md), [gatilhos musicais](audio-trilhas-gatilhos.md) e [canais/transições](audio-transicoes-renpy.md). A entrega registra os testes executados e seus limites em [audio-trilhas-entrega.md](audio-trilhas-entrega.md).

A documentação oficial descreve [canais, volume e reprodução](https://www.renpy.org/doc/html/audio.html), [voz ligada ao diálogo](https://www.renpy.org/doc/html/voice.html) e [eventos dos personagens](https://www.renpy.org/doc/html/character_callbacks.html). As chamadas foram conferidas também no SDK local 8.5.3; a documentação online pode mostrar uma versão posterior.
