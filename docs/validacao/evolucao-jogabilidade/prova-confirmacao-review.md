# Revisão independente — confirmação manual da Prova

Alvo: `f065f4f..6d9b70aa498ed5e84cfb4bc75392d157d1f99dd2`, branch Sol. Produção em `67b1085`; evidências em `6d9b70a`.

## SPEC: aprovado

A folha usada dentro de `prova_questao` passa a alterar o estado local de seleção, e a confirmação continua sendo a ação que retorna a resposta. Desfazer limpa a seleção; voltar cancela. O botão de ID preservado `prova_resolver` revela uma orientação contextual e não chama retorno nem registra resposta ou nota. A orientação da segunda questão reconhece a hipótese como alternativa justificável. As opções e a lógica de pontuação e registro preexistentes não foram modificadas.

A folha compartilhada continua atendendo à chamada direta da Mostra. Os testes apresentados abrangem as duas questões, prévia, desfazer, confirmação manual, orientação antes e depois da seleção, escolha alternativa, Escape, save/load e rollback; os eventos repetidos de Enter na orientação não confirmam a resposta nos casos testados. As escolhas de foco exercitadas são evidência automatizada do motor, não aprovação humana de acessibilidade.

## QUALIDADE: aprovada

Não identifiquei achados Critical, Important ou Minor no intervalo revisado. Inspecionei amostras reais antes e depois com texto maior, as orientações das duas questões, orientação com escolha e folha direta da Mostra. A prévia e o botão de confirmação aparecem após seleção; na ajuda, a solução possível tem texto, negrito e destaque, e a tela mantém as opções e os controles visíveis. A coluna de conteúdo possui rolagem quando o conteúdo é maior.

Conferi os 33 arquivos listados em `SHA256SUMS.txt`: todos existem e seus hashes coincidem. Os logs preservados e o relatório registram 16 casos SDK e 85 asserções, 34 testes Python dirigidos e lint limpo; o RED específico documenta o defeito anterior. A expectativa Python removida exigia a antiga resposta automática; o teste substituto proíbe esse retorno e o comportamento é exercitado pelo SDK. Não reexecutei as suítes.

## Limites e integração

O save testado é sintético e a revisão não demonstra compatibilidade exaustiva com saves reais antigos, campanha integral, audição ou aprovação humana. Carregar o save anterior à ajuda restaura o estado daquele slot; não há mecanismo global de antirrecarregamento. As capturas históricas do defeito permanecem identificadas; após integração, a coordenação pode atualizar a demonstração de Luna com as novas imagens, sem substituir a evidência histórica.
