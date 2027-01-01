# Lugares que passavam no teste e pareciam parados

Frente `evo/quietos`, entrega `3e0ae89ad`, modelo claude-opus-5-6, esforço high. Commits locais, sem push.

## O que mudou

Medi 28 lugares por 8 s (33 quadros), com a câmera parada, com a câmera do teste e com a câmera da história: os 24 do pedido e mais quatro que os recibos também mostravam com até 4 níveis em 0,8 s.

- **18 ficaram como estão.** O movimento é lento e aparece no ciclo: de 9,7% a 48% da área muda 8 níveis ou mais.
- **10 ganharam luz** com `rw_claridade`, que já existia, na peça que a emite: os três cinemas escuros, a plateia e a cabine do cinema, os dois balcões da galeria, o atendimento da Saúde à noite, a janela do Compasso à noite e a mesa da cozinha à noite. Nenhuma arte, composição ou sombreador mudou.

Cada respiração leva cerca de 10 s. O maior ganho fica em 25 níveis, no cinema escuro; nos outros fica entre 13 e 18.

## Antes e depois

Cada célula mostra a porcentagem da área que muda 8 níveis ou mais em 8 s, e entre parênteses a amplitude que só 1% dos pontos supera.

| Lugar | Peça | Antes: parada / teste / história | Depois: parada / teste / história |
|---|---|---|---|
| animais_sala_noite | luz da sala, copa e piso | 28.0% (p99 12) / 31.4% (p99 11) / 32.5% (p99 12) | como está |
| cafe_torre_mesa_noite | luz da sala e prédios | 27.4% (p99 12) / 33.4% (p99 12) / 32.9% (p99 12) | como está |
| cafe_torre_terreo_noite | luz da sala, copa e prédios | 36.5% (p99 15) / 35.0% (p99 13) / 36.8% (p99 13) | como está |
| campus_sala_quadro | quadro | 37.1% (p99 14) / 45.0% (p99 14) / 41.5% (p99 14) | como está |
| campus_sala_quadro_noite | quadro | 32.9% (p99 14) / 39.6% (p99 14) / 36.4% (p99 14) | como está |
| compasso_escritorio_janela_noite | peitoril e prédios | 0.0% (p99 7) / 0.0% (p99 7) / 0.1% (p99 7) | 8.9% (p99 16) / 10.1% (p99 17) / 10.0% (p99 16) |
| cozinha_noite_mesa | coifa, piso, pano e prédios | 4.7% (p99 12) / 5.6% (p99 12) / 5.4% (p99 12) | 12.6% (p99 14) / 10.5% (p99 13) / 11.0% (p99 13) |
| favor_academia_recepcao_noite | luz da sala e piso | 46.9% (p99 15) / 45.8% (p99 13) / 47.1% (p99 14) | como está |
| favor_cine_cabine_g3 | luminária, arandela e visor | 4.1% (p99 9) / 4.9% (p99 9) / 4.4% (p99 9) | 9.9% (p99 15) / 8.5% (p99 16) / 10.1% (p99 16) |
| favor_cine_foyer_noite | luz da sala, copa e piso | 20.6% (p99 10) / 15.9% (p99 9) / 19.7% (p99 9) | como está |
| favor_cine_plateia_g3 | visor do projetor e degraus | 1.2% (p99 7) / 1.5% (p99 7) / 1.3% (p99 7) | 11.3% (p99 16) / 11.7% (p99 16) / 11.4% (p99 16) |
| favor_cine_sala_acesa | tela | 18.1% (p99 12) / 21.1% (p99 13) / 20.5% (p99 12) | como está |
| favor_cine_sala_acesa_noite | tela | 18.1% (p99 12) / 21.1% (p99 13) / 20.5% (p99 12) | como está |
| favor_cine_sala_acesa_publico | tela | 18.1% (p99 12) / 21.1% (p99 13) / 20.5% (p99 12) | como está |
| favor_cine_sala_escura | degraus e lambri | 0.1% (p99 5) / 0.0% (p99 3) / 0.1% (p99 4) | 12.9% (p99 22) / 12.4% (p99 22) / 12.9% (p99 22) |
| favor_cine_sala_escura_noite | degraus e lambri | 0.1% (p99 5) / 0.0% (p99 3) / 0.1% (p99 4) | 12.9% (p99 22) / 12.4% (p99 22) / 12.9% (p99 22) |
| favor_cine_sala_escura_publico | degraus e lambri | 0.1% (p99 5) / 0.0% (p99 3) / 0.1% (p99 4) | 12.9% (p99 22) / 12.4% (p99 22) / 12.9% (p99 22) |
| favor_cine_sala_projecao | tela e encostos | 17.6% (p99 12) / 20.9% (p99 12) / 19.6% (p99 12) | como está |
| favor_cine_sala_projecao_publico | tela e encostos | 17.6% (p99 12) / 20.9% (p99 12) / 19.6% (p99 12) | como está |
| favor_galeria_balcao_g3 | tampo e armário | 6.5% (p99 9) / 7.5% (p99 9) / 12.2% (p99 10) | 8.0% (p99 16) / 9.8% (p99 16) / 15.0% (p99 17) |
| favor_galeria_balcao_g3_noite | tampo e oficina | 4.6% (p99 8) / 5.3% (p99 8) / 9.3% (p99 9) | 8.0% (p99 16) / 9.8% (p99 16) / 15.1% (p99 18) |
| favor_galeria_bancada_noite | luminária, copa e piso | 36.3% (p99 12) / 38.4% (p99 12) / 38.7% (p99 12) | como está |
| favor_galeria_corredor_noite | luz da sala e piso | 46.6% (p99 16) / 47.7% (p99 14) / 47.8% (p99 15) | como está |
| favor_mercado_salao_noite | luz da sala, copa e piso | 46.4% (p99 16) / 47.0% (p99 15) / 46.8% (p99 16) | como está |
| gente_metro | vidros e piso | 17.4% (p99 12) / 17.7% (p99 12) / 17.7% (p99 12) | como está |
| laboratorio_monitor | monitor | 14.4% (p99 14) / 17.3% (p99 14) / 15.4% (p99 14) | como está |
| laboratorio_visita_noite | monitores, copa e piso | 10.6% (p99 11) / 9.7% (p99 11) / 10.2% (p99 11) | como está |
| saude_atendimento_noite | parede do monitor, basculante e piso | 1.4% (p99 7) / 0.2% (p99 4) / 0.2% (p99 6) | 13.3% (p99 16) / 13.3% (p99 16) / 13.0% (p99 16) |

Fotos: `fotos_1.jpg` e `fotos_2.jpg`. Cada linha tem dois instantes opostos e, à direita, a diferença ampliada 12 vezes.

## O teste

`vida_lugares::movimento` agora exige, com a câmera parada e andando, uma de duas coisas no ciclo:

- luz larga: 8 níveis em 4% da grade. O menor valor entre 57 lugares aprovados foi 5,2%;
- movimento pequeno e nítido (vapor, folha no vidro, LED, vela): 16 níveis em 0,2% da grade. O menor valor medido foi 0,28%.

O segundo critério entrou porque o primeiro sozinho reprovava 13 lugares em que o vapor, a folha ou o LED se vê bem, como o café do casarão. Só quem fica abaixo do limite na leitura de 0,8 s percorre o resto do ciclo, e o relógio da cena salta em vez de esperar.

O teste com as luzes de antes: 8 dos 10 reprovam, entre eles os três cinemas escuros, com 0,01% contra os 4% exigidos. O balcão da galeria de dia e a mesa da cozinha passavam raspando, com 4,2%, e a luz nova lhes deu folga.

## Texto maior

Medida com a mesma carga, ciclo inteiro, câmera parada e andando:

| Cinema escuro | Texto normal | Texto maior |
|---|---|---|
| Primeira versão da luz | 6,1% e 4,5% | 3,4% e 1,8% (reprova) |
| Versão entregue | 10,9% e 10,0% | 7,8% e 6,5% |

A causa apontada pela `evo/janelas` está confirmada: a caixa maior cobre o corredor do cinema. O teste fixa `persistent.texto_maior = False` nas suítes `vida_lugares` e `vida_retorno`, e a luz subiu para o lambri, então quem joga com Texto maior também vê. Os outros sete lugares passam nos dois estados; o menor valor é 4,9%, na cozinha com câmera e Texto maior.

## Movimento desligado

Nos dez lugares, dois instantes com 2,5 s de intervalo saíram idênticos em todos os pontos. O desenho é o mesmo, sem a oscilação da luz.

## Suítes na versão entregue

SHA `3e0ae89ad`, já com a `evo/junta` 02889d578 e a `main` dentro. É o mesmo SHA que entrou na `evo/junta` em b15e1367c.

| Suíte | Resultado | Tempo |
|---|---|---|
| lint | passou | — |
| vida_lugares 2/4 | passou | 233 s |
| evo_luz_lugares | passou | 18 s |
| camera25d | passou | 157 s |
| cenarios_vida | passou | 90 s |
| vida_retorno 1/4 | passou | 736 s |
| vida_lugares 4/4 | passou | 189 s |
| luz_ambientes | passou | 36 s |
| vida_lugares 1/4 | passou | 190 s |
| evo_alerta | passou | 132 s |
| conferir_fundos | passou | 4 s |
| vida_retorno 3/4 | passou | 689 s |
| vida_retorno 2/4 | passou | 705 s |
| vida_lugares 3/4 | passou | 279 s |
| evo_cenas | passou | 289 s |
| vida_retorno 4/4 | passou | 802 s |
| janelas | passou | 325 s |

As quatro partes de `vida_lugares` somaram 890 s, contra cerca de 720 s antes: quase um quarto a mais, com um lugar novo e a máquina carregada. Uma rodada anterior do mesmo teste, com menos carga, somou 816 s.

A `evo/junta` recebeu depois correções em viagens e no alerta, que esta rodada não cobre.

Python: 84 de 90 módulos passam. Os outros seis só falham com `FileNotFoundError` em `docs/arte` e `docs/catalogo`, que não estão neste worktree: test_catalog_preservation, test_catalogo_extras_manifest, test_harmonizacao, test_interiores_integracao, test_revisao_rayane_italo, test_varal_serie. `test_full_catalog` não rodou, por regra da frente.

## Arquivos

- `game/data/luz_ambientes.rpy`
- `game/tests/vida_lugares.rpy`

Textos novos para traduzir: nenhum. Encaixes pedidos a outras frentes: nenhum.
