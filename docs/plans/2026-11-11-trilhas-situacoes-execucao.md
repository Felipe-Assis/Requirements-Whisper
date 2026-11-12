# Execução da direção musical por lugar e situação

O autor autorizou executar os ajustes da auditoria e produzir novos recursos quando necessários. Especificação: `docs/design/audio-trilhas-lugares-situacoes.md`, oito variantes sobre as 36 trilhas existentes. Projeto de destino: `Renpy Projects/Requirements-Whisper`.

TodoWrite não está disponível; acompanhamento equivalente, com exatamente uma etapa em andamento:

1. Concluído: contratos e responsabilidades distribuídos, instalador protegido por quatro testes.
2. Concluído: oito variantes geradas/validadas, referências e hashes preservados, 83–85 segundos por loop, cerca de −20 LUFS, sem clipping. Instalador inclui o lote completo com procedência.
3. Concluído: contexto por atividade/ramo, silêncio e transições; 106 deixas vocais e 28 ações SFX conectadas, sem duplicar os antigos disparos especiais.
4. Concluído: 123 testes CPU, dez casos gerais de áudio, dez de direção/crossfade e matriz de favores (126 casos/405 asserções); seis campanhas até o epílogo sem erros ou áudio ausente. Checagem adicional de atividades em fechamento.
5. Concluído: audioteca/documentação atualizadas, pacote Windows conferido por hash, entrega na main local e retenção de temporários registrada.
6. Concluído: frente paralela NPCs e objetos integrada; dados e guardas passaram em testes CPU, efeito dirigido verificado no motor. Percursos entram na etapa 4.
7. Concluído: varredura e brainstorming documentados; foco delimitado nos exercícios/oficinas, dois novos sinais curtos para fim de dia e conclusão de favor, seis encerramentos e duas chegadas conectados. Crossfade nativo com sobreposição comprovada no SDK.

Responsabilidades: worker de produção cuida do novo plano de geração e evidências externas; worker de integração cuida das regras musicais e gatilhos, preservando os roteiros em revisão paralela; coordenador instala os assets e atualiza a audioteca; revisor independente verifica os diffs e critérios. Nenhum worker faz commit isolado. Modelos e masters permanecem em `X:\audio-local`; descartáveis em `X:\dev-tmp\Requirements-Whisper\trilhas-situacoes`.

Ruling: manter os oito IDs já definidos, priorizando referência de cada rota, sem gerar nova identidade musical por sala. Tensão depende de acontecimento real; resultado misto não recebe celebração automática. O custo de uma escolha artística inadequada é revisão da variante, não substituição cega de todas as faixas existentes.

Ampliação autorizada: o terceiro worker, depois de transmitir seus achados musicais, assume direção e distribuição de interjeições, risadas e objetos no roteiro. Ownership: `game/data/audio_voice_cues.json`, novo `game/data/audio_sfx_cues.json`, teste e documento próprios. Coordenador faz o hook no runtime após a edição musical, evitando conflito. Reaproveitar recursos; novos gestos só com demanda concreta.

Ruling: referências condicionantes musicais derivadas dos raw próprios podem ser estendidas com edição documentada para cerca de 88 segundos; ACE-Step cover usa a duração da referência. Preservar o raw anterior e registrar hash da base e da derivação, para cumprir loops mais longos sem sobrescrever a produção anterior.

Ownership de roteiros concedido ao worker musical para marcadores mínimos: `st_18_lancamento.rpy`, `co_18_implantacao_avaliacao.rpy`, `co_14_comemoracao.rpy`, `scene_20_deploy_final.rpy` e `06_cineclube.rpy`. Falas e gates de jogo permanecem; o marcador delimita a intenção sonora do trecho. Ler antes/depois e registrar justificativa nos gatilhos.

Retomada após encerramento interno Rust informado pelo autor: nenhum worker anterior permaneceu ativo; nenhum Python de geração permanecia em execução. Duas entregas Saúde tinham metadados e SHA256 válidos, confirmados por `job_is_complete`; somente as seis faltantes foram retomadas. Os quatro testes do instalador passaram novamente. Diff parcial de `audio_local.rpy`, helper e plano foram preservados para completar, sem reiniciar a produção pronta. Demais processos preexistentes foram preservados.

Ruling de mix: as oito entregas usam cerca de −20 LUFS, alinhadas às bases anteriores; a redução para foco, conversa e voz ocorre no canal, evitando somar master muito baixo a ganho de cena baixo. Sem compressão; true peak das entregas entre −6,75 e −2,78 dBTP. O worker validou os oito hashes e preservou os dois raws Saúde anteriores.

Verificação adicional de atividades concluída: cinco casos e 26 asserções no SDK. O crossfade foi corrigido com evidência real de duas posições avançando e cauda terminando; a configuração de sincronismo global bloqueava a cauda na primeira versão. Foram preservados o diagnóstico e o log final.

Limpeza: revisão automática recusou `Remove-Item` dos temporários próprios, mesmo após conferir os caminhos resolvidos, com razão `blocked by policy`. Retidos `X:\dev-tmp\Requirements-Whisper\trilhas-situacoes\validacao`, `tests`, `npcs` e `crossfade` (logs e saves de teste). Não houve contorno da política. Responsável pelo registro: coordenador da entrega. Nenhum processo SDK/modelo ficou ativo; servidores preexistentes de outros trabalhos foram preservados. Masters, raws, referências e pacote final são entregas intencionais no X:, não descartáveis. Não foram criados containers ou worktrees.
