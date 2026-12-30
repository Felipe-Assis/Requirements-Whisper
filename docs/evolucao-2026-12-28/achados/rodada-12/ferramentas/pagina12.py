"""Monta a página da rodada 12. Uso: python pagina12.py <pasta das provas>"""
import json, sys
from html import escape as e
from pathlib import Path

AQUI = Path(__file__).resolve().parent
D = AQUI.parents[2]
P = Path(sys.argv[1])
le = lambda p: json.loads((P / p).read_text("utf8"))


def voto(k, t, op, dica="Comentário (opcional)", varios=False):
    tipo = "checkbox" if varios else "radio"
    o = "".join(f'<label><input type="{tipo}" name="{k}" value="{e(x)}"> {e(x)}</label>' for x in op)
    return (f'<fieldset class="voto" data-v="{k}" data-t="{e(t)}"><legend>{e(t)}</legend>{o}'
            f'<textarea rows="2" aria-label="Comentário: {e(t)}" placeholder="{e(dica)}"></textarea></fieldset>')


def troca(nome, estados, alt):
    """Uma imagem por vez no mesmo lugar, para comparar sem mexer os olhos."""
    b = "".join(f'<button type="button" data-i="{i}" aria-pressed="{"true" if i == 0 else "false"}">{e(r)}</button>' for i, (r, _) in enumerate(estados))
    im = "".join(f'<img src="r12/{s}" alt="{e(alt)}: {e(r)}" loading="lazy"{"" if i == 0 else " hidden"}>' for i, (r, s) in enumerate(estados))
    return f'<div class="troca"><div class="quadro">{im}</div><div class="ctl" role="group" aria-label="{e(nome)}">{b}</div></div>'


LUZ = [
    ("saude", "Saúde, sala depois das 18h", "A camisa clara deixa de parecer acesa. Aqui a versão forte também funciona."),
    ("terraco", "Startup, terraço à noite", "O lado da porta recebe o amarelo das luminárias."),
    ("casarao", "Startup, casarão às 19h", "A luz do pendente chega à blusa listrada e as pernas escurecem um pouco."),
    ("poente", "Corporativo, janela no fim da tarde", "O lado da janela acompanha o sol. É a mudança mais discreta."),
    ("servidores", "Corporativo, sala de servidores", "A camisa recebe a luz fria do corredor. Na versão forte, o rosto do Jorge fica acinzentado."),
    ("chuva", "Casa da Joice, noite de chuva", "O casaco esquenta com a luz da sala, sem perder o azul."),
]
luz = "".join(
    f'<figure class="cena"><figcaption><h3>{e(t)}</h3><p>{e(x)}</p></figcaption>'
    + troca(t, [("Hoje", f"luz-{k}-antes.webp"), ("Luz suave", f"luz-{k}-proposta.webp"), ("Luz forte", f"luz-{k}-forte.webp")], t)
    + "</figure>" for k, t, x in LUZ)

fam = le("r12-emotes/familias.json")
icones = "".join(f'<li><img src="r12/em-{f["simbolo"]}.webp" alt=""><b>{e(f["leitura"])}</b></li>' for f in fam)
mapa = {m["id"]: m for m in le("r12-emotes/mapa.json")}
nomes = {f["simbolo"]: f["leitura"] for f in fam}
emotes = ""
for c in le("r12-emotes/cenas.json"):
    n = c["recorte"].split("/")[1].replace("_recorte.png", "")
    m = mapa[c["id_mapa"]]
    emotes += (f'<figure class="cena"><figcaption><h3>{e(c["pessoa"])}, {e(c["rota"])}</h3><p>“{e(m["texto"])}”</p></figcaption>'
               + troca(c["pessoa"], [("Hoje", f"ec-{n}-antes.webp"), (nomes[c["proposta"]], f"ec-{n}-depois.webp")], c["pessoa"]) + "</figure>")

ouve = lambda s, r: f'<button type="button" class="ouvir" data-ouve="r12/som/{s}" aria-pressed="false">{e(r)}</button>'
SOM = {
    "01-festa": "Hoje a vibração do celular dura mais de quatro segundos e passa por cima da risada do Jorge.",
    "02-saude": "A mesma vibração longa, agora no meio da conversa do escritório.",
    "03-candidatura": "Hoje o som de teclado chega atrasado. A proposta é uma tecla Enter, na hora do envio.",
    "04-reuniao": "Hoje tocam dois sons de sala ao mesmo tempo. A proposta deixa um.",
    "05-granago": "Desfazer uma exclusão hoje soa como qualquer clique. Na proposta, o papel volta para o lugar.",
    "06-foto": "O disparo da câmera fica curto, para a conquista aparecer logo depois.",
    "07-cordao": "Hoje toca um cabo sendo ligado. A proposta é o clique do interruptor.",
}
pares = "".join(
    f'<li><div><b>{e(c["titulo"])}</b>{e(SOM[c["id"]])}</div><span>{ouve(c["hoje"], "Hoje")}{ouve(c["proposta"], "Proposta")}</span></li>'
    for c in le("r12-som/comparar/comparar.json"))
suspiros = "".join(
    f'<li><div><b>{e(s["titulo"])}</b></div><span>{ouve(s["id"] + "-hoje.wav", "Hoje")}{ouve(s["id"] + "-corrigido.wav", "O mesmo, mais alto")}{ouve(s["id"] + "-alternativa.wav", "Outra gravação")}</span></li>'
    for s in le("r12-som/comparar/suspiros.json"))
AMOSTRA = {
    "keyboard-return-soft": "Enviar a candidatura", "writing-pencil-tick": "Guardar a autoavaliação",
    "foley-card-touch": "Trocar a ordem das etapas na Saúde", "foley-paper-slide": "Desfazer no GranaGo",
    "foley-fabric-touch": "Guardar o último item na mochila", "phone-vibrate-hand": "Mensagem no celular",
    "props-page-turn": "Passar das pessoas para o final", "props-book-close": "Fim do dia",
    "click-toggle-on-soft": "Cordão de luz acende", "click-toggle-off-soft": "Cordão não acende",
    "props-zip": "Mochila pronta, outra opção", "foley-wood-touch": "Prender a foto no mural",
}
amostras = "".join(f'<li><div><b>{e(a["titulo"])}</b>{e(AMOSTRA[a["id"]])}</div><span>{ouve(Path(a["arquivo"]).name, "Ouvir")}</span></li>'
                   for a in le("r12-som/amostras.json"))

VISUAL = [
    ("Saúde: qual teste refazer", "Ao trocar a ordem das etapas, os resultados somem sem explicação. O jogo passa a dizer “Ordem alterada. Teste de novo Documento já cadastrado”."),
    ("GranaGo: o que voltou", "Ao desfazer, a linha que voltou fica marcada e o total mostra a diferença, de R$ 80 para R$ 100."),
    ("Compasso: a entrada nova", "O histórico mostra “1 → 2 entradas” e marca a linha acrescentada."),
    ("Foto da equipe", "Hoje a tela inteira pisca em branco. O clarão fica só na borda do papel, e passar de uma foto para outra não faz barulho."),
    ("Mochila completa", "O último item hoje dispara dois avisos seguidos. Vira um só."),
    ("Favores em andamento", "O cartão mostra primeiro o próximo passo e o que você precisa devolver."),
    ("Mural do quarto", "Escolher e guardar a foto hoje soam iguais. A tela passa a dizer qual foto fica para a próxima partida."),
    ("Setas do modo de pular", "Hoje piscam sem parar. Param quando a pessoa reduz o movimento nas Preferências."),
]
visual = "".join(f"<li><b>{e(a)}.</b> {e(b)}</li>" for a, b in VISUAL)

FERR = {
    "MCP for Blender": "Controla o Blender por conversa. O jogo não usa cenas em 3D.",
    "Infinigen": "Cria mundos novos em 3D. Não melhora os fundos que já existem.",
    "Blosm": "Traz mapas reais para o Blender. Só serviria para conferir uma rua.",
    "TRELLIS.2": "Inventa um objeto 3D a partir de uma imagem. Pede placa de 24 GB, a sua tem 16.",
    "TripoSG": "Também cria objetos 3D, sem o acabamento desenhado do jogo.",
    "PartCrafter": "Separa um objeto 3D em peças. Não pinta o que está escondido atrás da cadeira.",
    "Material Maker": "Cria texturas. Pode ajudar a desenhar uma máscara de luz, se a simples não bastar.",
    "ArmorPaint": "Pinta objetos 3D. Os fundos do jogo não são objetos.",
    "Dream Textures": "Gera texturas por IA e mudaria a ilustração.",
    "Three Geospatial": "Céu e nuvens em 3D. Serve só para observar a cor do horizonte.",
    "Filament": "Outro motor gráfico. Seriam semanas de trabalho para trocar o que já funciona.",
    "MoonRay": "Renderizador de cinema. Exigiria construir cada sala em 3D.",
    "Humanoit": "Editor de pessoas em 3D. Mudaria o rosto e a silhueta do elenco.",
    "MPFB2": "Cria pessoas no Blender. Pode servir de molde para conferir altura e pés.",
    "Kimodo": "Gera movimento de esqueletos. Os personagens daqui são desenhos.",
    "Mesh2Motion": "Anima modelos 3D, com o mesmo limite.",
}
repos = le("r12-render/repositorios.json")
assert {r["nome"] for r in repos} == set(FERR)
ferr = "".join(f'<tr><th scope="row"><a href="{e(r["url"])}">{e(r["nome"])}</a></th><td>{"Talvez, como apoio" if r["veredito"] == "talvez" else "Não"}</td><td>{e(FERR[r["nome"]])}</td></tr>' for r in repos)
AAA = [
    ("Luz de panorama (HDRI)", "Não", "A luz já está pintada. O que dá para fazer é a luz do lugar na roupa, acima."),
    ("Materiais físicos, relevo e rugosidade", "Não", "Precisam de objetos 3D com material próprio."),
    ("Sombra de contato", "Sim", "É a sombra sob o sapato, abaixo."),
    ("Profundidade no ar", "Em parte", "O jogo já separa planos. Névoa geral apagou folhas e janelas no teste."),
    ("Reflexos na tela", "Quase nunca", "Só uma mancha de luz perto de uma tela acesa."),
    ("Ajuste de tons", "Em parte", "Serve para a cor da roupa, não para a imagem inteira."),
    ("Brilho em volta das luzes", "Não", "Testado nas lâmpadas e descartado. O brilho das telas que você já aprovou continua."),
    ("Suavização entre quadros (TAA)", "Não", "Pode duplicar bocas e mãos em desenho."),
    ("Borrão de movimento", "Não", "Atrapalha leitura e pode incomodar quem é sensível a movimento."),
]
aaa = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in AAA)

LET = [("bandejao", "Balcão do bandejão", "O papel branco virou placa verde com moldura, na mesma inclinação do balcão."),
       ("central", "Central de atendimento", "A televisão ganhou fundo escuro e o aviso virou papel preso com fita."),
       ("vidro", "Vidro da Startup", "As notas ganharam dobra, sombra e transparência. Os cabeçalhos brancos do alto ainda vão mudar.")]
letr = "".join(f'<figure class="cena"><figcaption><h3>{e(t)}</h3><p>{e(x)}</p></figcaption>' + troca(t, [("Antes", f"let-{k}-antes.webp"), ("Depois", f"let-{k}-depois.webp")], t) + "</figure>" for k, t, x in LET)

IDEIAS = [
    ("A última imagem da semana", "Três rotas",
     "Hoje 24 dos 25 finais de semana do roteiro fecham com uma lição, e depois vem um placar. A semana passa a acabar numa imagem que deixa uma pergunta, respondida logo adiante. A lição e os números ficam no caderno. “Salvar” e “Sair” continuam à vista, e quem volta dias depois revê a pergunta.",
     ["Startup: o mesmo biscoito lançado duas vezes na lista.", "Saúde: Nathalia avisa que descobriu um jeito novo de fazer os resumos.", "Corporativo: o chamado 48213 aparece como resolvido, com a solução em branco."]),
    ("O combinado aparece na hora do aperto", "Saúde",
     "Na semana 5 você escolhe como a equipe lida com imprevistos. O jogo guarda a resposta e nunca mais usa. Na semana 8, quando o sistema trava, ela passa a definir como a equipe começa a reagir.",
     ["Reunião diária: César pede a última contagem que passou.", "Documento de riscos: Daiana procura o limite anotado.", "Resolver na hora: todo mundo fala junto, e Emily organiza a conversa."]),
    ("O túnel, de novo na sua mão", "Startup",
     "Na semana 1, o túnel duplicou o seu lançamento. Na 8, a volta dele cabe numa linha de narração. A proposta é você mesmo tocar em Salvar, com a equipe em silêncio. A cena está escrita abaixo.", []),
    ("A brincadeira que virou objeto", "Startup e Corporativo",
     "Você promete ou escolhe algo divertido e nunca mais vê. Agora o objeto aparece.",
     ["Kauã mostra pronta a placa que mandou imprimir, e Jorge comenta.", "Se você brindou ao bug, o papel da Lorena aparece colado no monitor dela."]),
    ("A sua frase no aviso", "Startup",
     "Quando 212 telefones ficam expostos, você escolhe como o aviso começa. A mensagem sempre diz o que aconteceu, o risco e o que fazer. Na semana seguinte, Bia repete a sua frase e pergunta se alguém copiou a lista. Precisa ser lida por alguém que entenda de proteção de dados.", []),
    ("A vaga que você quase escolheu", "Três rotas",
     "No epílogo, uma das outras vagas acende no portal. Em vez de uma ordem fixa, aparece a empresa que você experimentou com Rafa na semana 7, com um detalhe daquele dia. É um convite natural para jogar outra rota.", []),
]
ideias = "".join(f'<li><h3>{e(a)}</h3><p class="onde">{e(b)}</p><p>{e(c)}</p>' + (f'<ul>{"".join(f"<li>{e(x)}</li>" for x in d)}</ul>' if d else "") + "</li>" for a, b, c, d in IDEIAS)
FALA = lambda q, x: f"<p><b>{q}:</b> {x}</p>"
engajar = f"""<section id="engajar"><h2>O que dá vontade de jogar mais uma semana</h2>
<p>Lemos o roteiro das três rotas para achar onde a curiosidade cai. São seis ideias, da que eu faria primeiro à última. Todas usam histórias e lugares que já existem.</p>
<ol class="ideias">{ideias}</ol>
<h3>A cena do túnel, semana 8</h3>
<div class="fala"><p><i>Quinta, 14h20. A equipe inteira vai no mesmo ônibus. Davi leva o celular da apresentação no colo, com as duas mãos.</i></p>
{FALA("Vinícius", "“Boa tarde, eu sou o Vinícius.” Ou “meu nome é Vinícius”? Gente, qual dos dois?")}
{FALA("Tainá", "O que sair primeiro.")}{FALA("Davi", "Pô. O túnel.")}
<p><i>O ônibus escurece e o motor fica abafado. Lorena olha para você.</i></p>
{FALA("Lorena", "E aí, vai arriscar um café?")}
<p><i>O seu celular abre em “Café, R$ 5,00”. Você toca em Salvar. Aparece “sem sinal”. Dá para tocar de novo ou esperar. Se você esperar, o próprio aplicativo tenta outra vez.</i></p>
<p><i>A luz volta. A tela mostra “2 tentativas” e, na lista, um café.</i></p>
{FALA("Davi", "E aí?")}{FALA("Lorena", "Um.")}<p><i>Ninguém fala por um tempo.</i></p>
{FALA("Vinícius", "Posso voltar a ficar nervoso?")}{FALA("Tainá", "Agora pode.")}</div>
<h3>O que eu cortaria junto</h3>
<ul class="lista"><li>A lição e o placar no fim da semana. Eles vão para o caderno.</li><li>A frase “Escolher é deixar algo de fora”, repetida em vários resumos.</li><li>Parte da leitura em voz alta dos relatórios finais. As informações continuam no painel.</li></ul>
<h3>O que os leitores simulados disseram</h3>
<p>São três personas do seu catálogo, simuladas por IA só com os documentos. Ninguém jogou.</p>
<ul class="lista"><li><b>Caio, que joga em sessões curtas,</b> voltaria pela última imagem da semana, mas quer sair do jogo sem procurar o botão.</li>
<li><b>Ravi, que acompanha os personagens,</b> achou a primeira versão da caneca do Otávio um truque de suspense. Ela saiu.</li>
<li><b>Marina, professora,</b> aceita tirar a lição da tela se o caderno guardar o que aconteceu, a regra e o que ficou em aberto.</li></ul>
{voto("ideias", "Quais ideias fazer?", [i[0] for i in IDEIAS] + ["Nenhuma"], "O que mudaria?", varios=True)}
{voto("tunel", "Cena do túnel", ["Gostei", "Quase", "Não"], "Qual fala soou estranha?")}
{voto("cortes", "Cortes no fim da semana e nos relatórios", ["Pode cortar", "Cortar só a lição e o placar", "Não cortar"])}</section>"""

CAM = [
    ("startup", "Startup, convite para o café", "Davi fica atrás da mesa, da caneca e do notebook. É a que eu faria primeiro."),
    ("saude", "Saúde, a conversa com César na semana 7", "A cadeira e a bancada passam na frente dele. Para caber, César foi um pouco para o lado nas duas imagens."),
    ("quarto", "Quarto, convite do Rafa", "O efeito é bonito, mas Rafa precisou mudar de lugar nas duas imagens, e ainda falta ver se ele cabe entre a cama e a mesa. Deixaria para depois."),
    ("compasso", "Corporativo, surpresa do Jorge", "A divisória cobre o caderno do Kauã e aparece pouco acima da caixa de fala. Deixaria como está."),
]
cam = "".join(
    f'<figure class="cena"><figcaption><h3>{e(t)}</h3><p>{e(x)}</p></figcaption>' + troca(t, [("Hoje", f"cam-{k}-antes.webp"), ("Com o móvel na frente", f"cam-{k}-depois.webp")], t)
    + (f'<details><summary>Ver com a câmera se aproximando</summary><video controls muted playsinline preload="none" src="r12/{k}.mp4" aria-label="Antes e depois com a câmera: {e(t)}"></video></details>' if k in ("startup", "saude") else "")
    + "</figure>" for k, t, x in CAM)
camadas = f"""<section id="camadas"><h2>Mais profundidade, só onde a mesa passa na frente</h2>
<p>Você perguntou se valia separar mais mesas e cadeiras do fundo. Vale em poucas cenas. Quase metade das falas já acontece em lugares com móveis separados. Nos outros, só muda alguma coisa quando o móvel passa na frente da pessoa.</p>
<p><b>Recomendo fazer duas cenas agora</b> e ver o resultado no jogo antes de continuar. A pintura não muda: um recorte do próprio fundo volta por cima do personagem.</p>
<div class="grade">{cam}</div>
{voto("camadas", "Móveis na frente do personagem", ["Fazer as duas recomendadas", "Fazer as quatro", "Não fazer"], "Outra cena que mereça?")}</section>"""

NAV = [("luz", "Luz do lugar"), ("sombra", "Sombra nos pés"), ("camadas", "Mais profundidade"), ("ferramentas", "As 16 ferramentas"),
       ("emotes", "Emotes"), ("letreiros", "Placas e cartazes"), ("som", "Sons"), ("retorno", "Respostas na tela"), ("engajar", "Vontade de continuar"), ("fim", "Suas respostas")]

html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Rodada 12: acabamento, sons e emotes</title>
<style>{(AQUI / "pagina12.css").read_text("utf8")}</style></head><body><div class="pag">
<nav class="lado" aria-label="Partes da página"><details class="navm" open><summary>Partes da página</summary><ul>{"".join(f'<li><a href="#{a}">{b}</a></li>' for a, b in NAV)}</ul></details></nav>
<main><header class="abre"><h1>Imagem mais polida, sons melhores e emotes sem rosto</h1>
<p>Este é o plano que você pediu antes de aplicar. Só as placas e cartazes já estão sendo trocados, porque você deixou essa decisão comigo. O resto espera a sua resposta.</p>
<p>As imagens são montagens feitas com a arte do jogo. Nenhum fundo ou personagem foi refeito.</p></header>

<section id="luz"><h2>O personagem recebe a luz do lugar</h2>
<p>Hoje a pessoa tem a mesma cor de dia, à noite ou na sala de servidores, e por isso às vezes parece colada no fundo. A proposta muda só a luz na roupa e no cabelo. O desenho não muda, nem o do rosto.</p>
<p><b>Recomendo a suave como regra</b> e a forte só onde ficar bem, como na Saúde à noite.</p>
<div class="grade">{luz}</div>
{voto("luz", "Luz do lugar no personagem", ["Suave, com a forte onde ficar bem", "Só a suave", "Só a forte", "Deixar como está"], "Alguma cena não convenceu?")}</section>

<section id="sombra"><h2>Sombra embaixo de cada sapato</h2>
<p>Nas chegadas das três rotas, a sombra fica deslocada ou nem existe. Com uma sombra curta sob cada sola, a pessoa pisa no chão. À esquerda, hoje. À direita, a proposta.</p>
<img src="r12/solas.webp" alt="Sapatos nas três rotas, com a sombra de hoje e a proposta sob cada sola" loading="lazy">
{voto("solas", "Sombra embaixo do sapato", ["Pode aplicar", "Não"])}</section>

{camadas}

<section id="ferramentas"><h2>As 16 ferramentas do post</h2>
<p><b>Não recomendo instalar nenhuma.</b> Quase todas criam ou iluminam objetos 3D, e o jogo é feito de ilustrações. Três podem servir de apoio um dia, fora do jogo.</p>
<div class="rolar"><table><thead><tr><th>Ferramenta</th><th>Usar?</th><th>Por quê</th></tr></thead><tbody>{ferr}</tbody></table></div>
<h3>A instrução de imagem “AAA” faz sentido?</h3>
<p>Em boa parte, não. Ela descreve um jogo em 3D, em que o computador calcula a luz. Duas ideias servem aqui: a luz do lugar e a sombra de contato.</p>
<div class="rolar"><table><thead><tr><th>O que ela pede</th><th>Serve?</th><th>No seu jogo</th></tr></thead><tbody>{aaa}</tbody></table></div>
<details><summary>A instrução reescrita para este jogo</summary><blockquote>Preserve o traço, o rosto, as proporções e os enquadramentos. Ajuste a luz da roupa à luz do lugar, com a cabeça e a silhueta intactas. Ponha uma sombra curta sob cada sola visível. Use desfoque só quando a fala pedir destaque. Mantenha a luz aprovada das telas acesas. Evite brilho geral, rastro e mudança de cor nos menus. Respeite Texto maior e as opções de movimento. Compare sempre o mesmo quadro, antes e depois.</blockquote></details>
<h3>E aumentar a nitidez dos fundos com IA?</h3>
<p>Testei e não vale. À esquerda está o jogo, no centro uma ampliação comum e à direita a IA. Ela apagou parte da grade dos servidores e redesenhou o rosto de quem serve. A ampliação comum melhora pouco e gasta mais memória, então eu deixaria para depois.</p>
<div class="pilha"><img src="r12/nitidez-servidores.webp" alt="Grade dos servidores no jogo, com ampliação comum e com IA" loading="lazy"><img src="r12/nitidez-bandejao.webp" alt="Pessoa servindo no bandejão no jogo, com ampliação comum e com IA" loading="lazy"></div>
{voto("ferramentas", "Ferramentas e nitidez", ["Concordo, não instalar nada", "Quero testar uma delas"], "Qual, e para quê?")}</section>

<section id="emotes"><h2>Emotes sem rosto, e só quando ajudam</h2>
<p>Hoje há 91 aparições, 22 delas com uma carinha. O personagem já tem rosto, e o emote repete o que ele mostra. Estes nove símbolos ficam no lugar.</p>
<ul class="icones">{icones}</ul>
<div class="grade">{emotes}</div>
<p><b>Recomendo ficar com 28 momentos</b>, os que dizem algo que a fala e o rosto não dizem. Com mais 13 extras seriam 41. Nos outros, o emote sai e a expressão do personagem conta a história.</p>
{voto("emotes", "Desenho dos emotes", ["Gostei", "Quase", "Prefiro outro estilo"], "Qual símbolo mudaria?")}
{voto("emotes-n", "Quantos momentos com emote", ["28, só os essenciais", "41, com os extras", "Manter todos, trocando os que têm rosto"])}</section>

<section id="letreiros"><h2>Placas e cartazes que parecem do lugar</h2>
<p>Você apontou o cardápio torto e o retângulo branco. Achei o mesmo problema em outros lugares e estou trocando por placas, papéis e telas com acabamento, sempre com o texto legível. Esta parte já está em andamento.</p>
<div class="grade">{letr}</div>
{voto("letreiros", "Placas e cartazes", ["Pode seguir assim", "Precisa de ajuste"], "O que mudaria?")}</section>

<section id="som"><h2>Sons mais curtos e no lugar certo</h2>
<p>O jogo tem 1.207 arquivos de áudio, e o maior problema não é falta de som: alguns duram demais ou tocam juntos. Cada trecho abaixo tem 8 segundos e é uma montagem, sem as falas gravadas. Ninguém ouviu estes sons ainda. Escolhi pelas medidas, e a sua escuta decide.</p>
<ul class="sons">{pares}</ul>
{voto("som", "Em quais a proposta ficou melhor?", ["Mensagem na festa", "Mensagem no escritório", "Candidatura", "Reunião", "Desfazer no GranaGo", "Foto", "Cordão de luz", "Nenhuma"], varios=True)}
<h3>Cinco suspiros que quase não se ouvem</h3><p>Comece com o volume moderado.</p><ul class="sons">{suspiros}</ul>
{voto("suspiros", "Qual suspiro usar", ["O mesmo, mais alto", "A outra gravação", "Melhor tirar", "Varia por pessoa"], "Se varia, diga qual para cada pessoa")}
<h3>O que aproveitei do sfx-kit</h3>
<p>O pacote tem 320 sons curtos, livres para usar sem pagar nem dar crédito. Eu usaria no máximo 12, só em gestos que mudam alguma coisa.</p>
<details><summary>Ouvir os 12 sons</summary><ul class="sons">{amostras}</ul></details></section>

<section id="retorno"><h2>A tela mostra o que você acabou de mudar</h2>
<p>Efeito visual a mais não prende ninguém. O que ajuda é ver o resultado do próprio gesto. São oito ajustes pequenos.</p>
<ol class="lista">{visual}</ol>
{voto("retorno", "Respostas na tela", ["Fazer os oito", "Fazer alguns", "Não"], "Quais tiraria?")}</section>

{engajar}

<section id="fim"><h2>Suas respostas</h2><p>Copie e cole na conversa. Elas também ficam guardadas neste navegador.</p>
<textarea id="respostas" rows="16" readonly aria-label="Suas respostas"></textarea><button type="button" class="bto" id="copiar">Copiar respostas</button>
<details><summary>Quem fez cada estudo</summary><p>Imagem, profundidade, ferramentas, emotes, letreiros e sons: GPT-6.3-Astra, esforço alto. Engajamento: Claude Opus 5.6, esforço alto, com conferência do Astra. As três leituras de personas são simulações com Claude Sonnet 5.6, feitas só com documentos. Coordenação e luz forte: Claude Opus 5.6.</p></details></section>
</main></div><script>{(AQUI / "pagina12.js").read_text("utf8")}</script></body></html>"""
(D / "rodada-12.html").write_text(html, "utf8", newline="\n")
print("ok", len(html))
