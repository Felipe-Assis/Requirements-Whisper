/* Documento de revisão: imagens existentes e propostas, sem alterar o jogo. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const data = window.RW_BG_REVIEW;
  if (!data || !Array.isArray(data.scenes) || !Array.isArray(data.references)) {
    $('result-count').textContent = 'As fichas locais não carregaram. Confira cenarios-direcao-arte-data.js ao lado deste HTML. Os pareceres continuam disponíveis em Fontes e limites.';
    return;
  }
  const node = (tag, text, cls) => {
    const e = document.createElement(tag);
    if (text != null) e.textContent = text;
    if (cls) e.className = cls;
    return e;
  };
  const assetUrl = path => '../../' + path.split('/').map(encodeURIComponent).join('/');
  if ($('coverage-body') && data.coverage) {
    const link = (path, label) => {
      const a = node('a', label || path);
      a.href = assetUrl(path);
      return a;
    };
    data.coverage.forEach(item => {
      const row = node('tr');
      const identity = node('th');
      identity.scope = 'row';
      identity.append(node('strong', item.id), node('p', item.locality), link(item.file), node('br'), link(item.before, 'Antes / referência'));
      const state = node('td', item.decision + ' · ' + item.status);
      if (item.feedbackStatus) state.append(node('p', item.feedbackStatus));
      const evidence = node('td');
      const details = node('details');
      details.append(node('summary', item.deliveries.length + ' entregas vinculadas'));
      item.deliveries.forEach(path => details.append(link(path), node('br')));
      evidence.append(details);
      item.evidence.forEach(path => evidence.append(link(path, path.split('/').pop()), node('br')));
      const consumers = node('td');
      item.consumers.slice(0, 4).forEach(use => consumers.append(link(use.path, use.path + ':' + use.line), node('br')));
      consumers.append(node('p', item.consumers.length ? 'Ocorrências completas na matriz JSON; declaração não prova alcance.' : 'Nenhum consumidor exato no rastreio estático.'));
      const pending = node('td');
      pending.append(node('p', item.pending), node('p', 'Owner: ' + item.owner));
      row.append(identity, state, evidence, consumers, pending);
      $('coverage-body').append(row);
    });
  }
  const describeAsset = path => {
    const info = data.assets && data.assets[path];
    return info ? info.width + ' × ' + info.height + ' · SHA-256 ' + info.sha256.slice(0, 12) : '';
  };
  const dialog = $('image-dialog');
  let opener = null;

  function picture(path, title) {
    const button = node('button', null, 'image-button');
    button.type = 'button';
    button.setAttribute('aria-label', 'Ampliar: ' + title);
    const img = node('img');
    img.src = assetUrl(path);
    img.alt = title + ' — arquivo existente';
    img.loading = 'lazy';
    img.decoding = 'async';
    const hint = node('span', 'Ampliar');
    button.append(img, hint);
    img.addEventListener('error', () => {
      button.classList.add('is-missing');
      hint.textContent = 'Arquivo indisponível · conferir caminho';
      button.setAttribute('aria-label', 'Conferir caminho indisponível: ' + title);
    });
    button.addEventListener('click', () => {
      opener = button;
      $('image-dialog-title').textContent = title;
      $('dialog-image').src = assetUrl(path);
      $('dialog-image').alt = img.alt;
      $('dialog-caption').textContent = path + (describeAsset(path) ? ' · ' + describeAsset(path) : '');
      $('dialog-original').href = assetUrl(path);
      dialog.showModal();
      document.body.classList.add('modal-open');
    });
    return button;
  }
  $('close-image').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
  dialog.addEventListener('close', () => {
    document.body.classList.remove('modal-open');
    if (opener) opener.focus({ preventScroll: true });
  });

  data.references.forEach(ref => {
    const fig = node('figure', null, 'ref-card');
    const caption = node('figcaption');
    caption.append(node('h3', ref.title), node('p', ref.quality), node('div', ref.path, 'path'), node('div', describeAsset(ref.path), 'path'));
    fig.append(picture(ref.path, ref.title), caption);
    $('reference-grid').append(fig);
  });

  function listGroup(title, entries) {
    const group = node('div', null, 'module-group');
    group.append(node('h4', title));
    const list = node('ul');
    entries.forEach(entry => list.append(node('li', entry)));
    group.append(list);
    return group;
  }

  if (data.newPlaces && $('new-place-details')) {
    data.newPlaces.forEach(place => {
      const article = node('article', null, 'new-module');
      article.id = 'proposta-' + place.id;
      const heading = node('header', null, 'module-heading');
      heading.append(node('p', place.scope, 'eyebrow'), node('h3', place.title), node('p', place.summary, 'module-lead'));
      const existing = node('div', null, 'existing-context');
      existing.append(node('strong', 'O que já existe: '), document.createTextNode(place.existing));
      const flow = node('ol', null, 'story-flow');
      flow.setAttribute('aria-label', 'Sequência proposta de ' + place.title);
      place.flow.forEach(step => {
        const item = node('li');
        item.append(node('span', step.status, 'label'), node('h4', step.title), node('p', step.text));
        flow.append(item);
      });
      const groups = node('div', null, 'module-grid');
      groups.append(listGroup('Atividades e escolhas propostas', place.activities), listGroup('Composição, objetos e planos', place.composition), listGroup('Acesso e tempo propostos', place.access), listGroup('Revisitas e mudanças do mundo', place.revisits));
      const wrap = node('div', null, 'table-scroll module-routes');
      const table = node('table');
      table.append(node('caption', 'Integração proposta por rota — não implementada'));
      const head = node('thead');
      const headRow = node('tr');
      ['Rota', 'Gancho atual', 'Novo conteúdo proposto', 'Consequência e retorno'].forEach(label => headRow.append(node('th', label)));
      head.append(headRow);
      const body = node('tbody');
      place.routes.forEach(route => {
        const row = node('tr');
        row.append(node('th', route.route), node('td', route.hook), node('td', route.content), node('td', route.return));
        body.append(row);
      });
      table.append(head, body);
      wrap.append(table);
      const limit = node('p', null, 'dependency');
      limit.append(node('strong', 'Limite de integração: '), document.createTextNode(place.limit));
      article.append(heading, existing, flow, groups, wrap, limit);
      $('new-place-details').append(article);
    });
  }

  if (data.productionPlan && $('transition-plan-body')) {
    const plan = data.productionPlan;
    plan.rows.forEach(family => {
      const row = node('tr');
      row.append(node('th', family.title), node('td', family.views), node('td', family.existing), node('td', family.proposed), node('td', family.firstBatch + ' / ' + family.complete), node('td', family.uses));
      $('transition-plan-body').append(row);
    });
    $('production-total').textContent = plan.total;
    $('production-count-limit').textContent = plan.countLimit;
  }

  if (data.deliveries && $('delivery-grid')) {
    data.deliveries.forEach(item => {
      const article = node('article', null, 'audit-card');
      article.id = 'entrega-' + item.path.split('/').pop().replace(/\.png$/, '');
      article.append(node('h3', item.group + ' · ' + item.title), node('p', 'Gerado · Revisado pelo produtor · ' + item.runtimeStatus, 'status-note'));
      const comparison = node('div', null, 'comparison');
      const images = item.before ? [[item.before, 'Antes · original preservado'], [item.path, 'Depois · resultado revisado']] : [[item.path, 'Nova vista ou variante · sem substituição neste caminho']];
      if (!item.before) comparison.style.gridTemplateColumns = '1fr';
      images.forEach(([path, label]) => {
        const fig = node('figure');
        const caption = node('figcaption');
        caption.append(node('strong', label), node('div', path, 'path'), node('div', describeAsset(path), 'path'));
        fig.append(picture(path, item.title + ' · ' + label), caption);
        comparison.append(fig);
      });
      const evidence = node('div', null, 'audit-body');
      if (item.userFeedback) evidence.append(node('p', item.feedbackStatus, 'status-note'), node('p', item.userFeedback));
      evidence.append(node('p', 'Parecer do produtor: ' + item.review), node('p', item.rootReview ? 'Coordenador: amostra inspecionada; materiais, profundidade e iluminação adequados. Composição no motor ainda pendente.' : 'Coordenador: sem inspeção individual confirmada nesta rodada.'));
      const link = node('a', 'Proveniência: prompt, referências, saída nativa e SHA-256 completo');
      link.href = assetUrl(item.manifest);
      evidence.append(link);
      if (item.runtimeReport) {
        const report = node('a', item.runtimeReportLabel || 'QA da primeira onda: escopo, capturas e limitações');
        report.href = assetUrl(item.runtimeReport);
        evidence.append(report);
      }
      if (item.runtimeCapture) {
        const capture = node('a', 'Captura atual no motor · diálogo ampliado (mare1)');
        capture.href = assetUrl(item.runtimeCapture);
        evidence.append(node('p', item.runtimeLimit), capture);
      }
      article.append(comparison, evidence);
      $('delivery-grid').append(article);
    });
  }

  const cards = data.scenes.map(scene => {
    const article = node('article', null, 'audit-card');
    article.id = 'cena-' + scene.id;
    const top = node('div', null, 'audit-top');
    const badges = node('div', null, 'badges');
    const priority = node('span', scene.priority + ' · ' + data.priorityLabels[scene.priority], 'badge');
    priority.dataset.priority = scene.priority;
    badges.append(priority, node('span', scene.status, 'badge'), node('span', scene.intervention, 'badge'));
    top.append(badges, node('h3', scene.title), node('p', scene.summary));

    const comparison = node('div', null, 'comparison');
    [[scene.path, scene.fileLabel || 'Arquivo existente a avaliar'], [scene.after || scene.reference, scene.after ? 'Depois · refinamento entregue; QA integrado pendente' : 'Referência de acabamento · não é uma versão nova']].forEach(([path, label]) => {
      const figure = node('figure');
      const caption = node('figcaption');
      caption.append(node('strong', label), node('div', path, 'path'), node('div', describeAsset(path), 'path'));
      figure.append(picture(path, scene.title + ' · ' + label), caption);
      comparison.append(figure);
    });
    const body = node('div', null, 'audit-body');
    [['O problema observado', scene.problems], ['A proposta', scene.proposals], ['O que preservar', scene.preserve], ['Telas, luz ou estado', scene.screen]].forEach(([title, entries]) => {
      const group = node('div');
      group.append(node('h4', title));
      const list = node('ul');
      entries.forEach(text => list.append(node('li', text)));
      group.append(list);
      body.append(group);
    });
    const bottom = node('div', null, 'audit-bottom');
    const runtime = node('p');
    runtime.append(node('strong', 'Uso atual: '), document.createTextNode(scene.runtime));
    const dependency = node('p');
    dependency.append(node('strong', 'Dependências e cuidado: '), document.createTextNode(scene.dependencies));
    bottom.append(runtime, dependency);
    if (scene.activePath) {
      const active = node('p');
      const link = node('a', 'Abrir o arquivo ativo correspondente');
      link.href = assetUrl(scene.activePath);
      link.target = '_blank';
      link.rel = 'noopener';
      active.append(link, node('span', ' · ' + scene.activePath, 'path'));
      bottom.append(active);
    }
    article.append(top, comparison, body, bottom);
    $('audit-grid').append(article);
    const corpus = [scene.title, scene.summary, scene.path, scene.reference, scene.status, scene.intervention, scene.runtime, scene.dependencies, ...scene.problems, ...scene.proposals, ...scene.preserve, ...scene.screen].join(' ');
    return { scene, article, corpus };
  });

  const normalized = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const params = new URLSearchParams(location.search);
  $('scene-search').value = params.get('q') || '';
  for (const [id, key] of [['priority-filter', 'prioridade'], ['kind-filter', 'tipo']]) {
    const value = params.get(key);
    if (value && Array.from($(id).options).some(option => option.value === value)) $(id).value = value;
  }
  function filter() {
    const query = normalized($('scene-search').value.trim());
    const priority = $('priority-filter').value;
    const kind = $('kind-filter').value;
    let count = 0;
    cards.forEach(({ scene, article, corpus }) => {
      const visible = (!query || normalized(corpus).includes(query)) && (priority === 'all' || scene.priority === priority) && (kind === 'all' || scene.kinds.includes(kind));
      article.hidden = !visible;
      if (visible) count++;
    });
    $('result-count').textContent = count + ' de ' + cards.length + ' cenários ou famílias na revisão. As prioridades orientam decisões futuras; não são notas automáticas de qualidade.';
    $('empty-result').hidden = count !== 0;
    try {
      const url = new URL(location.href);
      [['q', $('scene-search').value.trim()], ['prioridade', priority], ['tipo', kind]].forEach(([key, value]) => {
        if (value && value !== 'all') url.searchParams.set(key, value);
        else url.searchParams.delete(key);
      });
      history.replaceState(null, '', url);
    } catch (_) { /* Algumas configurações bloqueiam history em arquivo local; a consulta continua funcionando. */ }
  }
  ['scene-search', 'priority-filter', 'kind-filter'].forEach(id => $(id).addEventListener(id === 'scene-search' ? 'input' : 'change', filter));
  $('audit-filters').addEventListener('reset', () => setTimeout(filter, 0));
  filter();
})();
