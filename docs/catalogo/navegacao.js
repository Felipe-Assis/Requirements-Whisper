/* Demonstração local da navegação interna. Dados copiados de game/data e
   game/logic (ver revisao-navegacao-interna.md). Nada aqui roda o jogo. */
(function () {
  'use strict';
  var IMG = '../../game/images/';
  var TAG = {
    motor: ['nv-motor', 'Motor'], integ: ['nv-integ', 'Integração'],
    prop: ['nv-prop', 'Proposta'], sim: ['nv-sim', 'Simulação']
  };

  // Fundo por período como im_poi_bg escolheria. kind: ok | falta (repete outro período) | unico (sala sem janela).
  function bgs(m, t, n, faltaM, faltaN, unico) {
    return {
      manha: { src: m, kind: unico ? 'unico' : (faltaM ? 'falta' : 'ok') },
      tarde: { src: t, kind: unico ? 'unico' : 'ok' },
      noite: { src: n, kind: unico ? 'unico' : (faltaN ? 'falta' : 'ok') }
    };
  }
  function escurece(b) { b.noite.kind = 'escurecida'; return b; }
  var BG = {
    escritorio: bgs(IMG + 'bg/escritorio_interior_manha.png', IMG + 'bg/escritorio_interior_tarde.png', IMG + 'bg/escritorio_interior_noite.png'),
    compasso: bgs(IMG + 'bg/compasso_escritorio_manha.png', IMG + 'bg/compasso_escritorio_tarde.png', IMG + 'bg/compasso_escritorio_noite.png'),
    cab: bgs(IMG + 'bg/torre_cab_dia.png', IMG + 'bg/torre_cab_dia.png', IMG + 'bg/torre_cab_noite.png'),
    cafe_torre: bgs(IMG + 'bg/cafe_torre_terreo_dia.png', IMG + 'bg/cafe_torre_terreo_dia.png', IMG + 'bg/cafe_torre_terreo_noite.png'),
    refeitorio_torre: bgs(IMG + 'bg/refeitorio_torre_tarde.png', IMG + 'bg/refeitorio_torre_tarde.png', IMG + 'bg/refeitorio_torre_noite.png'),
    central: bgs(IMG + 'evolucao/interiores/farol_central_dia.png', IMG + 'evolucao/interiores/farol_central_dia.png', IMG + 'evolucao/interiores/farol_central_noite.png'),
    cafe: bgs(IMG + 'bg/empresa_cafe_manha.png', IMG + 'bg/empresa_cafe_tarde.png', IMG + 'bg/empresa_cafe_tarde.png', false, true),
    refeitorio: bgs(IMG + 'bg/refeitorio_tarde.png', IMG + 'bg/refeitorio_tarde.png', IMG + 'bg/refeitorio_noite.png'),
    arquivo: bgs(IMG + 'bg/sala_arquivo_tarde.png', IMG + 'bg/sala_arquivo_tarde.png', IMG + 'bg/sala_arquivo_tarde.png', true, true),
    reunioes: bgs(IMG + 'bg/sala_reunioes_manha.png', IMG + 'bg/sala_reunioes_tarde.png', IMG + 'bg/sala_reunioes_tarde.png', false, true),
    servidores: bgs(IMG + 'bg/sala_servidores.png', IMG + 'bg/sala_servidores.png', IMG + 'bg/sala_servidores.png', false, false, true),
    campus: bgs(IMG + 'evolucao/campus/campus_mesa.png', IMG + 'evolucao/campus/campus_mesa.png', IMG + 'evolucao/campus/campus_noite_mesa.png'),
    // Favores: à noite o motor usa bg favor_*_noite (mesmo arquivo com TintMatrix + BrightnessMatrix).
    gal_corredor: escurece(bgs(IMG + 'favores/bg/galeria_corredor_tarde.png', IMG + 'favores/bg/galeria_corredor_tarde.png', IMG + 'favores/bg/galeria_corredor_tarde.png', true)),
    gal_balcao: escurece(bgs(IMG + 'favores/bg/galeria_balcao_tarde.png', IMG + 'favores/bg/galeria_balcao_tarde.png', IMG + 'favores/bg/galeria_balcao_tarde.png', true)),
    gal_bancada: escurece(bgs(IMG + 'favores/bg/galeria_bancada.png', IMG + 'favores/bg/galeria_bancada.png', IMG + 'favores/bg/galeria_bancada.png'))
  };

  var PESSOAS = {
    co_dev: 'Kauã', co_supervisora: 'Rosângela', co_mentora: 'Valéria', co_legado: 'Jorge',
    co_qualidade: 'Ingrid', co_solicitante: 'Edson',
    developer_quality: 'Daiana', developer_ai: 'Lucas', developer_requirements: 'Emily',
    developer_management: 'Robert', developer_coding: 'Joseph', developer_test: 'César',
    developer_project: 'Heitor', developer_security: 'Mateus'
  };

  // Objetos: caixa em coordenadas da tela 1920×1080 (x, y = canto superior esquerdo).
  // Interiores do motor usam pos = canto; favores usam centro/pé (convertido aqui).
  function obj(id, nome, arq, x, y, w, h, texto, acao, cond) {
    return { id: id, nome: nome, src: IMG + arq, x: x, y: y, w: w, h: h, texto: texto, acao: acao || null, cond: cond || null };
  }
  function pe(id, nome, arq, cx, fy, w, h, texto, cond) { return obj(id, nome, arq, cx - w / 2, fy - h, w, h, texto, null, cond); }
  var BLOCO = function (x, y, txt) { return obj('bloco', 'Seu bloco de notas', 'evolucao/objetos/bloco_de_notas.png', x, y, 175, 90, txt, 'Guardar pergunta no notebook'); };
  var GARRAFA = function (x, y) { return obj('garrafa', 'Sua garrafinha', 'evolucao/objetos/garrafinha.png', x, y, 72, 130, 'A garrafa continua na mochila depois de beber. Não há ganho de energia ou amizade por repetir este gesto.', 'Beber água'); };
  var CANETA = function (x, y) { return obj('caneta', 'Sua caneta', 'evolucao/objetos/caneta.png', x, y, 145, 35, 'O empréstimo só acontece se seu mentor estiver nesta sala. A caneta sai da mochila e volta quando for devolvida.', 'Emprestar minha caneta'); };
  var NOTA_CAFE = 'NOTA DA PAUSA. Separei uma dúvida para a próxima conversa, em vez de tentar resolver tudo ao mesmo tempo. Tomar água e organizar uma pergunta não concluem atividade, teste ou entrega do projeto.';

  var PREDIOS = {
    torre: {
      nome: 'Torre Vértice', rota: 'Corporativo', estado: 'motor', layout: 'andares', inicio: 'baia',
      interno: 'Troca interna sem custo; entre andares altos, cartão contextual sem fingir passagem pelo hall térreo.',
      semanas: [1, 2, 5, 7],
      pisos: ['15º', '12º', '3º', '2º', 'Térreo', 'Subsolo'],
      flag: 'Observação da central já feita (mostra o terminal)',
      salas: [
        { id: 'sala_cab', nome: 'Sala do CAB', piso: '15º', sub: '15º andar · sala do CAB', bg: BG.cab, abre: 5, acoes: [] },
        { id: 'baia', nome: 'Baia do Compasso', piso: '12º', sub: '12º andar · baia do Compasso', bg: BG.compasso, abre: 1, acoes: [] },
        { id: 'central', nome: 'Central de atendimento', piso: '3º', sub: '3º andar · central de atendimento', bg: BG.central, abre: 1, acoes: ['Observar o atendimento'],
          objetos: [
            obj('fonte', 'Terminal de demonstração', 'evolucao/interiores/farol_terminal.png', 80, 695, 160, 100, 'Caminho do atendente: chamado → histórico → fila técnica → e-mail de suporte. Quatro abas para uma resposta. Três observações não são uma taxa de toda a central.', 'Guardar observação no notebook', 'flag'),
            BLOCO(315, 740, 'Pergunta de campo · resolvido para quem? O estado Resolvido não respondeu, sozinho, à pessoa que ligou. Esta nota não altera chamado, permissão ou trilha do sistema.'),
            GARRAFA(540, 650)] },
        { id: 'refeitorio', nome: 'Refeitório', piso: '2º', sub: '2º andar · refeitório', bg: BG.refeitorio_torre, abre: 1, acoes: ['Descansar'] },
        { id: 'cafe', nome: 'Café do térreo', piso: 'Térreo', sub: 'térreo · café', bg: BG.cafe_torre, abre: 1, acoes: ['Descansar'],
          objetos: [BLOCO(690, 640, NOTA_CAFE), GARRAFA(1020, 540), CANETA(550, 660)] },
        { id: 'cidade_torre', nome: 'Torre Vértice · café público', piso: 'Térreo', sub: 'térreo · café e informações para visitantes', bg: BG.cafe_torre, abre: 1, acoes: ['Conhecer o espaço público'], nota: 'Mesmo fundo do Café do térreo: duas entradas para o mesmo lugar visual.' },
        { id: 'arquivo', nome: 'Sala do arquivo', piso: 'Subsolo', sub: 'subsolo · arquivo', bg: BG.arquivo, abre: 1, acoes: ['Estudar'] },
        { id: 'servidores', nome: 'Sala de servidores', piso: 'Subsolo', sub: 'subsolo · servidores', bg: BG.servidores, abre: 7, acoes: [] }
      ],
      agenda: {
        1: { baia: ['co_dev'], central: ['co_supervisora'], cafe: ['co_mentora'], arquivo: ['co_legado'] },
        2: { baia: ['co_dev', 'co_qualidade'], central: ['co_supervisora'], cafe: ['co_solicitante'], refeitorio: ['co_mentora'], arquivo: ['co_legado'] },
        5: { baia: ['co_dev'], central: ['co_supervisora', 'co_solicitante'], cafe: ['co_mentora'], arquivo: ['co_legado'], sala_cab: ['co_qualidade'] },
        7: { baia: ['co_dev'], central: ['co_supervisora'], cafe: ['co_mentora'], refeitorio: ['co_solicitante'], arquivo: ['co_legado'], servidores: ['co_qualidade'] }
      },
      portaProposta: { rotulo: 'Elevador · escolher andar', rect: [50, 190, 150, 400] },
      fonte: 'game/data/intermissoes_corporativo.rpy:24'
    },
    saude: {
      nome: 'Prédio da equipe', rota: 'Saúde', estado: 'motor', layout: 'andares', inicio: 'mesa',
      interno: 'Sem meio interno: o fundo troca sem tela de transição.',
      semanas: [3, 6],
      pisos: ['3º', '2º', 'Térreo', 'Subsolo'],
      salas: [
        { id: 'mesa', nome: 'Mesa da equipe', piso: '3º', sub: '3º andar · mesa da equipe', bg: BG.escritorio, abre: 1, acoes: [] },
        { id: 'sala_reunioes', nome: 'Sala de reuniões', piso: '3º', sub: '3º andar · sala de reuniões', bg: BG.reunioes, abre: 1, acoes: ['Estudar'] },
        { id: 'cafe', nome: 'Café', piso: '2º', sub: '2º andar · copa', bg: BG.cafe, abre: 1, acoes: ['Descansar'],
          objetos: [BLOCO(690, 640, NOTA_CAFE), GARRAFA(1020, 540), CANETA(550, 660)] },
        { id: 'refeitorio', nome: 'Refeitório', piso: 'Térreo', sub: 'térreo · refeitório', bg: BG.refeitorio, abre: 1, acoes: [] },
        { id: 'campus_sala', nome: 'Sala de estudo da faculdade', piso: 'Térreo', sub: 'térreo · sala aberta do campus', bg: BG.campus, abre: 1, acoes: ['Participar da aula aberta', 'Estudar com o grupo'],
          objetos: [
            obj('mural', 'Mural da faculdade', 'evolucao/interiores/saude_prancheta.png', 770, 300, 200, 65, 'FACULDADE · SUA SEMANA. Consultar o mural não reserva uma noite nem marca presença.'),
            BLOCO(700, 820, 'Pergunta para o grupo de estudo: como explicar uma decisão do estágio com contexto, motivo e consequência, sem expor dados de ninguém?'),
            GARRAFA(1040, 700)] },
        { id: 'servidores', nome: 'Sala de servidores', piso: 'Subsolo', sub: 'subsolo · sala de servidores', bg: BG.servidores, abre: 6, acoes: [] }
      ],
      agenda: {
        3: { mesa: ['developer_quality', 'developer_ai'], sala_reunioes: ['developer_requirements', 'developer_management'], cafe: ['developer_coding', 'developer_test'], refeitorio: ['developer_project', 'developer_security'] },
        6: { mesa: ['developer_coding', 'developer_ai'], sala_reunioes: ['developer_project'], cafe: ['developer_requirements', 'developer_quality'], refeitorio: ['developer_management'], servidores: ['developer_security'] }
      },
      portaProposta: { rotulo: 'Escada · outros andares', rect: [50, 190, 150, 400] },
      fonte: 'game/data/intermissoes_saude.rpy:19'
    },
    galeria: {
      nome: 'Galeria Estação', rota: 'Todas as rotas', estado: 'integ', layout: 'linha', inicio: 'corredor',
      interno: 'Portas desenhadas no cenário levam à sala vizinha (0 min). A lista continua permitindo pular salas.',
      semanas: [2, 3, 5], abreLugar: 3,
      flag: 'Portfólio preparado e visita à bancada combinada',
      salas: [
        { id: 'corredor', nome: 'Galeria Estação · corredor', sub: 'exposição de gravuras e mural', bg: BG.gal_corredor, abre: 3, acoes: ['Favor opcional · Uma vitrine, duas histórias'],
          portas: [{ para: 'balcao', rect: [1090, 190, 150, 400], rotulo: 'Balcão da loja de Sérgio' }],
          objetos: [
            pe('expositor', 'Expositor das gravuras de Nara', 'favores/objetos/nara_expositor.png', 360, 770, 520, 340, 'As três obras autorizadas de Nara continuam na ordem que ela decidiu. Olhar a exposição não muda a vitrine.'),
            pe('placa', 'Placa da abertura', 'favores/objetos/nara_placa_tema.png', 900, 790, 240, 170, 'Placa da abertura por tema: as histórias pequenas aparecem primeiro, antes da seção de encomendas.', 'flag')] },
        { id: 'balcao', nome: 'Galeria Estação · balcão da loja', sub: 'prateleiras, telefone e tampo do balcão', bg: BG.gal_balcao, abre: 3, acoes: [],
          portas: [{ para: 'corredor', rect: [50, 190, 150, 400], rotulo: 'Corredor da galeria' }, { para: 'bancada', rect: [1090, 190, 150, 400], rotulo: 'Bancada de reparos' }],
          objetos: [
            pe('luminaria', 'Luminária reservada', 'favores/objetos/sergio_luminaria.png', 700, 940, 330, 240, 'Luminária de haste flexível, reservada. Olhar não guarda outra igual nem compra.'),
            pe('caixa', 'Caixa de costura', 'favores/objetos/sergio_caixa.png', 960, 960, 230, 150, 'Caixa de costura com um risco na tampa. Perguntar sobre ela é uma conversa com Sérgio.'),
            pe('vaso', 'Vaso reparado', 'favores/objetos/sergio_vaso.png', 1140, 950, 170, 190, 'Vaso com uma emenda visível. A condição fica escrita, não escondida.')] },
        { id: 'bancada', nome: 'Galeria Estação · bancada de reparos', sub: 'sala dos fundos · só com visita combinada', bg: BG.gal_bancada, abre: 3, reservada: true, acoes: [],
          portas: [{ para: 'balcao', rect: [1090, 190, 150, 400], rotulo: 'Balcão da loja' }] }
      ],
      agenda: {},
      fonte: 'game/data/favores_mundo.rpy:74 e :175'
    }
  };

  var st = { b: 'torre', room: 'baia', week: 1, period: 'tarde', mode: 'motor', inspect: false, sel: null, listOpen: false, flag: false };
  var $ = function (id) { return document.getElementById(id); };
  function el(tag, attrs, kids) {
    var e = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === 'text') e.textContent = attrs[k];
      else if (k === 'class') e.className = attrs[k];
      else if (k === 'style') e.setAttribute('style', attrs[k]);
      else if (k.slice(0, 2) === 'on') e.addEventListener(k.slice(2), attrs[k]);
      else if (attrs[k] !== null && attrs[k] !== false) e.setAttribute(k, attrs[k] === true ? '' : attrs[k]);
    });
    (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return e;
  }
  function tag(t) { return el('span', { class: 'nv-tag ' + TAG[t][0], text: TAG[t][1] }); }
  function box(x, y, w, h) {
    return 'left:' + (x / 19.2) + '%;top:' + (y / 10.8) + '%;' + (w ? 'width:' + (w / 19.2) + '%;' : '') + (h ? 'height:' + (h / 10.8) + '%;' : '');
  }

  function P() { return PREDIOS[st.b]; }
  function sala(id) { return P().salas.filter(function (s) { return s.id === id; })[0]; }
  function estado(s) {
    var p = P();
    if (p.abreLugar && st.week < p.abreLugar) return { ok: false, motivo: 'Salas dos favores aparecem a partir da semana ' + p.abreLugar };
    if (s.abre > st.week) return { ok: false, motivo: 'Abre na semana ' + s.abre };
    if (s.reservada && !st.flag) return { ok: false, motivo: 'Só com visita combinada', oculta: true };
    return { ok: true };
  }
  function abertas() { return P().salas.filter(function (s) { return estado(s).ok; }); }
  function gente(id) { var a = P().agenda[st.week]; return a ? (a[id] || []) : null; }
  function objetosVisiveis(s) { return (s.objetos || []).filter(function (o) { return o.cond !== 'flag' || st.flag; }); }

  function log(texto, t) {
    var li = el('li', null, [tag(t), el('span', { text: texto })]);
    var l = $('nv-log'); l.insertBefore(li, l.firstChild);
  }

  function irPara(id, via) {
    var s = sala(id), e = estado(s);
    if (!e.ok) { log(s.nome + ': ' + e.motivo + '. No jogo esta sala não aparece na lista do prédio.', 'motor'); return; }
    if (id === st.room) return;
    st.room = id; st.inspect = false; st.sel = null; st.listOpen = false;
    var ori = via === 'porta' ? (P().estado === 'integ' ? 'integ' : 'prop') : (via === 'planta' ? 'sim' : 'motor');
    var meio = st.b === 'torre' ? ' Tela do elevador, 0 min.' : ' 0 min, relógio parado.';
    var como = via === 'porta' ? 'pela porta' : via === 'planta' ? 'pela planta desta página' : 'pela lista “Outras salas”';
    log('Foi para ' + s.nome + ' ' + como + '.' + meio + (via === 'planta' ? ' No jogo, o mesmo salto acontece pela lista de salas.' : ''), ori);
    render(true);
  }

  // ---------- planta ----------
  function renderPlanta() {
    var p = P(), plan = $('nv-plan');
    plan.textContent = '';
    $('nv-plan-title').textContent = p.nome + ' · ' + p.rota;
    $('nv-plan-note').textContent = p.interno;
    function botao(s) {
      var e = estado(s);
      if (e.oculta) return null;
      var b = el('button', { type: 'button', class: 'nv-room', 'aria-current': s.id === st.room ? 'true' : null, disabled: !e.ok,
        onclick: function () { irPara(s.id, 'planta'); } }, [s.nome.replace('Galeria Estação · ', ''), e.ok ? null : el('small', { text: e.motivo })]);
      return b;
    }
    if (p.layout === 'andares') {
      p.pisos.forEach(function (piso) {
        var rooms = el('div', { class: 'nv-floor-rooms' });
        p.salas.filter(function (s) { return s.piso === piso; }).forEach(function (s) { var b = botao(s); if (b) rooms.appendChild(b); });
        plan.appendChild(el('div', { class: 'nv-floor' }, [el('div', { class: 'nv-floor-name', text: piso }), rooms]));
      });
    } else {
      var row = el('div', { class: 'nv-row' });
      p.salas.forEach(function (s, i) {
        var b = botao(s);
        if (i > 0) row.appendChild(el('span', { class: 'nv-door-link' + (b ? '' : ' is-none'), 'aria-hidden': 'true', text: '↔' }));
        if (b) row.appendChild(b);
      });
      plan.appendChild(row);
    }
  }

  // ---------- cenário ----------
  function hotspot(o) {
    var b = el('button', { type: 'button', class: 'nv-hot', style: box(o.x, o.y, o.w, o.h), 'aria-pressed': st.sel === o.id ? 'true' : 'false',
      'aria-label': 'Examinar ' + o.nome, onclick: function () {
        st.sel = o.id; st.inspect = true;
        log('Examinou ' + o.nome + '. Examinar não gasta tempo.' + (st.mode === 'prop' ? ' Clique direto na sala é proposta; no jogo o objeto só aparece na tela de inspeção.' : ''), st.mode === 'prop' ? 'prop' : (P().estado === 'integ' ? 'integ' : 'motor'));
        render(); var f = document.querySelector('.nv-inspect-panel button[aria-pressed=true]'); if (f) f.focus();
      } }, [el('img', { src: o.src, alt: '' }), el('span', { class: 'nv-name', text: o.nome })]);
    return b;
  }

  function painelLateral(s, alvo, mobile) {
    var g = gente(s.id), acoes = el('div', { class: 'nv-actions' });
    var pessoas = el('div', { class: 'nv-people' });
    if (g === null) pessoas.appendChild(el('p', { class: 'nv-dim', text: P().estado === 'integ' ? 'Pessoas dos favores não têm agenda por sala; no mapa, as seis com sprite aparecem nos balões enquanto há uma etapa aberta.' : 'Agenda desta semana não reproduzida aqui.' }));
    else if (!g.length) pessoas.appendChild(el('p', { class: 'nv-dim', text: 'Ninguém agora.' }));
    else g.forEach(function (cid) {
      pessoas.appendChild(el('div', { class: 'nv-person' }, [el('img', { src: IMG + 'characters/' + cid + '/portrait.png', alt: '' }), el('span', { text: PESSOAS[cid] })]));
      acoes.appendChild(el('button', { type: 'button', onclick: function () { log('Conversar com ' + PESSOAS[cid] + ': no jogo custa minutos e roda a conversa da semana. A demonstração não executa.', 'sim'); }, text: 'Conversar com ' + PESSOAS[cid] }));
    });
    s.acoes.forEach(function (a) {
      acoes.appendChild(el('button', { type: 'button', onclick: function () { log(a + ': no jogo a ação cobra minutos e energia e roda o conteúdo. A demonstração não executa.', 'sim'); }, text: a }));
    });
    if (!acoes.childNodes.length) acoes.appendChild(el('p', { class: 'nv-dim', text: 'Sem ação nesta sala agora.' }));
    var kids = [el('h4', { text: s.nome }), el('p', { class: 'nv-dim', text: s.sub }), pessoas, acoes];
    if (s.nota) kids.push(el('p', { class: 'nv-dim', text: s.nota }));
    if (mobile) return kids;
    alvo.appendChild(el('div', { class: 'nv-box nv-box-side', style: box(1260, 190, 620, 710) }, kids));
  }

  function listaSalas(mobile) {
    var lista = el('div', { class: 'nv-rooms-list' });
    var todas = st.mode === 'prop' ? P().salas.filter(function (s) { return !estado(s).oculta; }) : abertas();
    todas.forEach(function (s) {
      var e = estado(s), aqui = s.id === st.room;
      lista.appendChild(el('button', { type: 'button', disabled: aqui || !e.ok, onclick: function () { irPara(s.id, 'lista'); } },
        [s.nome + (aqui ? ' · você está aqui' : '') + (e.ok ? '' : ' · ' + e.motivo)]));
    });
    return lista;
  }

  function painelInspecao(s, alvo) {
    var objs = objetosVisiveis(s), sel = objs.filter(function (o) { return o.id === st.sel; })[0];
    var lista = el('div', { class: 'nv-list' });
    objs.forEach(function (o) {
      lista.appendChild(el('button', { type: 'button', 'aria-pressed': o.id === st.sel ? 'true' : 'false', onclick: function () { st.sel = o.id; render(); var f = document.querySelector('.nv-inspect-panel button[aria-pressed=true]'); if (f) f.focus(); }, text: o.nome }));
    });
    var kids = [el('h4', { text: 'Examinar' }), lista];
    if (sel) {
      kids.push(el('p', { text: sel.texto }));
      if (sel.acao) kids.push(el('button', { type: 'button', onclick: function () { log(sel.acao + ': no jogo depende da posse real do item e não repete recompensa. Aqui é só o botão.', 'sim'); }, text: sel.acao }));
    } else kids.push(el('p', { class: 'nv-dim', text: 'Clique num objeto ou use Tab e Enter na lista.' }));
    kids.push(el('p', { style: 'margin-top:.8cqw' }, [el('button', { type: 'button', onclick: fecharInspecao, text: st.mode === 'prop' ? 'Fechar · Esc' : 'Voltar à sala · Esc' })]));
    alvo.appendChild(el('div', { class: 'nv-box nv-inspect-panel', role: 'region', 'aria-label': 'Inspeção de objetos', style: box(1260, 150, 620, 760) }, kids));
  }
  function fecharInspecao() {
    st.inspect = false; st.sel = null;
    log('Fechou a inspeção e continuou em ' + sala(st.room).nome + '.', st.mode === 'prop' ? 'prop' : (P().estado === 'integ' ? 'integ' : 'motor'));
    render(); var d = $('nv-stage').querySelector('button'); if (d) d.focus();
  }

  function render(trocouFundo) {
    var p = P(), s = sala(st.room);
    if (!estado(s).ok) { var a = abertas(); st.room = a.length ? a[0].id : p.inicio; s = sala(st.room); }
    renderPlanta();
    var bg = s.bg[st.period];
    var img = $('nv-bg'); if (img.getAttribute('src') !== bg.src) img.src = bg.src;
    img.classList.toggle('is-escurecida', bg.kind === 'escurecida');
    img.alt = 'Fundo do jogo: ' + s.nome + ', ' + st.period;
    var fechado = p.abreLugar && st.week < p.abreLugar;
    var layer = $('nv-layer'), hud = $('nv-hud'), below = $('nv-below');
    layer.textContent = ''; hud.textContent = ''; below.textContent = '';

    var objs = objetosVisiveis(s);
    var modoProp = st.mode === 'prop';
    var mostrarObjs = !fechado && (st.inspect || modoProp);
    if (mostrarObjs) objs.forEach(function (o) { layer.appendChild(hotspot(o)); });

    // Portas: reais (favores, integração) em qualquer vista; propostas só na vista proposta.
    if (!fechado && !(st.inspect && !modoProp)) {
      (s.portas || []).forEach(function (d) {
        var alvo = sala(d.para), e = estado(alvo);
        if (!e.ok) return;
        var r = d.rect;
        layer.appendChild(el('button', { type: 'button', class: 'nv-door', style: box(r[0], r[1], r[2], r[3]), 'aria-label': 'Porta para ' + d.rotulo + '. Não gasta minutos.',
          onclick: function () { irPara(d.para, 'porta'); } }, [el('span', { text: d.rotulo })]));
      });
      if (modoProp && p.portaProposta && abertas().length > 1) {
        var r2 = p.portaProposta.rect;
        layer.appendChild(el('button', { type: 'button', class: 'nv-door is-proposal', style: box(r2[0], r2[1], r2[2], r2[3]), 'aria-expanded': st.listOpen ? 'true' : 'false',
          onclick: function () { st.listOpen = !st.listOpen; log(p.portaProposta.rotulo + ': abre a lista de salas sobre o cenário.', 'prop'); render(); } }, [el('span', { text: p.portaProposta.rotulo })]));
      }
    }

    // Título
    hud.appendChild(el('div', { class: 'nv-box nv-box-title', style: box(180, 24, 1390) }, [
      el('h4', { text: fechado ? p.nome : s.nome }),
      el('p', { text: (fechado ? 'Fechado nesta semana' : p.nome + ' · ' + s.sub) + ' · semana ' + st.week + ' · ' + st.period })]));

    if (fechado) {
      hud.appendChild(el('div', { class: 'nv-box', style: box(480, 420, 960) }, [el('p', { text: 'Semana ' + st.week + ': as salas dos favores ainda não aparecem no mapa (a partir da semana 3, só no bloco principal).' })]));
      below.appendChild(el('p', { text: 'Fechado nesta semana.' }));
    } else if (st.inspect) {
      painelInspecao(s, hud);
      below.appendChild(el('p', { class: 'nv-dim', text: 'Inspeção aberta. Use o painel sobre a imagem; Esc fecha.' }));
    } else {
      if (!modoProp && objs.length) {
        hud.appendChild(el('button', { type: 'button', class: 'nv-hud-btn', style: box(180, 130), onclick: function () {
          st.inspect = true; log('Abriu “Objetos desta sala”: os objetos aparecem numa tela à parte, sobre o mesmo fundo.', p.estado === 'integ' ? 'integ' : 'motor'); render();
          var f = $('nv-layer').querySelector('.nv-hot'); if (f) f.focus();
        }, text: 'Objetos desta sala' }));
      }
      painelLateral(s, hud);
      var n = abertas().length;
      if (n > 1) {
        if (!modoProp) {
          hud.appendChild(el('div', { class: 'nv-box nv-box-rooms', style: box(40, 610, 1160, 290) }, [el('h4', { text: 'Outras salas · sem gastar minutos' }), el('p', { class: 'nv-dim', text: 'Alt + ↑/↓: rolar salas' }), listaSalas()]));
        } else {
          var bt = el('button', { type: 'button', 'aria-expanded': st.listOpen ? 'true' : 'false', onclick: function () { st.listOpen = !st.listOpen; render(); }, text: 'Salas do prédio (' + n + ') ' + (st.listOpen ? '▴' : '▾') });
          var kids = [bt, tag('prop')];
          if (st.listOpen) kids.push(listaSalas());
          hud.appendChild(el('div', { class: 'nv-box nv-box-rooms', style: box(230, st.listOpen ? 430 : 840, 700) + (st.listOpen ? 'max-height:40%' : 'overflow:visible;width:auto') }, kids));
        }
      }
      hud.appendChild(el('div', { class: 'nv-box nv-box-bottom', style: box(40, 930) + 'background:transparent;display:flex;gap:1.2cqw;padding:0' }, [
        el('button', { type: 'button', onclick: voltarMapa, text: 'Mapa da cidade · Esc' }),
        el('button', { type: 'button', onclick: function () { log('Encerrar o tempo livre: no jogo mostra o trajeto até a República e o resumo da semana. Fora desta demonstração.', 'sim'); }, text: 'Encerrar o tempo livre' })]));

      // Versão de celular: os mesmos controles, legíveis, abaixo do cenário.
      painelLateral(s, null, true).forEach(function (k) { below.appendChild(k); });
      if (!modoProp && objs.length) below.appendChild(el('p', null, [el('button', { type: 'button', onclick: function () { st.inspect = true; log('Abriu “Objetos desta sala”.', p.estado === 'integ' ? 'integ' : 'motor'); render(); }, text: 'Objetos desta sala' })]));
      if (n > 1) { below.appendChild(el('h4', { text: modoProp ? 'Salas do prédio' : 'Outras salas · sem gastar minutos' })); below.appendChild(listaSalas(true)); }
      below.appendChild(el('p', null, [el('button', { type: 'button', onclick: voltarMapa, text: 'Mapa da cidade' })]));
    }

    var aviso = bg.kind === 'falta' ? ' · △ sem fundo de ' + st.period + ': o motor repete outro período' : bg.kind === 'escurecida' ? ' · noite: mesmo arquivo escurecido pelo motor (filtro aproximado aqui)' : '';
    $('nv-stamp').textContent = (modoProp ? 'Vista com a proposta · ' : 'Como o jogo mostra · ') + 'fundo real, objetos nas coordenadas dos dados' + aviso;
    syncButtons();
  }
  function voltarMapa() { log('Voltar ao mapa (botão, Esc, Backspace ou clique direito): no jogo abre im_mapa no mesmo bloco de tempo. Esta página não reproduz o mapa.', 'sim'); }

  // ---------- controles ----------
  function seg(id, itens, chave, ao) {
    var c = $(id); c.textContent = '';
    itens.forEach(function (it) {
      c.appendChild(el('button', { type: 'button', 'data-k': chave, 'data-v': it[0], onclick: function () { ao(it[0]); } }, [it[1]]));
    });
  }
  function syncButtons() {
    document.querySelectorAll('.nv-seg button[data-k]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(st[b.getAttribute('data-k')]) === b.getAttribute('data-v') ? 'true' : 'false');
    });
  }
  function semanas() {
    var w = $('nv-week'); w.textContent = '';
    P().semanas.forEach(function (n) { w.appendChild(el('option', { value: n, selected: n === st.week, text: 'Semana ' + n })); });
    var p = P(); $('nv-flag-wrap').hidden = !p.flag; $('nv-flag-label').textContent = p.flag || ''; $('nv-flag').checked = st.flag;
  }

  function init() {
    seg('nv-building-buttons', [['torre', 'Torre Vértice'], ['saude', 'Prédio da equipe'], ['galeria', 'Galeria Estação']], 'b', function (v) {
      st.b = v; st.room = P().inicio; st.week = P().semanas[P().abreLugar ? 1 : 0]; st.inspect = false; st.sel = null; st.flag = false; st.listOpen = false;
      semanas(); log('Abriu ' + P().nome + ' (' + P().rota + ').', P().estado); render(true);
    });
    seg('nv-period-buttons', [['manha', 'Manhã'], ['tarde', 'Tarde'], ['noite', 'Noite (18h+)']], 'period', function (v) {
      st.period = v; var k = sala(st.room).bg[v].kind;
      log('Relógio em ' + v + '. ' + (k === 'falta' ? 'Esta sala não tem fundo próprio para o período: o motor repete outro.' : k === 'unico' ? 'Sala com fundo único.' : k === 'escurecida' ? 'Sala de favor: o motor escurece o mesmo fundo (TintMatrix + BrightnessMatrix).' : 'O motor troca o fundo pela variante do período.'), k === 'escurecida' ? 'integ' : 'motor');
      render();
    });
    seg('nv-mode-buttons', [['motor', 'Como o jogo mostra'], ['prop', 'Com a proposta']], 'mode', function (v) {
      st.mode = v; st.inspect = false; st.sel = null; st.listOpen = false; render();
    });
    $('nv-week').addEventListener('change', function (e) { st.week = +e.target.value; st.inspect = false; log('Semana ' + st.week + ': salas e agenda recalculadas.', 'motor'); render(); });
    $('nv-flag').addEventListener('change', function (e) { st.flag = e.target.checked; render(); });
    $('nv-log-clear').addEventListener('click', function () { $('nv-log').textContent = ''; });
    $('nv-stage').closest('.nv-stage-wrap').addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      if (st.inspect) { e.preventDefault(); fecharInspecao(); }
      else if (st.listOpen) { st.listOpen = false; render(); }
      else { e.preventDefault(); voltarMapa(); }
    });
    semanas(); render(true);
    tabelaPeriodos(); gradeObjetos();
  }

  // ---------- tabelas geradas dos mesmos dados ----------
  function tabelaPeriodos() {
    var t = $('nv-period-table');
    var head = el('thead', null, [el('tr', null, [el('th', { scope: 'col', text: 'Sala' }), el('th', { scope: 'col', text: 'Manhã' }), el('th', { scope: 'col', text: 'Tarde' }), el('th', { scope: 'col', text: 'Noite (18h–6h)' })])]);
    var body = el('tbody');
    var vistos = {};
    ['torre', 'saude', 'galeria'].forEach(function (k) {
      PREDIOS[k].salas.forEach(function (s) {
        var chave = s.bg.manha.src + s.bg.noite.src;
        if (vistos[chave]) return; vistos[chave] = true;
        var tr = el('tr', null, [el('th', { scope: 'row' }, [s.nome, el('br'), el('small', { text: PREDIOS[k].nome })])]);
        ['manha', 'tarde', 'noite'].forEach(function (per) {
          var b = s.bg[per];
          var nota = b.kind === 'falta' ? 'repete outro período' : b.kind === 'unico' ? 'fundo único' : b.kind === 'escurecida' ? 'mesmo arquivo escurecido' : 'variante própria';
          tr.appendChild(el('td', { class: b.kind === 'falta' ? 'is-fallback' : '' }, [el('img', { src: b.src, alt: s.nome + ', ' + per, loading: 'lazy', class: b.kind === 'escurecida' ? 'is-escurecida' : null }), el('small', { text: nota })]));
        });
        body.appendChild(tr);
      });
    });
    t.appendChild(head); t.appendChild(body);
  }

  function gradeObjetos() {
    var g = $('nv-object-grid');
    var lista = [
      ['Prancheta de demonstração', 'evolucao/interiores/saude_prancheta.png', 'Ambulatório (Saúde), após observar', 'motor'],
      ['Pasta da entrevista', 'evolucao/interiores/trocado_pasta_recibo.png', 'Sala de vidro (Startup), após estudar', 'motor'],
      ['Terminal de demonstração', 'evolucao/interiores/farol_terminal.png', 'Central (Corporativo), após observar', 'motor'],
      ['Seu bloco de notas', 'evolucao/objetos/bloco_de_notas.png', 'Ambulatório, sala de vidro, central, quarto, sala de estudo, café', 'motor'],
      ['Sua garrafinha', 'evolucao/objetos/garrafinha.png', 'Ambulatório, central, quarto, sala de estudo, café, casa de Joice', 'motor'],
      ['Sua caneta', 'evolucao/objetos/caneta.png', 'Sala de vidro, café (empréstimo só com o mentor presente)', 'motor'],
      ['Mural da faculdade', 'evolucao/interiores/saude_prancheta.png', 'Sala de estudo da faculdade', 'motor'],
      ['Caderno de esboços de Joice', 'evolucao/joice/caderno_colecao.png', 'Casa de Joice, com convite e Joice presente', 'motor'],
      ['Referências de cores', 'evolucao/joice/amostras_tecido.png', 'Casa de Joice', 'motor'],
      ['Expositor das gravuras de Nara', 'favores/objetos/nara_expositor.png', 'Galeria · corredor', 'integ'],
      ['Placa da abertura', 'favores/objetos/nara_placa_tema.png', 'Galeria · corredor, depois do portfólio', 'integ'],
      ['Luminária reservada', 'favores/objetos/sergio_luminaria.png', 'Galeria · balcão', 'integ'],
      ['Caixa de costura', 'favores/objetos/sergio_caixa.png', 'Galeria · balcão', 'integ'],
      ['Vaso reparado', 'favores/objetos/sergio_vaso.png', 'Galeria · balcão', 'integ'],
      ['Banco de apoio', 'favores/objetos/academia_banco.png', 'Academia · recepção', 'integ'],
      ['Peça de Joice', 'favores/objetos/peca_cadeira_original.png', 'Mercado · ateliê, com o concurso aceito', 'integ'],
      ['Envelope da montadora', 'favores/objetos/cine_envelope.png', 'Cineclube · foyer, com o favor aceito', 'integ'],
      ['Tigela de água', 'favores/objetos/bento_tigela.png', 'Centro Pontes · sala comunitária', 'integ'],
      ['Panela funda', 'favores/objetos/jantar_panela_funda.png', 'República · cozinha', 'integ'],
      ['Luminária de Nair', 'favores/objetos/feira_luminaria.png', 'Praça, com a feira aceita', 'integ']
    ];
    lista.forEach(function (o) {
      g.appendChild(el('div', { class: 'nv-object' }, [el('img', { src: IMG + o[1], alt: '', loading: 'lazy' }), el('div', null, [el('strong', { text: o[0] }), el('span', { text: o[2] }), tag(o[3])])]));
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
