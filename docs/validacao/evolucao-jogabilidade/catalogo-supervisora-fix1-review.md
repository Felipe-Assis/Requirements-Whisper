# Re-revisão — figurino da supervisora 755d4aa

**I1: ADDRESSED. SPEC: APROVADO. QUALIDADE: APROVADA para a reconciliação parcial**, preservados os aceites anteriores das seis fontes e dos outros 15 assets. Nenhum novo achado Critical, Important ou Minor neste escopo.

Abri as duas imagens integrais e os recortes diurno e noturno: a região entre as pernas está no enquadramento, sem janela de fala, e não identifiquei mancha cinza perceptível nesses contextos. No original conferi a amostra (530,935) RGBA (127,127,127,2) e os 212 pixels dessa cor e alfa na região indicada; é uma amostra, não prova sobre todas as bordas. A captura dirigida resolve a lacuna da revisão anterior e não justifica regeneração apenas por esses pixels.

Os quatro originais do ensaio conferem com seus hashes; os dois recortes têm os mesmos pixels RGB dos recortes das imagens originais nas coordenadas do manifesto. As imagens derivadas conferem com os hashes. O hash de instrumentacao.json corresponde aos bytes CRLF do checkout; o blob Git usa LF. O asset permanece idêntico ao checkpoint df61411, SHA-256 5bfbf20415b203bf15f7577e612c9b253b7b0f4f47c4388fb70e97ea5e0ca0b1. O diff do contrato muda apenas a justificativa e o documento da revisão deste asset, preservando original, hash aceito e os demais registros.

O log do SDK registra dois casos aprovados e zero asserções automáticas, adequado como evidência de captura e não como avaliação automatizada da imagem. A instrumentação usa label e transform reais, seleciona os fundos de tarde e noite e oculta/restaura a janela com H; não demonstra navegação real ao diálogo noturno. Checker REVIEW com 16 ocorrências R28 e 562 verificações é relato do autor, não PASS global; R28 e índices finais seguem pendentes. Não executei o motor, não alego aprovação humana nem ausência de artefatos em todos os fundos.

SHA-256 do blob Git de manifesto.json: c0a013f1a10ca00385b6aaa7d5a507e083ddd39088ceff403a11edf31e2359d4. O snapshot permanece em X após bloqueio automático de limpeza relatado, sem contorno.
