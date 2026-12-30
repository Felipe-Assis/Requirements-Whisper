# Instantes em segundos na mesma base de tempo do plano (st). O render só lê.
default rw_movimento_pausas = set()
default rw_movimento_marco = (0.0, 0.0, 1.0)
define RW_MOVIMENTO_RAMPA = 0.15

init python:
    def rw_movimento_iniciar():
        """Corte de plano. Descarta a animação anterior sem esperar o fim da rampa."""
        store.rw_movimento_pausas = set()
        store.rw_movimento_marco = (0.0, 0.0, 1.0)

    def _rw_movimento_amostra(st):
        inicio, posicao, velocidade = rw_movimento_marco
        dt = max(0.0, st - inicio)
        alvo = 0.0 if rw_movimento_pausas else 1.0
        rampa = min(dt, RW_MOVIMENTO_RAMPA)
        atual = velocidade + (alvo - velocidade) * (rampa / RW_MOVIMENTO_RAMPA)
        # Integral da velocidade: parar e retomar não desloca o desenho de uma vez.
        posicao += rampa * (velocidade + atual) / 2 + (dt - rampa) * alvo
        return posicao, atual

    def rw_movimento_tempo(st):
        """None manda usar só a ilustração original, sem aplicar o efeito nem no quadro zero."""
        if not im_animacoes_ligadas():
            return None
        return _rw_movimento_amostra(st)[0]

    def rw_movimento_pausar(motivo, st):
        if motivo in rw_movimento_pausas:
            return False
        if not rw_movimento_pausas:
            store.rw_movimento_marco = (st,) + _rw_movimento_amostra(st)
        store.rw_movimento_pausas.add(motivo)
        return True

    def rw_movimento_retomar(motivo, st):
        if motivo not in rw_movimento_pausas:
            return False
        if len(rw_movimento_pausas) == 1:
            store.rw_movimento_marco = (st,) + _rw_movimento_amostra(st)
        store.rw_movimento_pausas.remove(motivo)
        return True
