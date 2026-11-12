# Reuniões — produção de 12/11/2026

Quatro PNGs novos, 1672×941 nativos, produzidos com `image_gen` built-in e inspecionados individualmente. Sem upscale, edição Python, mudanças no runtime, HTML, áudio, SDK ou commits. Prompts completos, referências, originais e SHA-256 estão em `reunioes.json`. Os originais automáticos do gerador foram preservados; nenhum temporário foi criado em X: ou dentro do repositório.

## Contrato e consumidores

O integrador `ctx_025ed6959295` confirmou estes caminhos em `msg_1f34e760f2eb`, antes da variante noturna. Prefixo: `game/images/bg/`.

| Arquivo | Local e consumidores | Luz |
| --- | --- | --- |
| `casarao_reuniao_dia.png` | Casarão: st_02 reunião de ciclo, st_05 entrevista, st_15 gestão | Dia neutro para 10h, 14h e 9h30. A conversa de st_15 às 15h40 já muda para coworking. |
| `torre_reuniao_dia.png` | Torre, sala da equipe: co_02, co_05, co_13, co_15 | Dia neutro para 14h, 10h e 9h. Co_15 às 22h30 ocorre na baia, não nesta sala. |
| `torre_cab_dia.png` | Torre, CAB do 15º andar: POI aberto desde semana 5 | Semanas 5/6, 15–18h; semana 7, 14–17h. |
| `torre_cab_noite.png` | Mesmo CAB | Semana 8, 18–21h; CAB não consta entre os POIs fechados. |

A sala Polo conserva integralmente `sala_reunioes_manha/tarde.png`. Não remapear aliases globais nem interpretar todas as reuniões da Torre como CAB. A sala do Casarão não substitui `startup_sala_vidro_dia`.

## Inspeção e continuidade

- Casarão: mesa de vidro, seis cadeiras azuis, três quadros, cortina clara e planta remetem à U2. Aberturas verdes arqueadas e porta com vista para azulejos ligam a sala ao casarão. Quadro branco vazio permite conteúdo de ciclo/Kanban sem fixar estado narrativo. Luz diurna sem pôr do sol; piso em primeiro plano disponível.
- Torre equipe: laminado cinza, carpete, metal, seis cadeiras, porta para circulação corporativa; quadro frontal amplo e projetor alinhado. Não há dashboards inventados. Área esquerda livre para atuação. O quadro pode receber o diagrama SGC/JSF/Oracle → anticorrupção/API → Compasso e calendário de mudanças conforme a cena; esses conteúdos não foram compostos nesta entrega.
- CAB: sala de canto com panorama elevado, mesa maior, oito cadeiras de patim, parede acústica azul e superfície de apresentação própria. A âncora diurna foi inspecionada antes da geração noturna. Noite mantém mesa, assentos, porta e esquadrias; luminárias existentes iluminam o interior e a cidade ganha luzes. Não foi aplicada matriz de cor sobre o dia. Detalhes finos do carpete e da iluminação variam; não prometer dissolução com registro pixel a pixel.

**Dependência U2:** a CG foi vista via `view_image` e não foi editada. Seus móveis e três quadros foram usados como referência de continuidade, mas a janela da CG é retangular e a nova sala tem arco verde; a câmera também mudou. É necessário revisar/atualizar a arquitetura da CG em trabalho próprio. Não declarar continuidade geométrica completa nem substituir a entrevista silenciosamente sem registrar essa diferença.

## Composição para integração

O JSON contém quadriláteros aproximados de quadro e tampo em coordenadas nativas, como orientação visual, não hotspots prontos. Multiplicar x por 1920/1672 e y por 1080/941 antes de conferir no canvas do jogo.

Personagens em pé podem ocupar o piso à frente dos móveis; Torre/CAB favorecem a faixa esquerda. Sprites na frente do fundo não simulam pessoas sentadas atrás da mesa: isso requer pose e máscara local ainda não produzidas. Não colocar notebook com escala de inventário sobre o tampo. O apoio de objetos precisa de composição real e revisão de perspectiva.

A caixa ampliada começa em y648 do canvas 1920×1080: ela pode esconder parte do tampo, cadeiras e mãos. O quadro da equipe fica acima dela, mas sprites ainda podem cobri-lo. O painel de exploração à direita pode cobrir a porta e a superfície do CAB; preservar saída por texto/teclado e artefato ampliado. Não há hotspot novo implementado por esta frente.

## Verificação e limites

Arquivos decodificados como PNG, dimensões e hashes conferidos; cada geração foi vista, incluindo comparação da âncora CAB com a noite. Referências de acabamento vistas: elevador, campus, escada, coworking tarde e academia; acabamento ilustrado, com materiais próprios de cada local. U2 e bases Polo permanecem nos caminhos originais, sem alteração desta frente.

Integração de aliases, conteúdo contextual dos quadros, sprites reais, HUD, diálogo normal/ampliado e retorno de save continuam com o integrador e QA. Esta entrega certifica produção e inspeção da arte, não execução do jogo. TodoWrite não está disponível nas ferramentas desta sessão; rastreio/contrato, geração/inspeção e documentação foram concluídos sequencialmente.
