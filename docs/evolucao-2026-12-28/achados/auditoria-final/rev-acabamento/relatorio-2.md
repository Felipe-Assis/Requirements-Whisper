# Revisão do acabamento, segunda rodada

- Commits revisados: `efafd9d8` e `090125c4`. Os números de linha são do `090125c4`. O commit `0e3066ae`, que só mexe em testes, entrou depois e não foi revisado.
- Revisor: Claude Opus 5.6 (claude-opus-5-6), esforço high, só leitura, em cópia própria.
- Provas: `provas/rodada2/`. Há uma folha por lote, com mapa de mudança e três instantes por fundo.

## Veredito

**Nenhum dos quatro lotes está aprovado.** A madeira e a faixa de sol dos fundos da primeira revisão foram corrigidas. O efeito novo, aplicado aos 254 interiores, trouxe seis defeitos visíveis. Quase todos se corrigem nos dados ou em uma linha.

## Achados da primeira revisão

Conferidos nos mesmos quadros (0, 4, 8, 13, 19 e 26 s). Estão resolvidos:

- madeira, veneziana, arco e toldo ficam parados;
- a mancha de sol cinza, com contorno, sumiu dos fundos apontados;
- as janelas à noite apagam como retângulo; sobra um resto fraco no canto em `cafe_esquina_noite`;
- o brilho da coifa e dos monitores ficou discreto;
- a nuvem não passa mais na frente dos prédios;
- a primavera rosa agora balança e o borrão junto ao caixilho sumiu.

Provas: `0-madeira-e-predio-ok.jpg`, `0-mancha-de-sol-ok.jpg`, `0-noite-ok.jpg`.

## O que impede a aprovação

### 1. Nuvem cortada em linha reta dentro do vidro

- **Onde:** mais forte em `demo_day_coxia`, `casarao_reuniao_mesa`, `casarao_reuniao_dia`, `compasso_escritorio_quadro_manha` e `_tarde`, `compasso_escritorio_telas_*`, `compasso_escritorio_chegada`, `compasso_escritorio_janela_*`, `sala_reunioes_*` de dia, `sala_reunioes_mesa_*` de dia, `sala_arquivo_mesa`, `sala_arquivo_tarde`, `escritorio_medica*`, `torre_reuniao_mesa`, `torre_reuniao_ilha`, `central_atendimento_baia`, `escritorio_manha_*`, `escritorio_interior_tarde`, `transito_manha_ponto`, `cidade_predio_corredor` e `cidade_onibus_janela_tarde`. Mais fraco em `empresa_cafe_*` de dia, `favor_aterro_abrigo*` e `copa_torre_maquina`.
- **Arquivo:** `game/ui/styles/ar_lugares.rpy:151-152`, com os polígonos `vaos` de `game/data/vida_lugares.json`. O polígono é menor que o vidro, e a nuvem termina nele.
- **Imagem:** `9-nuvem-quadrada-casarao.jpg`, `9b`, `9c`, `9d`, `12-poste-com-anel-e-quadrado-demo-day.jpg`, `13-lote-3-nuvem-postes-sol.jpg`.
- **Correção:** usar o polígono só para as folhas e levar o céu até o caixilho, em todos os vidros. O teste `vidros.rpy` só vê o que vaza para fora; falta um caso que compare a borda da nuvem com a borda do vidro.

### 2. Vapor saindo do lugar errado

- **Onde:** `cafe_torre_terreo_dia` e `_noite` (frente do balcão), `cafe_torre_mesa_noite` (parede), `empresa_cafe_manha` e `_noite` (lateral da cafeteira), `empresa_cafe_tarde_balcao` (ar, sem xícara), os cinco `cafe_esquina_*` internos (painel da máquina), `copa_torre_tarde` (canto da base), `gente_padaria_balcao`, `_noite`, `_salao_dia`, `_salao_noite` e `_tarde` (bancada e vidro da vitrine).
- **Arquivo:** campo `vapor` em `game/data/vida_lugares.json`, linhas 36, 39-41, 136, 143, 144, 146, 251, 253 e 256, e as das variantes.
- **Imagem:** `11-vapor-fora-do-lugar.jpg`, `11b-vapor-lote-3.jpg`, `11c-vapor-esquina-e-padaria.jpg`, `14-lote-4-vapor-sol.jpg`.
- **Correção:** medir a boca da xícara ou o bico em cada desenho e tirar o vapor onde não há de onde sair. Servem de modelo `empresa_cafe_tarde`, `cozinha_noite` e `gente_padaria_mesa`.

### 3. O sopro entorta o que não é tecido

- **Onde:** em `joice_tapete_*` os prédios e o peitoril entortam e a cortina fica parada. Em `joice_casa_*`, `joice_chao_*` e `joice_sofa_*` a moldura da janela ondula com a cortina.
- **Arquivo:** campo `pano` em `game/data/vida_lugares.json`, linhas 259, 263, 270 e 273 e as das variantes; efeito em `ar_lugares.rpy:168`.
- **Imagem:** `15-sopro-entorta-predios.jpg`, `15b-sopro-entorta-moldura.jpg`.
- **Correção:** medir a área de novo, terminando na borda do tecido.

### 4. Mancha de sol que perde o miolo e fica com contorno

- **Onde:** claro em `favor_republica_porta`, `favor_galeria_artistas_g3`, `quarto_manha_cabeceira`, `startup_sala_vidro_dia` e `favor_mercado_salao`; leve em `sala_reunioes_tarde_equipe`, `varal_corda`, `copa_aterro_dia` e `atelie_mesa`.
- **Arquivo:** `game/ui/styles/ar_lugares.rpy:188`. A máscara só pega os tons mais claros, e a borda da mancha fica de fora.
- **Imagem:** `10-contorno-de-sol-e-quadrado-da-noite.jpg`, `13-lote-3-nuvem-postes-sol.jpg`, `14-lote-4-vapor-sol.jpg`.
- **Correção:** deixar a mancha parada, como nos fundos da primeira revisão, ou escurecer a mancha inteira com a borda.

### 5. Postes de rua tratados como janela de prédio

- **Onde:** `copa_mesa_noite`, `copa_aterro_noite` e `cafe_casarao_noite`. O halo vira um anel escuro. No café, os três postes escurecem quase juntos.
- **Arquivo:** campo `pontos` em `game/data/vida_lugares.json`, linhas 30, 129 e 134; efeito em `ar_lugares.rpy:159`.
- **Imagem:** `12-poste-com-anel-e-quadrado-demo-day.jpg`, `13-lote-3-nuvem-postes-sol.jpg`.
- **Correção:** tirar os postes de `pontos`.

### 6. Quadrado claro no céu da noite

- **Onde:** `saude_consultorio_noite` (13 s). O mesmo retângulo aparece na medida, quase invisível a olho, em outros fundos de noite, como `startup_mesa_visita_noite` e `favor_republica_porta_noite`.
- **Arquivo:** `game/ui/styles/ar_lugares.rpy:154`, mesma causa do item 1.
- **Imagem:** `10-contorno-de-sol-e-quadrado-da-noite.jpg`, última linha.
- **Correção:** a mesma do item 1.

## Menor

- `cafe_casarao_dia`: o ponto do vapor está certo, mas no acontecimento as colunas ficam brancas e cheias e cobrem a máquina. Vale reduzir o pico.

## Critérios 5 e 6

- **Câmera 2.5D, segundo clique, segunda visita e recarga:** o movimento continuou nos 14 fundos novos que testei na tela do jogo: `startup_sala_vidro_dia`, `sala_reunioes_manha`, `compasso_escritorio_quadro_manha`, `laboratorio_dia`, `empresa_cafe_tarde`, `refeitorio_torre_noite`, `varal_corda`, `atelie_livre`, `cafe_casarao_mesinha`, `biblioteca_dia`, `gente_padaria_mesa`, `joice_casa_dia`, `joice_escrivaninha` e `favor_cine_sala_acesa`.
- **Movimento na tela desligado:** nenhum ponto medido mudou em 1,5 s nesses 14 fundos. Números em `provas/rodada2/percurso.jsonl`.

- **Ritmo das janelas à noite:** medi 60 s em oito fundos. Cada janela apaga por uns 4 a 6 s, a cada 20 a 30 s, sem piscar. As fases são diferentes na maioria; em `favor_pontes_sala_fazer_noite` duas janelas apagam quase juntas.
- **Peso:** não medi. O registro da frente (`custo_planos.log`) mostra de 2,6 a 7,7 ms por quadro em 1920 × 1080, em dez fundos neste computador.
- **Teste de retorno da frente:** `retorno_todos.log`, de 23:45, terminou com falha: 62 dos 254 fundos rodaram, 60 passaram e 2 falharam no segundo clique (`cidade_casarao_escada_gente` e `cidade_metro_plataforma_cheia`). Os dois têm câmera própria em movimento, e o `0e3066ae` diz esperar essa câmera. Falta uma rodada completa depois dele.

## O que não foi conferido

- Os filmes da frente, a versão web e um computador mais fraco.
- Câmera, segundo clique, segunda visita e recarga nos 254 fundos: a minha prova é uma amostra.
- Os acontecimentos foram vistos só no ponto forte (1,6 s), não do começo ao fim.
