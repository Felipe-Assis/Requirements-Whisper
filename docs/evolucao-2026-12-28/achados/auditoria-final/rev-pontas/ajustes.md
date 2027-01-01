# Pontas visuais após revisão

evo/pontas-visuais · 4f24f678 · 459569bf entrou em dd546795. Os dois conflitos eram números de linha da mesma fala. Conferi os destinos em co_16_codificacao.rpy, linhas 292 e 309, e rodei tools/linhas_citadas.py --corrige. Modelo pedido e configurado no Orca, GPT-6.3-Astra High.

- No fim da Saúde 6, o quarto acompanha a hora. Às 7h e às 15h29 usa quarto_manha.webp. A noite mantém quarto_noite_mesa. O Compasso usa compasso_escritorio_poente.webp quando sol_baixo() e há arte. A semana 5 terminou às 17h30 na partida de teste e a 6 às 18h.
- A folha da semana 6 do Compasso ganhou 30 px de margem junto aos furos. Mantive os tamanhos de letra. Afastei os slides e o cadastro da coluna de avisos. A festa da Saúde 4 usa a bancada noturna do escritório. Espelhei a mesa para encostar o corte na borda direita e deixar todas as velas à vista.
- Retirei do gerador, do registro e do teste de monitores a bancada noturna que escondia todas as telas. Saíram os três mapas k, l1 e l2. Sem referência restante aos mapas em game ou tools. O fundo e o móvel continuam em uso. Corrigi “móvel” no comentário.
- Contando semanas, 12 eram em itálico e 12 em letra reta. As duas variantes adicionais da Saúde dão 14 de 26 falas em itálico. Usei esse critério no desempate. Conferi por comparação com a junção que as únicas mudanças nos 12 arquivos de roteiro e quatro de tradução são as marcas de itálico. Nenhuma pergunta nova ou mudança de ID traduzido.

## Verificação

Ren’Py 8.5.3 em cópia isolada, uma partida de cada vez, vaga pontas. Veja sete-fins.jpg para os sete encerramentos com três avisos e sem eles. A coluna de avisos foi preenchida no jogo por uma sonda de teste. As cenas e os horários são dos percursos reais com primeiras escolhas. A alternativa das 7h também está no teste horário. A primeira passagem termina às 20h08 na cena de programação e às 15h29 na de cadastro.

- Antes do ajuste, hora_do_fundo falhou nas duas horas diurnas da Saúde e nos dois poentes das 18h, com os dois controles corretos. Depois, 6/6. Logs em antes/ultima_imagem-hora_do_fundo e depois/ultima_imagem.
- A primeira rodada de ultima_imagem passou em 69 de 70 casos. A falha foi a expectativa fixa de noite em st_7. Em st_17_testes_seguranca.rpy:331–335,353–357 a integração já trazia o envio para quinta de dia. O teste dos cartões agora se guia pelo período real em todos os percursos.
- Python em python.tsv. Dos 87 módulos, 79 passaram. Os outros oito registraram FileNotFoundError por documentação fora do checkout parcial. São test_catalog_preservation, test_catalogo_extras_manifest, test_full_catalog, test_harmonizacao, test_interiores_integracao, test_localizacao, test_revisao_rayane_italo e test_varal_serie. Ficam para a coordenação na cópia completa. Nenhum recurso Docker criado.

- Repeti todos os 22 percursos do cartão com o teste corrigido. Passaram as 132 verificações em final/ultima_imagem-cartao. Os 42 desenhos com letra normal e maior já tinham passado, assim como os seis horários. Portanto, 70 casos cobertos em duas rodadas. evo_monitores passou nos 32 casos e 75 verificações. Lint limpo. Logs em depois/evo_monitores e depois/lint. Na folha, Saúde 2 e 4 vêm da captura final/folhas_pontas, as demais de depois/folhas_pontas. Em festa.png, a captura com os avisos reais. Em texto-maior.jpg, as peças na cena sintética de leitura.
- Branch limpa, pronta para junção pela coordenação. A política automática bloqueou Remove-Item em X:/dev-tmp/requirements-whisper/evolucao/pontas-ajustes/projeto. A cópia temporária ainda precisa ser retirada pela coordenação. Os demais arquivos são evidências da entrega e o comando de reprodução. Já não existe a cópia de revisão rev-relogio/projeto na última conferência.
