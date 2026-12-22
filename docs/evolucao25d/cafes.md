# Cafés e refeitórios

Piloto de 22/12/2026, à espera da aprovação do dono: o café da empresa (cenas 8 e 20) e o refeitório do
Instituto (cena 11), só de dia. As visitas do tempo livre continuam com os fundos antigos.

## Dois planos do mesmo lugar

A cena abre no plano aberto, com a arte que já existia e corpo inteiro, e corta uma vez para o plano próximo.
A cena 20 é curta e já começa no plano próximo.

| Cena | Quando corta | Técnica do plano próximo | Por quê |
|---|---|---|---|
| Café | "Você se senta ao lado deles" | Balcão que corre para o fundo, objeto desfocado só à esquerda, câmera que avança | O convite é para sentar: o balcão faz parte da ação |
| Refeitório | Ao escolher com quem ficar | Pessoas em três distâncias, linhas de fuga, luz no piso, folhas só à esquerda | Salão cheio, gente que chega e se intromete: nada na frente |

Móvel atravessando a frente não é padrão da família. Só o café usa.

No refeitório, zoom e altura de cada lugar saem da perspectiva do fundo (`game/ui/styles/cenas_cafes.rpy`), e
qualquer pose em pé serve. No café as poses são próprias, porque os braços se apoiam no balcão.

## Refazer a arte

1. Gere o quadro inteiro com os personagens, para acertar ângulo e tamanho; dele saem o ambiente limpo e as
   poses em fundo magenta. Prompts em `prompts/cafes.json`.
2. `python tools/cenarios/cafes.py <staging> [previas]` recorta e monta.
3. Rostos com `tools/rostos/`; depois `python tools/emotes_cabecas.py`.
4. `python tools/cenarios/capturar_cafes.py <pasta>` fotografa antes e depois (abre a janela do jogo duas vezes).

## Cuidados

- Placa com texto do jogo deve ser pedida de frente: a letra não acompanha uma placa em perspectiva.
- O gerador põe relógios a mais na parede. O refeitório precisa de um só, porque a cena fala dele.
- Linha nova numa cena desloca `game/data/emotes_cenas.json`, que guarda arquivo e linha.
- O recorte automático errou duas poses do César sem avisar: a boca saiu do peito e os olhos levaram a boca.
  Caixas usadas com `--ajustes`, no quadro de 1920x1080:
  - `cafe_confident`: olhos `[1355, 272, 1490, 339]`, boca `[1385, 343, 1485, 408]`
  - `cafe_thinking`: boca `[1390, 338, 1475, 384]`

Custo do piloto: 21 imagens (19 de arte e 2 folhas de rosto), 695.704 tokens no log do Codex.
