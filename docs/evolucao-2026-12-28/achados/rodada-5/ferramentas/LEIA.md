# Ferramentas da quinta rodada

Scripts usados para gerar as amostras de voz, medir sotaque e semelhança, montar a página e preparar as cenas animadas. Os caminhos apontam para `X:/audio-local` e para uma pasta temporária que já foi apagada: ajuste antes de rodar de novo.

- `cbx.py`: Chatterbox Multilingual pt-BR. A: seed 7, exaggeration 0,35 + 0,08 × intensidade, cfg 0,5.
- `vox.py`: VoxCPM2, com a descrição da fala em inglês ("Brazilian Portuguese, Rio de Janeiro accent...").
- `sotaque.py`: vogais mantidas por fonemas. Controles: pt-BR perto de 1, pt-PT 0,79. Não substitui a escuta.
- `semelha.py` e `confere.py`: semelhança com a voz de referência e transcrição.
- `monta.py`: volume em -17 LUFS e montagem das cenas.
- `cenas/`: máscaras e texturas das seis chegadas animadas.
- `pagina5.py`, `nav.py`, `vivo.json`: página e capturas.
