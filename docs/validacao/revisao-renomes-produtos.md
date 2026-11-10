# Revisão dos renomes — 10/11/2026

O diff final contra `HEAD` foi conferido por arquivo. Em **61 arquivos**, o conteúdo atual corresponde exatamente à substituição por palavra inteira `Trocado` → `GranaGo` e `Farol` → `Compasso`, admitindo as variantes em maiúsculas. São 57 arquivos Ren’Py e quatro Python: `tools/test_chat_contextual.py`, `tools/build_full_catalog.py`, `tools/arte/galeria/gerar_galeria.py` e `tools/arte/montar_mapa.py`. Não houve outras alterações nesses arquivos, após normalizar apenas as quebras CRLF/LF para comparar o texto.

As duas variantes em maiúsculas aparecem na folha de entrevista em `game/logic/interiores_integracao.rpy` e na descrição do quadro de arquitetura em `game/story/rota_corporativo/co_13_arquitetura.rpy`. A busca por Trocado, Miúdo e Farol como palavras isoladas não encontrou ocorrências nos `.rpy` ativos fora de `game/tl/`; identificadores e caminhos com `trocado`, `farol` e `miudo` continuam existentes e não foram renomeados.

Há duas exceções explícitas aos renomes nas fontes existentes, ambas conferidas: `game/options.rpy` muda somente a versão de `1.4.2-arte` para `1.4.3-identidades`; `game/story/rota_startup/st_01_chegada.rpy` substitui a piada que dependia do nome Trocado por **“O app é Go. O celular é que ainda tá no loading.”**. O restante desse roteiro equivale aos renomes, com ações, condições e avanço de tempo preservados.

## Interfaces e coerência

As cinco screens de `oficina_trocado`, `oficina_farol`, `oficina_saude`, `artefatos_vivos` e `joice_previa` têm alterações intencionais de marca, cores, estilos e composição do histórico. A comparação das linhas de ações, estado, condições, atalhos e seleção confirmou sua preservação. O novo `game/ui/styles/produtos.rpy` reúne estilos e o cabeçalho que escolhe nome, símbolo e aparência pela rota. Não acrescenta estado de jogo, critérios, recompensas ou passos concluídos. A versão final usa GranaGo violeta/lima; o texto dos controles desabilitados dos três produtos tem contraste reforçado. A verificação no motor e as capturas estão no [relatório das identidades](identidades-produtos.md).

**SGC continua sendo o legado. Compasso é o módulo novo**, que cresce ao lado dele e traduz seus dados. O campo de domínio `produto: SGC` da rota corporativa e as referências a JSF/Oracle foram preservados; isso não renomeia o SGC como Compasso. ByeByeFumo também mantém seu nome.

## Contrato de preservação

Na primeira revisão, ainda com a direção Miúdo, o verificador apresentou `REVIEW`, com zero erros e seis ocorrências `source.review_drift`. Foram encadeadas as seis entradas já existentes abaixo, cujo diff era exclusivamente o renome por palavra inteira:

- `game/data/character_names.rpy`
- `game/data/friends_data.rpy`
- `game/data/intermissoes_corporativo.rpy`
- `game/data/mapa_cidade.rpy`
- `game/data/routes.rpy`
- `game/story/intermissoes/startup/mentoria.rpy`

Na revisão final GranaGo, **cinco** dessas entradas voltaram a apresentar drift. Seus hashes da etapa Miúdo foram acrescentados a `previous_reviews` e os hashes correntes passaram a apontar aos bytes GranaGo. `game/data/intermissoes_corporativo.rpy` já correspondia à revisão Compasso e permaneceu intacto, sem duplicar a mesma aprovação.

Cada `original_sha256` permanece intacto. As revisões anteriores conservam hash, justificativa e documento. Os hashes da etapa Miúdo também foram conferidos contra o conteúdo de `HEAD` com os renomes daquela etapa, materializado em CRLF, o formato físico usado pelo contrato neste checkout Windows.

As outras quatro fontes alteradas que aparecem em `source_files` não têm hash histórico referenciado pelos manifests e não geraram drift. Não foram criadas entradas só para ampliar o escopo. `baseline_commit`, documentos, assets, aliases e sentinelas textuais/literais do contrato permanecem iguais. Os manifests históricos não foram escritos.

## Verificação

Após o encadeamento, `python -B tools/check_catalog_preservation.py` passou com **508 verificações, zero falhas e zero alterações a revisar**. Os **13 testes** de `python -B -m unittest tools.test_catalog_preservation` passaram, incluindo detecção de drift futuro, original forjado e documento ausente. `git diff --check` também passou.

O resultado estático não certifica uma partida, uma mídia nova ou os serviços externos. Esta revisão de fontes não aprova arquivos de arte nem regrava referências históricas.
