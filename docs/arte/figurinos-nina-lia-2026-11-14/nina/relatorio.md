# Nina: novos figurinos

Sete PNGs ativos substituídos: as três poses principais, as três alternativas e o retrato. O vestido usa alças, cintura marcada, saia evasê acima do joelho e estampa geométrica ocre/coral/azul-petróleo. A alternativa tem regata coral canelada, short jeans e rasteirinha. As argolas, o rosto, a pele retinta e o afro preto muito volumoso foram preservados.

As duas âncoras foram geradas e inspecionadas antes das variantes, com aprovação adicional da coordenação. Cada uma das sete gerações foi vista individualmente; não houve tentativa rejeitada. A estampa e o corte do vestido permanecem coerentes entre as poses e no retrato. A roupa alternativa mantém os mesmos materiais e cores nas três expressões. As folhas finais foram conferidas após a normalização, incluindo os avatares em 96 e 144 px.

Ferramenta: `image_gen` embutida, pelo runner Codex autenticado já adotado pelo projeto; sem API de imagens. Os prompts executados estão em `tarefas-bases.json` e `tarefas-variantes.json`; a ordem e os hashes das referências, em `referencias-entradas.json`. Cada variante recebe primeiro sua própria âncora de figurino e depois o alvo original de gesto/expressão.

`procedencia.json` registra sete sessões, hashes gerado/final, arquivos anteriores e a sucessão do lote histórico de convivência. Nenhum manifesto anterior foi reescrito. Os sete hashes anteriores conferem com o inventário central e com os blobs do commit `dbcd59fcca32754dcd7c051822d4cea65e8cdb8d`.

`verificacao-estrutural.json` comprova dimensões e canais originais, transparência, margens, hashes únicos e mudança em relação aos anteriores. Os sprites mantêm RGBA 1024×1536, figura com altura de até 1490 px e pés a 22 px da base; o retrato próprio mantém RGBA 1254×1254. A normalização apenas ajusta escala e canvas, sem redesenhar os resultados gerados.

Provas: `qa-bases.png`, `qa-sprites.png`, `qa-portrait.png` e `qa-avatares.png`. A coordenação confirmou por auditoria independente que nenhuma CG ativa mostra Nina; esta frente não alterou CGs, consumidores, declarações, lógica ou saves. Não executou SDK ou testes de motor, não criou recursos Docker/worktrees/branches e não fez stage ou commit.

Limpeza pertence à coordenação. `temporarios.json` lista os 16.610.726 bytes próprios no X:; `fontes-para-limpeza.json` identifica os sete PNGs/sessões de origem no C:, somando 10.377.307 bytes. Nenhuma exclusão foi tentada por esta frente, e nenhum alvo de limpeza anteriormente bloqueado foi tocado. Os arquivos finais e as evidências úteis já estão preservados no repositório.
