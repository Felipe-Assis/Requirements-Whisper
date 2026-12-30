"""Geometria e gestos dos sinais. Tudo no espaço dos sprites, antes da câmera."""
from math import cos, radians, sin, pi
from typing import NamedTuple


class Lugar(NamedTuple):
    x: float
    y: float
    lado: int
    escala: float
    giro: float
    vira: bool
    caixa: tuple


def cruza(a, b):
    return a[2] > b[0] and a[0] < b[2] and a[3] > b[1] and a[1] < b[3]


def girar(x, y, graus):
    a = radians(graus)
    return x * cos(a) - y * sin(a), x * sin(a) + y * cos(a)


def enquadrar(limites, interface, centro, cameras):
    """Traz os recortes da tela para o plano dos personagens (zpos = 0)."""
    cx, cy = centro
    esquerda, topo, direita, base = limites
    obstaculos = list(interface)
    for dx, dy, zoom in cameras:
        def na_cena(rect):
            x0, y0, x1, y1 = rect
            return (cx + dx + (x0-cx)/zoom, cy + dy + (y0-cy)/zoom,
                    cx + dx + (x1-cx)/zoom, cy + dy + (y1-cy)/zoom)

        x0, y0, x1, y1 = na_cena(limites)
        esquerda, topo = max(esquerda, x0), max(topo, y0)
        direita, base = min(direita, x1), min(base, y1)
        obstaculos.extend(na_cena(o) for o in interface)
    return (esquerda, topo, direita, base), obstaculos


def lugar(tipo, ficha, cabeca, lado, maior, obstaculos, limites):
    """Os deslocamentos usam a largura da cabeça. O apoio usa o alpha visível."""
    x0, y0, x1, y1 = cabeca
    d, meio = x1 - x0, (x1 + x0) / 2
    if d <= 0:
        return None
    a, b, c, e = ficha["visivel"]
    ref = ficha["referencia"]
    piso = 60 if tipo in ("irritado", "gota") else 84
    tamanho = max(piso, min(d, 184) * ficha["tamanho"]) * (130 / 112 if maior else 1)
    escala = tamanho / max(c - a, e - b)
    folga = d * ficha["distancia"]
    u, v = ficha["apoio"]
    dx, dy = ficha["deslocamento"]
    # Em planos cortados pelo topo, o último recurso é a lateral alta.
    tentativas = [("normal", lado), ("normal", -lado), ("acima", 0)]
    if ref == "topo":
        tentativas = [("acima", 0), ("normal", lado), ("normal", -lado)]
        dx, dy = .39, .10
    tentativas += [("lateral", lado), ("lateral", -lado)]
    for modo, s in tentativas:
        vira = (s < 0 or (s == 0 and lado < 0)) and ficha["espelhar"]
        giro = s * ficha["inclinacao"]
        if modo == "acima":
            x, y = meio, y0 - folga - (1-v) * (e-b)*escala
        else:
            x = meio + s * (dx*d + (folga if ref in ("testa", "orelha") else 0))
            y = y0 + dy*d - (folga if ref in ("alto", "topo") else 0)
        # Até símbolos assimétricos que não podem virar precisam trocar de apoio.
        ux = 1-u if s < 0 and not vira and ref in ("testa", "orelha") else u
        w, h = (c-a)*escala, (e-b)*escala
        mx, my = girar((.5-ux)*w*(-1 if vira else 1), (.5-v)*h, giro)
        cx, cy = x + mx, y + my
        if tipo == "irritado" and modo == "normal":
            # O piso de leitura pode ocupar metade de uma cabeça pequena.
            # Manter a marca no canto, com a base ainda dentro do cabelo.
            cy = min(cy, y0 + .23*d - h/2)
        ang = abs(radians(giro))
        rx, ry = (w*cos(ang)+h*sin(ang))/2, (h*cos(ang)+w*sin(ang))/2
        # Reservar o percurso também quando as preferências mudam durante a fala.
        extra = {"rabisco": .18, "confete": .15, "coracao_partido": .075}.get(tipo, .04)
        mx = tamanho*extra
        my = 18 if tipo == "confete" else 13 if tipo in ("exclamacao","sono","tensao","gota") else tamanho*extra
        if modo == "lateral":
            # Descer só o necessário para caber a inclinação e o movimento.
            # A borda interna fica junto ao cabelo.
            cx = meio + s * (d/2 + folga + rx)
            cy = max(y0 + .22*d, limites[1] + ry + my + 1)
        elif modo == "acima":
            # A folha pode cortar a lateral do cabelo sem atingir o centro.
            # A ponta do balão deve ficar acima da borda também nesse caso.
            cx = meio
            for esq, topo, direita, base in obstaculos:
                if (esq < cx+rx+mx and direita > cx-rx-mx
                        and topo <= y0+.1*d and base > y0):
                    cy = min(cy, topo-ry-tamanho*extra-1)
            if y0-(cy+ry) > .36*d:
                continue
        caixa = (cx-rx, cy-ry, cx+rx, cy+ry)
        area = (cx-rx-mx, cy-ry-my, cx+rx+mx, cy+ry+tamanho*extra)
        if tipo in ("suspiro", "bufando"):
            # O ar só se desloca para fora. Reservar 15 px para dentro
            # também mandaria o sopro para cima em planos abertos.
            area = (area[0] - (15 if s < 0 else 0), area[1],
                    area[2] + (15 if s >= 0 else 0), area[3])
        if (area[0] < limites[0] or area[1] < limites[1] or
                area[2] > limites[2] or area[3] > limites[3]):
            continue
        if cruza(area, (x0+.10*d, y0+.275*d, x1-.10*d, y1)):
            continue
        if any(cruza(area, o) for o in obstaculos):
            continue
        return Lugar(cx, cy, s, escala, giro, vira, caixa)
    return None


def fase(t, inicio, fim):
    x = min(1., max(0., (t-inicio)/(fim-inicio)))
    return x*x*(3-2*x)


def onda(t, inicio, fim):
    return sin(pi*fase(t, inicio, fim))


def quadro(tipo, f, p, t=None):
    """Cada camada descreve peça, centro, escala horizontal/vertical, giro e opacidade.

    -1 usa a arte completa e -2 o coração intacto. Sem tempo, desenha a
    pose final inteira, sem costuras de recorte nem relógio de animação.
    """
    a, b, c, d = f["visivel"]
    sinal = -1 if p.vira else 1
    lado = p.lado or 1
    if t is None:
        yield -1, p.x, p.y, p.escala*sinal, p.escala, p.giro, 1.
        return
    alfa = fase(t, 0, .09) * (1-fase(t, f["duracao"]-.22, f["duracao"]))
    if not alfa:
        return
    # O gesto acontece uma única vez. Na pausa o motor usa a imagem pronta.
    if t >= 1.20:
        yield -1, p.x, p.y, p.escala*sinal, p.escala, p.giro, alfa
        return
    if tipo == "coracao_partido" and t < .28:
        yield -2, p.x, p.y, p.escala*sinal*1.09, p.escala*1.09, p.giro, alfa
        return
    partes = f.get("partes")
    for i, (x,y,w,h) in enumerate(partes or [(a,b,c-a,d-b)]):
        dx = dy = giro = 0.
        z = zy = op = 1.
        if tipo == "coracao":
            z += .078 * (onda(t,.06,.36) + onda(t,.52,.86))
        elif tipo == "coracao_partido":
            dx = (1 if i else -1)*sinal*5*onda(t,.28,1.03)
        elif tipo == "brilho":
            op = fase(t,.16*i,.16*i+.22)
            giro = 9 * onda(t,.16*i,.16*i+.50)
        elif tipo == "forca":
            zy += .075 * onda(t,.08,.63)
        elif tipo == "maos_juntas":
            giro = 9*lado*onda(t,.12,.88)
        elif tipo == "sono":
            u = t-i*.19
            op = fase(u,0,.13) * (1-.8*onda(u,.22,.78))
            dy = -12*onda(u,.08,.75)
        elif tipo == "irritado":
            z += .08 * (onda(t,.03,.245) + onda(t,.55,.765))
        elif tipo == "bufando":
            dx = lado*13*(onda(t,.02,.41) + onda(t,.54,.98))
        elif tipo == "suspiro":
            dx = lado*14*onda(t,0,1.1)
            op = 1-.8*onda(t,.18,1.14)
        elif tipo == "nota":
            giro = 9*(onda(t,.02,.50)-onda(t,.50,.99))
        elif tipo == "chuvinha" and i:
            u = t-.115*i
            dy = -13*(1-fase(u,0,.5))
            op = fase(u,0,.19)
        elif tipo == "foguinho":
            giro = 5*(onda(t,.02,.36)-onda(t,.36,.71))
            zy += .075*onda(t,.23,.68)
        elif tipo == "confete":
            dx = (x+w/2-256)*sinal*p.escala*(fase(t,0,.35)-1)
            dy = (512-y-h/2)*p.escala*(1-fase(t,0,.35)) - 18*onda(t,0,.99)
            giro = (-1 if i%2 else 1)*32*onda(t,0,1.12)
        elif tipo == "lampada" and i:
            op = fase(t,.12,.38)
            dx = (x+w/2-256)*sinal*.045*(op-1)
            dy = (y+h/2-256)*.045*(op-1)
        elif tipo == "exclamacao":
            dy = -12*onda(t,.02,.51)
        elif tipo == "interrogacao":
            giro = 5*lado*onda(t,.08,.74)
        elif tipo == "reticencias" and i:
            op = fase(t,.17*i,.17*i+.12)
        elif tipo == "pensamento":
            op = fase(t,(2-i)*.13,(2-i)*.13+.2)
        elif tipo == "gota":
            dy = -11*(1-fase(t,.09,.64))
        elif tipo == "rabisco":
            giro = -56*(1-fase(t,0,1.08))
        elif tipo == "tensao":
            dy = -12*(1-fase(t,0,.32))
            dx = 2*(onda(t,.33,.48)-onda(t,.48,.63))
        if not op:
            continue
        # Contrair ou inclinar em torno do apoio, sem deslocar a ponta.
        ox = (x+w/2-(a+c)/2)*p.escala*sinal
        oy = (y+h/2-(b+d)/2)*p.escala
        if not partes:
            u,v = f["apoio"]
            if p.lado < 0 and not p.vira and f["referencia"] in ("testa", "orelha"):
                u = 1-u
            ax, ay = (u-.5)*w*p.escala*sinal, (v-.5)*h*p.escala
            gx, gy = girar(ax*z, ay*z*zy, giro)
            ox += ax-gx
            oy += ay-gy
        ox,oy = girar(ox,oy,p.giro)
        yield (i if partes else -1), p.x+ox+dx, p.y+oy+dy, p.escala*z*sinal, p.escala*z*zy, p.giro+giro, alfa*op
