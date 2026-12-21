(() => {
  const dados = window.INTERACOES_CATALOGO || [];
  const grid = document.querySelector('#interaction-cards');
  const index = document.querySelector('#catalog-index');
  const busca = document.querySelector('#interaction-search');
  const familia = document.querySelector('#family-filter');
  const rota = document.querySelector('#route-filter');
  const contador = document.querySelector('#result-count');
  const slug = texto => texto.toLocaleLowerCase('pt-BR').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text !== undefined) n.textContent = text; return n; };

  [...new Set(dados.map(d => d.family))].sort().forEach(v => familia.add(new Option(v, v)));
  [...new Set(dados.flatMap(d => d.routes))].sort().forEach(v => rota.add(new Option(v, v)));

  const viewer = document.createElement('dialog');
  viewer.id = 'image-viewer';
  viewer.setAttribute('aria-label', 'Captura ampliada');
  viewer.innerHTML = '<form method="dialog"><button aria-label="Fechar captura">Fechar ×</button></form><img alt=""><p></p>';
  document.body.append(viewer);
  viewer.addEventListener('click', e => { if (e.target === viewer) viewer.close(); });

  function figura(s, cls) {
    const fig = el('figure', cls), b = document.createElement('button'), img = document.createElement('img');
    b.type = 'button'; b.setAttribute('aria-label', `Ampliar: ${s.caption}`);
    img.src = s.src; img.alt = s.alt; img.loading = 'lazy'; img.decoding = 'async'; b.append(img);
    b.addEventListener('click', () => { const big = viewer.querySelector('img'); big.src = s.src; big.alt = s.alt; viewer.querySelector('p').textContent = s.caption; viewer.showModal(); viewer.querySelector('button').focus(); });
    fig.append(b, el('figcaption', '', s.caption));
    return fig;
  }

  function render() {
    const q = busca.value.trim().toLocaleLowerCase('pt-BR');
    const filtrados = dados.filter(d => {
      const texto = [d.title, d.family, d.action, d.access, d.routes.join(' ')].join(' ').toLocaleLowerCase('pt-BR');
      return (!q || texto.includes(q)) && (!familia.value || d.family === familia.value) && (!rota.value || d.routes.includes(rota.value));
    });
    grid.replaceChildren(); index.replaceChildren();
    filtrados.forEach(d => {
      const capa = d.shots?.[d.cover || 0];
      const a = el('a'); a.href = `#${d.id}`;
      if (capa) { const mini = document.createElement('img'); mini.src = capa.src; mini.alt = ''; mini.loading = 'lazy'; a.append(mini); }
      a.append(el('span', '', d.title)); index.append(a);
      const card = el('article', 'interaction-card'); card.id = d.id; card.dataset.status = d.status;
      if (capa) card.append(figura(capa, 'card-lead'));
      const top = el('div', 'card-top'); top.append(el('h2', '', d.title));
      const badge = el('span', 'state-badge', ({capturado:'Captura do motor',documentado:'Guia vinculado',pendente:'Pendente'})[d.status] || d.status); top.append(badge); card.append(top);
      card.append(el('p', 'card-meta', `${d.family} · ${d.routes.join(' / ')} · ${d.access}`));
      const facts = el('dl', 'card-facts');
      [['O que faz',d.action],['Controles',d.controls],['Efeito',d.effects],['Ajuda e confirmação',d.help],['Retorno',d.exit],['Variações e limites',d.variants]].forEach(([k,v]) => { facts.append(el('dt','',k), el('dd','',v)); });
      card.append(facts);
      if (d.shots?.length) {
        const gallery = el('div','gallery');
        d.shots.filter(s => s !== capa).forEach(s => gallery.append(figura(s)));
        if (gallery.childElementCount) card.append(gallery);
      } else card.append(el('p','no-capture', d.status==='pendente' ? 'Captura aguardando a integração; a tela final ainda não foi observada.' : (d.capture_pending || 'Sem captura permanente nesta rodada; consulte a documentação e a fonte do motor.')));
      const links=el('div','card-links'); d.links.forEach(([label,href]) => { const l=el('a','',`${label} ↗`); l.href=href; links.append(l); }); card.append(links);
      grid.append(card);
    });
    contador.textContent = `${filtrados.length} de ${dados.length} interações exibidas.`;
  }
  [busca,familia,rota].forEach(n => n.addEventListener(n===busca?'input':'change', render));
  render();
})();
