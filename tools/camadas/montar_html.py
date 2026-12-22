"""Monta docs/camadas/comparacao.html (rostos vivos e cenário em camadas).

  python tools/camadas/montar_html.py

A página abre do disco, sem rede; usa os .webp da mesma pasta. Textos e custos
são escritos à mão: depois de recapturar, confira se ainda valem.
"""

from pathlib import Path

PASTA = Path(__file__).resolve().parents[2] / "docs" / "camadas"

VARIANTES = {
    "a": ("A. Referência: só a câmera E", "O ajuste que você aprovou, sem nada novo.", [], []),
    "b": ("B. Rostos vivos", "Emily pisca e mexe a boca.",
          ["O rosto continua igual ao desenho original.", "Uma imagem gerada por pose. Os recortes pesam 18 KB."],
          ["Só uma pose de Emily. Cada pose precisa dos seus recortes e coordenadas.",
           "A boca é só aberta ou fechada, sem acompanhar o texto."]),
    "c": ("C. Camadas: cadeiras", "As duas cadeiras da frente viram um plano separado.",
          ["Profundidade clara quando a caixa de fala some.", "As cadeiras são as do próprio cenário."],
          ["Com a caixa de fala, quase não aparece.", "Passam na frente das pernas dos personagens.",
           "Exige repintar o fundo e contornar cada objeto à mão, cenário por cenário."]),
    "d": ("D. Camadas: planta", "Uma planta nova na lateral, levemente desfocada.",
          ["Aparece mesmo com a caixa de fala.", "Não mexe no fundo e pode ser reaproveitada em outros cenários."],
          ["Cobre parte da mão de Emily.", "A mesma planta repetida em muitas salas fica evidente."]),
    "e": ("E. Planta + rostos", "B e D juntos.", ["É o conjunto mais vivo dos testados."],
          ["Soma os pontos contra de B e D."]),
}

CUSTOS = [
    ("Rosto (olhos e boca fechados)", "1 por pose", "37 mil", "2 min 8 s", "Acertar dois retângulos"),
    ("Fundo sem as cadeiras", "1 por cenário", "34 mil", "1 min 22 s", "Contornar cada objeto à mão: o passo mais trabalhoso"),
    ("Planta", "1, reaproveitável", "38 mil", "não medido", "Nenhum contorno: o fundo magenta sai por código"),
]

ESCALA = [
    ("Rostos dos 8 desenvolvedores da rota de saúde", "24 poses: 24 imagens, cerca de 0,9 milhão de tokens"),
    ("Rostos de todos os desenhos de personagem", "214 arquivos: cerca de 8 milhões de tokens"),
    ("Planta ou objeto de lateral", "Poucas imagens servem a muitos cenários"),
    ("Camadas como as cadeiras", "1 imagem e um contorno manual para cada cenário; há 108 arquivos em images/bg"),
]

NAO_VERIFICADO = [
    "Só a pose neutral de Emily pisca e fala. As outras poses e personagens não foram testados.",
    "Só o escritório à tarde. Outros cenários e horários não foram testados.",
    "Nada disso está em cena da história: tudo fica na demonstração em game/tests.",
    "Versão web, celular e desempenho não foram testados.",
    "A opção de desligar movimento não desliga o piscar, a boca nem a planta nesta demonstração. Precisa ser feito antes de usar no jogo.",
    "As animações têm 800x450, 7,5 quadros por segundo e compressão com perdas. O piscar no jogo é mais suave. Julgue nitidez pelas fotos.",
]

ESTILO = """
body{margin:0;background:#14201f;color:#eee;font:16px/1.5 system-ui,sans-serif}
main{max-width:1100px;margin:auto;padding:24px}
img{width:100%;border-radius:6px;display:block}
.par{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:16px}
section{margin:36px 0}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #456;padding:6px 10px;text-align:left;vertical-align:top}
.aviso{border-left:4px solid #d9b44a;padding:8px 14px;background:#1d2d2c}
button,select,textarea{font:inherit}textarea{width:100%;min-height:80px}
a{color:#9bd8ce}figure{margin:0}figcaption{font-weight:600;margin-bottom:4px}
"""


def figura(arquivo, legenda):
    return f'<figure><figcaption>{legenda}</figcaption><img src="{arquivo}" alt="{legenda}"></figure>'


def variante(v):
    nome, resumo, pros, contras = VARIANTES[v]
    lista = "".join(f"<li>A favor: {p}</li>" for p in pros) + "".join(f"<li>Contra: {c}</li>" for c in contras)
    return (f'<section id="{v}"><h2>{nome}</h2><p>{resumo}</p><img class="anima" src="{v}.webp" '
            f'alt="Animação da variante {v.upper()}"><ul>{lista}</ul>'
            f'<label>Sua nota e comentário sobre {v.upper()}<textarea data-v="{v.upper()}"></textarea></label></section>')


def tabela(cabecalho, linhas):
    corpo = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in linhas)
    return "<table><tr>" + "".join(f"<th>{c}</th>" for c in cabecalho) + f"</tr>{corpo}</table>"


def main():
    fotos = [("geral", "Geral, com caixa de fala"), ("esquerda", "Foco à esquerda"),
             ("direita", "Foco à direita"), ("sem-caixa", "Sem caixa, à esquerda"),
             ("sem-caixa-dir", "Sem caixa, à direita")]
    opcoes = "".join(f'<option value="{k}">{n}</option>' for k, n in fotos)
    grade = "".join(f'<figure><figcaption>{VARIANTES[v][0]}</figcaption>'
                    f'<a href="{v}-sem-caixa.webp"><img class="foto" data-v="{v}" src="{v}-sem-caixa.webp" '
                    f'alt="Foto da variante {v.upper()}"></a></figure>' for v in "acde")
    html = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Rostos vivos e cenário em camadas</title><style>{ESTILO}</style></head><body><main>
<h1>Rostos vivos e cenário em camadas</h1>
<p>Continuação do <a href="../camera25d/comparacao.html">teste da câmera</a>. Todas as variantes usam a câmera E.</p>
<p class="aviso"><b>Minha opinião:</b> os rostos vivos (B) são o que mais muda a impressão pelo que custam.
Para o cenário, a planta (D) rende mais que as cadeiras (C). Guarde cadeiras e outros objetos baixos para
momentos sem caixa de fala. A escolha é sua.</p>
<p><button onclick="document.querySelectorAll('img.anima,img.rosto').forEach(i=>i.src=i.getAttribute('src'))">Reiniciar animações</button></p>

<section><h2>Rosto de perto</h2><div class="par">
<figure><figcaption>Antes</figcaption><img class="rosto" src="a-rosto.webp" alt="Emily parada"></figure>
<figure><figcaption>Depois: pisca e depois fala</figcaption><img class="rosto" src="b-rosto.webp" alt="Emily piscando e falando"></figure>
</div></section>

{variante("a")}{variante("b")}{variante("c")}{variante("d")}{variante("e")}

<section><h2>Fotos lado a lado</h2>
<p><label>Momento <select onchange="troca(this.value)">{opcoes}</select></label> Clique numa foto para abrir em tamanho cheio.</p>
<div class="par">{grade}</div></section>

<section><h2>Parallax no seu jogo</h2>
<p>Cabe, e a câmera E já faz: fundo e personagens se movem em velocidades diferentes. Os planos da frente
acrescentam um terceiro. O limite é a caixa de fala, que cobre cerca de 40% da parte de baixo.</p>
<ul><li>Em diálogo: parallax discreto, com objetos altos nas laterais.</li>
<li>Sem caixa de fala (abertura de cena, passagem de semana, menu principal, ilustrações): é onde rende mais.</li>
<li>Parallax que segue o mouse também é possível no Ren'Py; não foi testado.</li></ul></section>

<section><h2>Custo</h2>
<p><b>Dinheiro a mais: nenhum.</b> As imagens saíram da assinatura do Codex. O medidor semanal mostrava 98%
antes e depois das três imagens; como ele só mostra números inteiros, não dá para saber quantas ainda cabem.</p>
{tabela(["O que foi gerado", "Imagens", "Tokens do Codex", "Tempo de geração", "Trabalho depois"], CUSTOS)}
<h3>Se estender (estimativa a partir dessas três imagens)</h3>
{tabela(["Escopo", "Ordem de grandeza"], ESCALA)}
<p>A estimativa não inclui refazer imagens que saiam erradas. Aqui nenhuma precisou, mas três é pouco para prever.</p>
</section>

<section><h2>O que não foi verificado</h2><ul>{"".join(f"<li>{t}</li>" for t in NAO_VERIFICADO)}</ul></section>

<section><h2>Sua avaliação</h2><p>Preencha os campos acima e copie o resumo para me enviar.</p>
<button onclick="copiar()">Montar e copiar o resumo</button><textarea id="resumo" aria-label="Resumo"></textarea></section>
</main><script>
function troca(m){{document.querySelectorAll('img.foto').forEach(i=>{{i.src=i.dataset.v+'-'+m+'.webp';i.parentElement.href=i.src}})}}
function copiar(){{const r=document.getElementById('resumo');
r.value=[...document.querySelectorAll('textarea[data-v]')].map(t=>t.dataset.v+': '+(t.value||'sem comentário')).join('\\n');
r.select();document.execCommand('copy')}}
</script></body></html>
"""
    (PASTA / "comparacao.html").write_text(html, "utf-8")
    faltam = [n for v in "abcde" for n in [f"{v}.webp"] + [f"{v}-{k}.webp" for k, _ in fotos]
              if not (PASTA / n).exists()]
    print("comparacao.html gerado; arquivos faltando:", faltam or "nenhum")


if __name__ == "__main__":
    main()
