
/* Smartphone do jogo em pé: o jogo chama celularPe(estado), de game/logic/celular_pe.rpy, e a página cuida do tamanho.
   Só o canvas muda. Nada gira dentro do jogo, e a orientação não é travada: o iPhone não deixa. */
(function () {
    const FAIXA = 646 / 1920;   // a largura do aparelho, em celular_corpo
    const BARRA = 60;           // os botões da página, embaixo do aparelho ampliado
    const MENOR = 256;          // o motor trata janela mais baixa que isto como se tivesse isto, e corta o jogo
    const canvas = document.getElementById('canvas');
    const entrada = document.getElementById('inputDiv');
    let estado = null, pedido = false, deiteFechado = false, dicaUsada = false, janela = null, posto = '', avisando = false;

    const estilo = document.createElement('style');
    estilo.textContent = `
        html.celular-pe, html.celular-pe body { background: #000; overflow: hidden; }
        html.celular-pe #ContextContainer { top: 0; transform: none; }
        html.celular-pe #ContextMenu { top: 0; transform: none; }
        html.celular-pe-ampliado #ContextContainer { display: none; }
        html.celular-pe #inputDiv { box-sizing: border-box; max-width: 100%; }
        #celularPe { position: fixed; display: none; gap: 10px; box-sizing: border-box; padding: 0 12px;
                     align-items: center; justify-content: center; font-family: sans-serif; }
        #celularPe p { margin: 0; color: #f5f0e7; font-size: 17px; line-height: 1.35; }
        #celularPe button { min-height: 48px; min-width: 48px; padding: 6px 18px; border: 0; border-radius: 12px;
                            background: #ffe39a; color: #17141f; font: bold 17px sans-serif; }
        #celularPe button.fecha { background: #2b3a46; color: #f5f0e7; padding: 0; font-size: 24px; }
        #celularPe button:focus-visible { outline: 3px solid #fff; outline-offset: 2px; }
        #celularPe.caixa { background: #14222c; border-radius: 12px; padding: 10px 10px 10px 16px; }`;
    document.head.appendChild(estilo);

    const aviso = document.createElement('div');
    aviso.id = 'celularPe';
    document.body.appendChild(aviso);
    // O toque nestes botões não pode chegar ao jogo.
    for (const nome of ['mousedown', 'mouseup', 'mousemove', 'touchstart', 'touchend', 'touchmove', 'touchcancel', 'keydown', 'keyup'])
        aviso.addEventListener(nome, e => e.stopPropagation());

    function botao(texto, acao, classe, alt) {
        const b = document.createElement('button');
        b.textContent = texto;
        if (classe) b.className = classe;
        if (alt) b.setAttribute('aria-label', alt);
        b.addEventListener('click', () => { b.blur(); acao(); });
        return b;
    }

    function frase(texto, fechar) {
        const p = document.createElement('p');
        p.textContent = texto;
        p.setAttribute('role', 'status');
        return [p, botao('×', () => { fechar(); arruma(); }, 'fecha', estado.textos.fechar)];
    }

    function mostra(itens, lugar, caixa) {
        aviso.replaceChildren(...itens);
        aviso.className = caixa ? 'caixa' : '';
        aviso.style.cssText = itens.length ? 'display: flex; ' + lugar : '';
    }

    function arruma() {
        const t = estado.textos, aberto = estado.centro !== null;
        let vw = window.innerWidth, vh = window.innerHeight;
        // O teclado do aparelho encolhe a janela. Enquanto se escreve, o jogo fica do tamanho que estava.
        const escrevendo = entrada.classList.contains('visible') && janela && janela.vw == vw && janela.vh > vh;
        if (escrevendo) vh = janela.vh; else janela = { vw, vh };

        const emPe = vh > vw;
        if (!aberto) pedido = false;
        const amplia = emPe && aberto && (estado.modo == 'auto' || (estado.modo == 'pedir' && pedido));
        document.documentElement.classList.toggle('celular-pe', emPe);
        // O menu da página cairia em cima do aparelho.
        document.documentElement.classList.toggle('celular-pe-ampliado', amplia);

        let tamanho = '';
        if (emPe) {
            const sobra = amplia ? vh - BARRA : vh;
            const w = Math.min(amplia ? vw / FAIXA : vw, sobra * 16 / 9), h = w * 9 / 16;
            const x = vw / 2 - (amplia ? estado.centro : 0.5) * w, y = (sobra - h) / 2;
            // A folga preta tem a mesma proporção nos dois tamanhos: na troca, o quadro antigo só cresce, sem esticar.
            const alto = w * Math.max(9 / 16, MENOR / Math.min(vw, vh * 16 / 9));
            tamanho = `position: fixed; left: ${Math.round(x)}px; top: ${Math.round(y - (alto - h) / 2)}px; width: ${Math.round(w)}px; height: ${Math.round(alto)}px;`;
            const embaixo = `left: 0; right: 0; top: ${Math.round(y + h + 14)}px;`;
            if (amplia) {
                const botoes = estado.guardar ? [botao(estado.guardar, () => renpy_exec("renpy.queue_event('celular_guardar')"))] : [];
                if (estado.modo == 'pedir') botoes.push(botao(t.inteira, () => { pedido = false; arruma(); }));
                mostra(botoes, `left: 0; right: 0; top: ${Math.round(y + h + 6)}px;`);
            } else if (aberto && estado.modo == 'pedir') {
                mostra([botao(t.ampliar, () => { pedido = true; arruma(); })], embaixo);
            } else {
                mostra(deiteFechado ? [] : frase(t.deite, () => { deiteFechado = true; }), embaixo);
            }
        } else {
            if (escrevendo) tamanho = `width: ${vw}px; height: ${vh}px;`;
            const dica = aberto && estado.modo == 'auto' && estado.pequeno && dicaUsada != 'fechada';
            if (dica && !dicaUsada) dicaUsada = 'aberta';
            if (!aberto && dicaUsada) dicaUsada = 'fechada';
            mostra(dica ? frase(t.dica, () => { dicaUsada = 'fechada'; }) : [], 'left: 12px; bottom: 12px; max-width: 250px;', true);
        }
        if (posto != tamanho) {
            canvas.style.cssText = posto = tamanho;
            // O motor só relê o tamanho do canvas quando a janela avisa que mudou.
            avisando = true;
            window.dispatchEvent(new Event('resize'));
            avisando = false;
        }
    }

    window.celularPe = function (novo) { estado = novo; arruma(); };

    // Registrado antes do motor: quando ele ler o canvas, o tamanho já é o novo.
    window.addEventListener('resize', () => { if (estado && !avisando) arruma(); });
    // O iPhone às vezes avisa do giro antes de trocar as medidas.
    window.addEventListener('orientationchange', () => setTimeout(() => { if (estado) arruma(); }, 300));
})();
