# Produção das variantes por situação

Lote de 11/11/2026. Plano executável: [audio-trilhas-situacoes-jobs.json](audio-trilhas-situacoes-jobs.json).

- [x] Ler direção, cenas e contextos de cada rota.
- [x] Conferir ambiente, referências e hashes; criar oito jobs.
- [x] Gerar as oito variantes com ACE-Step 1.5 2B Turbo.
- [x] Conferir duração, loudness, clipping, emendas e diferença técnica.
- [x] Entregar masters, trechos de audição e relatório ao integrador.

## Contexto usado

Saúde: modelagem e implementação pedem foco seco, diferente da escuta clínica. O aniversário de segurança é uma festa pequena no próprio escritório, com bolo, cartões e equipe próxima.

GranaGo: foco cobre requisitos, arquitetura e testes. O lançamento envolve revisão das lojas, exclusão de conta, flags e carga do começo do semestre; tensão deve seguir o problema real do ramo. A celebração no terraço marca mil estudantes no beta, enquanto a retenção ainda é uma preocupação. Não é vitória total nem o pitch do demo day.

Compasso: foco acompanha leitura do legado e dependências. Na implantação a carga histórica viola o critério de zero corrupção e exige reversão parcial; o texto explicita que nenhum serviço parou. A homenagem reconhece 25 anos de trabalho de Jorge e depois abre espaço para a conversa sobre aposentadoria e documentação. O arranjo de celebração deve sair quando o silêncio da cena pede atenção.

## Método

Saúde usa `music__saude_escritorio`, GranaGo usa `music__startup` e Compasso usa `music__corporativo`, sempre a partir do raw da produção própria. As bases e masters anteriores permanecem intactos.

O ACE-Step fixa a duração de `cover` no áudio de referência, ignorando `duration`. As bases têm cerca de 64 segundos; para cumprir os loops de 75–90 segundos, o helper cria uma cópia condicionante de 88 segundos por rota. Aplica crossfade de um segundo e correção local da emenda à base, repete esse loop e recorta 88 segundos. O plano guarda os caminhos e SHA256 da referência original e da cópia. Esta cópia serve ao condicionamento, não substitui a base no jogo.

Cada variante tem seed própria, prompt contextual e força de cover entre 0,42 e 0,48 para permitir contraste preservando identidade. A entrega usa o editor existente para emenda em compassos e normalização sem compressão: todas as variantes em −20 LUFS, como as bases existentes; o runtime aplica os volumes contextuais. O teto de true peak fica em −2 dBTP antes do Vorbis. A validação usa o OGG decodificado.

Saídas: `X:/audio-local/producao/requirements-whisper-20261111/trilhas-situacoes-20261111/`. Raw, masters, referências, metadados, trechos e relatório técnico ficam fora do repositório. Geração no Python de `ACE-Step-1.5/.venv`, ambiente `X:/audio-local/ambiente.ps1` e `ACESTEP_CHECKPOINTS_DIR=X:/audio-local/cache/acestep`; análise CPU no ambiente Chatterbox já existente, que contém pyloudnorm.

Não houve escuta subjetiva por este agente. Aprovação estética e teste com o áudio da cena devem ser distinguidos da validação de sinal e da integração automatizada.

## Resultado técnico

Na retomada, `job_is_complete` confirmou as duas variantes Saúde; foram gerados apenas os seis jobs pendentes. Os oito raws foram preservados. A decisão final de mix padronizou o master em −20 LUFS, sem nova geração. Nenhuma faixa exigiu limitação por pico ou compressão.

| Variante | Segundos | LUFS OGG | dBTP OGG | Delta da emenda |
| --- | ---: | ---: | ---: | ---: |
| saude_foco | 83.721 | -20.000 | -5.326 | 0.000803 |
| saude_celebracao | 85.000 | -19.978 | -6.754 | 0.000572 |
| startup_foco | 85.000 | -19.986 | -6.628 | 0.000088 |
| startup_tensao | 85.384 | -20.034 | -3.715 | 0.001631 |
| startup_celebracao | 84.445 | -20.032 | -2.787 | 0.001143 |
| corporativo_foco | 84.545 | -19.994 | -3.875 | 0.007563 |
| corporativo_tensao | 83.478 | -20.004 | -4.886 | 0.000668 |
| corporativo_celebracao | 85.000 | -20.000 | -5.471 | 0.000084 |

Os oito OGGs têm zero amostras clipadas e passam novamente em `job_is_complete` após o mastering. Metadados registram job, referências, SHA256 do raw, master e entrega, além do hash da entrega anterior ao mastering. `verificacao-situacoes.json` contém diferenças espectrais em relação à base e sete comparações entre variantes da mesma rota. Essas medidas mostram contraste de sinal; não aprovam a direção artística.

Os diretórios `masters/` e `audicao/` contêm os WAVs de entrega e trechos de 12 segundos, mais emendas de quatro segundos para revisão humana. A tentativa inicial com caminho padrão de checkpoints foi interrompida; seus 57 arquivos auxiliares recém-baixados (24.503.778 bytes) foram removidos. O cache compartilhado existente foi preservado. Nenhum container Docker foi criado ou usado nesta frente.
