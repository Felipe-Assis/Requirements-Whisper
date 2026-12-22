"""Monta docs/camera25d/comparacao.html a partir de manifest.json.

  python tools/camera25d/montar_html.py

A página abre do disco, sem rede; usa os .webp da mesma pasta.
"""

import json
from html import escape
from pathlib import Path

PASTA = Path(__file__).resolve().parents[2] / "docs" / "camera25d"

# Escrito à mão, olhando as capturas. "ajustes" é o que foi olhado: se o
# manifesto mudar, a página avisa que o texto precisa ser revisto.
NOTAS = {
    "a": {
        "ajustes": {"camera": "nenhuma"}, "deslize": "0",
        "pros": ["Nada é cortado.", "Não exige cuidado nenhum na cena."],
        "contras": ["Sem profundidade e sem destaque de enquadramento em quem fala."],
    },
    "b": {
        "ajustes": {"camera": "2d", "z": 1.04, "t": 0.8}, "deslize": "0",
        "pros": ["Movimento leve, já existe no jogo (cam_foco).", "Nada é cortado."],
        "contras": ["Parece uma foto ampliada: não há profundidade."],
    },
    "c": {
        "ajustes": {"camera": "3d", "z": 1.06, "prof": 600.0, "t": 1.2, "desfoque": 0.0}, "deslize": "39 px",
        "pros": ["Há paralaxe e quase nada é cortado.", "Fundo nítido."],
        "contras": ["A profundidade é discreta e pode passar despercebida."],
    },
    "d": {
        "ajustes": {"camera": "3d", "z": 1.3, "prof": 2500.0, "t": 1.0, "desfoque": 0.0}, "deslize": "416 px",
        "pros": ["Profundidade evidente.", "Pode servir a um momento de impacto com uma pessoa só."],
        "contras": ["Quem ouve sai do quadro.", "Os personagens parecem escorregar pela sala."],
    },
    "e": {
        "ajustes": {"camera": "3d", "z": 1.1, "prof": 1200.0, "t": 1.4, "desfoque": 2.0}, "deslize": "99 px",
        "pros": ["Profundidade visível sem os personagens escorregarem.",
                 "O desfoque leve separa quem fala do fundo."],
        "contras": ["Parte da mochila ou do braço de quem ouve é cortada na borda.",
                    "O fundo perde um pouco de nitidez, por causa do desfoque."],
    },
}

NAO_VERIFICADO = [
    "A caixa de fala cobre os pés. Com a interface escondida ou numa fala sem caixa, o personagem pode parecer escorregar no piso.",
    "Só um cenário (escritório) e dois personagens. Três personagens e outros fundos não foram testados.",
    "Personagens em profundidades diferentes e inclinação da câmera ficaram de fora.",
    "Versão web, celular e custo de desempenho do desfoque não foram testados.",
    "As animações desta página têm 960x540, 15 quadros por segundo e compressão com perdas. No jogo, o movimento e a nitidez podem parecer diferentes.",
    "Nenhuma cena da história usa a câmera 2.5D ainda.",
]

FOTOS = [("geral", "Geral"), ("esquerda", "Foco à esquerda (Emily)"), ("direita", "Foco à direita (Lucas)")]
ROTULOS = {"camera": "Câmera", "z": "Ampliação", "prof": "Distância do fundo", "t": "Tempo (s)",
           "desfoque": "Desfoque do fundo"}
CAMERAS = {"nenhuma": "nenhuma", "2d": "zoom 2D", "3d": "3D Stage"}

ESTILO = """
*{box-sizing:border-box}
body{margin:0;background:#f6f5f2;color:#1b1b1b;font:16px/1.5 system-ui,Segoe UI,sans-serif}
main{max-width:1200px;margin:auto;padding:16px}
h1{font-size:1.7rem}h2{margin-top:2rem;border-bottom:2px solid #1b1b1b}
section.variante,.caixa{background:#fff;border:1px solid #8a8a8a;border-radius:8px;padding:16px;margin:16px 0}
img{max-width:100%;height:auto;display:block}
.anima{width:100%;aspect-ratio:16/9;margin:8px 0 12px}
.duas,.fotos{display:grid;gap:12px;grid-template-columns:repeat(2,minmax(0,1fr))}
.fotos{grid-template-columns:repeat(3,minmax(0,1fr))}
.duas>div,figure{margin:0;min-width:0}
figcaption{font-size:.9rem}
button,select,input,textarea{font:inherit;color:#1b1b1b;background:#fff;border:1px solid #555;border-radius:6px;padding:6px 10px}
button{cursor:pointer}
.foto{padding:0;width:100%;overflow:hidden}
:focus-visible{outline:3px solid #0b57d0;outline-offset:2px}
.tabela{overflow-x:auto}
table{border-collapse:collapse;width:100%;background:#fff}
th,td{border:1px solid #8a8a8a;padding:6px 8px;text-align:left}
.selo{background:#ffe08a;border-radius:4px;padding:2px 8px;font-size:.85rem;white-space:nowrap}
.aviso{background:#ffe2dc;border-left:4px solid #a1260d;padding:8px 12px}
fieldset{border:1px solid #8a8a8a;border-radius:6px;margin:8px 0;display:flex;flex-wrap:wrap;gap:12px;align-items:center}
fieldset input[type=text]{flex:1;min-width:180px}
textarea{width:100%;min-height:160px}
dialog{width:min(96vw,1920px);max-width:96vw;max-height:96vh;padding:8px}
dialog::backdrop{background:rgba(0,0,0,.8)}
@media (max-width:720px){.duas,.fotos{grid-template-columns:1fr}}
"""

SCRIPT = """
const $ = s => document.querySelector(s), todos = s => [...document.querySelectorAll(s)];
let pausado = matchMedia('(prefers-reduced-motion: reduce)').matches, volta = 0;

// Endereço novo faz a animação recomeçar; as duas entram juntas, já carregadas.
function mostrar(imagens) {
  const vez = ++volta;
  const novos = imagens.map(img => {
    const d = DADOS[img.dataset.v];
    const src = pausado ? d.parada : d.animacao + '?r=' + vez;
    const carga = new Image();
    const pronta = new Promise(ok => { carga.onload = carga.onerror = ok; });
    carga.src = src;
    return {img, src, pronta};
  });
  Promise.all(novos.map(n => n.pronta)).then(() => novos.forEach(n => {
    if (Number(n.img.dataset.vez || 0) > vez) return;
    n.img.dataset.vez = vez;
    n.img.src = n.src;
  }));
}

function escolher() {
  ['1', '2'].forEach(n => {
    const id = $('#sel' + n).value, img = $('#lado' + n);
    img.dataset.v = id;
    img.alt = 'Animação da variante ' + DADOS[id].rotulo;
  });
  mostrar([$('#lado1'), $('#lado2')]);
}

todos('#sel1, #sel2').forEach(s => s.addEventListener('change', escolher));
$('#reiniciar').addEventListener('click', () => mostrar([$('#lado1'), $('#lado2')]));

function rotuloPausa() {
  $('#pausar').textContent = pausado ? 'Tocar animações' : 'Parar animações';
}
$('#pausar').addEventListener('click', () => {
  pausado = !pausado;
  rotuloPausa();
  mostrar(todos('img.anima'));
});

todos('.foto').forEach(b => b.addEventListener('click', () => {
  const img = b.querySelector('img');
  $('#grande').src = img.src;
  $('#grande').alt = img.alt;
  $('#zoom').showModal();
}));
$('#zoom').addEventListener('click', () => $('#zoom').close());

function avaliacao() {
  const linhas = Object.keys(DADOS).map(id => {
    const marcado = $('input[name="op-' + id + '"]:checked');
    const nota = $('#nota-' + id).value.trim();
    return DADOS[id].rotulo + ': ' + (marcado ? marcado.value : 'sem opinião') + (nota ? ' | ' + nota : '');
  });
  return 'Avaliação da câmera 2.5D\\n' + linhas.join('\\n');
}

$('#copiar').addEventListener('click', () => {
  const caixa = $('#texto');
  caixa.value = avaliacao();
  caixa.hidden = false;
  caixa.focus();
  caixa.select();
  const falhou = () => {
    let ok = false;
    try { ok = document.execCommand('copy'); } catch (e) {}
    $('#estado').textContent = ok ? 'Copiado.' : 'Não deu para copiar sozinho: o texto está selecionado, use Ctrl+C.';
  };
  if (navigator.clipboard) {
    navigator.clipboard.writeText(caixa.value).then(() => $('#estado').textContent = 'Copiado.', falhou);
  } else falhou();
});

rotuloPausa();
escolher();
mostrar(todos('section img.anima'));
"""


def lista(itens):
    return "<ul>" + "".join(f"<li>{escape(i)}</li>" for i in itens) + "</ul>"


def valor(chave, v):
    if chave == "camera":
        return CAMERAS.get(v, v)
    return f"{v:g}".replace(".", ",")


def monta(manifesto):
    variantes = manifesto["variantes"]
    recomendada = manifesto.get("recomendada")
    dados, secoes, linhas, avaliar, opcoes = {}, [], [], [], []
    for v in variantes:
        vid = v["id"]
        rotulo = f"{vid.upper()}: {v['nome']}"
        r, e_id = escape(rotulo), escape(vid)
        nota = NOTAS.get(vid, {})
        velho = nota.get("ajustes") != v["ajustes"]
        if velho:
            print(f"Aviso: revise NOTAS['{vid}'], os ajustes do manifesto mudaram.")
        aviso = ('<p class="aviso">Os ajustes mudaram depois que estes prós, contras e o deslize '
                 'foram escritos. Reveja antes de confiar neles.</p>') if velho else ""
        selo = ' <span class="selo">recomendação do agente</span>' if vid == recomendada else ""
        dados[vid] = {"rotulo": rotulo, "animacao": v["animacao"], "parada": v["fotos"]["geral"]}
        opcoes.append((vid, f'<option value="{e_id}">{r}</option>'))

        fotos = "".join(
            f'<figure><button type="button" class="foto" aria-label="Ampliar: {r}, {leg}">'
            f'<img loading="lazy" src="{escape(v["fotos"][k])}" alt="{r}, {leg}" width="1920" height="1080">'
            f"</button><figcaption>{leg}</figcaption></figure>"
            for k, leg in FOTOS)
        ajustes = "; ".join(f"{ROTULOS.get(k, k)}: {valor(k, x)}" for k, x in v["ajustes"].items())
        secoes.append(f"""<section class="variante" aria-labelledby="t-{e_id}">
<h3 id="t-{e_id}">{r}{selo}</h3>
<img class="anima" data-v="{e_id}" src="{escape(v['fotos']['geral'])}" alt="Animação da variante {r}" width="960" height="540">
<div class="fotos">{fotos}</div>
<p><strong>Ajustes.</strong> {escape(ajustes)}.</p>
<p><strong>O que foi observado.</strong> {escape(v.get('observacoes') or 'Sem observações.')}</p>
{aviso}<div class="duas"><div><strong>A favor</strong>{lista(nota.get('pros', []))}</div>
<div><strong>Contra</strong>{lista(nota.get('contras', []))}</div></div>
</section>""")

        celulas = "".join(
            f"<td>{escape(valor(k, v['ajustes'][k])) if k in v['ajustes'] else '–'}</td>" for k in ROTULOS)
        deslize = "rever" if velho else nota.get("deslize", "–")
        linhas.append(f'<tr><th scope="row">{r}{selo}</th>{celulas}<td>{escape(deslize)}</td>'
                      f"<td>{v['quadros_com_borda_vazia']} de {v['quadros']}</td></tr>")

        radios = "".join(
            f'<label><input type="radio" name="op-{e_id}" value="{o}"> {o}</label>'
            for o in ("gostei", "não gostei"))
        avaliar.append(f'<fieldset><legend>{r}</legend>{radios}'
                       f'<input type="text" id="nota-{e_id}" aria-label="Nota sobre {r}" placeholder="Nota (opcional)">'
                       "</fieldset>")

    ids = [v["id"] for v in variantes]
    escolhida = next((v for v in variantes if v["id"] == recomendada), None)
    padrao = ["a" if "a" in ids else ids[0], recomendada if recomendada in ids else ids[-1]]
    seletores = "".join(
        f'<div><label for="sel{n}">{lado}</label> <select id="sel{n}">'
        + "".join(o.replace('">', '" selected>', 1) if i == atual else o for i, o in opcoes)
        + f'</select><img class="anima" id="lado{n}" data-v="{escape(atual)}" '
        f'src="{escape(dados[atual]["parada"])}" alt="" width="960" height="540"></div>'
        for n, lado, atual in ((1, "Lado esquerdo", padrao[0]), (2, "Lado direito", padrao[1])))

    if escolhida:
        opiniao = (f"<p>Na opinião do agente que fez o teste, a melhor é a <strong>"
                   f"{escape(dados[recomendada]['rotulo'])}</strong>. {escape(escolhida.get('observacoes', ''))}</p>"
                   "<p>É uma opinião, não uma aprovação: quem decide é você.</p>")
    else:
        opiniao = "<p>Nenhuma variante foi recomendada.</p>"

    cabecalho = "".join(f'<th scope="col">{escape(r)}</th>' for r in ROTULOS.values())
    json_dados = json.dumps(dados, ensure_ascii=False).replace("<", "\\u003c")

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Câmera 2.5D: comparação</title>
<style>{ESTILO}</style>
</head>
<body>
<main>
<h1>Câmera 2.5D: compare e avalie</h1>
<p>A ideia é dar profundidade às cenas sem arte nova: o fundo fica "mais longe" que os personagens e,
quando a câmera se aproxima e desliza de um para o outro, ele se mexe menos que eles. Todas as variantes
mostram a mesma conversa no escritório: quadro geral, foco na Emily, foco no Lucas e volta.</p>
<p>A pergunta para você: alguma delas melhora a cena a ponto de valer usar no jogo?</p>
<p><button type="button" id="pausar">Parar animações</button></p>
<noscript><p class="aviso">Com o JavaScript desligado aparecem só as fotos.</p></noscript>

<h2>Lado a lado</h2>
<div class="caixa"><div class="duas">{seletores}</div>
<p><button type="button" id="reiniciar">Recomeçar as duas juntas</button></p></div>

<h2>Cada variante</h2>
<p>Clique numa foto (ou use Enter) para ampliar; clique de novo ou aperte Esc para fechar.</p>
{''.join(secoes)}

<h2>Resumo</h2>
<div class="tabela" tabindex="0" role="region" aria-label="Tabela de resumo"><table>
<thead><tr><th scope="col">Variante</th>{cabecalho}<th scope="col">Deslize: quanto o personagem anda a mais que o fundo</th><th scope="col">Quadros com borda vazia</th></tr></thead>
<tbody>{''.join(linhas)}</tbody></table></div>
<p>O deslize é quantos pixels, numa tela de 1920, os personagens andam a mais que o fundo entre um foco e outro.
Os valores vêm da geometria da câmera; nas fotos das variantes C e E a medida ficou a poucos pixels desses valores.</p>

<h2>Recomendação (opinião do agente)</h2>
<div class="caixa">{opiniao}</div>

<h2>O que não foi verificado</h2>
{lista(NAO_VERIFICADO)}

<h2>Sua avaliação</h2>
<p>Marque o que quiser, copie e cole na conversa. Nada é salvo: ao recarregar a página, as marcas somem.</p>
{''.join(avaliar)}
<p><button type="button" id="copiar">Copiar minha avaliação</button> <span id="estado" role="status"></span></p>
<textarea id="texto" aria-label="Texto da sua avaliação" hidden></textarea>
</main>
<dialog id="zoom" aria-label="Foto ampliada">
<form method="dialog"><button>Fechar</button></form>
<img id="grande" src="data:," alt="">
</dialog>
<script>
const DADOS = {json_dados};
{SCRIPT}</script>
</body>
</html>
"""


def main():
    manifesto = json.loads((PASTA / "manifest.json").read_text("utf-8"))
    saida = PASTA / "comparacao.html"
    saida.write_text(monta(manifesto), "utf-8", newline="\n")
    print(saida)


if __name__ == "__main__":
    main()
