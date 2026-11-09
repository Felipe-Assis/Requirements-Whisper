# Revisão da arte de Bia, Lorena e dos nomes do mapa

Revisão de 09/11/2026. Foram comparados os diffs de `characters.rpy`, `friends_data.rpy` e `mapa_cidade.rpy` com a base 76dda90, os PNGs novos e as composições do SDK.

As identidades, os IDs, os nomes e os figurinos das duas personagens permanecem. Bia conserva franja, olhos castanhos, camiseta amarela, mochila com golfinho e o conjunto alternativo lilás/verde. Lorena conserva cabelo ruivo, óculos, sardas, tatuagem, tablet, jardineira e conjunto de pesquisa. Os caminhos antigos continuam no projeto com os mesmos bytes.

Quinze imagens novas substituem o acabamento dos aliases de Bia e Lorena: sete de Bia e oito de Lorena. `positive` e `enthusiastic` agora usam a expressão positiva própria; `confident` e `concentrated` continuam compartilhando a pose neutra. Os retratos de mapa e contatos apontam para a mesma identidade atual. A inclusão dos seis participantes antes somente por fala já tinha sido revisada no lote anterior.

No mapa, apenas os rótulos visuais mudaram: Prédio da equipe e Bandejão têm nomes curtos; o primeiro foi deslocado para a esquerda e Orla para cima. Coordenadas de edifícios, áreas de clique, meios de transporte, agendas e nomes completos continuam iguais. Os nomes são desenhados depois dos edifícios para não ficarem cobertos pela arte vizinha.

## Evidência

- `harmonizacao`, ciclo13: 14 casos e 32 asserções aprovados. A fixture usa dois figurinos, três expressões e dois fundos, além dos contatos em duas configurações de texto.
- Coordenador inspecionou os trios original/neutro/claro e alternativo/pensativo/escuro e os contatos ampliados. Revisor inspecionou sete capturas representativas do lote. Não foi observado halo, recorte de rosto ou troca de identidade nessas composições.
- `revisao-visual-campus.md` registra os mapas Startup às 09h, 15h e 19h, com hashes. Os rótulos não colidem com os controles nas capturas observadas.
- Os testes Python de harmonização e figurinos passaram. A suíte ampla do motor continua separada desta aprovação visual.

Limites: os trios são composições de inspeção, não encontros novos do roteiro. O horário das duas cenas de fundo é preparado pela fixture, e não prova sincronização do relógio. Esta revisão não afirma uniformidade de todo o elenco.

## Fontes aprovadas

```text
97b59fb9765c141f8672d1b9f8ae5338fe35aabc2e271f204967eddb5412c8fd  game/data/characters.rpy
5d3ae53d95361667b9d8fea2770b91b580c83767f8f1254b23c6b568a78c78cd  game/data/friends_data.rpy
078acce6bf8624727bf272e2321ec08d4e0e212c394075b05663ca1107590e58  game/data/mapa_cidade.rpy
```

O contrato conserva os hashes e grupos de aliases anteriores no histórico. Somente os três grupos de Bia/Lorena recebem novos destinos aprovados; as sentinelas dos PNGs originais continuam ativas.
