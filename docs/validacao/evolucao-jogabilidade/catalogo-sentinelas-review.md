# Revisão independente — sentinelas do catálogo `21a9c54..0e12821`

**SPEC: não aprovado. QUALIDADE: não aprovada.** Dois falsos negativos foram reproduzidos por inspeção executável em memória, sem alterar repositório ou catálogo. Nenhum Critical identificado. O estado REVIEW das fontes e artes reais permanece uma pendência deliberada de E8, não um finding desta revisão.

## Findings

### Important — literal com porcentagem pode ser descartado como template
`tools/check_catalog_preservation.py:126-128` considera template qualquer trecho do caminho que combine com especificador printf, mesmo sem operador de formatação. Reproduzi `_source_file_references('define a = "images/100%completo.png"') == set()`: `%c` casa com a primeira letra de “completo”, embora a declaração seja um caminho literal; se o arquivo faltar, não haverá `source.reference_missing`. O caso `100%.png` do teste passa porque o próximo caractere não é especificador. Distinguir, na medida viável para o checker estático, uso efetivo de formatação de uma string literal e testar `100%completo.png` ausente ao lado dos templates reais; se uma construção for ambígua, não dar PASS silencioso para arquivo potencialmente literal.

### Important — sentinela aceita sobrescrita das flags e Call em comentário inline
`docs/catalogo/preservation-contract.json:595` confere presença independente das atribuições e guardas, mas não impede que seu resultado seja sobrescrito antes da guarda. Em uma `contact_tile` sintética, inseri `$ _contato = True` logo após o getter e `$ _disponivel = True` logo após o helper: todos os cinco padrões continuam casando, embora ambas as guardas usem `True`. Também substituí a ação por `action Jump("chat_amigo") # Call("chat_amigo")`; o padrão `Call` encontra o comentário inline, pois `_active` remove apenas comentários de linha inteira. Os negativos existentes só trocam ou ignoram as atribuições originais e trocam `Call` sem deixar comentário inline. Acrescentar regressões para sobrescrita e comentário e ajustar a sentinela para verificar as atribuições/guardas e a ação efetivas dentro do escopo; manter explícito que a análise estática não prova todo fluxo arbitrário.

## Evidências e limites

A fixture é sintética, com par de revisão e arte próprios; não aprova automaticamente hashes ou fontes reais. Os testes relatados cobrem revisão, drift posterior, histórico, templates exemplificados e bypasses incluídos. Li a saída dos 41 testes relatados, sem reexecutar a suíte. Conferi os JSONs antes/depois: `FAIL` 2 erros/30 revisões passa a `REVIEW` 0 erros/30 revisões, com lista integral de findings de revisão igual; o restante do contrato é idêntico após repor apenas os patterns de `contacts.flags`. `git diff --check 21a9c54 0e12821` retornou 0.

Os dois contraexemplos foram executados em memória com Python e sem escrever arquivos de teste; não rodei jogo, lint, rede ou suíte global. A arte e os hashes reais seguem aguardando as revisões E8 específicas, sem exigência de PASS antecipado. Logs e recursos preservados permanecem sob coordenação; não fiz limpeza nem alterações no checkout.
