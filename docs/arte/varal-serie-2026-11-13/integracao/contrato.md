# Contrato — série da janela de Iara no varal (13/11/2026)

Responsável: integrador do varal. Escopo: `varal_exposicao_material` e funções vizinhas em `game/scripts/mechanics/materiais_cenas.rpy`, o consumidor `game/scripts/mechanics/conteudos_localidades.rpy`, as legendas curtas em `game/story/favores/07_varal.rpy` e os testes. Não toca `data/` e `logic/favores_mundo`, áudio, Copa nem os fundos.

## O que estava errado

A camada física pendurava as fotos em y≈390 com números medidos só numa captura da cena. Os mesmos PNG de fundo (1536×1024, `fit="cover"` em 1920×1080 → 1920×1280) são desenhados de dois jeitos:

| Onde | Como entra o fundo | Perda no alto | Corda (centro) |
|---|---|---|---|
| Cena (`scene bg`, `show varal_exposicao`) | `default_transform` com yalign 1.0 | 200 px | y ≈ **387** |
| Mapa (`screen im_interior`, `add im_bg_disp(...)`) | `add` no topo, sem transform | 0 | y ≈ **587** |

Por isso, no mapa, as fotos ficavam 200 px acima da corda. A mensagem original dizia que a geometria do fundo estava certa; ela só estava certa para a cena. Os PNG de fundo não foram alterados.

## Medição (os 5 PNG de fundo)

`medir_corda.py` mede a corda em `aterro_abrigo`, `aterro_abrigo_exposicao`, `aterro_abrigo_noite`, `copa_aterro_dia` e `copa_aterro_noite`; resultado e hashes em `medicao-corda.json`. Nos cinco, a corda é a mesma linha quase reta entre os painéis: x 516–1040 (fonte), y ≈ 469 no meio e ≈ 465 nas pontas (flecha ≈ 4,7). Em 1920×1080: x 645–1300; y ≈ 386–387 na cena e 586–587 no mapa. Os quatro fundos pedidos (Varal dia/noite e Copa seca dia/noite) estão nessa lista; `aterro_abrigo_exposicao` é o fundo do Varal depois de concluído, de dia. Medida em capturas do motor, no vão entre fotos: cena 387,3 (dia) e 386,7 (noite); mapa 587,3 / 585,7 (Copa dia/noite) e 587,3 / 586,3 (Varal dia/noite); a função dá 386,6 e 586,6.

## Projeção

`varal_corda_y(x, contexto)` aplica a parábola medida e converte fonte → 1920×1080 (×1,25 e `VARAL_DESLOC_Y`: −200 na cena, 0 no mapa). `varal_exposicao_layout` centra as fotos na corda (passo 195 px, largura 150 px), põe a borda de cima da foto 2 px acima da corda e o pregador (recorte do `varal_linha.png` existente, 14×34) montado sobre ela. A altura da foto vem da proporção real do arquivo (`renpy.image_size`), não de um canvas fixo. Nenhuma corda nova é desenhada; só fotos e pregadores. As fotos têm 150 px porque os pôsteres pintados nos painéis do fundo têm ≈ 95×120 px: é a escala do plano da corda.

Gates preservados e testados: rodízio + troca confirmada = 3; história = só a da tarde; segunda etapa pendente = 0; nada antecipa a troca (`varal_periodos` é a única fonte, para a camada, o botão e a folha).

## Arte da série

As três fotos são substituídas em `game/images/favores/artefatos/varal_impressao_{manha,tarde,noite}.png` (manifesto `../manifesto.json`). Requisitos para qualquer troca futura, verificados por `medir_corda.py --fotos` e pelo teste CPU: borda a borda, sem transparência, sem margem clara maior que 16 px, proporção entre 1,2 e 1,8. Se a proporção ou o enquadramento mudarem, o código se adapta; se a corda dos fundos mudar, o teste CPU acusa.

## Inspeção e legenda

- Mapa: o painel "Outras salas" (x 40–1200, y 610–900, 92 % opaco) cobre a parte de baixo das fotos. O botão "Examinar a série da janela" (overlay `varal_serie_consulta`, x 180 / y 275, abaixo do botão da Copa) abre a folha existente `favor_folha` com título curto, autoria e períodos, e as fotos que estão na linha. Olhar não grava nada, não gasta minutos nem energia e não entrega item.
- Cena: duas legendas curtas no retorno (rodízio com troca; história). Sem texto técnico.
- Limite honesto: a folha existente mostra cada foto com no máximo 280 px de largura. A arte entregue traz o reflexo de Iara pequeno em um painel; ele pode ser lido como uma pessoa atrás do vidro. O texto das legendas diz "reflexo" porque o roteiro diz; a arte não garante essa leitura.

## Fora deste contrato

`favores_mundo` (dados e lógica), áudio, Copa (arte e fundos) e HTML. Fundos novos devem manter 1536×1024 e a corda em y≈470 (fonte), ou o teste CPU `test_corda_da_funcao_bate_com_os_cinco_fundos` falha.
