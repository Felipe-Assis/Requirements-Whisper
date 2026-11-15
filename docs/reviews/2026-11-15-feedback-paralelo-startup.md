# Feedback paralelo: Startup e revisão dos NPCs

Referências enviadas pelo autor em 15/11/2026. As sete capturas ficam em `2026-11-15-feedback-paralelo-startup/`.

- [x] Registrar os relatos e preservar as capturas.
- [x] Corrigir posição das consultas e investigar enquadramento e continuidade ao terminar a semana. Frente até `3037d47` integrada na main: consulta compacta no canto com personagens, câmera restaurada, sábado com saída contextualizada, HUD sem local anterior na chegada e resumo. Composição com celular `6a408f7` validada em snapshot: 20 casos e lint aprovados; logs e hashes preservados. Timeout histórico de save não reproduzido em três matrizes 6/6; causa desconhecida registrada.
- [x] Produzir e integrar terraço diurno com iluminação e ocupação próprias, mantendo a versão noturna. Commit `d08fe29` integrado; três testes Python repetidos na main passaram. Oito casos/15 asserções no SDK isolado têm log e capturas em `docs/arte/terraco-diurno-20261115/`; coordenação conferiu dia às 15h, noite às 18h e festa original.
- [x] Apresentar nova proposta de Edson, sem substituir suas poses.
- [x] Obter aprovação de Edson antes de propagar seu novo desenho: proposta 2 aprovada no feedback seguinte.
- [x] Propagar proposta 2 de Edson nas poses e retratos, mantendo traço e objetos. Sete PNGs em `a2d8c80`, integrados na main. Contratos de Edson/Otávio e figurinos: 16 testes Python passaram na integração; capturas de pose neutra e retorno conferidas. Evidências em `docs/arte/edson-revisao-20261115/`.
- [x] Propagar a barba cheia de Otávio, aprovada pelo autor, preservando expressões e figurinos. Sete assets em `a14a381`, integrados na main; 15 testes Python passaram novamente na integração. Capturas de cena, retorno e chat conferidas pela coordenação; 42 casos/68 asserções no motor reportados com log preservado. Isso não cobre todos os enquadramentos da campanha.
- [x] Concluir ajuste dos avisos no resumo, atualizar catálogo e fechar validação do conjunto. 594 testes Python passaram sem skips; ensaio integrado e limpeza/exceções documentados em `docs/validacao/fechamento-feedback-20261115.md`.

## Relatos

1. O botão “Consultar: GranaGo · painel da equipe” cobre personagens. Mover consultas para uma área de canto, respeitando HUD, falas, escolhas e demais janelas. Captura 01.
2. O terraço noturno aparece às 15h. Criar variação de dia, com outra iluminação e ocupação coerente, sem substituir a arte da festa noturna. Captura 02.
3. A passagem de fim da semana 1 da Startup mostra fundo preto e texto cortado/deslocado. Investigar também a transformação/câmera herdada. Captura 03.
4. Rever a sequência resumo do tempo livre → casa → viagem novamente para casa. A segunda saída, quando necessária ao incidente do GranaGo, deve ser mostrada e contextualizada; evitar retornos duplicados, relógio regressivo e custos inconsistentes. Capturas 04–07. O resumo ainda mostra o local antigo sobre a fachada da república.
5. Otávio aprovado com barba cheia. Para Edson, propor aparência de cerca de 35 anos, pele um pouco mais escura, olhos e sobrancelhas mais adequados e linha frontal do cabelo mais baixa e natural. Rever a semelhança das polos: os personagens pertencem a organizações diferentes, portanto não pressupor uniforme comum. Proposta com camiseta de trabalho sob o colete; aprovação ainda pendente.

## Referências de arte

`proposta-npcs-01.png`: primeira proposta; Otávio aprovado. `proposta-npcs-02.png`: Edson revisado; conceito para avaliação, não asset de produção. Ambas geradas com imagegen embutido a partir dos sprites do jogo, mantendo traço estilizado, sem realismo.

## Causas iniciais encontradas

Limpeza do terraço: worktree limpo, HEAD integrado e ausência de saves/reparse points conferidos; removido pelo Orca em 15/11/2026. Snapshot temporário `X:/dev-tmp/requirements-whisper/terraco-dia-task00347868` preservado porque a revisão automática bloqueou sua exclusão pelo worker. Não foi tentado contorno; responsável: coordenação, revisão pendente no fechamento. Biblioteca original do imagegen preservada conforme instrução da ferramenta. Docker não foi usado.

O botão de consulta usa `xpos 180 / ypos 195` em `conteudos_localidades.rpy`. O terraço tem somente `startup_terraco_noite` no POI. `st_03_casa_sem1.sabado` acrescenta uma viagem após o retorno da sexta, introduzida por `centered` sobre `scene black`. A correção deve considerar o fluxo narrativo completo e saves anteriores, não apenas ocultar telas.
