# Produção de áudio — execução

Plano: `audio-direcao.md`, `audio-personagens.md` e `audio-inventario.md`. Autorização do autor em 11/11/2026 para executar, inclusive baixar Qwen VoiceDesign e Base.

TodoWrite indisponível. Uma etapa em andamento:

1. **Concluído:** VoiceDesign e Base baixados; manifesto inicial com 387 tarefas. Doze testes de edição, exportação, briefings e referências passando.
2. **Concluído:** primeiro lote de 12 candidatos entregue; seis referências escolhidas pelo autor em `audio-casting-escolhas.json`.
3. Pendente: completar trilhas, ambientes, efeitos físicos e travessias. Os 49 sons de UI/eventos e 11 trilhas foram gerados; a retomada foi testada sem regenerar arquivos.
4. **Em andamento:** produzir as interjeições e vocalizações com as seis referências escolhidas. Demais candidatos serão produzidos com direção carioca; sem presumir escolha dos candidatos ainda não ouvidos.
5. Pendente: conferir arquivos, loops, origem e cobertura; entregar pacote para escuta; integrar somente material aprovado ao runtime.

Decisões de execução:

- Produção e cache permanentes em `X:\audio-local\producao\requirements-whisper-20261111`; downloads reutilizam `X:\audio-local\cache`.
- Worktree de ferramentas/documentação em `X:\dev-tmp\Requirements-Whisper\audio-producao\worktree`, branch `audio-producao`. Não modificar o trabalho de favores que está em andamento na main.
- Ruling: a etapa E será feita por processamento com NumPy/SoundFile/SciPy já disponíveis — é um editor equivalente para síntese, cortes, fades e loops reproduzíveis, sem instalar um aplicativo extra. Isso não substitui aprovação auditiva.
- Ruling: `gerado`/`tecnicamente conferido` não significa `aprovado pelo autor` nem `integrado`. Casting exige referência individual escolhida; silêncio e mensagens sem voz permanecem conforme o plano.
- Ruling: a implementação de novos sistemas de áudio no jogo depende da audição do material e da estabilização das alterações paralelas de quests. Produzir arquivos e pontos de ligação agora não autoriza sobrescrever esse trabalho.
- O autor escolheu Joice = antiga Tainá B; Emily B; Tainá A; Valéria A; Jorge B; Seu Ivo A. Nenhuma referência compartilhada entre os seis. Próximos candidatos pedem português brasileiro do Rio, carioca discreto, e contraste de timbre/ritmo/ressonância; preservar os atuais.
- Diagnóstico de exportação: `sf.write` de OGG longo encerrou o processo Windows com stack overflow (`-1073741571`). Escrita em blocos de 8192 frames passou no mesmo áudio e no teste estéreo de 64 s. Lote musical retomado; nova interrupção nativa após 11 trilhas (`-1073741819`, no offload do modelo) exige retomar em processo novo com diagnóstico habilitado.

Verificação prevista: operações de edição testadas com sinais conhecidos; WAV/OGG decodificáveis, valores finitos, presença de sinal, formato e duração; início/fim de loops; manifesto por arquivo com modelo, prompt, seed, referência, edição e estado de revisão.
