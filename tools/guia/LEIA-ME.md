# Guia visual

`docs/catalogo/guia.html` conta o jogo com prints tirados do próprio motor. Ele é gerado: não edite o HTML.

1. `python tools/guia/capturar.py --saida X:/dev-tmp/requirements-whisper/guia/capturas` joga as três campanhas e os favores numa cópia e fotografa cada interação.
   Depois, `python tools/guia/suites.py --capturas <capturas>` tira os prints avulsos (`suites/nome.png`) com as suítes de teste. `--lista` mostra de onde vem cada um, sem abrir o jogo.
2. `python tools/guia/folhas.py --capturas <capturas> --saida <folhas>` gera, por arquivo de roteiro, a lista de falas com o número do quadro (`.txt`) e as folhas de contato (`.jpg`).
3. Escolha os quadros e escreva os textos em `curadoria/*.json`.
4. `python tools/guia/montar.py --capturas <capturas>` importa os prints escolhidos e monta a página. Se só o texto mudou, rode sem `--capturas`.
5. `python tools/guia/montar.py --check` confere arquivos, âncoras, as imagens usadas nas outras páginas do catálogo e se toda cena do roteiro está no guia.

6. `python tools/guia/citacoes.py` compara as escolhas, as falas e os trechos entre aspas do guia com o roteiro de hoje. Rode depois de mudar uma fala.

Se outras sessões também abrem o jogo, passe `--vez <script>` a `capturar.py`, `suites.py` e `filmar.py`: cada jogo espera a vez antes de abrir.

As capturas são temporárias; os prints escolhidos ficam em `docs/catalogo/guia/`.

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

## Acrescentar um clipe ou um cartão

Só entra o que já está na `main`.

- **Clipe do capítulo O que se move**: acrescente um item no fim de um bloco de `curadoria/movimento.json` e rode `python tools/guia/filmar.py --saida <pasta nova em X:> --ffmpeg <ffmpeg.exe> --clipes <bloco>-<posição>`. O vídeo sai mudo, com capa, em `docs/catalogo/guia/clipes/`. Depois, `montar.py`. O arquivo leva a posição no nome: ao mudar a ordem, grave de novo ou renomeie o par.
- Em `gravar`: `rota` e `cena` dizem aonde o piloto vai (para uma parte avulsa, crie um label em `filmador.rpy` e use o nome dele em `cena`); `quando` é a fala, o fundo ou a tela em que a gravação começa; `tempos` são os segundos até avançar cada fala; `capa` é o segundo da imagem parada; `corte` aproxima um pedaço da tela.
- **Atividade**: acrescente um item em `curadoria/atividades.json`. `onde` lista pares de texto e id da cena ou do favor, e a cena ganha sozinha o link de volta. `fica` diz o que a pessoa guarda.
- **Print avulso**, tirado por uma suíte de teste: use `"quadro": "suites/nome.png"` e diga em `suites.py` qual suíte grava o arquivo. Se nenhuma grava, acrescente um caso em `fotos_guia.rpy`.
- **Gente que não é contato do celular**: nome, retrato e uma frase em `curadoria/gente.json`, e o id no grupo certo de `elenco.py`.

## Como escrever

- Presente, segunda pessoa, frases curtas. Conte a cena; não explique o sistema nem cite rótulos do código.
- Só o que está no roteiro. Nome, número, consequência e fala entre aspas têm de existir no `.rpy`.
- Não use gênero para quem joga: a pessoa escolhe o nome e os pronomes.
- A legenda diz o que o print mostra ou o que está em jogo ali, sem repetir a fala que já aparece na imagem.
- A sequência de quadros precisa contar a cena sozinha: chegada, conversa, objeto ou tela, virada, saída. Varie enquadramento, pessoas e expressões.
- Evite quadros quase iguais, telas pretas, menus com só uma opção e avisos cobrindo o rosto de alguém.
