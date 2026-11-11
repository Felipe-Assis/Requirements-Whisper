# Produção de áudio — execução

Plano: `audio-direcao.md`, `audio-personagens.md` e `audio-inventario.md`. Autorização do autor em 11/11/2026 para executar, inclusive baixar Qwen VoiceDesign e Base.

TodoWrite indisponível. Uma etapa em andamento:

1. **Em andamento:** baixar VoiceDesign e Base; preparar manifesto e testes dos processos de edição.
2. **Em andamento:** gerar candidatos de identidade vocal e apresentar o primeiro lote para escolha do autor.
3. Pendente: produzir sons de interface, quests e documentos; trilhas e ambientes por família; efeitos físicos e travessias.
4. Pendente: produzir as interjeições e vocalizações com referências de voz escolhidas.
5. Pendente: conferir arquivos, loops, origem e cobertura; entregar pacote para escuta; integrar somente material aprovado ao runtime.

Decisões de execução:

- Produção e cache permanentes em `X:\audio-local\producao\requirements-whisper-20261111`; downloads reutilizam `X:\audio-local\cache`.
- Worktree de ferramentas/documentação em `X:\dev-tmp\Requirements-Whisper\audio-producao\worktree`, branch `audio-producao`. Não modificar o trabalho de favores que está em andamento na main.
- Ruling: a etapa E será feita por processamento com NumPy/SoundFile/SciPy já disponíveis — é um editor equivalente para síntese, cortes, fades e loops reproduzíveis, sem instalar um aplicativo extra. Isso não substitui aprovação auditiva.
- Ruling: `gerado`/`tecnicamente conferido` não significa `aprovado pelo autor` nem `integrado`. Casting exige referência individual escolhida; silêncio e mensagens sem voz permanecem conforme o plano.
- Ruling: a implementação de novos sistemas de áudio no jogo depende da audição do material e da estabilização das alterações paralelas de quests. Produzir arquivos e pontos de ligação agora não autoriza sobrescrever esse trabalho.

Verificação prevista: operações de edição testadas com sinais conhecidos; WAV/OGG decodificáveis, valores finitos, presença de sinal, formato e duração; início/fim de loops; manifesto por arquivo com modelo, prompt, seed, referência, edição e estado de revisão.
