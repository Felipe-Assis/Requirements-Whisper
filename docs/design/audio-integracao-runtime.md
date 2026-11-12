# Integração dos áudios no jogo

Registro da entrega 1.6.1-audio. A revisão posterior [Uso real e primeira correção](audio-auditoria-uso.md) descreve a versão 1.7.1-audio, o aproveitamento baixo identificado e os ajustes. Os números de execução e tamanho abaixo pertencem ao pacote histórico.

Pedido de 11/11/2026: disponibilizar os áudios produzidos no jogo e no pacote distribuído. Os sintetizadores, referências, raw e alternativas permanecem fora do runtime; o jogo recebe somente takes indicados e recursos escolhidos.

TodoWrite não está disponível nesta sessão; acompanhamento equivalente:

1. Concluído: conferir callbacks/eventos existentes e selecionar os arquivos de entrega.
2. Concluído: instalar 992 arquivos (128.049.880 bytes), com manifesto e hashes; 767 gestos vocais de 59 identidades.
3. Concluído: integrar ambiente/música/viagem, UI e reações vocais sem eventos repetidos por redraw.
4. Concluído: 76 testes de regras e sete casos no Ren’Py (18 asserções); Saúde, Startup e Corporativo chegaram ao epílogo sem erros nem arquivos de áudio ou imagem ausentes.
5. Concluído: pacote Windows 1.6.1-audio gerado e conferido; integração entregue na main local.

Decisões: ambiente em canal próprio; efeitos e UI separados; callbacks consultam o fundo real e preservam a faixa quando o contexto é igual. Vozes usam as referências fixadas, gestos compatíveis com o texto e marcações específicas de riso. Preferências do usuário continuam nos mixers nativos. Os hooks adicionam-se aos existentes e não substituem comportamento da história.

Arquivos novos: tools/audio/install_game.py (cópia e manifesto), game/logic/audio_local.rpy (execução), game/data/audio_local.json (dados escolhidos), tools/test_audio_local.py e game/tests/audio_local.rpy (verificação). Alterações pontuais nos eventos de favores e na sequência de viagem; sem reescrever os roteiros em revisão paralela.

O banco inclui as 59 identidades planejadas; 44 personagens estão declarados atualmente e recebem a referência correspondente pelo callback. As outras identidades ficam disponíveis para as futuras cenas. Ter um arquivo instalado não cria uma fala ou uma aparição nova.

As interjeições acompanham aberturas compatíveis do texto, com intervalo mínimo de três linhas; risos têm marcações narrativas explícitas. As passagens completas exercitaram 5 vozes em Saúde, 5 em Startup (incluindo os risos de Davi e Tainá) e 3 em Corporativo. Isso confirma execução nesses percursos, sem representar uma audição humana de todas as 767 células ou todas as combinações de sidequests.

O mapeamento cobre 87 cenários. Prova sem trilha, projeção do cineclube, conversa após a chuva e chuva na casa de Joice respeitam condições da narrativa. Durante a travessia o ambiente da sala sai com fade; no destino, o ambiente retorna pelo fundo real. A voz reduz trilha e ambiente sem alterar a preferência do mixer.

A revisão independente identificou a trilha incorreta nos créditos; o resolver agora preserva o tema previsto para esse fundo. Também foi corrigido o reenfileiramento repetido de música antiga durante o fade. O teste específico de redraw/fade passou no motor.

Lint do SDK 8.5.3: saída 0, sem problemas de áudio. Há um aviso preexistente no teste paralelo `game/tests/gestos_figurinos.rpy:725` sobre prioridade init 1000; os testes não entram no pacote. O ZIP será uma fotografia do checkout compartilhado, incluindo as revisões visuais e narrativas presentes, e não somente do commit de áudio.

Pacote: `X:\dev-tmp\Requirements-Whisper\entregas\1.6.1-audio\TheRequirementsWhisperer-1.6.1-audio-win.zip`.
Tamanho: 1.101.794.843 bytes no ZIP (1,10 GB; 1.050,75 MiB), 1.200.988.415 bytes descompactados (1,20 GB). Os 992 arquivos de áudio e o manifesto foram conferidos por hash dentro do ZIP. Não contém diretórios de testes, documentação, ferramentas ou saves do projeto. SHA256 e detalhes estão em `docs/validacao/audio-runtime/pacote.json` e ao lado do ZIP.

A audioteca HTML foi aberta no Chromium: 2.017 tomadas, exatamente 992 marcadas como instaladas, sem erro JavaScript. As alternativas ficam fora do jogo; sintetizadores e modelos continuam em `X:\audio-local`.
