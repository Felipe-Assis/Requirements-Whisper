> Registro da primeira janela. A rodada final e capturas sem restauração indevida do quarto estão em [fechamento.md](fechamento.md); hashes históricos abaixo não representam automaticamente o estado final.

# Foyer e Aterro — integração e QA

54 casos / 155 asserções passaram: localidades_finais11/56 e cinema_localidades43/99. Lint final limpo; SDK liberado ao coordenador. [Manifesto com hashes e capturas](qa-foyer-aterro.json).

Causa foyer comprovada: visita comum e inspeção redesenhavam um fundo opaco acima de master; Celina era chamada só na história. Agora ambas recompõem as camadas físicas, a chegada aberta mostra Celina conferindo e o cartaz usa o quadro de Portão existente com aviso de programa em preparação. Painel inferior direito deixa o cartaz visível; inspeção à esquerda deixa envelope e Celina acessíveis. Texto de presença não contradiz o sprite. História e projeção mantêm chamadas próprias e limpeza.

Aterro: nova variante só após montagem concluída e de dia; noite/preparo mantêm base anterior. Fotos pessoais continuam dependentes de composição/troca e foram realinhadas com a corda pintada; não antecipar entrega nem primeira troca. Binding novo reutiliza exatamente música/ambiente do abrigo existente. Nenhum arquivo sonoro substituído.

Coberto: entrada real pelo mapa nas três rotas, fontes normal/ampliada, custos, consulta de objetos, Esc, salvar/carregar, rollback de cena, ausência de conclusão indevida, dia/noite Aterro e limpeza/retorno. Os primeiros testes falharam na preparação: Show com Return saiu da chamada errada, e fonte ampliada inicia mapa em lista; testes corrigidos para entrada pelo botão real e alternância Ver como mapa. A inspeção também revelou a altura antiga das fotos, corrigida antes da rodada final.

Limites: evidência localizada, não campanha completa ou Web; sem audição artística. Painéis ainda cobrem partes inferiores/laterais do cenário, sem encobrir cartaz/rosto/fotos centrais. As cinco CGs novas de Joice não foram entregues nem testadas nesta janela.
