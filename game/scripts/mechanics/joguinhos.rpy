init -2 python in jogos_regras:
    import math

    # python_object: a partida muda dezenas de vezes por segundo e não entra na volta de falas nem no save.
    class Estado(python_object):
        def __init__(self, **k):
            self.__dict__.update(k)

        def copia(self):
            novo = Estado()
            for k, v in self.__dict__.items():
                if isinstance(v, Estado):
                    v = v.copia()
                elif isinstance(v, python_list):
                    v = [z.copia() if isinstance(z, Estado) else z for z in v]
                novo.__dict__[k] = v
            return novo

    class Entrada(python_object):
        """x: para onde o dedo aponta, ou None. dir: -1, 0 ou 1. acao: apertou agora. segura: está apertando."""
        def __init__(self, x=None, dir=0, acao=False, segura=False):
            self.x, self.dir, self.acao, self.segura = x, dir, acao, segura

    def lim(v, a, b):
        return max(a, min(b, v))

    def sinal(v):
        return (v > 0) - (v < 0)

    def semente(n):
        return (int(abs(n)) % 2147483646 + 1) * 48271 % 2147483647

    def sorte(J):
        J.z = J.z * 16807 % 2147483647
        return J.z / 2147483647.0

    def mexe(J, e, dt, a, b):
        calma = J.modo == "calma"
        if e.x is not None:
            J.x += lim(e.x - J.x, -1100 * dt, 1100 * dt)
        elif e.dir:
            J.vel = min(340 if calma else 640, (J.vel or (90 if calma else 230)) + (500 if calma else 2400) * dt)
            J.x += e.dir * J.vel * dt
        else:
            J.vel = 0
        J.x = lim(J.x, a, b)
