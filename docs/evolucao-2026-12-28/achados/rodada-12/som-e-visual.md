# Som e movimento para dar vontade de tentar de novo

## Para ouvir agora · sete cenas e cinco suspiros

**Montagens de áudio com os clipes locais. Não são gravações do jogo.** Despacho `ctx_836ca1bf0f89`, GPT-6.3-Astra High, 30/12/2026. Não ouvi os trechos. As conclusões abaixo vêm das medições, do roteiro e das regras de som. A decisão de gosto e reconhecimento de voz fica para a escuta. Use volume moderado, sobretudo ao comparar os suspiros. Não aumente o volume do dispositivo para tentar ouvir os originais quase mudos.

[Dados das sete cenas para a página](comparar/comparar.json) · [Dados dos cinco suspiros](comparar/suspiros.json). Os nomes dos arquivos de escuta são relativos à pasta dos dois JSON. Em cada cena, `tempo_texto` traz as frases e os instantes de entrada. `eventos` indica arquivo, canal, ganho e início e fim de cada som. `camadas` registra a posição inicial escolhida dentro da música e do ambiente. `medidas` informa o nível antes e depois de igualar o volume. Os originais do jogo ficam no projeto e os sons novos em `sons/`, com a origem CC0 registrada em [amostras.json](amostras.json).

### Cada trecho dura oito segundos

| Momento e texto | Comparar | O que observar no relógio da montagem |
|---|---|---|
| 1 · Corporativo. “O grupo da equipe vibra.” Jorge ri e tira os óculos. | [Hoje](comparar/01-festa-hoje.ogg) · [Proposta](comparar/01-festa-proposta.ogg) | Vibração aos 1,00 s. A atual acaba em 5,43 s e a curta em 1,34 s. A risada de Jorge ocupa 4,20–4,89 s. Na montagem, só a atual atravessa toda a risada. |
| 2 · Saúde. “Se precisarem de revisão de documentação técnica, me avisem!” | [Hoje](comparar/02-saude-hoje.ogg) · [Proposta](comparar/02-saude-proposta.ogg) | O mesmo par aos 1,00 s em outra sala. A mensagem de Daiana dá lugar ao texto de Joseph em 4,80 s. Restam 0,63 s da vibração longa. |
| 3 · Quarto. “Você anota os detalhes da vaga e manda a candidatura pelo notebook.” | [Hoje](comparar/03-candidatura-hoje.ogg) · [Proposta](comparar/03-candidatura-proposta.ogg) | Envio em 2,30 s. Digitação cruza −50 dBFS em 3,17 s e o arquivo vai até 6,80 s. O Enter acaba em 2,41 s. |
| 4 · Saúde. “Hoje vamos definir a arquitetura base do sistema.” | [Hoje](comparar/04-reuniao-hoje.ogg) · [Proposta](comparar/04-reuniao-proposta.ogg) | A camada de reunião entra em 1,00 s apenas hoje. A fala escrita de Heitor começa em 1,35 s. Ouvir o que muda quando fica só o escritório com a música. |
| 5 · GranaGo. “Última alteração desfeita. Valores e ordem restaurados” | [Hoje](comparar/05-granago-hoje.ogg) · [Proposta](comparar/05-granago-proposta.ogg) | Em 2,00 s, a linha AL-18 volta e o total passa de R$ 80 a R$ 100 no exemplo. O clique de 120 ms dá lugar ao papel de 492 ms. |
| 6 · Foto da Startup. “Ficar com a foto 17” | [Hoje](comparar/06-foto-hoje.ogg) · [Proposta](comparar/06-foto-proposta.ogg) | Em 1,80 s, disparo de 2,83 s ou 108 ms. Os dois lados mantêm o botão e a primeira conquista em 1,86 s. O disparo curto sozinho ficou 16,1 dB abaixo das demais camadas juntas em RMS nos mesmos 108 ms. Verificar se ainda é reconhecível antes de aprovar. |
| 7 · Terraço. “Acendeu até a 4. Dali para trás está tudo bom.” | [Hoje](comparar/07-cordao-hoje.ogg) · [Proposta](comparar/07-cordao-proposta.ogg) | Com a garra já em mãos, Enter em 1,50 s. O cabo vai até 5,87 s. O clique dura 38 ms. Teste simulado na quarta de oito lâmpadas, com a sexta queimada. |

**O que vem do jogo.** Usei as faixas escolhidas pela direção de áudio, com controles no padrão 1, sem tocador manual. Na festa, `corporativo_celebracao` a 0,44 e `office_gathering`. Nas duas cenas da Saúde, `saude_foco` a 0,40 e `saude_escritorio`. No quarto, `jogador_media` a 0,41 × 0,668 = 0,27388 e `casa`. Nas três atividades da Startup, `startup_foco` a 0,40, com `startup` na bancada e coxia e `terraco` no cordão. Ambiente a 0,55. Efeitos diretos a 1, disparo e cabo a 0,65, botão a 1, aviso de conquista a 0,70. A segunda camada da reunião é `cab.ogg` em `sound` a 1. Ver `game/logic/audio_local.rpy:255–259,416–425,474–475,486–492,525–580,642–650,674–690,740–764` e `game/data/audio_local.json`.

**Voz.** Só a primeira janela tem reação vocal prevista. A risada contida de Jorge vem de `game/data/audio_voice_cues.json` para `game/story/rota_corporativo/co_14_comemoracao.rpy:70`. Durante a risada, a música desce de 0,44 para 0,1936 e o ambiente de 0,55 para 0,30 em 180 ms. Voltam em 600 ms após a voz. A vibração permanece no canal de efeitos. A narração menciona parabéns, sem gravação cantada nesse ponto. As demais falas aparecem como texto. Não acrescentei locução ou reação inventada.

**O que escolhi para simular.** Velocidade de avanço, posições dentro dos ciclos, intervalos de botão e conquista, rampas lineares e cortes de 90 ms na entrada e 250 ms na saída são da montagem. Pressupus o contexto musical já estabelecido e nenhum toque de passagem de ponteiro. Para a proposta, vibração, Enter e papel entram a 1, o clique do cordão a 0,65 e o obturador curto a 0,70 em canal separado da conquista. O relógio real depende da leitura, do dispositivo e da fila de avisos.

**Volume conferido após a compressão.** Os 14 OGG Vorbis estéreo a 48 kHz somam 1.418.453 bytes. Cada montagem recebeu um ganho final uniforme, sem compressão dinâmica, para aproximar todas de −28 LUFS integrados. A diferença máxima dentro de um par foi 0,018 LU e o maior pico estimado com reamostragem 4× foi −3,52 dBTP. Igualar o volume integrado conserva a proporção entre camadas dentro de cada versão. Como o próprio efeito altera a média, o fundo pode parecer mais alto no lado curto, principalmente nas vibrações. Para comparar a intensidade original, consultar `lufs_antes` e `ajuste_final_db`.

### Suspiros · escutar na ordem indicada, sem subir o volume

**Não identifiquei tom vocal sustentado em nenhum dos cinco arquivos atuais.** Todos têm sinal variável parecido com sopro ou ruído. Uma expiração sem voz também pode ter esse perfil. Só a medida não prova que seja ruído descartável. A segunda opção de Júlio é a única das cinco alternativas com um trecho periódico sustentado. A identificação final de um suspiro exige escuta.

| Pessoa | Original, ganho e outra tomada | Leitura das medidas e sugestão |
|---|---|---|
| Kauã | [02 atual](comparar/co_dev-hoje.wav) · [02 +38,96 dB](comparar/co_dev-corrigido.wav) · [01](comparar/co_dev-alternativa.wav) | A 01 tem mais contraste entre o gesto e a pausa. Já existe em `co_dev/suspiro_b.wav`. Ouvir nas duas falas antes de escolher. |
| Malu | [01 atual](comparar/favor_malu-hoje.wav) · [01 +40,83 dB](comparar/favor_malu-corrigido.wav) · [02](comparar/favor_malu-alternativa.wav) | A 02 concentra energia em cerca de 140 ms ativos. Conferir se parece uma batida curta. Se sim, preferir a 01 corrigida ou silêncio. |
| Júlio | [02 atual](comparar/julio-hoje.wav) · [02 +37,00 dB](comparar/julio-corrigido.wav) · [01](comparar/julio-alternativa.wav) | Priorizar a 01. Cerca de 130 ms de periodicidade perto de 110 Hz, também presentes no bruto. É a candidata com melhor indício de voz. |
| Paciente | [01 atual](comparar/paciente_ambulatorio-hoje.wav) · [01 +39,96 dB](comparar/paciente_ambulatorio-corrigido.wav) · [02](comparar/paciente_ambulatorio-alternativa.wav) | A 02 ainda é fraca e irregular. Se nenhuma soar como expiração, preferir silêncio. |
| Dona Célia | [01 atual](comparar/saude_npc_celia-hoje.wav) · [01 +38,72 dB](comparar/saude_npc_celia-corrigido.wav) · [02](comparar/saude_npc_celia-alternativa.wav) | A 02 tem nível maior e espectro mais espalhado. Comparar o sopro com o possível chiado antes de decidir. |

Os cinco originais são cópias idênticas aos WAV do jogo. Nas colunas de ganho e alternativa usei o mesmo alvo de diagnóstico, −28 dBFS RMS, **sem** remover ruído, recortar ou gerar voz. É uma amplificação para escuta, não o volume sugerido para publicação. O maior pico dessas cópias é inferior a −5 dBFS. Não confundir RMS dos arquivos isolados com LUFS dos pares de cenas.

As alternativas vieram da pasta local de produção `requirements-whisper-20261111/entrega/voice`. Conferi os SHA-256 das dez tomadas contra os recibos e a mesma referência por pessoa. Inspecionei também os dez brutos. Medi variação de energia, distribuição por frequência e repetição da onda na faixa de 75 a 420 Hz, em janelas de 40 ms a cada 10 ms. Considerei ativas as janelas a partir de 15% do maior RMS de janela. Para indicar periodicidade, procurei autocorrelação normalizada acima de 0,65 e frequência variando menos de 8% entre janelas. Como controle, a risada de Jorge apresentou 80 ms regulares. Estes critérios servem para triagem e não classificam respiração humana com certeza. Não houve troca de voz no jogo.

## Auditoria inicial

**Recomendação para a página** — Começar pelo que o jogador acabou de mudar. Na Saúde, apontar o teste a repetir. No GranaGo, mostrar qual lançamento voltou. No Compasso, indicar o que apareceu no histórico. Nos três, deixar a comparação à vista até a próxima ação. Antes de incluir efeitos, experimentar a vibração curta e retirar a segunda camada de reunião.

**30/12/2026 · R12 · Orca ctx_40994dda67ac · gpt-6.3-astra, esforço high**, configuração pedida e informada no despacho. Base local `70583849404226c2c75f7781ec255184253e0bfa`. Windows, alvo Ren’Py 8.5.3, computador e web. Li fontes e dados e medi os arquivos. **Não ouvi os sons, não executei o jogo e não capturei telas.** Não medi desconforto, mix de saída, quadros por segundo ou retenção de jogadores. Nada foi aplicado. A coordenação prepara a página.

## Oito escolhas em ordem de ganho pelo trabalho

**Simulação baseada apenas em documentos**. São hipóteses orientadas pelas personas fictícias de `docs/PERSONAS.md`, em uma análise individual, sem sessões independentes com pessoas ou agentes. As referências apontam para a versão lida. Nas propostas, “substituir” significa também evitar o clique genérico no mesmo gesto. Cada retorno importante continua disponível como texto, sem depender de cor, som, tempo ou animação.

1. **Talita sabe qual caso refazer · Saúde** — `game/scripts/mechanics/oficina_saude.rpy:145` e `game/logic/oficina_saude.rpy:99–104`. Depois de testar Documento já cadastrado, trocar Gravar ficha de posição. A ordem muda e a lista de resultados é limpa. A frase sobre perda de validade na tela (linhas 219–222) exige um relatório, que essa troca esvazia. No lugar do rastro vazio, dizer “Ordem alterada. Teste de novo Documento já cadastrado” se aquele era o caso visto. Se havia vários, nomear o último e dizer quantos perderam validade. Um toque de cartão ao soltar, sem marcar acerto. **Ganho alto, trabalho pequeno, risco médio** de mencionar um ensaio inexistente. Só usar o que existia antes da troca, sem preservar resultados como válidos, sem tocar na mesma posição ou no passo a passo automático. **Desligar** pelo volume de efeitos. Texto estático, lido uma vez, sem deslocar o foco. **Conferir** se Talita repete o caso certo sem abrir ajuda.

2. **Ivo distingue cancelar de desfazer · Startup** — `game/logic/oficina_trocado.rpy:85–94` e `game/scripts/mechanics/oficina_trocado.rpy:159–161`. Pôr junto do total a diferença real em relação ao passo anterior. Na amostra intacta com a correção, excluir AL-18 dá R$ 100 → R$ 80 e desfazer dá R$ 80 → R$ 100. Mostrar “AL-18 voltou” e marcar a linha pelo ID. Se cancelar preservou tudo, “Nada mudou ao cancelar”. Um deslizar de papel só na reinserção. **Ganho alto, trabalho pequeno, risco médio** de encobrir o defeito que a oficina ensina. Comparar IDs, posições e valores reais. Na versão defeituosa, a perda acontece ao abrir a pergunta. Não anunciar restauração ao cancelar. Não tocar nas cópias internas do ensaio. **Desligar** efeitos e manter a linha fixa com texto legível. **Conferir** se Ivo identifica qual dos dois almoços de R$ 20 voltou.

3. **Denise localiza a nova entrada · Corporativo** — `game/logic/oficina_farol.rpy:152–167` e `game/scripts/mechanics/oficina_farol.rpy:17–25`. Ao ensaiar RN-07 no chamado 48215, usar a comparação que a lógica já faz. Acima do histórico, “1 → 2 entradas” se esse for o resultado, e “Nova nesta tentativa” na linha acrescentada. Se a lista não mudou, dizê-lo. Ajuda a separar a resposta da operação da evidência. **Ganho alto, trabalho pequeno, risco médio** de expor nota interna. Usar só os eventos da visão atual, do mesmo chamado e revisão. A bancada traz um caso de 72 h, sem inventar duas fichas de 71 e 73 h. **Desligar** por construção, sem som ou movimento. Leitura em voz anuncia a diferença uma vez. **Conferir** trocando de visão e de chamado, repetindo uma recusa sem novo evento.

4. **Ouvir a reação depois da mensagem · três rotas** — `game/story/rota_corporativo/co_14_comemoracao.rpy:67–70` e `game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:131–134`. Experimentar uma única vibração de 344 ms em mensagem curta, preservando o texto e a identificação de quem enviou. A risada seguinte ganha espaço. Manter o tom de ligação separado. **Ganho alto, trabalho pequeno, risco médio** de sinal duplo. A proteção atual procura “cell_vibration” no nome do arquivo. Preservar a identidade do evento ou o nome reconhecido, conferir também avanço rápido. **Desligar** efeitos. Com movimento ou transições desligados, manter o aparelho parado. Se houver leitura em voz, ceder o início da frase ao leitor. **Conferir** se Ravi reconhece a mensagem com exatamente um sinal e se a reação seguinte continua perceptível.

5. **Uma foto escolhida, um disparo · jogo da equipe** — `game/logic/jogos_convivencia.rpy:385–399` e `game/scripts/mechanics/jogo_foto.rpy:122–131,143–149,184–185`. Ao percorrer as 24 fotos, retirar o som de foco repetido da tira e o pedido por mudança de índice. Manter o número, a contagem já vista e a fala. Ao escolher, experimentar o obturador curto que já existe em UI e limitar o clarão à borda do papel. **Ganho alto, trabalho pequeno, risco baixo** se só mudar apresentação. Preservar teclado e botões Anterior e Próxima. **Desligar** efeitos, movimento ou transições. Mostrar “Foto 7 escolhida” com o índice real, sem branco em tela cheia. **Conferir** com Lúcia em Texto maior e sem som, passando várias vezes pela mesma foto.

6. **Uma confirmação para o último objeto · mochila** — `game/logic/inventory.rpy:59–66` e `game/scripts/mechanics/hud_faixa.rpy:258–263`. Hoje o último essencial pode disparar entrada de item e kit preparado. Manter os dois fatos num retorno contínuo, por exemplo “Notebook na mochila · kit preparado”, com o nome real e só um som. Testar tecido contra o toque atual. Bia sabe que pode sair. **Ganho médio, trabalho pequeno, risco médio** de perder o aviso do item. Agrupar só quando as duas mudanças vierem da mesma aquisição, sem mexer na posse. **Desligar** efeitos e usar o cartão existente sem voo com movimento reduzido. Permitir conferir a lista depois. **Conferir** com dois últimos itens diferentes e ao tentar pegar de novo.

7. **Reencontrar o combinado · favores** — `game/logic/favores.rpy:130–140`, `game/logic/favores_mundo.rpy:557–574` e `game/scripts/mechanics/favores_screen.rpy:84–90`. Depois de uma etapa, apresentar no alto do próprio cartão a próxima pendência já revelada e o objeto a devolver, se houver. Na retomada de Caio ou Ravi, o cartão responde “O que ficou comigo?”. Aproveitar o aviso de missão existente. **Ganho médio, trabalho médio, risco médio** de antecipar convites ou confundir etapa opcional com obrigação. Respeitar os filtros do painel, sem inventar compromisso se não houver. **Desligar** efeitos, conservar texto parado, sem contagem regressiva nem toque ao reabrir. **Conferir** um favor aceito, outro concluído com continuidade e um empréstimo devolvido.

8. **Que foto vai ficar no quarto · epílogo e nova partida** — `game/scripts/mechanics/epilogo_vivo.rpy:151–175,414–443`. Hoje prender no mural e guardar para a próxima partida usam o mesmo clipe. Manter a seleção em silêncio e reservar um toque de madeira para a gravação explícita. Exibir “No mural” e “Fica no quarto na próxima partida” sobre as respectivas escolhas. Hugo pode experimentar sem confundir a prévia com o que vai reencontrar. **Ganho médio, trabalho pequeno, risco baixo** usando só os dados que já existem. **Desligar** efeitos. Sem animação, com os dois estados no rótulo acessível. **Conferir** escolher A, guardar, destacar B sem guardar, recomeçar e encontrar A. Tirar a foto continua possível.

## Outras oito ideias consideradas na simulação

| Hipótese | Decisão |
|---|---|
| 9 · Bia, uma tecla no envio da candidatura, `game/story/act1_descoberta/scene_1_quarto.rpy:133` | Testar contra o teclado atual, que demora a entrar. Preservar o teclado de busca na linha 91. |
| 10 · Nando, uma marca de lápis ao guardar a revisão, `game/scripts/mechanics/learning_activities.rpy:211` | Segunda rodada. A marca só significa guardado, nunca que o texto está certo. |
| 11 · Ravi, distinguir envio e resposta pelo rodapé da última bolha, `game/logic/chat_roteiro.rpy:109,189` | Integrar ao trabalho do celular C02/C03. Não criar outro toque nem alongar “está digitando”. |
| 12 · Caio, substituir o som de fim de dia por livro fechando, `game/story/rota_startup/st_08_casa_sem2.rpy:87` | Ouvir como alternativa. A palavra notebook pode sugerir um computador. Evitar som literal se confundir. |
| 13 · Ivo, dois cliques curtos para o cordão, `game/logic/jogos_ludicos.rpy:321–335` | Testar depois. O intervalo narrado já orienta a próxima escolha. |
| 14 · Hugo, virar uma folha ao avançar da turma para o final, `game/scripts/mechanics/finais_tela.rpy:20–21,47` | Só se o papel longo incomodar. Ao reler, não repetir aplausos como se o prêmio fosse novo. |
| 15 · Ravi, dar voz a Pingo na escolha da água, `game/story/favores/14_animais.rpy:87–94` | Descartar. Bento pede que a tigela fique onde está e o cão descansa. Nem latido nem tigela mexendo. |
| 16 · Lúcia, manter os três indicadores de avanço parados quando reduzir movimento, `game/screens.rpy:1579–1585` | Ajuste de acessibilidade a conferir. O piscar é contínuo no modo de pular e não precisa de outro efeito. |

## O que medi nos arquivos

Usei o Python de áudio já instalado, SoundFile e NumPy. Li os canais de cada arquivo em blocos. RMS em dBFS é a energia média no clipe inteiro, pico é o maior valor absoluto de amostra e início é a primeira amostra em qualquer canal a atingir −50 dBFS. Sem cruzamento, o JSON traz `null`. É uma aproximação de atraso, não silêncio digital garantido. A média cai com pausas longas. Estes números não medem percepção, LUFS, pico reconstruído, ganho do jogo ou caixas de som.

| Pasta em game/audio | Arquivos | Duração mediana em s | RMS mediano | Pico mediano | Início mediano em ms |
|---|---:|---:|---:|---:|---:|
| local/sfx | 81 | 4,02 | −29,64 | −2,07 | 13,5 |
| local/ui | 70 | 0,19 | −28,03 | −18,41 | 7,6 |
| local/voice | 880 | 0,56 | −25,70 | −10,49 | 17,4 entre os 875 que cruzam |
| local/ambience | 60 | 31,00 | −28,49 | −10,78 | 0 |
| local/music | 89 | 58,60 | −22,13 | −5,11 | 0 |
| effects | 15 | 8,49 | −24,79 | −2,35 | 11,7 |
| music | 11 | 140,50 | −13,16 | −0,51 | 181,5 |
| Arquivo avulso | 1 | 231,24 | −14,10 | −0,10 | 2.192,5 |

**1.207 arquivos decodificados.** Os 1.180 arquivos locais conferem com os SHA-256 de `game/data/audio_local.json`. Sem pico de amostra em 0 dBFS ou acima. As metas de produção de `tools/audio/README.md:67–68` usam outra escala. Não normalizar a biblioteca inteira a partir destes números.

| Prioridade para escutar no contexto | Duração | RMS / pico em dBFS | Início em ms | O que conferir |
|---|---:|---:|---:|---|
| sfx/cell_vibration.wav | 4,43 s | −19,84 / −9,78 | 252,9 | Cerca de 10 dB acima da mediana de efeitos em RMS. Sinal acima de −40 ainda aos 4,36 s. |
| sfx/typing_short.wav | 4,50 s | −34,49 / −2,01 | 869,7 | O primeiro toque pode parecer atrasado. Ainda cruza −40 aos 4,48 s. Na candidatura, alinhar ao envio. |
| sfx/alarm_clock.ogg | 2,83 s | −17,60 / −1,06 | 1,4 | Mesmo arquivo a 0,20 na abertura e 0,55 na sexta-feira, diferença nominal de 8,8 dB. Há pressa na segunda cena. Conferir antes de nivelar. |
| voice/co_dev/suspiro.wav | 0,60 s | −66,96 / −50,48 | não cruza | Fala de responsabilidade em `game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy:156` e despedida em `game/story/intermissoes/presenca_elenco.rpy:97`. Ouvir a fonte antes de aumentar ruído ou regravar. |
| sfx/paper_clip.wav | 4,29 s | −38,59 / −2,28 | 15 | Pico breve e média baixa. Confirmar se faz sentido repetir ao guardar a foto. |
| ambience/academia_recepcao.ogg | 31 s | −38,59 / −8,70 | 1.324,2 | Cerca de 10 dB abaixo da mediana do grupo. Conferir chegada à recepção nos três horários, ainda com entrada gradual de 0,7 s. |

Também ficam abaixo de −50 dBFS no pico os suspiros de `favor_malu`, `julio`, `paciente_ambulatorio` e `saude_npc_celia`. Não encontrei deixa explícita para esses quatro. Existe inferência por texto. No outro extremo, `favor_ademar/concordancia.wav` chega a −16,79 RMS. Na trilha, `joice_agitada.ogg` mede −16,41 RMS e já recebe multiplicador 0,49 antes do ganho da cena. A música antiga tem ajuste por faixa em `game/logic/audio_local.rpy:418–421,642–650`. Comparar durante o jogo.

## O que vi no código

### Vínculos e arquivos que parecem sobrar

Examinei 349 arquivos .rpy de produção fora de traduções, testes e saves. Procurei caminhos, nomes definidos, chaves, famílias geradas, eventos e frases em português. Não encontrei arquivo faltando nos 32 caminhos literais de áudio, nos catálogos checados, nos nomes dos 110 comandos de música, nas chamadas literais de UI, efeitos e retorno, nem nas deixas. Cada frase apareceu uma vez no arquivo indicado, retirando marcação e aspas escapadas. Isso não prova o caminho dinâmico, a fala traduzida ou a execução em cada partida.

- **Efeitos** — 50 de 81 com indício de chamada, ligação de transporte ou deixa. Os 31 sem gatilho incluem `page_turn`, `zipper`, `stamp_soft` e `projector_start/stop`. Os cinco `rede_*` entram por concatenação em `game/logic/rede.rpy:172–178`. Não confundir a abertura da mochila em UI com o clipe longo homônimo em sfx.
- **Interface** — 36 de 70 no fluxo identificado, 1 reserva (`message_new`), 6 pilotos fora da seleção e 27 sem gatilho localizado. Exemplos disponíveis para experimentar são `camera_shutter`, `message_send`, `project_delivery` e `project_pending`. O jogo já usa o disparo de sfx de 2,83 s, enquanto o de UI dura 108 ms. Comparar o nível antes de trocar.
- **Reações** — 66 pessoas, 810 arquivos principais, dos quais 133 aparecem nas 229 deixas explícitas. Os outros 677 dependem do uso de prefixos, regras ou chamadas, sem garantia de tocar. Mais 70 tomadas alternativas de 24 pessoas estão desativadas em `voice_variants_ativas`. As regras dão espaço de três falas por pessoa e entre inferências, com silêncio para inferências em atividades e telas de leitura (`game/logic/audio_local.rpy:200–245,300–338`). A regra não silencia automaticamente toda reação explícita. A voz integral das cenas é trabalho previsto na onda 4.
- **Ambientes** — 52 bases usadas nos 250 vínculos, seis por camadas ou exceções e dois arquivos sem uso localizado, `ambience/varal.ogg` e `ambience/patio_animal.ogg`. As músicas homônimas são independentes. Os 127 nomes simples distintos em `scene bg` ou `show bg` têm associação direta (109) ou um dos 18 apelidos em `game/ui/styles/cenas_saude.rpy:100–120`, `game/logic/audio_local.rpy:526–539` e `game/scripts/mechanics/jogo_lampada.rpy:52`. **Não confirmei lugar sem ambiente** nessa amostra. Em cenas montadas dinamicamente, a falta de vínculo devolve vazio e pode deixar o ambiente anterior. Verificar saídas do mapa e o Pátio Animal em partida antes de usar a sobra. O abrigo do varal pede pós-chuva na linha 569 e o jardim nublado não pede temporal. O menu principal para o ambiente (linhas 600–606).
- **Música e legado** — 89 trilhas locais, 30 encontradas diretamente nos vínculos e 59 tratadas como candidatas por direção, famílias ou tocador. Os 11 MP3 de `game/data/audio_library.rpy:3–13` têm comando e entrada em `secondary_music`. Os dois nomes de Stay Focused têm bytes idênticos. Os 15 efeitos antigos passam por `legacy_sfx` (linhas 740–742,764). Até três arquivos antigos idênticos, feedback positivo, notebook e recompensa, hoje levam a destinos diferentes. O avulso `audio/home_dreamy-Ian-Post-Closer.ogg` ficou sem ligação. **Não excluir automaticamente** os 61 sem gatilho localizado ou os duplicados. Há compatibilidade, alternativas e material de trabalho. O inventário distingue achado estático de execução.

### Frequência e cruzamento com fala

| Grupo de arquivos | play music | play sound | Efeitos por frase | Reações explícitas | Foco 2,5D direto | dissolve |
|---|---:|---:|---:|---:|---:|---:|
| Atos da Saúde, incluindo a abertura comum | 44 | 39 | 2 | 45 | 94 | 139 |
| Startup | 33 | 7 | 5 | 27 | 129 | 233 |
| Corporativo | 26 | 5 | 3 | 30 | 29 | 183 |
| Favores | 0 | 0 | 15 | 52 | 271 | 32 |
| Intermissões | 0 | 4 | 2 | 69 | 167 | 385 |
| Demais, incluindo Joice e telas | 7 | 1 | 2 | 6 | 66 | 60 |

São pontos no código, incluindo ramificações. Há funções auxiliares de câmera como `corp_foco` e som por evento fora das colunas. Os zeros dos favores não significam cenas mudas. As 29 deixas de efeitos pertencem à narração, sem coincidência de linha com as 229 vocais. As oito de transição têm linhas de origem antigas, por exemplo `game/story/rota_startup/st_08_casa_sem2.rpy:58` virou linha 87. Arquivo e texto continuam conferindo, pois a comparação ignora a linha em `game/logic/audio_local.rpy:282–298`. Atualizar as referências na próxima revisão dos índices.

**Possível sobreposição, dependente da velocidade de leitura.** O canal de voz baixa música a 44% do ganho, ambiente de 0,55 a 0,30 e camada de 0,30 a 0,15, em 180 ms. Não baixa `sound`, `rw_notice`, `rw_ui`, `rw_travel` ou `rede_luz` nessa função. A fila de avisos já filtra rajadas em 220 ms e o retorno semântico repetido na mesma linha em 1 s. O botão comum tem sons próprios ao receber foco e ao ativar. Não supor que a fila também os filtra. Ver `game/logic/audio_local.rpy:84–126,154–182,674–690,755–766` e `game/logic/audio_crossfade.rpy:59–87`.

| Conferir com avanço normal e rápido | O que pode disputar a fala |
|---|---|
| Saúde, `game/story/act5_implementacao/scene_20_deploy_final.rpy:92–98` | Xícara de 4,02 s, corte para balcão, risadinha de quem oferece café. |
| Startup, `game/story/rota_startup/st_05_entrevista.rpy:19–24` | Porta de 4,46 s antes do suspiro da estudante. |
| Corporativo, `game/story/rota_corporativo/co_14_comemoracao.rpy:67–70` | Vibração de 4,43 s antes da risada contida. |
| Saúde, `game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:16–26` e `game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy:8–23` | Seis comandos de reunião na Saúde apontam para 31 s de cab.ogg pelo canal de efeitos, além do ambiente automático do escritório. Experimentar só o ambiente automático, sem o segundo fundo. |

Entre os 56 comandos diretos de efeito, vibração aparece nove vezes, ônibus oito, retorno positivo sete e reunião seis. Os dois nomes de teclado somam seis, além de duas deixas (`game/story/rota_startup/st_16_codificacao.rpy:86` e `game/story/rota_corporativo/co_16_codificacao.rpy:191`). **42 dos 81 efeitos físicos duram pelo menos quatro segundos**. É mais útil encurtar o retorno de uma ação repetida do que encher as outras rotas de toques.

### Como as ações já respondem

- **Celular** — `game/scripts/mechanics/mensagens_recebidas.rpy:21–60,87–108,138–139` distingue vibração, ligação e retrato remoto. `game/scripts/mechanics/chat_screen.rpy:79–80,185–204` já mostra autor e digitação. A resposta local é guardada depois de 1 s em `game/logic/chat_roteiro.rpy:98–115`. Não achei toque específico de envio nessa transação. Evitar som ao reler ou restaurar o histórico.
- **Mochila, notebook e mapa** — `game/logic/audio_local.rpy:662–672,700–738` detecta abrir e fechar, energia, item, contato, conquista, partida e chegada. O registro novo já chama aviso e som uma vez (`game/logic/learning.rpy:89–107`). Favores já têm aceite, atualização, empréstimo e devolução. Evitar uma segunda comemoração em cima do cartão.
- **Bancadas** — Há tema de foco na atividade e texto de resultado. Nos três pontos propostos não achei retorno sonoro dedicado à alteração. O silêncio durante uma comparação é útil. Um clique não deve sugerir que a solução passou.
- **Jogos** — Tapa tem café, vapor, lata e lápis. Lanterna tem objeto, caixa e fósforo. Foto tem foco e disparo (`game/logic/jogos_convivencia.rpy:107–119,164–194,262–291,385–399`). Shiu usa passos e porta, Lâmpada usa cabo e interruptor, Sombra usa peça, objeto e clipe (`game/logic/jogos_ludicos.rpy:184–237,319–343,509–568`). Nos jogos de cartaz, celular e fio, conferir o papel de 3,78 s a cada soltura elegível antes de adicionar outro toque (`game/logic/mj_base.rpy:71–82,123–130`). Rede tem canal dedicado à luz. Frescobol e Xô, Pombo! estão no plano C17, sem tratar o protótipo como jogo presente nesta base.

## Movimento e efeitos visuais já presentes

Contei 178 declarações de transformação, incluindo posicionamentos estáticos, 756 chamadas diretas de foco, 1.032 usos de `with dissolve`, 216 de `with corte_de_plano` e 151 de `with fade`. São ocorrências no código. Não equivalem ao número de movimentos percebidos.

| Onde conferir | O que já há e o que vale preservar |
|---|---|
| `game/ui/styles/camera25d.rpy:105–117`, `game/ui/styles/vida_transforms.rpy:23–32`, `game/ui/styles/rostos_vivos.rpy:106–138` | Câmera, primeiro plano, respiração, piscada e boca de quem fala. Ajudam a reconhecer o interlocutor. Evitar outro zoom no resultado da bancada. Não alterar rosto, proporção ou pintura. |
| `game/data/cidade_viva.rpy:206–223,231–239`, `game/ui/styles/cidade_viva.rpy:10–42` | Deslocamento, balanço, passantes e camada de chuva. O som da chuva é selecionado separadamente. Desligar movimento não precisa cortar o ambiente. |
| `game/scripts/mechanics/cinema_projecao.rpy:81–109,310–324`, `game/scripts/mechanics/varal_ensaio.rpy:52–55,196` | Halo do projetor e fotos que balançam no ensaio. Preservar o projetor vinculado à exibição, não ao simples escurecimento da sala. |
| `game/scripts/mechanics/reacoes_visuais.rpy:85–92,146–162`, `game/scripts/mechanics/chat_screen.rpy:14–52` | Emotes animados ou estáticos e respostas selecionadas no chat. Evitar que um emote sinalize a opção certa antes da escolha. |
| `game/scripts/mechanics/hud_faixa.rpy:558–581,667–689`, `game/scripts/mechanics/favores_screen.rpy:9–61` | Voo, pulso, cartões em fila e avisos de favor de quatro segundos. O painel persistente ajuda quem perde o aviso. |
| `game/scripts/mechanics/mapa_screen.rpy:493–524,670–691`, `game/scripts/mechanics/kanban_granago.rpy:111–119,295` | Marcador que sobe e desce, destaque, trajeto, entrada de cartões. Evitar mais piscadas. Uma linha fixa ajuda a comparar. |
| `game/scripts/mechanics/jogo_tapa.rpy:68–81,161–163`, `game/scripts/mechanics/jogo_lanterna.rpy:31–53`, `game/scripts/mechanics/co_porta_luz.rpy:46–50,175` | Sacudida e vapor na máquina, cone de luz e figura que pulsa no incidente. Manter a consequência local à peça. Conferir navegação sem movimento. |
| `game/scripts/mechanics/jogo_foto.rpy:69–71,184–185`, `game/screens.rpy:1579–1595` | O branco começa em 90% e some em meio segundo quando há movimento. As setas de pular piscam em ciclo de 1 s sem condição local. São os dois primeiros pontos que eu simplificaria. |

**Fora desta rodada** — Os cenários e momentos M01–M05, pausa M06 e proibições M07 já estão definidos em `docs/evolucao-2026-12-28/decisoes.md:90–100` e `docs/plans/2026-12-29-evolucao-implementacao.md:184–218`. As propostas tratam dos resultados de ações. Nenhuma exige nova camada de fundo, câmera seguindo mouse, tremor de tela, brilho solto ou mudança de expressão.

## SFX Kit da Wyzowl

Leitura em 30/12/2026. [Repositório indicado](https://github.com/wyzowl/sfx-kit) e [metadados do GitHub](https://api.github.com/repos/wyzowl/sfx-kit) indicam `wyzowl/sfx-kit`, público, `fork=false`. A página do projeto é a mesma do catálogo e o README identifica Wyzowl como responsável. É a origem declarada, sem indício de espelho. **930 estrelas na API** e 927 na página capturada em cache. [Último commit da main](https://api.github.com/repos/wyzowl/sfx-kit/commits/main) na consulta, `92780e7ab0cdfb557497a988089c47f46e8c7412`, 20/10/2026 às 07:49:06 UTC. Versão 1.0.0.

- **Sons e dados** — [README](https://github.com/wyzowl/sfx-kit#licence), [LICENSE](https://github.com/wyzowl/sfx-kit/blob/main/LICENSE), [licença fixada na revisão](https://raw.githubusercontent.com/wyzowl/sfx-kit/92780e7ab0cdfb557497a988089c47f46e8c7412/LICENSE) e [manifesto](https://raw.githubusercontent.com/wyzowl/sfx-kit/92780e7ab0cdfb557497a988089c47f46e8c7412/sounds.json) declaram CC0 1.0. Segundo o publicador, admitem uso e adaptação comercial e não exigem crédito. Eu manteria “SFX Kit by Wyzowl” e a procedência. A autoria declara síntese por código com Claude sob direção da Wyzowl, sem gravações nem amostras externas. É declaração do fornecedor, sem perícia de autoria.
- **Cada arquivo** — Comparei os 320 caminhos únicos de WAV com a [árvore completa da revisão](https://api.github.com/repos/wyzowl/sfx-kit/git/trees/92780e7ab0cdfb557497a988089c47f46e8c7412?recursive=1). Todos correspondem. Os 320 herdam CC0-1.0 do conjunto. Nenhum item traz campo de licença individual ou exceção, nem há outra licença em subpasta. [Lista por som](licencas-kit.json) com caminho, link, licença e identificador do arquivo. A leitura da licença cobre todos. Baixei somente os 12 WAV escolhidos.
- **Código e pesos** — A árvore tem WAV, catálogo, dados, esquema JSON, documentação e licença geral. Não há gerador executável, código-fonte de síntese distribuído ou pesos de modelo. Não atribuir licença do conjunto ao gerador ausente ou ao Claude. Nada externo foi instalado ou executado.
- **O que combina** — Testaria materiais que a mão toca, como cartão, papel e tecido, além de uma vibração curta. A decisão é pelo contexto, duração e medidas, sujeita à escuta. Não importaria o pacote todo. Impactos de trailer, graves de revelação, sons de logotipo, moedas ao mexer no GranaGo, erros estridentes, aplausos por teste, brilhos e contagens de tempo acrescentam urgência ou aprovação onde interessa pensar. O kit não substitui o ambiente da rua, do ônibus ou do café no Rio.

### Doze amostras para a página

[Dados e origem de cada amostra](amostras.json) · 444.156 bytes, WAV originais, 48 kHz, 24 bits segundo o catálogo, sem edição. Os hashes de arquivo do Git conferem com os publicados. Começar pelo grupo A. B são comparações e C são alternativas menos promissoras. A página deve tocar uma por vez, só a pedido, sem reprodução automática, com parar, volume inicial baixo e texto de contexto. O ponto de sincronização do JSON é interno ao clipe, não uma espera a inserir antes de responder ao jogador.

| Grupo | Ouvir | Momento exato e hipótese |
|---|---|---|
| A | [keyboard-return-soft.wav](sons/keyboard-return-soft.wav) · 106 ms | `game/story/act1_descoberta/scene_1_quarto.rpy:133` — Envio da candidatura. Comparar com typing_short e testar o ponto no envio, antes da resposta. |
| A | [foley-card-touch.wav](sons/foley-card-touch.wav) · 50 ms | `game/logic/oficina_saude.rpy:100` — Só ao trocar etapas de posição de verdade. Substitui confirmação comum. |
| A | [foley-paper-slide.wav](sons/foley-paper-slide.wav) · 492 ms | `game/logic/oficina_trocado.rpy:93` — Uma vez quando Desfazer repõe a linha. Comparar com versão sem som. |
| A | [phone-vibrate-hand.wav](sons/phone-vibrate-hand.wav) · 344 ms | `game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:131` — Uma mensagem escrita. Comparar com a vibração longa. Não trocar automaticamente as chamadas. |
| A | [foley-wood-touch.wav](sons/foley-wood-touch.wav) · 128 ms | `game/scripts/mechanics/epilogo_vivo.rpy:175` — Ao guardar no quarto a escolha do mural. Reservar a confirmação para esse gesto. |
| B | [writing-pencil-tick.wav](sons/writing-pencil-tick.wav) · 242 ms | `game/scripts/mechanics/learning_activities.rpy:211` — Uma marca ao guardar a autoavaliação, inclusive se ficou pendente. Sem tom de aprovação. |
| B | [foley-fabric-touch.wav](sons/foley-fabric-touch.wav) · 265 ms | `game/logic/inventory.rpy:66` — Alternativa ao som de kit completo, em vez de item e acesso juntos. |
| B | [props-page-turn.wav](sons/props-page-turn.wav) · 540 ms | `game/scripts/mechanics/finais_tela.rpy:47` — Passagem manual de Pessoas para Final, substitui o papel longo. Manter silêncio ao voltar. |
| B | [click-toggle-on-soft.wav](sons/click-toggle-on-soft.wav) · 38 ms | `game/logic/jogos_ludicos.rpy:321` — No teste que acende o trecho do cordão, em vez do cabo de 4,37 s. |
| B | [click-toggle-off-soft.wav](sons/click-toggle-off-soft.wav) · 52 ms | `game/logic/jogos_ludicos.rpy:325` — Mesmo teste sem luz. Comparar com epilogo_interruptor. Manter o intervalo escrito. |
| C | [props-book-close.wav](sons/props-book-close.wav) · 204 ms | `game/story/rota_startup/st_08_casa_sem2.rpy:87` — Só na passagem de fim de dia com a frase da última página. Teste alternativo ao day_end. |
| C | [props-zip.wav](sons/props-zip.wav) · 611 ms | `game/logic/inventory.rpy:66` — Kit completo. Comparar com Tecido e com reward_access, uma opção por vez. |

## Como conferir antes de decidir

1. Na página, ouvir uma opção por vez. Em protótipo, comparar o trecho atual com a proposta no mesmo volume, mais uma passada sem som. Se o som for a única pista, falta texto. Se só repetir o botão, retirar.
2. Em computador e web, conferir cada cenário das oito propostas com teclado e Texto maior. Testar movimento e transições separadamente e ambos desligados (`game/screens.rpy:1076–1092`), efeitos em zero, Silenciar tudo e leitura em voz (`game/screens.rpy:1117–1145` para os volumes). O leitor tem prioridade. Apresentar o resultado uma vez ao concluir, sem roubar foco ou repetir a cada atualização. Não esperar o clipe terminar. Avançar, pular, voltar e carregar não devem duplicar avisos nem alterar a evidência.
3. Preservar as preferências separadas previstas em T03 e a voz de cena desligada por padrão. No piloto da onda 4, comparar reação curta, fala integral e leitura assistida isoladamente. Quando a fala já contém a reação, tocar uma só interpretação.
4. Pedir que a pessoa diga o que mudou e mostre qual passo testaria de novo. Observar se encontra isso sem ajuda e se volta por vontade própria. Sem prêmios por repetição, obrigação diária ou comparação social.

**Arquivos de apoio** — [Medições de todos os clipes](medidas.json), [vínculos, arquivos sem gatilho e linhas atuais](inventario.json), [transformações, transições e focos por arquivo](visual.json). As chaves de áudio são relativas a `game/`. “Indícios” incluem configuração e alternativas de código. A presença de um arquivo no catálogo não garante reprodução. As licenças do kit só valem para o kit. Não redistribuí sons do jogo ou vozes do elenco.
