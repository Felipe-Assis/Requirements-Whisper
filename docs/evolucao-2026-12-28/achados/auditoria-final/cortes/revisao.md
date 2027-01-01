# Revisão dos cortes de cena · 31/12/2026

**Segurar a junção de a57215fe.** Diff de 138 arquivos de roteiro e peças comuns contra `evo/junta` (ef1011cc, base e72bfb72). GPT-6.3-Astra High conforme o Orca. Caminhos em `game/`.

## Impedimentos enviados à coordenação

1. **M01 · Saúde, escritório ocupado às 18h.** Em `ui/styles/telas_vivas.rpy:91,265–267`, a variante de sol baixo entra nos monitores, mas fica sem a camada da sala. Só o PNG da tarde está em `data/movimento_ambientes.rpy:279–282`. A poeira some. Na segunda fala, etapa `papel`, aos 4/9/17 s, 660/759/705 pontos mudaram às 14h e **0/0/0** às 18h na mesma build. Reutilizar os efeitos da tarde no WebP de poente e cobrir esse horário em `tests/evo_cenas.rpy:70`.
2. **P12 · Startup, túnel da semana 8.** Em `story/rota_startup/st_tunel.rpy:15,29,47,71–74`, o ônibus começa com céu azul e sai com pôr do sol às mesmas 14h20. O ajuste de luz repõe `onibus_tarde`. **O elenco encolhe** no mesmo corte. No percurso Salvar → Esperar → Mostrar, Vinícius passa de 461 para 207 px de largura e Lorena de 573 para 321. Continuam assim até a última conversa. A composição de escala já existia na base. Manter `onibus_dia` e aplicar posição, escala e cor em um único transform por pessoa. Conferir as larguras e o fundo na saída em `tests/evo_lancamento.rpy:179–203`.

## Outros ajustes de cena

- **Saúde, apresentações.** `story/act1_descoberta/scene_2_escritorio.rpy:38–54,60–108`. Depois da ilustração aparecem em sequência sala vazia, Emily e colega. Cada troca repete duas fusões. Preparar os dois antes de retirar a ilustração e agrupar saída e entrada de pessoas distintas em uma fusão.
- **Saúde, caminho do Instituto.** `story/act2_levantamento/scene_5_preparacao_entrevista.rpy:93–97`. Dois fades com preto intermediário e nenhuma fala. Avançar os 15 minutos e passar direto à fachada. **Corporativo, testes.** `story/rota_corporativo/co_17_testes_seguranca.rpy:146–157`. O plano da dupla em pé mal abre e já escurece para a mesa. Deixar só o segundo corte. Esses dois intervalos já existiam na base.
- **Saúde, volta da avaliação.** `story/act5_implementacao/scene_21_avaliacao_final.rpy:176–184` usa o ônibus laranja mesmo antes das 17h30. `bilhete_da_mesa.rpy:93–95` só garante 17h20 e pode retornar antes. Escolher a janela por `sol_baixo()` também na volta.
- **Saúde, semana 4.** Em `story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:198–201`, o som antes ligado a “Fecha o notebook” agora vem depois da ligação de Heitor. A pausa passa de 1,2 para 1,1 s em `scripts/mechanics/ultima_imagem.rpy:189–196`. Manter o som no fechamento após a ligação e registrar essa mudança de ritmo.

## Ganhos e alcance da prova

Os cartões mantêm as ilustrações já usadas e o fechamento unifica o toque nas três rotas. A central e a baia de co_17 agora combinam com a fala sobre as persianas. Não encontrei remoção de chegada, chamada de pausa dramática, label, `default`, retorno `from` ou ID explícito. Em `story/act1_descoberta/scene_1_quarto.rpy:106` saiu “...” com 1,2 s de preto. Em `story/intermissoes/saude/s05.rpy:147` saiu a referência a quatro da tarde. Conferir na extração em inglês.

Ren’Py 8.5.3, `evo_cenas` **17/17**, inclusive as três câmeras. Na cópia, estendi `rw_cena_viva` com fade e segunda fala. Com movimento e transições ligados, comparei 13.930 pontos a 1,15 s de intervalo na segunda fala, volta, carga e revisita. Oito fundos mudaram nas quatro medições (Torre, casarão, central, Compasso, quarto, coworking, servidores e terraço). Saúde deu zero nas quatro. Repeti a prova longa pelo relógio após colisão com `rw_telas` em `tests/intermissoes.rpy:7`. Áudio conferido pelo código, sem audição.

`git diff --check` limpo. Python em paralelo, 79 de 86 módulos passaram. Faltaram arquivos de docs em `test_catalogo_extras_manifest`, `test_catalog_preservation`, `test_harmonizacao`, `test_interiores_integracao`, `test_localizacao`, `test_revisao_rayane_italo` e `test_varal_serie`. Esses sete e `test_full_catalog` ficam com a coordenação na main. Sem alterações no produto ou commit.

A política de execução bloqueou a limpeza. A cópia de teste permanece em `X:/dev-tmp/requirements-whisper/evolucao/rev-cena/projeto` para a coordenação remover ao integrar.
