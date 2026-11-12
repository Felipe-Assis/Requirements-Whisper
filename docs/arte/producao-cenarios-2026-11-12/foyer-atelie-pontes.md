# Foyer, ateliê e Pontes — produção e QA visual

Entrega de 12/11/2026: seis PNGs 1536×1024, sendo três refinamentos nos caminhos ativos e três noites novas. Produção por `image_gen` built-in, sem Python, redimensionamento ou crop posterior. Prompts integrais, caminhos de origem e SHA-256 em `foyer-atelie-pontes.json`. Bases anteriores preservadas em `foyer-atelie-pontes-originais/` antes das substituições.

## Arquivos e usos

Todos em `game/images/favores/bg/`:

| Base refinada | Noite nova | Consumidores |
| --- | --- | --- |
| `cine_foyer_tarde.png` | `cine_foyer_noite.png` | Foyer/bilheteria; preparar e retorno de cineclube, envelope condicional. |
| `mercado_atelie_tarde.png` | `mercado_atelie_noite.png` | Ateliê; preparar e continuidade de concurso Joice, peça/cadeira, manequim e carretel condicionais. |
| `pontes_sala_fazer.png` | `pontes_sala_fazer_noite.png` | Sessão reservada de continuidade de voluntariado, semanas 6–8, duração 45 min. |

O integrador `ctx_025ed6959295` confirmou os três horários noturnos em `msg_711a3956693e`: os blocos principal/legado podem cruzar as 18h; o bloqueio do bloco noturno separado não significa fechamento por hora. Exemplo: Saúde semana 7, 15h30 + 210 min, permite oficina Pontes às 18h–18h45. Conclusão, reserva e acesso da semana anterior continuam necessários. Nenhum gate foi ampliado por esta produção.

## Refino e inspeção

- **Foyer:** portas, câmera e balcão preservados. Bilheteria permanece fechada e vazia. A moldura direita recebeu papel creme vazio para cartaz controlado. Materiais de vidro canelado, latão, reboco e granilite distinguem-se; dia mais neutro. Na noite, a luminária existente ilumina o interior, rua escura e janelas externas discretamente acesas; nenhuma faixa de sol permanece.
- **Ateliê:** cadeira central, bancada grande, gabinete esquerdo, araras e espelho preservados. Retirado o volume coberto da bancada esquerda; mesas e cadeira ficam livres para estados reais. Araras conservam tecidos de estoque, sem peça pronta de Joice. Espelho mostra somente estrutura e piso, sem personagem ou peça fantasma. Noite motivada pelo pendente existente, com mercado escuro e reflexo correspondente.
- **Pontes:** bancada, cinco bancos, janelas, porta e cestos mantidos. Três trabalhos florais prontos retirados do varal; ficam corda e pregadores. Cortador permanente continua apoiado, com haste baixa. Papel, cola, caderno e escolha de reforçar/manter a dobra não estão pintados. Noite usa dois pendentes e arandela existentes, sem sombras solares na rua ou no piso. A roupa no varal da casa externa desapareceu na geração noturna: diferença secundária documentada, sem representar resultado do jogador.

Cada base foi inspecionada antes de derivar sua noite; todas as seis saídas foram vistas e decodificadas, com dimensão nativa conferida. Referências de acabamento consultadas nesta sessão: campus, elevador, escada, coworking e academia. O refino é localizado, não uma nova planta. Contornos principais permanecem próximos visualmente, mas não há certificação de alinhamento pixel a pixel entre horários.

## Superfícies, hotspots e CG

O JSON fornece quadriláteros aproximados em **1536×1024 nativos**. São orientação para composição, não coordenadas prontas de clique. Os aliases usam `fit="cover"` em 1920×1080; conferir escala, crop e âncora em captura antes de usar os pontos no motor.

- Foyer: porta existente `(770,230,420,370)` no canvas runtime permanece sobre a mesma porta central; validar clique/teclado. A moldura fica à direita e pode estar sob painel de exploração: artefato legível em UI é preferível. Envelope existente também precisa conferir apoio no balcão; esta frente não o reposicionou.
- Ateliê: peça existente em `(930,700)`, manequim `(1090,800)` e carretel `(260,560)` continuam responsabilidade da composição. Bancada e cadeira preservadas não provam apoio correto do sprite. Saída ao salão é atalho, não porta a inventar. Espelho é arquitetura fixa: props e personagens variáveis não ganham reflexo automático. A CG J3 ocorre no salão da mostra, outro ambiente intacto.
- Pontes: faixa livre da bancada entre x591–950/y487–512 nativos; varal vazio x610–840/y320–350. Entrada da sala de fazer é hotspot na sala comunitária, não neste fundo; retorno usa atalho. Não fabricar um caderno concluído antes da escolha. Montagem sentada exige pose/oclusão própria, não redução do sprite sobre o banco.

## Limites de QA

Sem execução do SDK, lint, captura de runtime ou teste de HUD/fonte ampliada. A leitura de cartaz, roteiro, peças e resultado da oficina deve continuar pela UI/artefatos reais; bases vazias não encerram essas camadas. Integração noturna deve substituir as matrizes antigas pelos PNGs sem duplicar tint. Nenhum runtime, prop, HTML, áudio ou CG foi editado; nenhum commit feito.

TodoWrite não está disponível nesta sessão. Rastreio e contrato, geração e inspeção de seis arquivos, preservação e manifesto concluídos. Não foram criados temporários descartáveis; os originais preservados são proveniência da entrega.
