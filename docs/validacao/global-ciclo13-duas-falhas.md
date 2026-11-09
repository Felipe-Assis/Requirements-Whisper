# Duas falhas da rodada global ciclo13

Diagnóstico de 9 de novembro de 2026, no worktree de continuidade visual. Fonte: `global-ciclo13.stdout.txt`, preservado pelo coordenador em `X:/dev-tmp/requirements-whisper/continuidade-qa/`. O relatório registra 311 casos aprovados, dois falhos e 388 pulados. Nenhuma das duas falhas ocorre depois do save: ambas interrompem o caso antes do primeiro `FileSave`.

## Trocado: expectativa anterior ao contrato de revisão

`layout_preserva_resultado_e_save` falhou na linha 140 ao exigir `repr(st_oficina_gastos) == rw_antes` depois de mudar a composição. O fonte atual de `st_interface_colocar` incrementa a revisão, apaga os ensaios e marca a bancada como não concluída quando a ordem muda. Essa invalidação faz parte do contrato atual: a composição mostrada pertence à revisão do candidato.

Reprodução com as funções reais carregadas em Python, sem motor: a sequência ensaio → patch de confirmação → ensaio → reorganização muda a revisão de 1 para 2. A comparação antiga retorna falso. A comparação com uma cópia completa da bancada anterior, alterando **somente** revisão, testes e conclusão, retorna verdadeiro. As três operações inválidas deixam essa cópia completa intacta.

A fixture agora exige:

- A amostra inicial tem os ensaios necessários e está pronta.
- Reorganizar muda exatamente revisão, testes e conclusão. Linhas, valores, patch, relatório anterior, feedback e os demais campos continuam iguais.
- Posição booleana, posição fora do intervalo e módulo inexistente não mudam nada.
- Save/load restaura tanto a ordem quanto a bancada completa da revisão salva.

Não se trocou apenas `repr` por igualdade para aceitar uma mutação inesperada. A mutação permitida é enumerada e todo o restante continua sendo comparado. Não foi alterado runtime.

## Universidade: cliques antes do save

`criterio_compara_dados_e_sobrevive_save` falhou na linha 62, na primeira comparação com `depois == 2`, antes de salvar. O log não registra o valor efetivo nem permite afirmar que o load perdeu dados.

As funções reais, executadas em Python, produzem o percurso esperado: três lembretes inicialmente, dois ao cancelar na versão defeituosa e três ao cancelar na versão corrigida. A fixture controla `persistent.texto_maior=False` antes de iniciar cada caso. Não foi encontrada evidência suficiente para mudar o domínio.

O runner do SDK 8.5.3 foi lido, sem executá-lo. `DisplayableSelector` encontra widgets por ID sem exigir que estejam focados. `find_position`, em `renpy/test/testfocus.py`, pode procurar o render de um displayable fora da lista de foco e devolver uma posição aproximada. `Click` posta eventos de mouse; não rola a área para o controle. Os controles de versão e cancelamento estão na parte inferior de uma folha com viewport de altura limitada. A entrega do clique nessa área recortada, ou uma leitura antes de sua transição, é a hipótese de fixture; ainda depende de reprodução no motor.

A preparação acrescenta rolagem explícita dentro da folha e esperas pelas transições de tema, modo, versão e cancelamento. Mantém as comparações originais de dois e três itens. Se o clique não executar a ação, a espera falha no estágio correspondente; não aplica a ação diretamente, não repete o clique até passar e não altera o valor esperado. Depois do load, aguarda o conteúdo restaurado antes de observá-lo.

## Verificação e limites

`python -B -m unittest tools.test_universidade tools.test_entrega_projeto`: **23 testes aprovados**. A reprodução descrita da Trocado e a sequência de critério também passaram com os helpers atuais. `git diff --check` dos dois arquivos não encontrou erro.

A nova execução SDK fica com o coordenador, em série com os outros testes. A correção da expectativa da Trocado tem causa reproduzida. A estabilização da interação da Universidade é uma hipótese sustentada pelo runner e pela estrutura da tela, ainda sem confirmação desta rodada. Não se declara a suíte global corrigida, save/load aprovado nesta revisão ou regressão de runtime descartada sem essa execução.

## Atualização após a execução serial ciclo14

O coordenador informou a repetição das suítes no SDK: Universidade **6 casos/21 asserções aprovados** e Trocado **9 casos/49 asserções aprovados**. As fixtures corrigidas chegam agora às etapas posteriores ao save/load. Isso confirma o resultado dessas suítes; a nova rodada global ciclo15 continua separada e em andamento. Não se atribui somente ao save uma falha que aconteceu antes dele no ciclo13.

## Fechamento da rodada global ciclo15

Em 9 de novembro de 2026, a repetição global no SDK 8.5.3 terminou com **318 casos, 1.364 asserções e 558 hooks aprovados**, sem falhas, em 917,481 segundos. Foram executadas 31 suítes; outras 15 são optativas e têm relatórios separados. As três rotas completas e seus percursos sem atividades opcionais chegaram ao final. As duas fixtures corrigidas passaram também nesta rodada ampla.
