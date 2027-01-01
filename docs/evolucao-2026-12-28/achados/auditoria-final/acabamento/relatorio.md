# Acabamento dos interiores

Orca ctx_2f965a18b11e · GPT-6.3-Astra High configurado no despacho · 01/01/2027. A coordenação integrou fd781f9f em evo/junta 001bea12. A pasta de evidências é X:/dev-tmp/requirements-whisper/evolucao/acabamento/.

**Escopo.** mapa.tsv ordena 418 entradas, inclusive os 385 fundos do catálogo. As durações estimam leitura em três partidas. Os quatro lotes cobrem 46 lugares e 254 interiores. A ladeira e os exteriores são de outras frentes. Mantive a câmera dos momentos altos, a composição, o texto, as traduções, a hora e os saves. Nenhuma mídia nova no jogo.

**Alterações.** 980d5211, 7b42ec17, 59b7b322 e 9c069637 aplicam luz, vento, reflexos e pequenos acontecimentos por lugar. efafd9d8, 090125c4, 0e3066ae e 2eae2903 corrigem janelas, chuva, retorno e medição da câmera. e04d3449, f6c83285, ce9584a3 e fd781f9f ajustam cortinas, sombras, vapor, reflexo da bancada e monitores. Com movimento ou transições desligados, o café continua servido e o monitor segue a etapa e o horário, parado.

Em game/data mudaram backgrounds, luz_ambientes, movimento_ambientes e vida_lugares.json. Em game/ui/styles mudaram ar_lugares, cidade_viva, movimento_interiores e telas_vivas. Em game/tests mudaram evo_monitores, luz_ambientes, vida_lugares e vidros, além de tools/test_vida_lugares.py.

**Provas.** Ren’Py 8.5.3 em cópia isolada. Lint limpo. retorno-consolidado.tsv reúne 762/762 leituras no segundo clique, na volta e ao carregar, com repetições focais. Escada e plataforma antes incluíam a chegada de 9 s. Dos 254, 249 passaram de primeira. A sonda confirmou animação nos outros cinco. Campus à noite, cinema escuro em duas variantes e balcão da galeria tiveram fases de luz quase imóvel. Seis medidas precisaram de 2,4 s, com os mesmos limites. Na bancada, o monitor escondia o foco, agora no piso. Monitores 30/33 na integração e 11/11 planos próximos após retirar a camada duplicada em três nomes. Luz 16/16. Vidros 20/20, acaso 15/15 e bainhas em 57 fundos na rodada anterior.

Python passou em 80 de 87 módulos, inclusive os 17 testes focais. Os outros sete tiveram 48 arquivos ausentes em docs neste checkout. A coordenação confirmou Python na integração e ficou com full_catalog e o pacote web. Estimativa de código e tabela em DEFLATE de +21.526 bytes. Na amostra anterior em 1080p, até 6,507 ms por interior e 7,237 ms por fachada em máquina compartilhada. Sem medição exclusiva ou no navegador.

**Página do jogo.** oito.tsv lista os 16 caminhos absolutos. oito.jpg compara os enquadramentos. filmes contém 111 pares de 960 × 540 com 5 s, antes preservados. A referência usa a mesma arte sem as novas camadas. Em startup_coworking_janela_noite os arquivos coincidem nesse intervalo, fora da seleção. inteiras e antes guardam as imagens 1080p. provas-finais.tsv confirma movimento em todos os novos filmes e igualdade dos dois modos estáticos. As quatro folhas em maior e retoques.jpg foram aprovadas.

**Fechamento.** A cópia de testes e os temporários listados em msg_a26e6f6290a5 ficaram com a coordenação porque a política bloqueou Remove-Item. Sem Docker, push ou deploy. A coordenação cuida do worktree e da integração na principal.
