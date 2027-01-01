# Rua da Ladeira · segunda revisão independente

**Corrigir o largo pelo mapa e atualizar o teste noturno antes de integrar.** Revisei `evo/ar-ladeira` em `37c572771`, que já contém `0bc47f964` de `evo/junta`. A árvore estava limpa ao copiar. Modelo pedido e configurado pelo Orca, GPT-6.3-Astra High, despacho `ctx_2dacb61bce45`. Nenhum arquivo do produto foi alterado.

## Pedidos

1. **Manter o largo vivo depois da chegada e na revisita pelo mapa.** Em `game/scripts/mechanics/intermissao_fluxo.rpy:169–176`, `im_visitar` chama `im_mostrar_local` antes da primeira descida e novamente ao final. Na visita seguinte usa só essa montagem. `game/logic/intermissao.rpy:1050–1054` mostra o fundo pelo nome. As três declarações em `game/data/favores_mundo.rpy:67–69` chamam `ladeira_quadro` com o padrão `animar=False` de `game/data/planos_ladeira.rpy:101`. O painel também lê essa imagem em `game/scripts/mechanics/mundo_rotina.rpy:118` via `mapa_screen.rpy:40–41` e `cenario_frente.rpy:92–96`. O painel permite o movimento em `game/ui/styles/movimento_ambientes.rpy:18–20`. O corte de história em `game/logic/ladeira.rpy:40–43,98–103` funciona.

   | Caminho | Dia | Dourada | Noite |
   |---|---:|---:|---:|
   | Corte da história, peças ativas e pontos que mudaram | 10 / 4.227 | 10 / 3.642 | 7 / 3.409 |
   | Mesmo nome após `im_mostrar_local` | 0 / 0 | 0 / 0 | 0 / 0 |

   Também entrei por `rw_ld_porta` de `game/tests/evo_ladeira.rpy:144–146`, na semana 6 às 14h. No fim da chegada e no painel `im_interior` medi zero peças e zero pontos alterados. O nome continuou correto. Usar a composição viva nos dois caminhos de visita, mantendo as fotos e miniaturas paradas. Ampliar `porta_passeio_missao` em `game/tests/evo_ladeira.rpy:402–415`, que hoje só valida o nome, a chegada e o título nesse ponto. Medir após a descida e ao retornar, inclusive com o painel. O problema já está em `0bc47f964`.

2. **Associar as quatro caixas do teste aos grupos atuais da máscara.** `game/tests/ar_ladeira.rpy:197–198,228–234` mantém os IDs da arte anterior. O gerador em `tools/movimento/ladeira.py:219–237,397` sorteia sobre a lista de componentes válidos. Uma semente fixa não conserva os IDs quando a lista muda. Falharam a medição independente e [a suíte do autor](../ar-ladeira/logs/f5_ar_ladeira.log). Nas mesmas caixas, com cobertura azul acima de 50 e tolerância 4,5, nenhum pixel pertence hoje ao grupo cobrado. Usar a identificação atual ou ler o grupo predominante válido da área, preservando a prova de escurecimento e a exigência de quatro janelas distintas.

   | Caixa da arte, canto inicial | ID anterior | ID atual | Pixels válidos do ID atual |
   |---|---:|---:|---:|
   | 626,157 | 60 | 50 | 694 |
   | 748,159 | 80 | 90 | 898 |
   | 838,221 | 120 | 80 | 1.070 |
   | 449,170 | 140 | 70 | 421 |

## Conferência dos quatro pedidos anteriores

1. **Janelas do morro — atendido.** Em `game/ui/styles/ar_de_cena.rpy:583–604` a luz agora incide sobre a cor que o vento devolveu. Repeti a contagem da [máscara anterior](mascara-janelas.tsv) com interpolação bilinear, cobertura azul acima de 50, grupo com tolerância de 4,5 e vermelho a partir de 2. O grupo 140 mudou de lugar, por isso comparei todos os grupos. Nos 24 grupos juntos, de 13.726/13.802 para 143/12.763. Com os grupos atuais, as quatro janelas passaram no mesmo limite de brilho na contraprova.
2. **Fio, pregadores e contorno — atendido.** `tools/movimento/ladeira.py:165–182,190–202,419–432,694–745,747–797` preserva a base de fixação do tecido e recompõe o que fica atrás dele. Conferi as três luzes da janela, o largo e o balcão. O fio segue inteiro entre os ganchos. Não reapareceu a faixa amarela atrás da camisa. A roupa da casa da curva se separa da fachada. Ver [janela](../ar-ladeira/ver/z_janela.png), [largo à noite](../ar-ladeira/ver/z_largo_noite.png) e [laje](../ar-ladeira/ver/z_laje.png).
3. **Peças rígidas e limite da sombra — atendido nos quadros examinados.** `tools/movimento/ladeira.py:158–162,565–657,737–741,758–781` limita a área de influência e suaviza a saída da sombra. No morro as três máscaras de força são idênticas entre luzes. Na baía os pontos de força acima de 1 caíram de 12.859 para 3.696 na máscara diurna. Não vi a antena, o telhado, o prédio claro, a viga ou a luminária entortarem durante a rajada, nem o retângulo sobre a parede. Ver [balcão](../ar-ladeira/ver/z_balcao.png) e [curva ao poente](../ar-ladeira/filmes/laje_dourada-depois.webp).
4. **Direção do vento — atendido.** `game/ui/styles/movimento_ambientes.rpy:129–136,529–535` e `game/ui/styles/ar_de_cena.rpy:180–188,489–516,548–552` compartilham parâmetros. O grupo de folhas recebe a rajada na posição média e as pétalas derivam 46 px para a direita, além da oscilação. A linha usa a mesma rotação da mão (`ar_de_cena.rpy:435–464`). Nos quadros 0, 9, 19, 28, 36, 49, 59, 69 e 74 da [pipa](../ar-ladeira/filmes/pipa-depois.webp), o fio acompanha os dedos inclusive no puxão.

## Observações

- **Câmera e bordas.** Examinei instantes dos 18 pares em [filmes](../ar-ladeira/filmes/), a sequência [depois2](../ar-ladeira/depois2/), ampliações em [ver](../ar-ladeira/ver/) e posições de [extremos2](../ar-ladeira/extremos2/). Não vi letra falsa sobre a parede, sobra retangular grudada nas flores ou a faixa de telhas na mureta. O trecho recomposto fica atrás dos recortes em `tools/movimento/ladeira.py:253–295,527–562`. Na laje, antes de aplicar a câmera, os cortes inferiores da baía, cidade, copas e curva ficam respectivamente 80, 119, 96 e 81 pixels sob a camada opaca seguinte, nas duas luzes. Os recortes de muro, chão, varal, cortina, Pontes, rabiola e mureta incluem todo o alfa não nulo da peça. Ver [flores](../ar-ladeira/ver/flores_ok.png) e [mureta](../ar-ladeira/ver/laje_ok.jpg).
- **Movimento desligado.** A composição em coordenadas da arte, com câmera neutra, coincidiu pixel a pixel com `0bc47f964` em sete comparações RGB das camadas alteradas. Foram três luzes de morro/casas/chão/muro, duas de copas/curva/Pontes/mureta e duas da cortina sobre a janela. Os 17 pares de capturas antigas em `parado_novo` e `parado_velho` também coincidiram, mas antecedem os últimos ajustes de recorte. A escada, a laje e a tampinha têm dia e dourada no roteiro do robô. O horário noturno ali usa a luz dourada por regra de `game/logic/ladeira.rpy:30–34`. Janela, largo e balcão têm as três luzes.
- **Junção.** O código de interiores de `0bc47f964` continua responsável pela sala do Pontes (`game/ui/styles/ar_lugares.rpy:220–245`). `f1a7acd1c` tirou a segunda camada e as 30 imagens que ela exigia. Nas oito sequências [salas_junta](../ar-ladeira/salas_junta/) há variação na região da porta nos quadros 3, 36 e 70. A troca não eliminou a vista. O diff de produto contra `0bc47f964` só altera os dois arquivos de planos da ladeira, dois estilos, o teste, o gerador e 78 imagens. `git diff --check` limpo em game e tools.
- **Peso no Git.** Os 78 WebP substituídos passaram de 22.439.966 para 22.327.574 bytes, redução de 112.392. Nenhuma imagem foi adicionada em relação à junta. Desde a base original `1e1973ac`, a pasta da Ladeira cresceu de 40.922.310 para 44.214.738 bytes. A subpasta `ar` contém 109 imagens e ocupa 3.321.134 bytes. Esses valores não medem memória de vídeo.
- **Limites.** A sombra junto aos pés na laje dourada já estava na base, fora do diff (`game/data/sombra_planos.rpy:56`, `game/ui/styles/sombra_planos.rpy:14–35`). O [ajuste separado](../ar-ladeira/encaixe-sombra-laje.patch) continua fora desta versão. O sorteio de `ArAcaso` e o relógio de `ar_janela` continuam independentes, como no [parecer anterior](relatorio.md). Não há nova medição de desempenho em máquina exclusiva nem validação em navegador.

## Execução isolada

Ren’Py 8.5.3.26051504 via `vez.sh`, sem saves do jogador. Nos [resultados](leituras-2.txt), passaram os dois testes originais de `conferir_fundos`. Na cópia, acrescentei dez casos de revisão. A primeira execução terminou com 11 de 12 aprovados. A falha foi a janela com o ID antigo. As leituras do mapa são diagnósticas, sem condição de aprovação sobre o movimento. A marca de sucesso indica que o roteiro de medição chegou ao fim.

Com `persistent.vida_movimento=True` e `_preferences.transitions=2`, os cinco planos medidos por `ar_prova_monta` continuaram ativos após dois avanços, foco da câmera, carga real após sair do plano e segunda montagem. Foram largo de dia e à noite, laje dourada, janela de dia e balcão à noite. Com movimento desligado, zero peças ativas e zero pontos alterados nos cinco. A grade de `rw_vivo_pontos` tem 13.930 pontos, diferença mínima de dois níveis em um canal RGB. Intervalo de 0,75 s nas montagens e 0,9 s no mapa. As linhas normais registram plano, etapa, peças, ativas, pontos, maior delta, falha e câmera. No mapa registram alvo, nome exibido, peças, objeto de movimento, pontos e maior delta.

Na contraprova isolada `rev2_luz` alterei apenas os quatro IDs na sonda, sem mover caixas, mudar a rajada ou afrouxar a condição. O caso passou, saída 0. Brilho médio antes e depois, na ordem da tabela, de 133,07 para 42,75, de 142,86 para 51,20, de 148,92 para 57,56 e de 127,47 para 53,04. A versão do teste no repositório ainda falha.

A política local recusou a remoção de `X:/dev-tmp/requirements-whisper/evolucao/rev-ladeira-2`. A coordenação pode apagar essa cópia descartável, perfis e logs ao fechar a revisão. Preservar este relatório e as leituras na pasta vizinha `rev-ladeira`. Sem Docker, worktree ou branch novos.
