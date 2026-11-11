# Produção de áudio — execução

Plano: `audio-direcao.md`, `audio-personagens.md` e `audio-inventario.md`. Autorização do autor em 11/11/2026 para executar, inclusive baixar Qwen VoiceDesign e Base.

TodoWrite indisponível. Uma etapa em andamento:

1. **Concluído:** VoiceDesign e Base baixados; manifesto inicial com 387 tarefas, ampliado para 408 pela cobertura de salas e noite. Vinte e três testes de edição, exportação, briefings, referências, retomada e ligações passando.
2. **Concluído:** primeiro lote de 12 candidatos entregue; seis referências escolhidas pelo autor em `audio-casting-escolhas.json`.
3. **Concluído:** 32 trilhas, 58 ambientes, 151 efeitos físicos e 49 sons de UI/eventos gerados. Retomada testada sem regenerar arquivos; ajuste inicial de volume executado.
4. **Concluído:** 96 palavras/interjeições e 24 vocalizações com as seis referências escolhidas; arquivos conferidos tecnicamente, com revisão artística pendente.
5. **Concluído:** 118 candidatos A/B para 59 pessoas; próximos candidatos pedem direção carioca, sem presumir escolha dos ainda não ouvidos. Lote de quatro validado na RTX 5070 Ti: quatro referências em 46,68 s, pico inicial de reserva PyTorch 6,14 GiB; a reserva chegou a 8,04 GiB e o uso total observado a cerca de 14 GB. CPU preparou arquivos e revisão em paralelo; não carregar um segundo modelo na GPU com essa margem.
6. **Em andamento:** entrega técnica e integração das ferramentas/documentação na main. Conferidos 528 arquivos, 241 masters e 86 aliases de cenário; nenhuma falha técnica. Pico máximo medido por oversampling 4x: -1,87 dBTP. A menor razão RMS mono/estéreo foi 0,825; não houve cancelamento grave na conversão para mono.
7. Pendente, depende da escuta do autor: escolher as outras referências, revisar reações/sons/loops e integrar somente material aprovado ao runtime. Não assumir aprovação dos candidatos A por preferência no primeiro lote.

Decisões de execução:

- Produção e cache permanentes em `X:\audio-local\producao\requirements-whisper-20261111`; downloads reutilizam `X:\audio-local\cache`.
- Worktree de ferramentas/documentação em `X:\dev-tmp\Requirements-Whisper\audio-producao\worktree`, branch `audio-producao`. Não modificar o trabalho de favores que está em andamento na main.
- Ruling: a etapa E será feita por processamento com NumPy/SoundFile/SciPy já disponíveis — é um editor equivalente para síntese, cortes, fades e loops reproduzíveis, sem instalar um aplicativo extra. Isso não substitui aprovação auditiva.
- Ruling: `gerado`/`tecnicamente conferido` não significa `aprovado pelo autor` nem `integrado`. Casting exige referência individual escolhida; silêncio e mensagens sem voz permanecem conforme o plano.
- Ruling: a implementação de novos sistemas de áudio no jogo depende da audição do material e da estabilização das alterações paralelas de quests. Produzir arquivos e pontos de ligação agora não autoriza sobrescrever esse trabalho.
- O autor escolheu Joice = antiga Tainá B; Emily B; Tainá A; Valéria A; Jorge B; Seu Ivo A. Nenhuma referência compartilhada entre os seis. Próximos candidatos pedem português brasileiro do Rio, carioca discreto, e contraste de timbre/ritmo/ressonância; preservar os atuais.
- Diagnóstico de exportação: `sf.write` de OGG longo encerrou o processo Windows com stack overflow (`-1073741571`). Escrita em blocos de 8192 frames passou no mesmo áudio e no teste estéreo de 64 s. Lote musical retomado; nova interrupção nativa após 11 trilhas (`-1073741819`, no offload do modelo) exige retomar em processo novo com diagnóstico habilitado.
- Cobertura atualizada durante o trabalho paralelo: 24 aliases de ambientes dos favores e 21 variantes noturnas adicionados às 41 declarações anteriores. As 86 ligações propostas estão em `audio-ligacoes-cenarios.json`; a igualdade com os aliases das fontes deve ser reconferida na entrega.
- Volume inicial: música -20 LUFS, ambientes -26 LUFS e efeitos físicos em torno de -20 LUFS, com limite de pico prioritário. Medição de true peak aproximada por oversampling 4x. Não normalizar referências selecionadas depois do uso nem aplicar LUFS a cliques curtos.
- O teste de Qwen com `HF_HUB_OFFLINE=1` falhou em consulta de metadados do próprio carregador, mesmo com os pesos locais. Retomado com consulta habilitada e cache preservado; não houve novo download de pesos nem troca de checkpoint.

Pedidos paralelos de 11/11: a revisão de energia foi feita por leitura e execução isolada das funções, sem mudar balanceamento. Os ajustes visuais de notificação/ícones/coração foram coordenados com a frente HUD que já possui esses arquivos; registro em `X:/dev-tmp/Requirements-Whisper/audio-producao/hud-coordenacao.md`. Não sobrescrever o trabalho dessa frente.

Revisão final da branch em contexto novo: dois P2 reproduzidos em CPU e corrigidos. A masterização valida stagings antes de substituir a entrega e guarda journal por tarefa para retomar interrupção entre arquivos e metadado, sem sobrescrever edição externa. Bancos só são pulados na retomada se a referência fixada também corresponder à usada na tomada. O caso de música com três compassos agora é recusado, pois não preservava compassos inteiros; as faixas atuais de 64 s não foram afetadas. Cinco testes novos cobrem as falhas; suíte 22/22 passou. Retomada real de Base e Chatterbox retornou zero tarefas pendentes; masterização não reescreveu arquivos já concluídos.

Conferência das fichas durante a produção: a tabela de participações tem três colunas e a direção vocal estava sendo confundida com a origem da cena. O extrator agora identifica a coluna pelo cabeçalho, em todas as tabelas. Novo teste reproduziu a falha de Neusa e passou com a correção; suíte 23/23. Os 16 candidatos das oito participações foram preservados em `history/brief-corrigido`, com o motivo, e retirados da entrega ativa para regeneração. Nenhuma das seis referências escolhidas foi alterada.

Entrega: `AUDICAO.md`, `CONTRASTE-VOZES.md`, `verificacao.json` e `provenance/conferencia-final.json` na pasta de produção. Metadados por tomada incluem hashes da entrega e do raw, revisão do modelo, commit do sintetizador e referência quando aplicável. `provenance` preserva instalação e freezes. A comparação auxiliar considera as seis referências escolhidas e o candidato A das outras pessoas como ponto inicial para contraste, sem aprová-lo; B permanece disponível. Os 16 candidatos corrigidos já foram regenerados e conferidos.

Verificação prevista: operações de edição testadas com sinais conhecidos; WAV/OGG decodificáveis, valores finitos, presença de sinal, formato e duração; início/fim de loops; manifesto por arquivo com modelo, prompt, seed, referência, edição e estado de revisão.
