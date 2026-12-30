"""Monta a página curta de aprovação. Uso: python pagina13.py <pasta evolucao/provas>"""
import json, shutil, subprocess, sys
from html import escape as e
from pathlib import Path
from PIL import Image

AQUI = Path(__file__).resolve().parent
D = AQUI.parents[2]
P = Path(sys.argv[1])
R = D / "r13"
R.mkdir(exist_ok=True)


def voto(k, t, op, dica="Comentário (opcional)", varios=False):
    tipo = "checkbox" if varios else "radio"
    o = "".join(f'<label><input type="{tipo}" name="{k}" value="{e(x)}"> {e(x)}</label>' for x in op)
    return (f'<fieldset class="voto" data-v="{k}" data-t="{e(t)}"><legend>{e(t)}</legend>{o}'
            f'<textarea rows="2" aria-label="Comentário: {e(t)}" placeholder="{e(dica)}"></textarea></fieldset>')


CENAS = [
    ("saude", "Saúde, chegada", "b", "As faixas de sol já descem para a esquerda, e a sombra segue junto."),
    ("startup", "Startup, chegada", "b", "Mesma direção do sol das janelas. Ainda vou acertar a sombra da perna de trás, que saiu fina demais."),
    ("dupla", "Startup, duas pessoas", "b", "Cada pose tem a própria sombra."),
    ("corporativo", "Corporativo, chegada", "a", "O carpete não recebe sol direto, então a forte pesa."),
    ("ponto", "Ponto de ônibus à noite", "b", "A luz vem do poste da esquerda, e parte da sombra some na faixa escura do calçadão."),
    ("cafe", "Café da Torre à noite", "a", "A luz vem do teto, por isso a sombra é curta."),
]
cenas = ""
for k, t, rec, x in CENAS:
    ordem = [("Suave", "a"), ("Forte", "b")]
    ini = [v for _, v in ordem].index(rec)
    im = "".join(f'<img src="r13/sombra-{k}-{v}.webp" width="1280" height="720" alt="{e(t)}, sombra {r.lower()}"{"" if i == ini else " hidden"}>' for i, (r, v) in enumerate(ordem))
    bt = "".join(f'<button type="button" aria-pressed="{"true" if i == ini else "false"}">{r}{" (recomendo)" if i == ini else ""}</button>' for i, (r, v) in enumerate(ordem))
    vid = ""
    if (P / f"1e/P02/{k}/{k}.mp4").exists():
        subprocess.run([sys.executable, AQUI / "encolhe.py", P / f"1e/P02/{k}/{k}.mp4", R / f"{k}.mp4"], check=True)
        vid = f'<details><summary>Ver com a câmera se aproximando</summary><p>Quatro segundos com a suave e quatro com a forte, sem som.</p><video controls muted playsinline preload="none" src="r13/{k}.mp4" aria-label="{e(t)}, as duas sombras em movimento"></video></details>'
    cenas += f'<figure class="cena"><figcaption><h3>{e(t)}</h3><p>{e(x)}</p></figcaption><div class="troca"><div class="quadro">{im}</div><div class="ctl" role="group" aria-label="{e(t)}">{bt}</div></div>{vid}</figure>'

OBJ = [
    ("startup", "Startup, Tainá recebe você", "A luminária cruza o alto da janela enquanto a câmera anda. Recomendo."),
    ("cidade", "Feira na Praça das Palmeiras", "O ramo florido quase sai do quadro quando a câmera chega perto da Dona Nair. Recomendo."),
    ("saude", "Saúde, festa surpresa", "Três bandeirinhas perto da câmera, só nesta festa."),
    ("corporativo", "Corporativo, café da Torre", "A folhagem entra pela esquerda. É a que ocupa mais espaço, então eu deixaria por último."),
]
obj = ""
for k, t, x in OBJ:
    for v in ("sem", "com"):
        Image.open(P / f"1h/{k}/{v}.png").convert("RGB").resize((1280, 720), Image.LANCZOS).save(R / f"objeto-{k}-{v}.webp", quality=84)
    subprocess.run([sys.executable, AQUI / "encolhe.py", P / f"1h/{k}.mp4", R / f"objeto-{k}.mp4"], check=True)
    obj += (f'<figure class="cena"><figcaption><h3>{e(t)}</h3><p>{e(x)}</p></figcaption><div class="troca"><div class="quadro">'
            f'<img src="r13/objeto-{k}-sem.webp" width="1280" height="720" alt="{e(t)}, sem o objeto" hidden><img src="r13/objeto-{k}-com.webp" width="1280" height="720" alt="{e(t)}, com o objeto perto da câmera"></div>'
            f'<div class="ctl" role="group" aria-label="{e(t)}"><button type="button" aria-pressed="false">Hoje</button><button type="button" aria-pressed="true">Com o objeto</button></div></div>'
            f'<details><summary>Ver com a câmera andando</summary><p>À esquerda, hoje. À direita, com o objeto. Sem som.</p><video controls muted playsinline preload="none" src="r13/objeto-{k}.mp4" aria-label="{e(t)}, os dois lados em movimento"></video></details></figure>')

pares = {p["id"]: p for p in json.loads((P / "1g/pares.json").read_text("utf8"))}


def som(ids, rotulos):
    out = ""
    for i, (arq, rot) in enumerate([(pares[ids[0]]["hoje"], "Hoje")] + [(pares[x]["proposta"], r) for x, r in zip(ids, rotulos)]):
        shutil.copyfile(P / "1g" / arq, R / arq)
        out += f'<button type="button" class="ouvir" data-ouve="r13/{arq}" aria-pressed="false">{e(rot)}</button>'
    return out


def linha(t, x, ids, rot):
    return f"<li><div><b>{e(t)}</b>{e(x)}</div><span>{som(ids, rot)}</span></li>"


ABC = ["A, um pouco mais alta", "B, mais alta", "C, bem mais alta"]
vibra = linha("Mensagem na festa", "Aos 1 segundo, no meio da conversa e da música.", ["01-festa-a", "01-festa-b", "01-festa-c"], ABC) \
    + linha("Mensagem no escritório da Saúde", "A mesma vibração num lugar mais quieto.", ["02-saude-a", "02-saude-b", "02-saude-c"], ABC)
tecla = linha("Enviar a candidatura", "O teclado de hoje, agora sem o atraso, seguido da confirmação.", ["03-candidatura-a", "03-candidatura-b"], ["A, som de mensagem enviada", "B, som de botão do jogo"])
curtos = linha("Reunião", "Sai o segundo som de sala, que tocava por cima do primeiro.", ["04-reuniao-ajuste"], ["Ajustado"]) \
    + linha("Foto da equipe", "O disparo de hoje, cortado para durar só o clique.", ["06-foto-ajuste"], ["Ajustado"]) \
    + linha("Cordão de luz no terraço", "O som de hoje, só com o primeiro estalo.", ["07-cordao-ajuste"], ["Ajustado"])
susp = "".join(linha(n, x, [i], ["Ajustado"]) for i, n, x in [
    ("08-co_dev-ajuste", "Kauã", "A gravação de hoje, mais alta."), ("09-favor_malu-ajuste", "Malu", "A outra gravação, como você pediu."),
    ("10-julio-ajuste", "Júlio", "A gravação de hoje, mais alta."), ("11-paciente_ambulatorio-ajuste", "Paciente", "A gravação de hoje, mais alta."),
    ("12-saude_npc_celia-ajuste", "Dona Célia", "A gravação de hoje, mais alta.")])

html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>O que espera a sua aprovação</title>
<style>{(AQUI / "pagina12.css").read_text("utf8")}.pag{{display:block}}main{{margin:0 auto}}</style></head><body><div class="pag">
<main><header class="abre"><h1>O que espera a sua aprovação</h1>
<p>São três assuntos: a sombra no chão, os objetos perto da câmera e os sons, refeitos com o que você pediu na rodada 12. Nada disto está no jogo ainda. O resto do plano segue sem esperar.</p></header>

<section id="sombra"><h2>A sombra agora sai da pessoa</h2>
<p>É a silhueta da própria pose, deitada no chão do lado contrário à luz, com um contato escuro sob cada sapato. Troque entre suave e forte. Cada cena abre na que eu recomendo.</p>
<p>Nas chegadas, a caixa de fala cobre os pés. A sombra aparece nos momentos sem caixa e quando a câmera abre.</p>
<div class="grade">{cenas}</div>
{voto("sombra", "Sombra no chão", ["Usar a recomendada em cada cena", "Sempre suave", "Sempre forte", "Ainda não ficou boa"], "Qual cena não convenceu?")}</section>

<section id="objetos"><h2>Um objeto pequeno perto da câmera</h2>
<p>Saíram os móveis grandes. Agora só um detalhe, levemente desfocado, passa perto da câmera quando ela anda. Ninguém muda de lugar e nada encosta em rosto, fala ou botão. O efeito aparece mesmo é no vídeo.</p>
<div class="grade">{obj}</div>
{voto("objetos", "Onde usar?", ["Startup", "Feira", "Festa surpresa", "Café da Torre", "Nenhum"], "Outra cena que mereça?", varios=True)}</section>

<section id="som"><h2>Os sons de hoje, com tempo e volume acertados</h2>
<p>Voltei às gravações que o jogo já usa, sem abafar nada. Cada trecho tem 8 segundos, com o fundo da cena. Conferi as medidas, mas não consigo ouvir. A sua escuta decide.</p>
<h3>Vibração do celular</h3><p>Hoje ela dura mais de quatro segundos. Ficou só o primeiro toque, em três volumes. Comece pela B.</p><ul class="sons">{vibra}</ul>
{voto("vibra", "Vibração", ["A", "B", "C", "Nenhuma"])}
<h3>Candidatura</h3><ul class="sons">{tecla}</ul>
{voto("tecla", "Confirmação da candidatura", ["A, mensagem enviada", "B, botão do jogo", "Nenhuma"])}
<h3>Reunião, foto e cordão</h3><ul class="sons">{curtos}</ul>
{voto("curtos", "Quais podem entrar?", ["Reunião", "Foto", "Cordão de luz", "Nenhum"], varios=True)}
<h3>Suspiros</h3><p>Você já aprovou as gravações. Como subi bastante o volume, falta saber se apareceu chiado em alguma.</p><ul class="sons">{susp}</ul>
{voto("susp", "Em qual suspiro dá para ouvir chiado?", ["Nenhum", "Kauã", "Malu", "Júlio", "Paciente", "Dona Célia"], varios=True)}</section>

<section id="depois"><h2>O que ainda vou trazer</h2>
<ul class="lista"><li><b>Letra do nome dos lugares.</b> A ideia já está aprovada. Você vai poder ver as três letras testadas, e eu sigo com a melhor.</li>
<li><b>Vozes.</b> A gravação está parada a seu pedido e só volta quando você disser.</li>
<li><b>Aviso dos telefones expostos, na Startup.</b> Vou escrever a cena, mas o texto precisa ser lido por alguém que entenda de proteção de dados antes de o jogo sair.</li></ul></section>

<section id="fim"><h2>Suas respostas</h2><p>Copie e cole na conversa. Elas também ficam guardadas neste navegador.</p>
<textarea id="respostas" rows="8" readonly aria-label="Suas respostas"></textarea><button type="button" class="bto" id="copiar">Copiar respostas</button></section>
</main></div><script>{(AQUI / "pagina12.js").read_text("utf8").replace("evolucao-r12", "evolucao-r13").replace("const mn=document.querySelector('.navm')", "const mn=document.querySelector('.navm')||document.createElement('details')")}</script></body></html>"""
(D / "para-aprovar-2.html").write_text(html, "utf8", newline="\n")
print("ok", len(html), sum(f.stat().st_size for f in R.iterdir()) // 1024, "KB")
