(() => {
  'use strict';
  if(location.hash&&!['#lugares','#place-detail'].includes(location.hash)){
    location.replace('_deprecated/integral-antes-localidades-2026-11-12.html'+location.hash);return;
  }
  const $ = id => document.getElementById(id), D = window.RW_LOCALITIES;
  if (!D) { $('place-title').textContent='Não foi possível carregar o acervo'; $('locality-count').textContent='Recarregue a página ou abra a matriz de uso.'; return; }
  const esc = v => String(v ?? '').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const nice = a => a.family || a.path.split('/').pop().replace(/\.[^.]+$/,'').replaceAll('_',' ');
  const current = D.assets.filter(a=>!a.archived&&!a.path.includes('/_deprecated/'));
  const places=[...D.places,{id:'sem-localidade',nome:'Compartilhados / sem vínculo',bairro:'Acervo transversal'}];
  let params=new URLSearchParams(location.search),selected=params.get('lugar')||'republica',limit=24,opener=null;
  if(!places.some(p=>p.id===selected))selected='republica';
  $('locality-search').value=params.get('busca')||'';
  for(const kind of [...new Set(current.map(a=>a.kind))].sort())$('locality-kind').add(new Option(kind,kind));
  $('locality-kind').value=params.get('tipo')||''; $('locality-time').value=params.get('horario')||'';
  const localAssets=id=>current.filter(a=>id==='sem-localidade'?!a.localities.length:a.localities.includes(id));
  function save(){ const p=new URLSearchParams(); p.set('lugar',selected);for(const [id,key] of [['locality-search','busca'],['locality-kind','tipo'],['locality-time','horario']])if($(id).value)p.set(key,$(id).value);history.replaceState(null,'','?'+p.toString()); }
  function render(){
    save();const place=places.find(p=>p.id===selected);
    $('place-list').innerHTML=places.map(p=>`<button type="button" data-locality="${esc(p.id)}" aria-pressed="${p.id===selected}">${current.some(a=>a.path===`game/images/mapa/lugares/${p.id}.png`)?`<img src="../../game/images/mapa/lugares/${esc(p.id)}.png" alt="">`:''}<span><strong>${esc(p.nome)}</strong><small>${localAssets(p.id).length} imagens</small></span></button>`).join('');
    $('place-title').textContent=place.nome;$('place-district').textContent=place.bairro.replaceAll('_',' ');
    const q=$('locality-search').value.trim().toLocaleLowerCase('pt-BR'),kind=$('locality-kind').value,time=$('locality-time').value;
    const order={'fachada':0,'cenário':1,'objeto':2,'personagem':3,'CG':4,'transição':5,'mapa':6};
    const rows=localAssets(selected).filter(a=>(!kind||a.kind===kind)&&(!q||[a.path,a.family,...a.aliases].join(' ').toLocaleLowerCase('pt-BR').includes(q))&&(!time||(time==='manha'?/_(manha|dia)(_|\.)/:new RegExp('_'+time+'(_|\\.)')).test(a.path))).sort((a,b)=>(order[a.kind]??9)-(order[b.kind]??9)||a.path.localeCompare(b.path));
    $('locality-count').textContent=`${rows.length} imagens · ${Math.min(limit,rows.length)} exibidas`;
    $('locality-grid').innerHTML=rows.length?rows.slice(0,limit).map(a=>`<button type="button" class="locality-card" data-image="${esc(a.path)}"><img loading="lazy" src="../../${esc(a.path)}" alt="${esc(nice(a))}"><span class="copy"><strong>${esc(nice(a))}</strong><small>${esc(a.kind)} · ${esc(a.path.split('/').pop())}</small></span></button>`).join(''):'<div class="locality-empty"><h3>Nenhuma imagem com esses filtros</h3><p>Limpe os filtros ou escolha outra localidade.</p></div>';
    $('locality-more').hidden=rows.length<=limit;
  }
  $('place-list').addEventListener('click',e=>{const b=e.target.closest('[data-locality]');if(!b)return;selected=b.dataset.locality;limit=24;render();$('place-list').querySelector(`[data-locality="${selected}"]`).focus();});
  $('locality-filters').addEventListener('submit',e=>e.preventDefault());
  for(const id of ['locality-search','locality-kind','locality-time'])$(id).addEventListener(id==='locality-search'?'input':'change',()=>{limit=24;render();});
  $('locality-clear').addEventListener('click',()=>{for(const id of ['locality-search','locality-kind','locality-time'])$(id).value='';limit=24;render();$('locality-search').focus();});
  $('locality-more').addEventListener('click',()=>{limit+=24;render();});
  $('locality-grid').addEventListener('click',e=>{const b=e.target.closest('[data-image]');if(!b)return;const a=current.find(a=>a.path===b.dataset.image);opener=b;
    $('lightbox-title').textContent=nice(a);$('lightbox-image').src='../../'+a.path;$('lightbox-image').alt=nice(a);$('lightbox-original').href='../../'+a.path;
    $('lightbox-info').innerHTML=`<p>${esc(a.use_status || a.reach)}</p><p>${esc(a.period)}</p><p>${esc(a.decision)}</p><details><summary>Arquivo e vínculos de uso</summary><p>${esc(a.path)}</p><p class="hash">SHA-256: ${esc(a.sha256)}</p>${a.dynamic.map(d=>`<p><a href="../../${esc(d.source)}">${esc(d.selector)}</a>: ${esc(d.reach)}</p>`).join('')}${a.references.slice(0,20).map(r=>`<p><a href="../../${esc(r.path)}">${esc(r.path)}:${r.line}</a> · ${esc(r.scope)}</p>`).join('')}</details>`;
    $('locality-lightbox').showModal();$('lightbox-close').focus();
  });
  $('lightbox-close').addEventListener('click',()=>$('locality-lightbox').close());
  $('locality-lightbox').addEventListener('close',()=>opener?.focus());
  $('locality-grid').addEventListener('error',e=>{if(e.target.tagName==='IMG'){e.target.alt='Imagem indisponível — consulte o arquivo original';}},true);
  render();
})();
