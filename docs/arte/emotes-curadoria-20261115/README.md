# Curadoria de emotes — 15/11/2026

O registro passou de 41 para 55 momentos, escolhidos por fala e personagem visível. A frequência anterior era baixa porque a lista editorial tinha poucos pontos; não há detecção por pontuação. A nova curadoria inclui encontros de tempo livre nas três rotas. Os 15 tipos e seus arquivos existentes foram preservados. A fonte reproduzível é `tools/curadoria_emotes_20261115.json`.

Contagem por rota (cenas compartilhadas contadas à parte):

| Grupo | Antes | Depois | Tipos depois (quantidade) |
|---|---:|---:|---|
| Saúde | 12 | 16 | cansaço 3, confusão 1, constrangimento 2, dúvida 1, frustração 1, ideia 3, preocupação 2, reflexão 1, riso 1, surpresa 1 |
| Startup | 8 | 13 | afeto 2, alegria 1, alívio 1, confusão 1, constrangimento 1, ideia 1, reflexão 2, riso 2, surpresa 2 |
| Corporativo | 7 | 12 | afeto 1, alívio 1, constrangimento 3, determinação 1, frustração 1, ideia 1, preocupação 2, reflexão 1, riso 1 |
| Compartilhado | 14 | 14 | afeto 1, alegria 2, constrangimento 3, frustração 1, ideia 2, lembrança 1, reflexão 1, riso 2, surpresa 1 |

As imagens `emotes_*` foram capturadas pelo SDK 8.5.3 em cenas de teste, nas três rotas e com texto normal e maior. A comparação de câmera usa zoom 1,2; o manifesto registra erro máximo de 0,4 pixel na borda do emote. São capturas da primeira revisão e antecedem as novas artes de Otávio e Edson; as imagens `novo_*` abaixo usam as artes atuais.

`python -m unittest tools.test_emotes`: 5 testes aprovados. No SDK, `inspecao_emotes::tres_personagens`: 6 casos aprovados; `inspecao_camera::quatro_capturas`: aprovado. A suíte `emotes_personagens` teve 26 casos aprovados e um timeout em `n2_load_atravessando_troca_de_pessoa`; isso impede declarar a regressão de load aprovada nesta execução. Os testes usaram snapshot e diretórios de save isolados em X:.

O motor e suas preferências não foram alterados. A exclusão do diretório temporário `X:/dev-tmp/requirements-whisper/emotes-curadoria-worker-20261115` foi bloqueada pela política da ferramenta; permanece para limpeza pelo coordenador.

## Revisão das quatro primeiras semanas

Após a primeira revisão (55 momentos), a lista chegou a 79: saúde 16→22, Startup 13→20, Corporativo 12→23 e compartilhados 14. A curadoria continua pontual e os 15 tipos continuam disponíveis. Exemplos: Edson demonstra frustração quando a VPN volta a impedir o trabalho; Bia se preocupa com a duplicação para as colegas; a médica se constrange ao contar a correção de dados enviados; Otávio agradece a anotação que permitiu encontrar o problema. Cada item é identificado pelo texto exato e arquivo, não pela pontuação ou pelo número de linha; o gerador exige um único literal correspondente.

Entre os 14 arquivos principais iniciais por rota, a quantidade sem momento caiu de 7 para 5 em Saúde, de 7 para 4 em Startup e de 9 para 4 em Corporativo. A maior sequência de arquivos sem momento caiu, respectivamente, de 4 para 2, de 3 para 1 e de 6 para 2. Esses números contam arquivos em ordem nominal, não duração de jogo nem caminhos efetivamente escolhidos; cenas de casa e caminhos condicionais podem não ter personagem visível.

Nos arquivos de tempo livre das semanas 1–4, labels sem momento passaram de 12/17 para 8/17 em Saúde, de 37/39 para 33/39 em Startup e de 43/45 para 37/45 em Corporativo. Labels incluem abertura, descanso e ações opcionais, inclusive narração sem personagem visível; não são uma sequência obrigatória de cenas. Ainda há trechos sem emotes, por escolha editorial e porque as atividades são alternativas.

As oito imagens `novo_*` mostram falas reais de cenas opcionais, incluindo pelo menos duas por rota, em texto maior. O teste salta diretamente para os labels e instala fundos de teste da rota, portanto não demonstra o percurso completo do mapa nem necessariamente o fundo específico de cada encontro. Capturas de Otávio e Edson usam snapshot da main `05b86e3`, com as artes aprovadas; suas medidas de cabeça foram recalculadas porque divergiam dos PNGs atuais, sem mudar os próprios PNGs. São amostras visuais e não substituem revisão humana de todas as poses, combinações de HUD e enquadramentos.

O timeout anterior não foi convertido em sucesso: na primeira execução o load voltou ao início e a espera por Helena expirou. Em novo snapshot isolado da main, o caso dirigido passou com quatro verificações e a suíte completa passou com 27 casos e 120 verificações; não foi possível reproduzir nem determinar a causa do timeout anterior. A suíte nova passou 8 casos e 16 verificações, e o teste Python no snapshot atualizado passou os 5 casos após recalibrar as duas medidas. O diretório temporário já mencionado permanece preservado pelo bloqueio de exclusão, junto dos saves sintéticos e capturas originais.

## Saídas e procedência

As saídas originais estão em [logs](logs/): [timeout e falha originais](logs/sdk-timeout-anterior.txt), [load dirigido](logs/sdk-load-dirigido.txt), [suíte de 27 casos](logs/sdk-emotes-completo.txt), [Python](logs/python-snapshot.txt) e [oito cenas](logs/sdk-curadoria-oito.txt). Foram extraídas do campo `aggregated_output` dos eventos de comando da sessão Codex `01a1dedb-6a56-7d81-9c62-4f2fb969c1d5`; o Git normaliza os fins de linha, e o arquivo Python também inclui o status Git produzido pelo mesmo comando. O [manifesto](evidencia-manifesto.json) registra linhas da sessão, horários, códigos de saída e hashes dos extratos originais, dos arquivos normalizados no Git e das oito capturas.

O teste dirigido e a suíte de 27 casos usaram snapshot da main `e0ad621` com a curadoria de 55 momentos. A suíte de oito e o teste Python usaram o snapshot posteriormente atualizado a partir da main `05b86e3`, com os dados, âncoras e teste depois registrados em `c9f2816` e `68277ea`; os três arquivos do snapshot foram comparados byte a byte com o commit final. O hash agregado no manifesto identifica o conteúdo atual do snapshot, excluídos bytecode e cache, e não é apresentado como hash medido nas execuções anteriores. O snapshot usa cópia de fontes com sobreposição dos arquivos do trabalho, não um checkout limpo de um único commit.
