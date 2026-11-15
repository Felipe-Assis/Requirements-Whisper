# Revisão independente do fixture de interiores

Alvo: `c7d33c8..795a5e9449bbc07bbf1d89d9c04b7560b03bd103`, somente `tools/test_interiores_exploracao.py`. Revisão de Sol em 15/11/2026, durante o gate final; nenhuma edição no candidato, no produto ou nos testes da main.

**SPEC: aprovado. QUALIDADE: aprovada. Findings: nenhum.** O aceite é deste commit de fixture; não declara a main corrigida antes da integração nem transforma a descoberta global vermelha em nova execução verde.

O fake passa a oferecer `get_screen` e `get_showing_tags` nas formas usadas pelo helper real. As telas são objetos com atributo `modal`, e a presença do quarto continua ligada ao estado do caso. As assertions existentes, inclusive movimentos/feedback do empréstimo adicionados em `1078633`/revisão Terra, permanecem no diff. Não há fallback ou alteração em produção.

Os dois casos novos conferem o botão com objetos visível, a suspensão por modal de nomes atuais e futuro, o retorno ao remover a modal, a permanência sob tela não modal e a exceção da sala-base. Isso exercita `sala_modal_por_cima`; não o substitui por um retorno constante.

Executei o módulo **exato do commit candidato** num processo isolado, com produto da main `a06ee0205f0a0a133a44dbfe6d94d04b13bec038`: **24 testes PASS**, zero failures/errors. O código foi obtido por `git show 795a5e9:tools/test_interiores_exploracao.py`, SHA256 `77b517d2df9f40241116385cca22f938ae30b72f2ba4c1e4ba432becb15c5a97`. O contexto de `__file__` conserva a raiz de assets esperada pelo módulo; o arquivo da main não foi sobrescrito e o compile usa o caminho de cópia em X. Não houve merge ou carregamento de código sem commit.

Em prova de mutação separada, uma subclasse de teste força `sala_modal_por_cima` a `False` **depois** de o código real ser carregado. O caso modal falha na assertion esperada: uma falha, nenhum erro. Assim, o teste novo detecta o helper anulado; esse RED deliberado não é falha do candidato nem foi ocultado no log.

Comando: `python -B X:/dev-tmp/Requirements-Whisper/sol-integracao-final-20261115a/review-candidate.py`. Evidências: `candidate-fixture-review.txt`, `candidate-fixture-review.json` e runner preservados junto ao relatório do gate final. Python 3.10.5; sem rede, SDK, saves reais ou nova descoberta global nesta revisão.

A descoberta única anterior da main `c7d33c8` continua registrada como **562 testes, zero failures, um ERROR** no fake sem `get_showing_tags`. O mesmo teste pontual passou em `5c8e4e6`; o diff até a main adiciona a chamada ao helper modal introduzido em `f780350`. Portanto, a falha atual é uma incompatibilidade do fixture com essa integração, não foi classificada como preexistente. Uma mensagem inicial ao coordenador antecipou incorretamente o resultado da base; foi corrigida imediatamente e o log da base preserva o PASS verdadeiro.

A integração pertence ao coordenador. Após integrar o commit, basta reexecutar o caso/módulo afetado e relacioná-lo ao erro original; não há motivo para repetir os 562 testes ou o SDK por uma alteração somente no fake.
