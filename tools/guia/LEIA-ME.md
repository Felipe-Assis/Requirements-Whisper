# Guia visual

`docs/catalogo/guia.html` conta o jogo com prints tirados do próprio motor. Ele é gerado: não edite o HTML.

1. `python tools/guia/capturar.py --saida X:/dev-tmp/requirements-whisper/guia/capturas` joga as três campanhas e os favores numa cópia e fotografa cada interação.
2. `python tools/guia/folhas.py --capturas <capturas> --saida <folhas>` gera, por arquivo de roteiro, a lista de falas com o número do quadro (`.txt`) e as folhas de contato (`.jpg`).
3. Escolha os quadros e escreva os textos em `curadoria/*.json`.
4. `python tools/guia/montar.py --capturas <capturas>` importa os prints escolhidos e monta a página. Se só o texto mudou, rode sem `--capturas`.
5. `python tools/guia/montar.py --check` confere arquivos, âncoras, as imagens usadas nas outras páginas do catálogo e se toda cena do roteiro está no guia.

As capturas são temporárias; os prints escolhidos ficam em `docs/catalogo/guia/`.

`docs/catalogo/novidades.html` ("O que há de novo") é outra página: `python tools/guia/novidades.py`.
Rode depois de cada junção. Cenas novas e "como chegar" são escritos em `novidades.json`; arte nova,
commits, verificações e pendências saem do git e de `docs/evolucao25d/changelog`.

## Formato de uma cena

```json
{
  "id": "saude-scene_5_exemplo",
  "semana": 2,
  "titulo": "Uma frase curta que dê vontade de ler",
  "lugar": "instituto",
  "sala": "Ambulatório",
  "texto": ["Parágrafo.", "Outro, se precisar."],
  "quadros": [{"quadro": "00412", "legenda": "O que está acontecendo neste quadro."}],
  "objetos": [{"arte": "items/notebook_aberto", "nome": "Notebook"}],
  "escolha": {
    "pergunta": "A situação, em uma frase.",
    "opcoes": [{"texto": "Texto da opção, igual ao do jogo", "efeito": "O que acontece se a pessoa escolher isso."}]
  }
}
```

- `id`: rota e nome do arquivo de roteiro, sem extensão.
- `lugar`: id de `MAPA_LUGARES`. `sala`: nome que a pessoa reconhece; opcional.
- `quadro`: número do quadro na captura da própria rota; de outro percurso, `favores-a/00022`.
- `objetos` e `escolha` são opcionais. `arte` é um caminho dentro de `game/images`, sem extensão.
- `elenco` e `luz` (`manha`, `tarde`, `noite`) só quando o valor tirado da captura estiver errado.
- `cobre`: outros arquivos de roteiro contados nesta mesma cena.

## Como escrever

- Presente, segunda pessoa, frases curtas. Conte a cena; não explique o sistema nem cite rótulos do código.
- Só o que está no roteiro. Nome, número, consequência e fala entre aspas têm de existir no `.rpy`.
- Não use gênero para quem joga: a pessoa escolhe o nome e os pronomes.
- A legenda diz o que o print mostra ou o que está em jogo ali, sem repetir a fala que já aparece na imagem.
- A sequência de quadros precisa contar a cena sozinha: chegada, conversa, objeto ou tela, virada, saída. Varie enquadramento, pessoas e expressões.
- Evite quadros quase iguais, telas pretas, menus com só uma opção e avisos cobrindo o rosto de alguém.
