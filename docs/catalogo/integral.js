/* Atlas local: consulta os dados; não executa scripts Ren'Py nem acessa saves. */
(() => {
'use strict';
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const D = window.RW_FULL_DATA, G = window.RW_FULL_GUIDE;
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const nice = v => String(v ?? '').replace(/_/g,' ').replace(/^./,c=>c.toUpperCase());
const norm = v => String(v ?? '').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const list = v => Array.isArray(v) ? v : v ? [v] : [];
const names = {saude:'Saúde',startup:'Startup',corporativo:'Corporativo',comum:'Compartilhado',compartilhada:'Compartilhada',all:'Todas'};
const cats = {background:'Cenários',sprite:'Sprites e retratos',object:'Objetos',ui:'Interface',map:'Mapa',audio:'Áudio',video:'Vídeo',other:'Outros arquivos'};
const paragraphs = v => list(v).map(t=>`<p>${esc(t)}</p>`).join('');
const bullets = v => `<ul class="bullet-list">${list(v).map(t=>`<li>${esc(typeof t==='object' ? t.description || t.title || JSON.stringify(t) : t)}</li>`).join('')}</ul>`;
const fileURL = path => '../../' + String(path).split('/').map(encodeURIComponent).join('/');
function sourceLink(s,label){
  const path=typeof s==='string'?s:s?.path || s?.source;
  if(!path)return '';
  const clean=path.split('#')[0],line=typeof s==='object'?s.line:null;
  if(['game/data/friends_data.rpy','game/scripts/mechanics/chat_screen.rpy'].includes(clean))return `<span>${esc(clean)}${line?' · linha '+line:''} (fonte local com configuração do chat)</span>`;
  return `<a href="${fileURL(clean)}">${esc(label || clean.replace(/^game\//,''))}${line?' · linha '+line:''}</a>`;
}
const sources = v => `<div class="source-links">${list(v).map(s=>sourceLink(s)).join('')}</div>`;
if(!D || !G){$('#load-state').textContent='Não foi possível carregar o atlas. Mantenha integral-data.js e integral-guide.js na mesma pasta do HTML.';return;}
$('#load-state').hidden=true;
const assets=new Map(D.assets.map(a=>[a.id,a]));
const categoryOrder=['background','sprite','object','map','ui','audio','video','other'];
const catalogAssets=[...D.assets].sort((a,b)=>categoryOrder.indexOf(a.category)-categoryOrder.indexOf(b.category)||a.path.localeCompare(b.path,'pt-BR'));
const chars=new Map(D.characters.map(c=>[c.id,c]));
const captures=list(D.captures);
const allMedia=new Map([...D.assets,...captures].map(a=>[a.id,a]));
const imageAsset = a => /\.(png|jpe?g|webp|gif|svg)$/i.test(a.path);
const refs = a => list(a.references).filter(r=>r.scope!=='test');
const filename = path => String(path).split('/').pop();
const friendlyAsset = a => a.characterIds?.length ? `${chars.get(a.characterIds[0])?.name || nice(a.characterIds[0])} · ${nice(a.variant || a.title)}` : nice(a.title || filename(a.path));
function thumb(a){return imageAsset(a)?`<img src="${esc(a.url || fileURL(a.path))}" alt="${esc(friendlyAsset(a))}" loading="lazy" decoding="async"${a.width?` width="${a.width}" height="${a.height}"`:''}>`:`<span>${a.category==='audio'?'♪ Áudio':a.category==='video'?'▶ Vídeo':'Arquivo'}</span>`;}
function assetCard(a){return `<button class="asset-card" data-asset="${esc(a.id)}"><span class="thumb">${thumb(a)}</span><span class="card-copy"><strong>${esc(friendlyAsset(a))}</strong><small>${esc(a.kind==='capture'?'Captura real do jogo':cats[a.category] || a.variantType || 'Arquivo visual')}</small><small>${esc(a.path)}</small></span></button>`;}
const assetCards = ids => list(ids).map(id=>assets.get(id)).filter(Boolean).map(assetCard).join('');
const dialog=$('#detail-dialog');let dialogOrigin=null;
function modal(html,kind){if(!dialog.open)dialogOrigin=document.activeElement;$('#detail-kind').textContent=kind;$('#detail-content').innerHTML=html;if(!dialog.open)dialog.showModal();dialog.scrollTop=0;$('#dialog-close').focus();}
$('#dialog-close').addEventListener('click',()=>dialog.close());
dialog.addEventListener('close',()=>{dialog.querySelectorAll('audio,video').forEach(a=>a.pause());if(dialogOrigin?.isConnected)dialogOrigin.focus();});
function showAsset(id){
 const a=allMedia.get(id);if(!a)return;
 let media=imageAsset(a)?`<img class="detail-image" src="${esc(a.url)}" alt="${esc(friendlyAsset(a))}">`:a.category==='audio'?`<audio controls preload="none" src="${esc(a.url)}"></audio>`:a.category==='video'?`<video controls preload="none" src="${esc(a.url)}" style="max-width:100%"></video>`:'';
 const references=list(a.references);
 modal(`<h2 id="detail-title">${esc(friendlyAsset(a))}</h2>${media}<div class="detail-meta"><p><a href="${esc(a.url)}" target="_blank" rel="noopener">Abrir arquivo original ↗</a></p><p><code>${esc(a.path)}</code></p>${a.kind==='capture'?'<p>Captura real obtida na validação da integração. Não representa todas as escolhas possíveis.</p>':`<p>${a.width?`${a.width} × ${a.height} px · `:''}${(a.bytes/1024).toLocaleString('pt-BR',{maximumFractionDigits:1})} KB · ${esc(a.variantType || 'arquivo')}</p><p><strong>Aliases:</strong> ${esc(list(a.aliases).map(x=>typeof x==='string'?x:x.id).join(', ') || 'Nenhum alias localizado.')}</p><p class="hash">SHA-256: ${esc(a.sha256)}</p><p>${references.length?`${references.length} referências estáticas encontradas. Isso inclui declarações; não é uma garantia de que a imagem aparece em toda partida.`:'Nenhuma referência estática localizada. Caminhos montados em tempo de execução podem não ser detectados.'}</p>`}</div>${references.length?`<details><summary>Examinar todas as referências (${references.length})</summary><div class="table-wrap"><table class="source-table"><thead><tr><th>Fonte</th><th>Contexto</th></tr></thead><tbody>${references.map(r=>`<tr><td>${sourceLink(r)}</td><td><code>${esc(r.context)}</code></td></tr>`).join('')}</tbody></table></div></details>`:''}`,'ARQUIVO · '+(a.kind==='capture'?'CAPTURA':(cats[a.category] || 'ACERVO')).toUpperCase());
}
document.addEventListener('click',e=>{const a=e.target.closest('[data-asset]');if(a)showAsset(a.dataset.asset);const c=e.target.closest('[data-character]');if(c)showCharacter(c.dataset.character);});

$('#edition-source').textContent=`Código do jogo ${D.meta.sourceRevision.slice(0,7)} · consulta offline`;
$('#overview').innerHTML=`<div class="columns"><div><h3>O ponto de partida</h3>${paragraphs(G.overview.opening)}</div><div><h3>O ritmo da jornada</h3>${paragraphs(G.overview.loop)}</div></div><details><summary>Progresso, duração e limites desta edição</summary>${paragraphs(G.overview.progress)}${paragraphs(G.overview.duration)}${bullets(G.overview.limitations)}</details>`;
$('#overview-stats').innerHTML=[['rotas',G.routes.length],['personagens',D.characters.length],['lugares',D.maps.locations.length],['arquivos de mídia',D.assets.length],['arquivos de roteiro',D.scenes.length]].map(([k,v])=>`<div><dd>${v}</dd><dt>${k}</dt></div>`).join('');
let routeId=G.routes[0].id;
function renderRoute(){
 $('#route-tabs').innerHTML=G.routes.map(r=>`<button data-route="${esc(r.id)}" aria-pressed="${r.id===routeId}">${esc(r.name)}</button>`).join('');
 const r=G.routes.find(r=>r.id===routeId);
 $('#route-story').innerHTML=`<div class="route-banner"><p class="eyebrow">${esc(r.name)}</p><h3>${esc(r.project)}</h3>${paragraphs(r.summary)}</div><ol class="timeline">${r.arc.map(a=>`<li><h4>${esc(a.title)}</h4>${paragraphs(a.description)}${sources(a.source)}</li>`).join('')}</ol><div class="columns"><div><h3>Escolhas que importam</h3>${bullets(r.choices)}</div><div><h3>Aprender ao resolver</h3>${bullets(r.learning)}</div></div><details><summary>Equipe e relações desta rota</summary>${bullets(r.people)}</details><details><summary>Finais e condições · contém spoilers</summary>${bullets(r.endings)}${sources(r.sources)}</details>`;
}
$('#route-tabs').addEventListener('click',e=>{const b=e.target.closest('[data-route]');if(b){routeId=b.dataset.route;renderRoute();$(`[data-route="${routeId}"]`).focus();}});renderRoute();

// A agenda é consultada, não simulada: flags de um save não são inferidas.
let selectedPlace='predio_projeto';
const M=D.maps;
$('#map-week').innerHTML=Array.from({length:8},(_,i)=>`<option value="${i+1}">${i+1}</option>`).join('');
$('#city-markers').innerHTML=M.locations.map(p=>`<button class="city-marker" data-place="${esc(p.id)}" style="left:${p.ancora[0]/25.6}%;top:${p.ancora[1]/14.4}%;width:${p.largura/25.6}%" aria-label="Explorar ${esc(p.nome)}" aria-pressed="false"><img src="${fileURL('game/images/mapa/lugares/'+p.id+'.png')}" alt=""></button>`).join('');
$('#place-picker').innerHTML=M.locations.map(p=>`<button data-place="${esc(p.id)}" aria-pressed="false">${esc(p.nome)}</button>`).join('');
function renderMap(){
 const period=$('#map-period').value;
 $('#city-map > img').src='../../game/images/mapa/cidade_'+(period==='manha'?'base':period)+'.png';
 $('#city-map > img').alt='Mapa ilustrado da cidade · '+({manha:'manhã',tarde:'tarde',noite:'noite'}[period]);
 const route=$('#map-route').value, week=Number($('#map-week').value), agenda=M.weeks.find(w=>w.route===route&&w.week===week), place=M.locations.find(p=>p.id===selectedPlace);
 $$('[data-place]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.place===selectedPlace)));
 $$('.city-marker').forEach(b=>{
   const pointIds=M.pois.filter(p=>p.route===route&&p.lugar===b.dataset.place).map(p=>p.id);
   const ids=[...new Set(pointIds.flatMap(id=>list(agenda?.agenda?.[id])))];
   b.querySelector('.map-people')?.remove();
   b.classList.toggle('outside-route',!pointIds.length && b.dataset.place!=='republica');
   if(ids.length){const first=chars.get(ids[0]),portrait=first?.assetIds.map(id=>assets.get(id)).find(a=>/portrait/.test(a.path));b.insertAdjacentHTML('beforeend',`<span class="map-people" aria-hidden="true">${portrait?`<img src="${esc(portrait.url)}" alt="" loading="lazy">`:''}<span>${ids.length}</span></span>`);}
   const title=M.locations.find(p=>p.id===b.dataset.place)?.nome;
   b.setAttribute('aria-label',`Explorar ${title}${ids.length?'. Na agenda: '+ids.map(id=>chars.get(id)?.name||id).join(', '):''}`);
 });
 const pois=M.pois.filter(p=>p.route===route&&p.lugar===selectedPlace), date=agenda?`${agenda.dia} · início ${agenda.inicio.map(n=>String(n).padStart(2,'0')).join(':')} · bloco de ${agenda.bloco} min`:'';
 $('#map-detail').innerHTML=`<p class="eyebrow">${esc(M.neighborhoods[place.bairro]?.nome)} · ${esc(names[route])} · semana ${week}</p><h3>${esc(place.nome)}</h3><p>${esc(date)}</p>${pois.length?pois.map(p=>{
   const people=list(agenda?.agenda?.[p.id]),closed=agenda?.fechados?.[p.id],locked=week<Number(p.abre||1);
   const activities=list(p.acoes).map(a=>typeof a==='string'?nice(a):JSON.stringify(a));
   return `<article class="poi"><h4>${esc(p.nome)} <small>${esc(p.sub)}</small></h4><p class="small">${locked?'Disponível a partir da semana '+p.abre:closed?'Fechamento previsto: '+esc(closed):'Ponto previsto nesta semana; o motor verifica horário e estado da partida.'}</p><div class="people-row">${people.map(id=>{const c=chars.get(id),portrait=c?.assetIds.map(i=>assets.get(i)).find(a=>/portrait/.test(a.path));const activity=agenda?.atividade?.[id] || p.icone;const act=Array.isArray(activity)?activity[0]:activity;const activityText=Array.isArray(activity)?activity[1]:(M.activityTypes[act]?.[0] || nice(act));return `<button class="person-chip" data-character="${esc(id)}">${portrait?`<img src="${esc(portrait.url)}" alt="" loading="lazy">`:''}<span>${esc(c?.name || nice(id))}<br><small>${esc(activityText)}</small></span></button>`;}).join('') || '<p class="small">Nenhuma pessoa listada para este ponto nesta agenda.</p>'}</div><p class="small">${activities.length?'Ações fixas: '+esc(activities.join(', '))+'. ':''}${Object.prototype.hasOwnProperty.call(agenda?.observar || {},p.id)?'Há observação prevista nesta semana. ':''}${people.some(id=>Object.prototype.hasOwnProperty.call(agenda?.ajudar || {},id))?'Há ajuda prevista nesta semana. ':''}Fundo: <code>${esc(p.bg)}</code>${p.bg_noite?` · noturno: <code>${esc(p.bg_noite)}</code>`:''}.</p>${sources(p.source)}</article>`;
 }).join(''):`<p>${selectedPlace==='republica'?'A república é o ponto de partida e retorno do protagonista.':'Este lugar faz parte da cidade, mas não tem um ponto de atividade listado para esta rota.'}</p>`}${sources(agenda?.source)}`;
}
document.addEventListener('click',e=>{const p=e.target.closest('[data-place]');if(p){selectedPlace=p.dataset.place;renderMap();}});
$('#map-period').addEventListener('change',renderMap);$('#map-route').addEventListener('change',renderMap);$('#map-week').addEventListener('change',renderMap);renderMap();
$('#travel-detail').innerHTML=`<p>${M.sameNeighborhoodMinutes} minutos é o tempo padrão entre lugares no mesmo bairro; exceções e circulação interna seguem os dados do jogo.</p><div class="table-wrap"><table class="source-table"><thead><tr><th>Origem</th><th>Destino</th><th>Tempo</th><th>Meio</th></tr></thead><tbody>${M.journeys.map(j=>`<tr><td>${esc(M.neighborhoods[j.from]?.nome || j.from)}</td><td>${esc(M.neighborhoods[j.to]?.nome || j.to)}</td><td>${j.minutes} min</td><td>${esc(M.modes[j.mode]?.nome || j.mode)}</td></tr>`).join('')}</tbody></table></div><p class="small">Exceções entre lugares: ${esc(Object.entries(M.placeJourneys||{}).map(([k,v])=>`${k.replaceAll('_',' ')}: ${v[0]} min, ${M.modes[v[1]]?.nome||v[1]}`).join('; '))}.</p>${sources(M.source)}`;

$('#art-direction').innerHTML=`${paragraphs(G.artDirection.summary)}<details><summary>Figurinos, iluminação e consistência</summary>${paragraphs(G.artDirection.wardrobe)}${paragraphs(G.artDirection.lighting)}${bullets(G.artDirection.limits)}</details>`;
function castPortrait(c){return c.assetIds.map(id=>assets.get(id)).filter(Boolean).find(a=>/\/neutral\./.test(a.path)) || c.assetIds.map(id=>assets.get(id)).filter(Boolean).find(a=>!/portrait/.test(a.path));}
function renderCast(){
 const q=norm($('#cast-search').value),route=$('#cast-route').value;
 const cs=D.characters.filter(c=>(route==='all'||list(c.route).includes(route))&&norm([c.name,c.role,c.description,c.route,c.id].join(' ')).includes(q));
 $('#cast-clear').hidden=!q;$('#cast-count').textContent=`${cs.length} de ${D.characters.length} personagens`;
 $('#cast-grid').innerHTML=cs.map(c=>{const a=castPortrait(c);return `<button class="cast-card" data-character="${esc(c.id)}"><span class="portrait">${a?`<img src="${esc(a.url)}" alt="${esc(c.name)}" loading="lazy">`:'<span>Sem sprite</span>'}</span><span class="card-copy"><strong>${esc(c.name)}</strong><small>${esc(names[c.route] || nice(c.route))}</small><small>${esc(c.description || c.role)}</small><span class="badge">${c.assetIds.length} arquivos</span>${c.outfitAssetIds?.length?'<span class="badge new">Roupa adicional</span>':''}</span></button>`;}).join('') || '<p class="empty">Nenhum personagem encontrado. Limpe a busca ou escolha outra rota.</p>';
}
function showCharacter(id){
 const c=chars.get(id);if(!c)return;
 const files=c.assetIds.map(i=>assets.get(i)).filter(Boolean),initial=castPortrait(c)||files[0];
 modal(`<h2 id="detail-title">${esc(c.name)}</h2><div class="character-detail"><div>${initial?`<img id="character-image" src="${esc(initial.url)}" alt="${esc(c.name)}">`:'<p class="empty">Este personagem existe no roteiro, mas não possui sprite associado no inventário.</p>'}</div><div><p class="eyebrow">${esc(names[c.route] || nice(c.route))}</p>${paragraphs(c.description)}<p>${files.length} arquivos associados. Retrato, expressão e alias são mostrados separadamente do figurino.</p><p>${c.outfitAssetIds?.length?'Há uma roupa adicional integrada, com duas poses. As roupas originais permanecem disponíveis.':'Não há roupa adicional comprovada nesta edição.'}</p><div id="pose-buttons" class="pose-buttons">${files.map(a=>`<button data-pose="${esc(a.id)}" aria-pressed="${a===initial}">${esc(nice(a.variant || filename(a.path)))}${a.variantType==='figurino'?' · roupa adicional':''}</button>`).join('')}</div><p id="pose-info" class="small"></p>${sources(c.source)}</div></div><details><summary>Todos os arquivos desta pessoa</summary><div class="asset-grid">${files.map(assetCard).join('')}</div></details>`,'ELENCO · IDENTIDADE E VARIAÇÕES');
 function setPose(a){$('#character-image').src=a.url;$('#character-image').alt=`${c.name} — ${nice(a.variant)}`;$('#pose-info').textContent=`${a.path} · ${a.variantType}. Aliases: ${list(a.aliases).join(', ') || 'nenhum localizado'}.`;$$('[data-pose]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.pose===a.id)));}
 if(initial)setPose(initial);
 $('#pose-buttons').addEventListener('click',e=>{const b=e.target.closest('[data-pose]');if(b)setPose(assets.get(b.dataset.pose));});
}
$('#cast-search').addEventListener('input',renderCast);$('#cast-route').addEventListener('change',renderCast);$('#cast-clear').addEventListener('click',()=>{$('#cast-search').value='';renderCast();$('#cast-search').focus();});renderCast();

const lightSets=[['Quarto do estudante','quarto/quarto_manha_base','quarto/quarto_noite_base'],['Consultório · Instituto XX','interiores/saude_consultorio_dia','interiores/saude_consultorio_noite'],['Sala de vidro · Trocado','interiores/trocado_entrevista_dia','interiores/trocado_entrevista_noite'],['Central de atendimento · Farol','interiores/farol_central_dia','interiores/farol_central_noite']];
$('#light-comparison').innerHTML=lightSets.map((v,i)=>`<details${i===0?' open':''}><summary>${esc(v[0])} · comparar dia e noite</summary><div class="comparison"><figure><img id="light-${i}" src="${fileURL('game/images/evolucao/'+v[1]+'.png')}" alt="${esc(v[0])} de dia" width="1672" height="941" loading="lazy"><figcaption id="light-caption-${i}">${esc(v[0])} · dia · arquivo de cenário, sem os objetos sobrepostos.</figcaption></figure><div class="segmented" role="group" aria-label="Iluminação de ${esc(v[0])}"><button data-light-set="${i}" data-light-mode="1" aria-pressed="true">Dia</button><button data-light-set="${i}" data-light-mode="2" aria-pressed="false">Noite</button></div></div></details>`).join('');
$('#light-comparison').addEventListener('click',e=>{const b=e.target.closest('[data-light-set]');if(!b)return;const i=Number(b.dataset.lightSet),mode=Number(b.dataset.lightMode),v=lightSets[i],name=mode===1?'dia':'noite';$(`#light-${i}`).src=fileURL('game/images/evolucao/'+v[mode]+'.png');$(`#light-${i}`).alt=`${v[0]} de ${name}`;$(`#light-caption-${i}`).textContent=`${v[0]} · ${name} · arquivo de cenário, sem os objetos sobrepostos.`;$$(`[data-light-set="${i}"]`).forEach(x=>x.setAttribute('aria-pressed',String(x===b)));});
$('#background-grid').innerHTML=D.assets.filter(a=>a.category==='background').map(assetCard).join('');

$('#mechanic-list').innerHTML=G.mechanics.map(m=>`<article class="mechanic" id="mechanic-${esc(m.id)}"><div class="mechanic-header"><h3>${esc(m.title)}</h3><span class="badge">${esc(m.status)}</span></div>${paragraphs(m.description)}${bullets(m.how)}<div class="columns"><div><h4>O que fica na partida</h4>${paragraphs(m.persistence)}</div><div><h4>O que se vê</h4>${paragraphs(m.visual)}</div></div>${m.assets?.length?`<details><summary>Artes relacionadas</summary><div class="asset-grid">${assetCards(m.assets)}</div></details>`:''}${sources(m.sources)}</article>`).join('');
$('#capture-grid').innerHTML=captures.map(assetCard).join('');
$('#artifact-list').innerHTML=G.artifacts.map(a=>`<article class="document"><p class="eyebrow">${esc(names[a.route] || a.route || 'Todas as rotas')}</p><h3>${esc(a.title)}</h3>${paragraphs(a.description)}<p><strong>Quando aparece:</strong> ${esc(a.unlock)}</p><p><strong>Como rever:</strong> ${esc(a.revisit)}</p>${a.assets?.length?`<div class="asset-grid">${assetCards(a.assets)}</div>`:''}${sources(a.source)}</article>`).join('');
const recordBlocks=Object.entries(D.routes||{}).map(([id,r])=>`<details><summary>${esc(names[id] || id)} · ${list(r.records).length} registros de aprendizagem</summary>${list(r.records).map(a=>`<article class="document"><h4>${esc(a.title)}</h4>${paragraphs(a.text)}<code>${esc(a.id)}</code></article>`).join('')}</details>`).join('');
$('#artifact-list').insertAdjacentHTML('afterend',recordBlocks);
$('#repo-docs').innerHTML=`<ul>${list(D.documents).map(d=>`<li>${sourceLink(d,d.path)} <small>· ${esc(d.kind)}</small></li>`).join('')}</ul>`;

$('#transition-art').innerHTML=D.assets.filter(a=>/\/transicao_/.test(a.path)).map(assetCard).join('');
const transforms=list(D.aliases).filter(a=>a.kind==='transform');
$('#transition-list').innerHTML=`<p>Respiração, foco de fala, hover e os movimentos do mapa fazem parte da apresentação. <code>cam_foco</code> existe e é testado, mas não foi localizada chamada no roteiro narrativo. São transformações de sprites 2D, não animação esquelética.</p><div class="table-wrap"><table class="source-table"><thead><tr><th>Declaração</th><th>Fonte</th><th>Definição</th></tr></thead><tbody>${[...D.transitions,...transforms].map(t=>`<tr><td><code>${esc(t.id)}</code></td><td>${sourceLink({path:typeof t.source==='string'?t.source:t.source?.path,line:t.line || t.source?.line})}</td><td><code>${esc(t.description || t.kind)}</code></td></tr>`).join('')}</tbody></table></div>`;
$('#audio-list').innerHTML=D.assets.filter(a=>a.category==='audio').map(a=>`<div class="audio-row"><div><strong>${esc(nice(a.title))}</strong><br><a href="${esc(a.url)}" class="small">${esc(filename(a.path))}</a></div><audio controls preload="none" aria-label="Ouvir ${esc(nice(a.title))}" src="${esc(a.url)}"></audio></div>`).join('');
document.addEventListener('play',e=>{if(e.target.matches('audio,video'))$$('audio,video').forEach(a=>{if(a!==e.target)a.pause();});},true);
function renderScenes(){const route=$('#scene-route').value,scenes=D.scenes.filter(s=>route==='all'||s.route===route);$('#scene-list').innerHTML=`<p class="small">${scenes.length} arquivos de roteiro. Inclui cenas principais e intermissões opcionais; a abertura e o epílogo são compartilhados.</p>`+scenes.map(s=>`<details class="scene-row"><summary><strong>${esc(nice(s.title))}</strong><span class="badge">${esc(names[s.route] || nice(s.route))}</span><small>${s.dialogueCount} blocos identificados · ${s.choiceCount} opções identificadas</small></summary>${sources(s.source)}<p><strong>Labels:</strong> <code>${esc(s.labels.join(' · '))}</code></p>${s.dialoguePreview?.length?`<h4>Trecho de abertura</h4>${s.dialoguePreview.map(d=>`<p class="small"><strong>${esc(d.speaker)}</strong>: ${esc(d.text)}</p>`).join('')}`:''}<details><summary>Arquivos associados por referência estática</summary><div class="asset-grid">${assetCards(s.assetIds)}</div></details></details>`).join('');}
$('#scene-route').addEventListener('change',renderScenes);renderScenes();
$('#screen-list').innerHTML=`<div class="table-wrap"><table class="source-table"><thead><tr><th>Tela</th><th>Fonte</th></tr></thead><tbody>${D.screens.map(s=>`<tr><td><code>${esc(s.id)}</code></td><td>${sourceLink({path:s.source,line:s.line})}</td></tr>`).join('')}</tbody></table></div>`;
$('#alias-list').innerHTML=`<p>${D.aliases.length} declarações identificadas. ${D.stats.aliasesWithUnresolvedPaths} possuem caminhos sem correspondência exata no catálogo; o motor pode resolver caminhos por suas próprias regras. Isso é uma limitação da inspeção estática, não uma confirmação de arquivo quebrado.</p><div class="table-wrap"><table class="source-table"><thead><tr><th>Nome e tipo</th><th>Fonte</th><th>Arquivo / expressão</th></tr></thead><tbody>${D.aliases.map(a=>`<tr><td><code>${esc(a.id)}</code><br>${esc(a.kind)}</td><td>${sourceLink({path:a.source,line:a.line})}</td><td>${list(a.assetIds).map(id=>`<a href="${esc(assets.get(id)?.url)}">${esc(id)}</a>`).join('<br>')}<code>${esc(list(a.unresolvedPaths).length?'Sem correspondência literal: '+a.unresolvedPaths.join(', '):!a.assetIds.length?a.description:'')}</code></td></tr>`).join('')}</tbody></table></div>`;

Object.entries(cats).filter(([k])=>D.assets.some(a=>a.category===k)).forEach(([k,v])=>$('#asset-category').insertAdjacentHTML('beforeend',`<option value="${k}">${v}</option>`));
let assetPage=0;const pageSize=24,params=new URLSearchParams(location.search);
$('#asset-search').value=params.get('q')||'';if([...$('#asset-category').options].some(o=>o.value===params.get('category')))$('#asset-category').value=params.get('category');
function renderAssets(reset=false){
 if(reset)assetPage=0;
 const q=norm($('#asset-search').value),cat=$('#asset-category').value,usage=$('#asset-usage').value;
 const filtered=catalogAssets.filter(a=>(cat==='all'||a.category===cat)&&(usage==='all'||(usage==='referenced'?refs(a).length:!refs(a).length))&&norm([a.path,a.title,...list(a.aliases),...list(a.characterIds).map(id=>chars.get(id)?.name || id)].join(' ')).includes(q));
 const pages=Math.max(1,Math.ceil(filtered.length/pageSize));assetPage=Math.min(assetPage,pages-1);
 const start=assetPage*pageSize,end=Math.min(start+pageSize,filtered.length);
 $('#asset-clear').hidden=!$('#asset-search').value;$('#asset-count').textContent=`${filtered.length} de ${D.assets.length} arquivos · ${filtered.length?`${start+1}–${end}`:'nenhum resultado'}`;
 $('#asset-grid').innerHTML=filtered.slice(start,end).map(assetCard).join('')||'<p class="empty">Nenhum arquivo encontrado. Limpe a busca ou altere os filtros.</p>';
 $('#asset-prev').disabled=assetPage===0;$('#asset-next').disabled=assetPage>=pages-1;$('#asset-page').textContent=`Página ${assetPage+1} de ${pages}`;
 const u=new URL(location.href);if(q)u.searchParams.set('q',$('#asset-search').value);else u.searchParams.delete('q');if(cat!=='all')u.searchParams.set('category',cat);else u.searchParams.delete('category');try{history.replaceState(null,'',u);}catch(_){/* Alguns navegadores restringem history em file://; a consulta continua local. */}
}
$('#asset-search').addEventListener('input',()=>renderAssets(true));$('#asset-category').addEventListener('change',()=>renderAssets(true));$('#asset-usage').addEventListener('change',()=>renderAssets(true));$('#asset-clear').addEventListener('click',()=>{$('#asset-search').value='';renderAssets(true);$('#asset-search').focus();});$('#asset-prev').addEventListener('click',()=>{assetPage--;renderAssets();$('#asset-count').scrollIntoView({block:'center'});});$('#asset-next').addEventListener('click',()=>{assetPage++;renderAssets();$('#asset-count').scrollIntoView({block:'center'});});renderAssets();

$('#critical-review').innerHTML=`<div class="columns"><div><h3>Forças do jogo</h3>${bullets(G.review.strengths)}</div><div><h3>Pontos a melhorar</h3>${bullets(G.review.gaps)}</div></div><h3>Pedidos e estado atual</h3>${G.roadmap.map(r=>`<article class="review-item"><h4>${esc(r.title)}</h4><span class="badge">${esc(r.status)}</span>${paragraphs(r.reason)}</article>`).join('')}`;
$('#coverage-report').innerHTML=`<div class="notice"><strong>Escopo auditável desta fotografia</strong><p>${esc(D.meta.scope)}</p><p>${D.assets.length} mídias, ${D.characters.length} personagens, ${D.maps.locations.length} lugares, ${D.maps.pois.length} pontos de interesse, ${D.maps.weeks.length} agendas, ${D.screens.length} screens e ${captures.length} capturas de validação.</p><p>${D.characters.filter(c=>!c.assetIds.length).length} personagens sem arte associada. ${D.assets.filter(a=>!refs(a).length).length} arquivos sem referência estática de produção encontrada. Esses estados permanecem visíveis no acervo.</p><p class="hash">Revisão do código: ${esc(D.meta.sourceRevision)}<br>Digest das fontes: ${esc(D.meta.sourceDigest || 'ver inventário')}</p></div>`;
const observer=new IntersectionObserver(entries=>{for(const e of entries)if(e.isIntersecting){$$('.chapters a').forEach(a=>a.classList.toggle('current',a.getAttribute('href')==='#'+e.target.id));}},{rootMargin:'-10% 0px -65% 0px'});$$('main>section').forEach(s=>observer.observe(s));
})();
