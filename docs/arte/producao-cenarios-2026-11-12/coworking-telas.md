# Coworking: arte-base e telas — 12/11/2026

Entregues `game/images/bg/startup_coworking_manha.png`, `startup_coworking_tarde.png` e `startup_coworking_noite.png`. Edição localizada via image_gen após inspeção de cada original; resultado da tarde inspecionado antes das demais versões. Originais preservados em `originais-coworking-telas/`; JSON adjacente registra prompts, fontes, dimensões e hashes. Sem runtime, HTML, áudio, SDK ou commits.

## Decisão acordada com integrador

O integrador ctx_025ed6959295 confirmou preservar a inclinação do notebook focal direito. A tela fica neutra quando a conversa não aborda conteúdo; etapas que exigem documento abrem a UI legível existente. **Vidro neutro não é tela funcional**, nem demonstração de sucesso. Não colar um artefato retangular diretamente sobre a perspectiva do notebook.

Quatro notebooks e três celulares perderam os gráficos repetidos. Arquitetura, janelas, paisagem, mobiliário, ocupantes incidentais já existentes, plantas, canecas, apoios e zonas de circulação foram preservados visualmente. Post-its seguem coloridos sem texto; não antecipam lançamento. Os bytes mudam por regeneração e não se afirma igualdade pixel a pixel fora das telas.

## Geometria por variante

Canvas nativo 1536×1024. Vértices estimados do interior da tela focal, ordem superior esquerdo, superior direito, inferior direito, inferior esquerdo:

| Variante | Quadrilátero nativo | Caixa delimitadora |
|---|---|---|
| manhã | (1161,582), (1253,594), (1227,690), (1142,669) | x1142 y582 w111 h108 |
| tarde | (1161,582), (1253,594), (1227,690), (1142,669) | x1142 y582 w111 h108 |
| noite | (1161,582), (1253,594), (1227,690), (1142,669) | x1142 y582 w111 h108 |

Medição visual aproximada, tolerância de 3px; validar contorno/máscara antes de qualquer overlay. A caixa delimitadora inclui área fora do vidro e não serve de superfície de colagem. Exigiria transformação projetiva de quatro pontos, máscara interna e preservação da moldura; textos seriam pequenos demais para leitura. Não há overlay implementado nesta entrega.

Para `fit=cover` em 1920×1080, escala 1,25 e corte vertical 100px: os pontos ficam aproximadamente (1451,628), (1566,643), (1534,763), (1428,736). Recalcular se resolução/fit mudar. A tela pode sofrer oclusão pelo sprite direito e pela caixa de diálogo expandida. A leitura deve permanecer na UI ampliada. Não deslocar o notebook para escapar da oclusão, pois perderia apoio no tampo.

## Estados e horários

| Momento | Estado concreto | Tratamento |
|---|---|---|
| st_01 chegada | recepção, antes de apresentar métricas | telas neutras; U1 mantida |
| st_01 painel; st_15 gestão | métricas ou Kanban apresentados no roteiro | documento real na UI existente, conforme etapa; nenhum gráfico pintado |
| st_18 início | folha 1.0 e quarta no Kanban, apenas semana8 | conteúdo textual contextual em camada/UI; post-its da base não afirmam esse estado |
| st_18 meio-dia | pico de cadastros e resultado condicionado ao teste de carga | usar base manhã/diurna, nunca o pôr do sol de tarde; mostrar artefato e status reais |
| st_18 demo day | depoimento e produto entregue/publicado | auditório e UI do produto; não reutilizar monitor do coworking |

Manhã conserva céu azul e luz diurna clara, adequada como base diurna também ao meio-dia e início da tarde (até15h, conforme alinhamento). Não é simulação solar exata. Tarde conserva sol no horizonte e só representa fim de tarde. Noite conserva iluminação de luminárias e exterior escuro. Seleção temporal é responsabilidade do integrador; não foi alterada aqui.

## U1 e U5 inspecionadas, sem edição

U1 mostra chegada pela escada, Tainá com caderno e notebooks neutros. É coerente com `st_01_chegada` no momento da CG; métricas aparecem depois. Nenhuma alteração concreta necessária.

U5 mostra Bia de microfone no auditório da Aceleradora Maré, não no coworking. O roteiro exibe a CG durante o depoimento; retira-a antes de `projeto_painel` e `st_produto_previa`. Portanto não há necessidade de inserir dashboard na CG. A tela azul é neutra: não comprova logo da aceleradora nem aplicativo funcional. Caso o diretor queira manter logo/slide durante o depoimento, será uma tarefa própria com recorte de oclusão de Bia (corpo sobre a projeção), sem cobrir rosto/mãos/microfone; nenhuma nova edição foi autorizada ou feita nesta rodada.

## Verificação

Todas as três referências e U1/U5 foram vistas antes da edição; três saídas inspecionadas visualmente. Conferidos ausência de dashboards, neutralidade de post-its, preservação de apoios e compatibilidade das fontes de luz. Hashes dos arquivos entregues conferidos contra as saídas do gerador. QA no motor, seleção temporal e documento ampliado ficam com o integrador. TodoWrite indisponível nesta sessão; etapas registradas no manifesto.
