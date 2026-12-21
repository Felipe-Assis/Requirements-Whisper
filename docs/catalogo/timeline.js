/* Consulta editorial: os ramos não executam escolhas nem simulam uma partida. */
(() => {
  'use strict';
  const root = document.getElementById('linha-do-tempo');
  if (!root) return;
  const data = window.RW_TIMELINE;
  const target = document.getElementById('timeline-weeks');
  const status = document.getElementById('timeline-status');
  if (!data) {
    status.textContent = 'Não foi possível carregar a linha do tempo. Consulte os roteiros em Markdown.';
    return;
  }
  const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const source = path => '../../' + path;
  const params = new URLSearchParams(location.search);
  let route = Object.hasOwn(data.routes, params.get('rota')) ? params.get('rota') : 'saude';
  const visible = kind => document.getElementById('timeline-' + kind).checked;
  const tag = (label, kind = '') => `<span class="timeline-tag ${esc(kind)}">${esc(label)}</span>`;
  const links = rows => `<div class="source-links">${rows.map(([url, text]) => `<a href="${esc(url)}">${esc(text)}</a>`).join('')}</div>`;
  const favorItems = favor => (favor.items || []).length ? `<details class="timeline-items"><summary>Itens e artefatos possíveis neste arco</summary><ul>${favor.items.map(item => `<li>${esc(item.name)} · ${esc({ proprio: 'posse própria', emprestimo: 'empréstimo', documento: 'documento', transferencia: 'transferência', consumivel: 'consumível' }[item.type] || item.type)}</li>`).join('')}</ul><p>A relação é do arco inteiro, não uma entrega automática desta etapa. Escolha, consentimento, posse e devolução definem o que fica na partida.</p></details>` : '';
  const fork = branch => `<div class="timeline-fork"><p class="timeline-decision">${esc(branch.question)}</p><div class="timeline-branches">${branch.options.map(option => `<div class="timeline-branch"><strong>${esc(option.title)}</strong><p>${esc(option.effect)}</p>${option.source ? links([[source(option.source), 'Cena deste ramo']]) : ''}</div>`).join('')}</div><p class="timeline-rejoin">${esc(branch.after)}</p></div>`;
  /* Miniaturas do guia visual (docs/catalogo/guia.html) */
  const sceneId = path => { const file = path.split('/').pop().replace('.rpy', ''); return file === 'scene_1_quarto' ? 'abertura-' + file : route + '-' + file.replace('18_2_codificacao_final', '18_codificacao_implementacao'); };
  const sceneTitle = scene => { const title = scene.title.split(' — ').pop(); return title[0].toUpperCase() + title.slice(1); };
  const scenePhoto = scene => `<a class="timeline-photo" href="guia.html#${sceneId(scene.source)}"><img src="guia/cenas/${sceneId(scene.source)}-2.webp" alt="Ver no guia visual: ${esc(sceneTitle(scene))}" loading="lazy"></a>`;
  const joiceArt = { 1: 'j6_campus', 2: 'j7_casual_preto', 5: 'j8_chuva', 6: 'j9_casa', 7: 'j10_praia', 8: 'j5_casa' };
  const sceneCard = (scene, branches, routeDoc) => `<li class="timeline-scene">${scenePhoto(scene)}${tag('Cena da campanha')}<strong>${esc(sceneTitle(scene))}</strong><details><summary>O que acontece e onde consultar</summary><p>${esc(scene.text)}</p>${links([[source(scene.source), 'Roteiro-fonte'], [routeDoc, 'Ficha da campanha']])}</details>${branches.filter(branch => branch.scene === scene.source).map(fork).join('')}</li>`;
  function render() {
    const current = data.routes[route];
    for (const button of root.querySelectorAll('[data-timeline-route]')) button.setAttribute('aria-pressed', String(button.dataset.timelineRoute === route));
    const query = new URLSearchParams(location.search);
    query.set('rota', route);
    history.replaceState(null, '', '?' + query.toString() + location.hash);
    document.getElementById('timeline-route-name').textContent = current.title;
    target.innerHTML = Array.from({ length: 8 }, (_, index) => {
      const week = index + 1;
      const scenes = current.scenes.filter(scene => scene.week === week && !scene.conditional);
      const branches = current.branches.filter(branch => branch.week === week);
      const favors = data.favors.flatMap(favor => favor.steps.filter(step => step.first <= week && step.last >= week).map(step => ({ favor, step })));
      const joice = data.joice[index];
      const events = current.events.filter(event => event.week === week);
      const companion = visible('joice') ? `<article class="timeline-event timeline-companion">${tag('Joice', 'companion')}${joiceArt[week] ? `<a class="timeline-photo" href="guia.html#joice"><img src="guia/cgs/${joiceArt[week]}.webp" alt="Ver Joice no guia visual" loading="lazy"></a>` : ''}<h5>${esc(joice.title)}</h5><p>${esc(joice.text)}</p>${links([['../roteiros/joice.md', 'Arco e condições'], [source('game/story/joice.rpy'), 'Fonte dos encontros']])}</article>` : '';
      const resources = visible('resources') ? events.map(event => `<article class="timeline-event">${tag(event.kind, 'resource')}<h5>${esc(event.title)}</h5><p>${esc(event.text)}</p>${links(event.links)}</article>`).join('') : '';
      const favorCards = visible('favors') && favors.length ? `<details class="timeline-favors"><summary>${favors.length} etapas de favor com janela nominal nesta semana</summary><p class="timeline-condition">As etapas abaixo são possibilidades condicionadas. Uma etapa não fica elegível só por estar na janela; ordem, escolha, presença, tempo e energia continuam valendo.</p>${favors.map(({ favor, step }) => `<article class="timeline-event">${tag((step.extra ? 'Extra · ' : '') + (step.first === step.last ? 'Só semana ' + week : 'Janela ' + step.first + '–' + step.last), 'window')}<h5>${esc(favor.title)}</h5><p><strong>${esc(step.title)}</strong> · ${step.minutes} min base · energia ${step.energy > 0 ? '+' : ''}${step.energy}</p><p class="timeline-condition">${esc(favor.condition)}</p>${favorItems(favor)}${links([[favor.doc, 'Ficha e ramos'], [source(step.extra ? 'game/data/favores_mundo.rpy' : 'game/data/favores_historias.rpy'), 'Janela e custo']])}</article>`).join('')}</details>` : '';
      return `<li id="timeline-week-${week}" class="timeline-week"><div class="timeline-week-label"><span>Semana</span><strong>${week}</strong></div><div class="timeline-week-body"><div class="timeline-campaign"><h4>${esc(current.weeks[index])}</h4><ol class="timeline-scenes">${scenes.map(scene => sceneCard(scene, branches, current.doc)).join('')}</ol><p class="timeline-budget"><strong>Onde o intervalo entra:</strong> ${esc(current.slots[index])}<br><strong>Orçamento:</strong> ${esc(current.budgets[index])}</p></div><aside class="timeline-parallel" aria-label="Possibilidades opcionais da semana ${week}">${companion}${resources}${favorCards}${!companion && !resources && !favorCards ? '<p class="timeline-condition">Camadas opcionais ocultas pelos filtros.</p>' : ''}</aside></div></li>`;
    }).join('');
    status.textContent = current.title + ': oito semanas. Marcadores opcionais mostram janelas e condições; não compõem uma agenda executável.';
  }
  root.addEventListener('click', event => {
    const button = event.target.closest('[data-timeline-route]');
    if (!button) return;
    route = button.dataset.timelineRoute;
    render();
  });
  for (const input of root.querySelectorAll('input[type="checkbox"]')) input.addEventListener('change', render);
  render();
})();
