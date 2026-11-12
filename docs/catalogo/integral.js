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
const routeLabel = route => Array.isArray(route)?route.map(r=>names[r] || nice(r)).join(' · '):(names[route] || nice(route));
const wardrobeNames={original:'Roupa original',campus:'Campus',casa:'Em casa',passeio:'Passeio',chuva:'Chuva',celebracao:'Celebração'};
const expressionNames={neutral:'Neutra',thinking:'Reflexiva',positive:'Positiva',caring:'Acolhedora',laugh:'Riso'};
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
const aliasDeclarations=new Map(list(D.aliases).map(a=>[a.id,a]));
// As artes harmonizadas mantêm o nome do arquivo; o hash evita exibir a cópia antiga em cache.
for(const a of assets.values())if(a.characterIds?.includes('joice')&&a.sha256)a.url=fileURL(a.path)+'?v='+a.sha256.slice(0,16);
const categoryOrder=['background','sprite','object','map','ui','audio','video','other'];
const catalogAssets=[...D.assets].sort((a,b)=>categoryOrder.indexOf(a.category)-categoryOrder.indexOf(b.category)||a.path.localeCompare(b.path,'pt-BR'));
const chars=new Map(D.characters.map(c=>[c.id,c]));
const captures=list(D.captures);
const historicalProductCaptures=new Set(list(G.productIdentities?.historicalCapturePaths));
const productCaptureNames=new Map(list(G.productIdentities?.cards).flatMap(p=>list(p.captures).map(c=>[c.path,c.title])));
const captureNames={av_kanban_extras:'Kanban · extras no ciclo',av_kanban_revisado:'Kanban · plano revisado e casos observados',av_cadastro_gravacao_prematura_abaixo_maior:'Cadastro · ficha gravada após recusa · fonte maior',av_cadastro_ordem_corrigida:'Cadastro · sequência revisada',av_farol_divergente:'Farol · SGC e portal divergentes',av_farol_publicado_maior:'Farol · publicação atômica · fonte maior',cidade_oficina_daiana:'Oficina aberta · Daiana como convidada',recepcao_cidade_casarao_maior:'Casarão · mesa pública do café · fonte maior',recepcao_cidade_instituto_maior:'Instituto · entrada pública · fonte maior',recepcao_cidade_torre_maior:'Torre Vértice · café público · fonte maior'};
const allMedia=new Map([...D.assets,...captures].map(a=>[a.id,a]));
const imageAsset = a => /\.(png|jpe?g|webp|gif|svg|ico)$/i.test(a.path);
const refs = a => list(a.references).filter(r=>r.scope!=='test');
const filename = path => String(path).split('/').pop();
function friendlyAsset(a){
 if(a.kind==='capture'){
   if(productCaptureNames.has(a.path))return productCaptureNames.get(a.path);
   if(captureNames[filename(a.path).replace(/\.png$/,'')])return captureNames[filename(a.path).replace(/\.png$/,'')];
   const p=filename(a.path),route=p.match(/(?:previa|entrega)_(saude|startup|corporativo)/);
   if(p==='notebook_antes_da_vaga.png')return 'Seu notebook · projeto ainda não escolhido';
   const notebook=p.match(/^notebook_rota_(saude|startup|corporativo)\.png$/);
   if(notebook)return 'Seu notebook · '+routeLabel(notebook[1]);
   if(p==='joice_mensagem_abertura.png')return 'Mensagem de Joice · retrato, anexo e transcrição';
   const house=p.match(/^joice_casa_(props|referencias)_(dia|noite|chuva)_/);
   if(house)return 'Casa de Joice · '+(house[1]==='props'?'objetos sobre a mesa':'referências de cores')+' · '+nice(house[2]);
   if(p.startsWith('faculdade_capacidade_excedente_'))return 'Capacidade · 105 minutos para um prazo de 90';
   if(p.startsWith('faculdade_capacidade_'))return 'Capacidade · 75 minutos dentro do prazo';
   const contacts=p.match(/^contatos_(completos|fim|so_joice)_(saude|startup|corporativo)_/);
   if(contacts)return (contacts[1]==='fim'?'Último contato após rolagem':contacts[1]==='so_joice'?'Somente Joice conhecida':'Contatos · topo da lista')+' · '+routeLabel(contacts[2])+' · fonte maior';
   if(p.startsWith('joice_previa_'))return 'Mostrar a Joice · '+routeLabel(route?.[1]);
   if(p.startsWith('entrega_'))return 'Painel de entrega · '+routeLabel(route?.[1]);
   const map=p.match(/^mapa_casa_joice_startup_(\d+)h/);if(map)return 'Mapa Startup · '+map[1]+'h';
   const pose=p.match(/^joice_(campus|casa|passeio|chuva|celebracao)_/);if(pose)return 'Joice em cena · '+wardrobeNames[pose[1]];
   if(p.startsWith('joice_caderno'))return 'Caderno de Joice aberto no jogo';
   if(p.startsWith('faculdade_'))return 'Aula aberta · '+nice(p.replace(/^faculdade_|_maior\.png$/g,''));
   if(p.startsWith('encontro_')){const c=D.characters.find(c=>p.includes(c.id+'_'));if(c)return 'Encontro com '+c.name;}
   if(p.startsWith('harmonizacao_'))return 'Bia e Lorena · '+(p.includes('contatos')?'retratos na lista de contatos':p.includes('alternativa')?'roupas alternativas · fundo escuro':'roupas originais · fundo claro');
   if(p.startsWith('agenda_planejada'))return 'Agenda planejada · fonte maior';
 }
 if(a.path.endsWith('/joice/caderno_colecao.png'))return 'Caderno de criação de Joice';
 if(a.path.endsWith('/joice/amostras_tecido.png'))return 'Cartão de tecidos · ocre, terracota e verde';
 if(a.path==='game/gui/window_icon.png')return 'Ícone do jogo · PNG da janela';
 if(a.path==='icon.ico')return 'Ícone do jogo · ICO do pacote';
 const home=a.path.match(/\/evolucao\/joice\/casa_(dia|tarde|noite|chuva)\.png$/);if(home)return 'Casa de Joice · '+nice(home[1]);
 if(a.characterIds?.includes('joice')){const [wardrobe,expression]=String(a.variant).split('_');return wardrobe==='portrait'?'Joice · Retrato':`Joice · ${wardrobeNames[wardrobe]||nice(wardrobe)} · ${expressionNames[expression]||nice(expression)}`;}
 return a.characterIds?.length?`${chars.get(a.characterIds[0])?.name || nice(a.characterIds[0])} · ${nice(a.variant || a.title)}`:nice(a.title || filename(a.path));
}
const poseTitle=a=>a.characterIds?.includes('joice')?friendlyAsset(a).replace(/^Joice · /,''):nice(a.variant||filename(a.path));
function thumb(a){return imageAsset(a)?`<img src="${esc(a.url || fileURL(a.path))}" alt="${esc(friendlyAsset(a))}" loading="lazy" decoding="async"${a.width?` width="${a.width}" height="${a.height}"`:''}>`:`<span>${a.category==='audio'?'♪ Áudio':a.category==='video'?'▶ Vídeo':'Arquivo'}</span>`;}
function assetCard(a){return `<button class="asset-card" data-asset="${esc(a.id)}"><span class="thumb">${thumb(a)}</span><span class="card-copy"><strong>${esc(friendlyAsset(a))}</strong><small>${esc(a.kind==='capture'?(a.evidenceType==='fixture'?'Fixture renderizada · '+a.validationCycle:'Captura do motor'):(['background','object','ui','map'].includes(a.category)?'Ilustração · ':'')+(cats[a.category] || a.variantType || 'Arquivo visual'))}</small>${a.archive?'<span class="badge">Versão anterior preservada</span>':''}${historicalProductCaptures.has(a.path)?'<span class="badge">Histórico · identidade anterior</span>':''}<small>${esc(a.path)}</small></span></button>`;}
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
 if(a.evidenceType==='fixture')$('#detail-content .detail-meta').insertAdjacentHTML('beforeend',`<p><strong>Fixture reproduzível · ${esc(a.validationCycle)}.</strong> Cena preparada e renderizada no motor. Não é uma partida humana nem prova de todos os ramos. Horário e estado podem ter sido preparados pela fixture.</p><p class="hash">SHA-256: ${esc(a.sha256)}</p>${sources(a.evidenceSource)}`);
 if(historicalProductCaptures.has(a.path))$('#detail-content .detail-meta').insertAdjacentHTML('afterbegin',`<aside class="notice"><strong>Identidade anterior preservada</strong><p>${esc(G.productIdentities.historicalNotice)}</p><a href="#produtos" data-current-products>Ver as identidades atuais</a></aside>`);
 if(a.path.endsWith('/harmonizacao_contatos_maior.png')&&a.validationCycle!=='ciclo14')$('#detail-content .detail-meta').insertAdjacentHTML('beforeend','<p><strong>Composição anterior da lista.</strong> Esta captura documenta os retratos harmonizados antes da revisão da grade e da rolagem. A galeria de contatos apresenta a estrutura atual.</p>');
 if(a.kind!=='capture')$('#detail-content .detail-meta').insertAdjacentHTML('beforeend',`<p><strong>Origem no catálogo:</strong> ${esc(a.origin || 'Arquivo do acervo atual')}. ${a.archive?'O nome ou pasta identifica uma versão anterior preservada.':''}</p>${list(a.sameContentAssetIds).length?`<p>Mesmo conteúdo físico em ${a.sameContentAssetIds.length} outro(s) caminho(s); não representa desenho novo.</p>${sources(a.sameContentAssetIds)}`:''}`);
}
document.addEventListener('click',e=>{const a=e.target.closest('[data-asset]');if(a)showAsset(a.dataset.asset);const c=e.target.closest('[data-character]');if(c)showCharacter(c.dataset.character,c.dataset.initialPose);});
document.addEventListener('click',e=>{if(e.target.closest('[data-current-products]')){e.preventDefault();dialog.close();location.hash='produtos';$('#produtos h2')?.focus({preventScroll:true});}});

$('#edition-source').textContent=`Último commit do jogo ${D.meta.sourceRevision.slice(0,7)} · fontes lidas no checkout · digest ${D.meta.sourceDigest.slice(0,10)}`;
if(G.iteration)$('#edition-iteration').textContent=G.iteration;
$('#overview').innerHTML=`<div class="columns"><div><h3>O ponto de partida</h3>${paragraphs(G.overview.opening)}</div><div><h3>O ritmo da jornada</h3>${paragraphs(G.overview.loop)}</div></div><details><summary>Progresso, duração e limites desta edição</summary>${paragraphs(G.overview.progress)}${paragraphs(G.overview.duration)}${bullets(G.overview.limitations)}</details>`;
$('#overview-stats').innerHTML=[['rotas',G.routes.length],['personagens',D.characters.length],['lugares',D.maps.locations.length],['arquivos de mídia',D.assets.length],['arquivos de roteiro',D.scenes.length]].map(([k,v])=>`<div><dd>${v}</dd><dt>${k}</dt></div>`).join('');
const evidenceNames={implementado:'Implementado',validado:'Validado no motor',dependencia:'Dependência externa',conceito:'Conceito'};
function renderEvidence(){const state=$('#evidence-filter').value,items=list(G.evidence).filter(e=>state==='all'||e.state===state);$('#evidence-count').textContent=`${items.length} de ${list(G.evidence).length} áreas apresentadas`;$('#evidence-grid').innerHTML=items.map(e=>`<article class="evidence-item"><span class="badge" data-state="${esc(e.state)}">${esc(evidenceNames[e.state] || e.state)}</span><h3>${esc(e.title)}</h3>${paragraphs(e.detail)}${sources(e.sources)}</article>`).join('')||'<p class="empty">Nenhuma área neste estado.</p>';}
$('#evidence-filter').addEventListener('change',renderEvidence);renderEvidence();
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
   if(ids.length){const first=chars.get(ids[0]),portrait=contactPortrait(first);b.insertAdjacentHTML('beforeend',`<span class="map-people" aria-hidden="true">${portrait?`<img src="${esc(portrait.url)}" alt="" loading="lazy">`:''}<span>${ids.length}</span></span>`);}
   const title=M.locations.find(p=>p.id===b.dataset.place)?.nome;
   b.setAttribute('aria-label',`Explorar ${title}${ids.length?'. Na agenda: '+ids.map(id=>chars.get(id)?.name||id).join(', '):''}`);
 });
 const pois=M.pois.filter(p=>p.route===route&&p.lugar===selectedPlace), date=agenda?`${agenda.dia} · início ${agenda.inicio.map(n=>String(n).padStart(2,'0')).join(':')} · bloco de ${agenda.bloco} min`:'';
 $('#map-detail').innerHTML=`<p class="eyebrow">${esc(M.neighborhoods[place.bairro]?.nome)} · ${esc(names[route])} · semana ${week}</p><h3>${esc(place.nome)}</h3><p>${esc(date)}</p>${pois.length?pois.map(p=>{
   const people=list(agenda?.agenda?.[p.id]),closed=agenda?.fechados?.[p.id],locked=week<Number(p.abre||1);
   const activities=list(p.acoes).map(a=>typeof a==='string'?(M.actions?.[a]?.nome||nice(a))+(M.actions?.[a]?` · ${M.actions[a].min} min${M.actions[a].energia?' · '+Math.abs(M.actions[a].energia)+' energia':''}`:''):JSON.stringify(a));
   return `<article class="poi">${p.public?'<span class="badge">Espaço público · três rotas</span>':''}<h4>${esc(p.nome)} <small>${esc(p.sub)}</small></h4><p class="small">${locked?'Disponível a partir da semana '+p.abre:closed?'Fechamento previsto: '+esc(closed):'Ponto previsto nesta semana; o motor verifica horário, convite e estado da partida.'}</p><div class="people-row">${people.map(id=>{const c=chars.get(id),portrait=contactPortrait(c);const activity=agenda?.atividade?.[id] || p.icone;const act=Array.isArray(activity)?activity[0]:activity;const activityText=Array.isArray(activity)?activity[1]:(M.activityTypes[act]?.[0] || nice(act));return `<button class="person-chip" data-character="${esc(id)}">${portrait?`<img src="${esc(portrait.url)}" alt="" loading="lazy">`:''}<span>${esc(c?.name || nice(id))}<br><small>${esc(activityText)}</small></span></button>`;}).join('') || '<p class="small">Nenhuma pessoa listada para este ponto nesta agenda.</p>'}</div><p class="small">${activities.length?'Ações fixas: '+esc(activities.join(', '))+'. ':''}${Object.prototype.hasOwnProperty.call(agenda?.observar || {},p.id)?'Há observação prevista nesta semana. ':''}${people.some(id=>Object.prototype.hasOwnProperty.call(agenda?.ajudar || {},id))?'Há ajuda prevista nesta semana. ':''}Fundo: <code>${esc(p.bg)}</code>${p.bg_noite?` · noturno: <code>${esc(p.bg_noite)}</code>`:''}.</p>${sources(p.source)}</article>`;
 }).join(''):`<p>${selectedPlace==='republica'?'A república é o ponto de partida e retorno do protagonista.':'Este lugar faz parte da cidade, mas não tem um ponto de atividade listado para esta rota.'}</p>`}${sources(agenda?.source)}`;
 if(selectedPlace==='casa_joice')$('#map-detail').insertAdjacentHTML('beforeend',`<h4>O mapa renderizado às 9h, 15h e 19h</h4><p class="small">Fixtures da rota Startup. Mostram composição e rótulos em três horários preparados, sem demonstrar todo o percurso de deslocamento.</p><div class="asset-grid">${captures.filter(c=>/mapa_casa_joice_startup_\d+h/.test(c.path)).map(assetCard).join('')}</div>`);
}
document.addEventListener('click',e=>{const p=e.target.closest('[data-place]');if(p){selectedPlace=p.dataset.place;renderMap();}});
$('#map-period').addEventListener('change',renderMap);$('#map-route').addEventListener('change',renderMap);$('#map-week').addEventListener('change',renderMap);renderMap();
$('#travel-detail').innerHTML=`<p>${M.sameNeighborhoodMinutes} minutos é o tempo padrão entre lugares no mesmo bairro; exceções e circulação interna seguem os dados do jogo.</p><div class="table-wrap"><table class="source-table"><thead><tr><th>Origem</th><th>Destino</th><th>Tempo</th><th>Meio</th></tr></thead><tbody>${M.journeys.map(j=>`<tr><td>${esc(M.neighborhoods[j.from]?.nome || j.from)}</td><td>${esc(M.neighborhoods[j.to]?.nome || j.to)}</td><td>${j.minutes} min</td><td>${esc(M.modes[j.mode]?.nome || j.mode)}</td></tr>`).join('')}</tbody></table></div><p class="small">Exceções entre lugares: ${esc(Object.entries(M.placeJourneys||{}).map(([k,v])=>`${k.replaceAll('_',' ')}: ${v[0]} min, ${M.modes[v[1]]?.nome||v[1]}`).join('; '))}.</p>${sources(M.source)}`;

$('#art-direction').innerHTML=`${paragraphs(G.artDirection.summary)}<details><summary>Figurinos, iluminação e consistência</summary>${paragraphs(G.artDirection.wardrobe)}${paragraphs(G.artDirection.lighting)}${bullets(G.artDirection.limits)}</details>`;
const revisions=list(D.artRevisions);
$('#revision-character').innerHTML=revisions.map(r=>`<option value="${esc(r.id)}">${esc(r.name)}</option>`).join('');
function poseLabel(id){if(id==='portrait')return 'Retrato';const parts=id.split('_');return parts.length===1?(expressionNames[id]||nice(id)):(wardrobeNames[parts[0]]||nice(parts[0]))+' · '+(expressionNames[parts.slice(1).join('_')]||nice(parts.slice(1).join('_')));}
function renderRevisionPose(){
 const revision=revisions.find(r=>r.id===$('#revision-character').value),pose=revision?.poses.find(p=>p.id===$('#revision-pose').value),after=assets.get(pose?.afterAssetId);
 if(!pose||!after){$('#revision-comparison').innerHTML='<p class="empty">Nenhum par de arquivos rastreados disponível. As referências entram após a próxima geração do inventário.</p>';$('#revision-status').textContent='Comparação indisponível nesta fotografia.';return;}
 $('#revision-status').textContent=`${revision.name} · ${poseLabel(pose.id)} · ${pose.changed?'arquivo revisado':'mesmo arquivo nos dois momentos'}`;
 $('#revision-comparison').innerHTML=[['Antes · original preservado',pose.before],['Atual no checkout',after]].map(([label,a])=>`<figure><div class="art-revision-stage"><img src="${esc(a.url)}" alt="${esc(revision.name+' · '+poseLabel(pose.id)+' · '+label)}"></div><figcaption><strong>${esc(label)}</strong><a href="${esc(a.url)}" target="_blank" rel="noopener">Abrir imagem ↗</a><br><code>${esc(a.path)}</code><p class="hash">SHA-256: ${esc(a.sha256)}</p></figcaption></figure>`).join('');
}
function renderRevisionCharacter(){const revision=revisions.find(r=>r.id===$('#revision-character').value);$('#revision-pose').innerHTML=list(revision?.poses).map(p=>`<option value="${esc(p.id)}">${esc(poseLabel(p.id))}${p.changed?'':' · sem mudança'}</option>`).join('');$('#revision-pose').disabled=!revision;$('#revision-character').disabled=!revisions.length;renderRevisionPose();}
$('#revision-character').addEventListener('change',renderRevisionCharacter);$('#revision-pose').addEventListener('change',renderRevisionPose);renderRevisionCharacter();
function contactPortrait(c){return assets.get(c?.portraitAssetId)||c?.assetIds.map(id=>assets.get(id)).filter(Boolean).find(a=>/portrait/.test(a.path));}
function castPortrait(c){const active=[c.id+' neutral',c.id+' campus_neutral'].flatMap(id=>list(aliasDeclarations.get(id)?.assetIds)).map(id=>assets.get(id)).find(Boolean);return active||c.assetIds.map(id=>assets.get(id)).filter(Boolean).find(a=>/(?:\/|_)neutral\./.test(a.path))||c.assetIds.map(id=>assets.get(id)).filter(Boolean).find(a=>!/portrait/.test(a.path));}
function renderCast(){
 const q=norm($('#cast-search').value),route=$('#cast-route').value;
 const cs=D.characters.filter(c=>(route==='all'||list(c.route).includes(route))&&norm([c.name,c.role,c.description,c.route,c.id].join(' ')).includes(q));
 $('#cast-clear').hidden=!q;$('#cast-count').textContent=`${cs.length} de ${D.characters.length} personagens`;
 $('#cast-grid').innerHTML=cs.map(c=>{const a=castPortrait(c);return `<button class="cast-card" data-character="${esc(c.id)}"><span class="portrait">${a?`<img src="${esc(a.url)}" alt="${esc(c.name)}" loading="lazy">`:'<span>Sem sprite</span>'}</span><span class="card-copy"><strong>${esc(c.name)}</strong><small>${esc(routeLabel(c.route))}</small><small>${esc(c.description || c.role)}</small><span class="badge">${c.assetIds.length} arquivos</span>${c.outfitAssetIds?.length?'<span class="badge new">Roupa adicional</span>':''}</span></button>`;}).join('') || '<p class="empty">Nenhum personagem encontrado. Limpe a busca ou escolha outra rota.</p>';
 $('#cast-coverage').innerHTML=wardrobeTable(cs);
}
function wardrobeTable(characters){const rows=characters.flatMap(c=>list(c.wardrobes).map(w=>`<tr><th scope="row"><button class="text-button" data-character="${esc(c.id)}">${esc(c.name)}</button><br><small>${esc((wardrobeNames[w.id]||nice(w.id))+(w.additional?' · roupa adicional':''))}</small></th><td>${w.assetIds.length} arquivo(s) · ${w.drawingCount} conteúdo(s) único(s)<br><small>${esc(w.expressions.map(e=>expressionNames[e]||nice(e)).join(' · '))}</small></td><td>${w.scenePaths.length?sources(w.scenePaths):'Sem uso narrativo estático localizado'}</td><td>${w.captureIds.length?w.captureIds.map(id=>`<button class="text-button" data-asset="${esc(id)}">${esc(nice(filename(id)))}</button>`).join('<br>'):'Sem captura associada'}</td></tr>`));return rows.length?`<div class="table-wrap"><table class="source-table coverage-table"><caption>Arquivos, atuação e evidências por roupa</caption><thead><tr><th scope="col">Pessoa e roupa</th><th scope="col">Arquivos e expressões</th><th scope="col">Uso no roteiro</th><th scope="col">Captura identificada</th></tr></thead><tbody>${rows.join('')}</tbody></table></div>`:'<p class="empty">O agrupamento por roupa ainda não está nesta fotografia. Atualize o inventário com o gerador.</p>';}
function showCharacter(id,initialPose){
 const c=chars.get(id);if(!c)return;
 const files=c.assetIds.map(i=>assets.get(i)).filter(Boolean),initial=files.find(a=>a.id===initialPose)||castPortrait(c)||files[0];
 modal(`<h2 id="detail-title">${esc(c.name)}</h2><div class="character-detail"><div>${initial?`<img id="character-image" src="${esc(initial.url)}" alt="${esc(c.name)}">`:'<p class="empty">Este personagem existe no roteiro, mas não possui sprite associado no inventário.</p>'}</div><div><p class="eyebrow">${esc(routeLabel(c.route))} · ${esc(c.role)}</p>${paragraphs(c.description)}<p>${files.length} arquivos associados. Retrato, expressão e alias são mostrados separadamente do figurino.</p><p>${c.outfitAssetIds?.length?`${c.outfitAssetIds.length} arquivo(s) de roupa adicional. A matriz abaixo mostra os estados físicos disponíveis.`:'Não há roupa adicional comprovada nesta fotografia.'}</p><div id="pose-buttons" class="pose-buttons">${files.map(a=>`<button data-pose="${esc(a.id)}" aria-pressed="${a===initial}">${esc(poseTitle(a))}${a.variantType==='figurino'?' · roupa adicional':''}</button>`).join('')}</div><p id="pose-info" class="small"></p>${sources(c.source)}</div></div>${wardrobeTable([c])}<details><summary>Todos os arquivos desta pessoa</summary><div class="asset-grid">${files.map(assetCard).join('')}</div></details>`,'ELENCO · IDENTIDADE E VARIAÇÕES');
 const sceneCaptures=list(c.captureIds).map(id=>allMedia.get(id)).filter(Boolean);
 if(sceneCaptures.length)$('#detail-content').insertAdjacentHTML('beforeend',`<h3>Composição no motor</h3><p>Capturas desta pessoa em estados preparados. Não representam uma partida humana ou todos os encontros.</p><div class="asset-grid">${sceneCaptures.map(assetCard).join('')}</div>`);
 function setPose(a){$('#character-image').src=a.url;$('#character-image').alt=`${c.name} — ${nice(a.variant)}`;$('#pose-info').textContent=`${a.path} · ${a.variantType}. Aliases: ${list(a.aliases).join(', ') || 'nenhum localizado'}.`;$$('[data-pose]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.pose===a.id)));}
 if(initial)setPose(initial);
 $('#pose-buttons').addEventListener('click',e=>{const b=e.target.closest('[data-pose]');if(b)setPose(assets.get(b.dataset.pose));});
}
$('#cast-search').addEventListener('input',renderCast);$('#cast-route').addEventListener('change',renderCast);$('#cast-clear').addEventListener('click',()=>{$('#cast-search').value='';renderCast();$('#cast-search').focus();});renderCast();

const lightSets=[['Quarto do estudante','quarto/quarto_manha_base','quarto/quarto_noite_base'],['Consultório · Instituto XX','interiores/saude_consultorio_dia','interiores/saude_consultorio_noite'],['Sala de vidro · Trocado','interiores/trocado_entrevista_dia','interiores/trocado_entrevista_noite'],['Central de atendimento · Farol','interiores/farol_central_dia','interiores/farol_central_noite']];
$('#light-comparison').innerHTML=lightSets.map((v,i)=>`<details${i===0?' open':''}><summary>${esc(v[0])} · comparar dia e noite</summary><div class="comparison"><figure><img id="light-${i}" src="${fileURL('game/images/evolucao/'+v[1]+'.png')}" alt="${esc(v[0])} de dia" width="1672" height="941" loading="lazy"><figcaption id="light-caption-${i}">${esc(v[0])} · dia · arquivo de cenário, sem os objetos sobrepostos.</figcaption></figure><div class="segmented" role="group" aria-label="Iluminação de ${esc(v[0])}"><button data-light-set="${i}" data-light-mode="1" aria-pressed="true">Dia</button><button data-light-set="${i}" data-light-mode="2" aria-pressed="false">Noite</button></div></div></details>`).join('');
$('#light-comparison').addEventListener('click',e=>{const b=e.target.closest('[data-light-set]');if(!b)return;const i=Number(b.dataset.lightSet),mode=Number(b.dataset.lightMode),v=lightSets[i],name=mode===1?'dia':'noite';$(`#light-${i}`).src=fileURL('game/images/evolucao/'+v[mode]+'.png');$(`#light-${i}`).alt=`${v[0]} de ${name}`;$(`#light-caption-${i}`).textContent=`${v[0]} · ${name} · arquivo de cenário, sem os objetos sobrepostos.`;$$(`[data-light-set="${i}"]`).forEach(x=>x.setAttribute('aria-pressed',String(x===b)));});
$('#background-grid').innerHTML=D.assets.filter(a=>a.category==='background').map(assetCard).join('');

$('#mechanic-list').innerHTML=G.mechanics.map(m=>`<article class="mechanic" id="mechanic-${esc(m.id)}"><div class="mechanic-header"><h3>${esc(m.title)}</h3><span class="badge">${esc(m.status)}</span>${m.id.startsWith('oficina-')?'<span class="badge">Protótipo interativo no jogo</span>':''}</div>${paragraphs(m.description)}${bullets(m.how)}<div class="columns"><div><h4>O que fica na partida</h4>${paragraphs(m.persistence)}</div><div><h4>O que se vê</h4>${paragraphs(m.visual)}</div></div>${m.assets?.length?`<details><summary>Artes relacionadas</summary><div class="asset-grid">${assetCards(m.assets)}</div></details>`:''}${sources(m.sources)}</article>`).join('');
$('#capture-grid').innerHTML=captures.map(assetCard).join('');
$('#artifact-list').innerHTML=G.artifacts.map(a=>`<article class="document"><p class="eyebrow">${esc(names[a.route] || a.route || 'Todas as rotas')}</p><span class="badge">${esc(a.kind || 'Documento da partida')}</span><h3>${esc(a.title)}</h3>${paragraphs(a.description)}<p><strong>Quando aparece:</strong> ${esc(a.unlock)}</p><p><strong>Como rever:</strong> ${esc(a.revisit)}</p>${a.assets?.length?`<div class="asset-grid">${assetCards(a.assets)}</div>`:''}${sources(a.source)}</article>`).join('');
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
const joice=chars.get('joice');
$('#joice-wardrobes').innerHTML=joice?list(joice.wardrobes).map(w=>{const files=w.assetIds.map(id=>assets.get(id)).filter(Boolean),active=list(aliasDeclarations.get('joice '+w.id+'_neutral')?.assetIds),a=files.find(a=>active.includes(a.id))||files.find(a=>/_neutral\./.test(a.path))||files[0];return `<button class="cast-card" data-character="joice" data-initial-pose="${esc(a?.id)}"><span class="portrait">${a?thumb(a):'Sem arquivo associado'}</span><span class="card-copy"><strong>${esc(wardrobeNames[w.id]||nice(w.id))}</strong><small>${w.assetIds.length} arquivos · ${esc(w.expressions.map(e=>expressionNames[e]||nice(e)).join(' · '))}</small><small>Ver expressões desta roupa ↗</small></span></button>`;}).join(''):'<p class="empty">As artes de Joice ainda não estão nesta fotografia.</p>';
// Conceitos produzidos ficam na mesma consulta visual, sem virar figurinos integrados no inventário do jogo.
const joiceConcepts=[
 {id:'casual-preto',title:'Casual preto',description:'Vestido preto assimétrico, saia com pregas e sandálias. O chiclete é uma expressão da mesma roupa.',poses:[
  {file:'casual-preto.png',title:'Base',sha256:'9b0f3a59585de298813cb449520511782abecef0b6b65f929e7561ca73c31826'},
  {file:'casual-preto-chiclete.png',title:'Chiclete',sha256:'043a234bb45c1961665d52abc33f4a06eea9352f6b4a0909105912d7d2e57756'}]},
 {id:'praia',title:'Praia',description:'Camisa azul listrada aberta, top preto, shorts claros, óculos no cabelo e chinelos de dedo.',poses:[
  {file:'praia.png',title:'Base · chinelos de dedo',sha256:'63d4597a8b8eddfa7aaff241d87c2e8342f573fb2d23e02b4e3e074bcb918b0a'}]}
];
const joiceConceptPath=pose=>'docs/arte/sidequests/joice/'+pose.file;
const joiceConceptURL=pose=>fileURL(joiceConceptPath(pose))+'?v='+pose.sha256.slice(0,16);
$('#joice-wardrobes').insertAdjacentHTML('beforeend',joiceConcepts.map(c=>`<button class="cast-card" data-joice-concept="${esc(c.id)}"><span class="portrait"><img src="${esc(joiceConceptURL(c.poses[0]))}" alt="Joice · ${esc(c.title)} · arte produzida fora do jogo" width="1024" height="1536" loading="lazy"></span><span class="card-copy"><strong>${esc(c.title)}</strong><span class="badge">Arte produzida · fora do jogo</span><small>${c.poses.length} arquivo(s) · ${esc(c.poses.map(p=>p.title).join(' · '))}</small><small>Ver expressões desta roupa ↗</small></span></button>`).join(''));
$('#joice-wardrobes').addEventListener('click',e=>{
 const button=e.target.closest('[data-joice-concept]');if(!button)return;
 const concept=joiceConcepts.find(c=>c.id===button.dataset.joiceConcept);if(!concept)return;
 const first=concept.poses[0];
 modal(`<h2 id="detail-title">Joice · ${esc(concept.title)}</h2><p><span class="badge">Arte produzida · fora do jogo</span></p><div class="character-detail"><div><img id="joice-concept-image" src="${esc(joiceConceptURL(first))}" alt="Joice · ${esc(concept.title+' · '+first.title)}" width="1024" height="1536"></div><div><p>${esc(concept.description)}</p><p>Conceito já gerado e revisado. Não substitui as cinco roupas atuais, não tem alias de personagem e ainda não aparece no jogo.</p><div id="joice-concept-poses" class="pose-buttons">${concept.poses.map((p,i)=>`<button data-concept-pose="${i}" aria-pressed="${i===0}">${esc(p.title)}</button>`).join('')}</div><p id="joice-concept-caption" class="small"></p><p><a id="joice-concept-original" href="${esc(joiceConceptURL(first))}" target="_blank" rel="noopener">Abrir PNG original ↗</a></p>${sources(['docs/arte/sidequests/joice/README.md','docs/arte/sidequests/joice/proveniencia.json'])}<p class="small">A expressão de chiclete é estática; não é outra roupa. O primeiro estudo de praia com sandálias ficou no histórico e não é uma opção atual.</p></div></div>`,'JOICE · FIGURINO PRODUZIDO');
 function selectPose(index){
  const pose=concept.poses[index];if(!pose)return;
  $('#joice-concept-image').src=joiceConceptURL(pose);$('#joice-concept-image').alt=`Joice · ${concept.title} · ${pose.title}`;
  $('#joice-concept-caption').textContent=`${pose.title} · ${joiceConceptPath(pose)}`;
  $('#joice-concept-original').href=joiceConceptURL(pose);
  $$('#joice-concept-poses [data-concept-pose]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.conceptPose)===index)));
 }
 $('#joice-concept-poses').addEventListener('click',event=>{const poseButton=event.target.closest('[data-concept-pose]');if(poseButton)selectPose(Number(poseButton.dataset.conceptPose));});
 selectPose(0);
});
const routine=list(D.companion?.routine);
$('#joice-routine').innerHTML=routine.length?`<div class="table-wrap"><table class="source-table"><caption>Rotina declarada, sujeita ao convite e ao estado da partida</caption><thead><tr><th scope="col">Semana</th><th scope="col">Ocasião e roupa</th><th scope="col">Tema</th></tr></thead><tbody>${routine.map(r=>`<tr><th scope="row">${r.week}</th><td>${esc(M.pois.find(p=>p.id===r.poi)?.nome||r.poi)}<br><small>${esc(wardrobeNames[r.roupa]||nice(r.roupa))}</small></td><td>${esc(r.tema)}</td></tr>`).join('')}</tbody></table></div>${sources(D.companion.source)}`:'<p class="empty">Rotina não incluída nesta fotografia.</p>';
$('#joice-homes').innerHTML=D.assets.filter(a=>/\/evolucao\/joice\/casa_(dia|tarde|noite|chuva)\.png$/.test(a.path)).map(assetCard).join('');
$('#joice-notebook').innerHTML=D.assets.filter(a=>a.path.endsWith('/joice/caderno_colecao.png')).map(assetCard).join('');
$('#joice-swatches').innerHTML=D.assets.filter(a=>a.path.endsWith('/joice/amostras_tecido.png')).map(assetCard).join('');
const lessons=D.education||{};
$('#lesson-grid').innerHTML=Object.entries(lessons.themes||{}).map(([id,t])=>`<article class="document"><span class="badge">Protótipo didático no jogo</span><h3>${esc(t.titulo)}</h3>${paragraphs(t.resumo)}<p><strong>O que experimentar:</strong> ${esc(t.pergunta)}</p>${paragraphs(t.nota)}${t.ideias?.length?`<h4>Ideias para retomar</h4>${bullets(t.ideias.map(i=>i[1]))}`:''}${sources(lessons.source)}</article>`).join('')||'<p class="empty">Os temas de aula ainda não estão nesta fotografia.</p>';
$('#lesson-applications').innerHTML=Object.entries(lessons.applications||{}).map(([route,text])=>`<article class="document"><p class="eyebrow">${esc(routeLabel(route))}</p><h3>Aplicar no instrumento da rota</h3>${paragraphs(text)}</article>`).join('');
$('#brand-assets').innerHTML=assetCards(D.brandAssetIds);
const harmonized=D.assets.filter(a=>a.path.includes('/harmonizacao/'));
$('#harmonization-count').textContent=`${harmonized.length} de 15 arquivos do lote estão rastreados nesta fotografia. A integração no jogo é verificada separadamente.`;
$('#harmonization-grid').innerHTML=harmonized.map(assetCard).join('')||'<p class="empty">O lote ainda não está no inventário rastreado desta fotografia. Integração em curso.</p>';
const sharedPreviewCaptures=captures.filter(c=>/(?:joice[_-]previa|previa[_-]joice)/i.test(c.path));
$('#joice-interface-captures').innerHTML=sharedPreviewCaptures.map(assetCard).join('');
if(sharedPreviewCaptures.length)$('#joice-interface-capture-state').textContent=`${sharedPreviewCaptures.length} fixtures renderizadas: uma prévia por rota. Compartilhar, cancelar, teclado e save/load foram verificados em 12 casos e 36 asserções; as imagens registram somente o estado preparado.`;
$('#joice-scene-captures').innerHTML=captures.filter(c=>/\/joice_(campus|casa|passeio|chuva|celebracao)_(neutral|thinking|positive|caring|laugh)_/.test(c.path)).map(assetCard).join('');
$('#joice-notebook-capture').innerHTML=captures.filter(c=>/\/joice_caderno_/.test(c.path)).map(assetCard).join('');
$('#lesson-captures').innerHTML=captures.filter(c=>/\/faculdade_/.test(c.path)).map(assetCard).join('');
$('#harmonization-captures').innerHTML=captures.filter(c=>/\/harmonizacao_/.test(c.path)).map(assetCard).join('');
$('#contacts-captures').innerHTML=captures.filter(c=>/\/contatos_(completos|fim|so_joice)_/.test(c.path)).map(assetCard).join('');
$('#joice-opening-captures').innerHTML=captures.filter(c=>c.path.endsWith('/joice_mensagem_abertura.png')).map(assetCard).join('');
$('#joice-house-captures').innerHTML=captures.filter(c=>/\/joice_casa_(props|referencias)_/.test(c.path)).map(assetCard).join('');
$('#capacity-captures').innerHTML=captures.filter(c=>/\/faculdade_capacidade_/.test(c.path)).map(assetCard).join('');
$('#notebook-choice-captures').innerHTML=captures.filter(c=>/\/notebook_(antes_da_vaga|rota_(saude|startup|corporativo))\.png$/.test(c.path)).map(assetCard).join('');
$('#revision10-summary').innerHTML=`<div class="revision10-grid">${list(G.revision10?.cards).map(c=>`<article class="document"><h3>${esc(c.title)}</h3>${paragraphs(c.description)}${sources(c.sources)}</article>`).join('')}</div>`;
$('#revision10-questions').innerHTML=bullets(G.revision10?.questions);
if(G.productIdentities){
 const products=G.productIdentities;
 const captureFigure=c=>`<figure class="product-capture"><a href="${esc(fileURL(c.path))}" target="_blank" rel="noopener" aria-label="Abrir captura original: ${esc(c.title)}"><img src="${esc(fileURL(c.path))}" alt="${esc(c.title)}" width="${Number(c.width)}" height="${Number(c.height)}" loading="lazy"></a><figcaption>${historicalProductCaptures.has(c.path)?'<strong>Identidade anterior · não valida a revisão atual.</strong> ':''}${esc(c.title)} · ${Number(c.width)} × ${Number(c.height)} px · captura nativa do motor</figcaption></figure>`;
 const productCards=list(products.cards).map(p=>`<article class="document product-card" id="produto-${esc(p.id)}"><div class="product-heading"><img src="${esc(fileURL(p.icon))}" alt="Símbolo do ${esc(p.name)}" width="64" height="64"><div><p class="eyebrow">${esc(routeLabel(p.route))}</p><h3>${esc(p.name)}</h3></div></div>${p.status?`<p class="badge">${esc(p.status)}</p>`:''}<p>${esc(p.description)}</p><ul class="product-palette" aria-label="Paleta do ${esc(p.name)}">${list(p.palette).map(c=>`<li><span class="product-swatch" style="background:${/^#[0-9a-f]{6}$/i.test(c.value)?c.value:'#ffffff'}" aria-hidden="true"></span><span>${esc(c.name)} <code>${esc(c.value)}</code></span></li>`).join('')}</ul>${p.captures?.[0]?captureFigure(p.captures[0]):''}<details><summary>Fonte maior e bancada do ${esc(p.name)}</summary>${list(p.captures).slice(1).map(captureFigure).join('')}</details>${sources(p.sources)}</article>`).join('');
 $('#revisao10').insertAdjacentHTML('afterend',`<section id="produtos"><div class="section-heading"><p class="eyebrow">${esc(products.status)}</p><h2 tabindex="-1">Três produtos,<br>três identidades.</h2><p>${esc(products.summary)}</p></div><div class="product-identities">${productCards}</div><aside class="notice"><strong>As capturas anteriores continuam identificadas</strong><p>${esc(products.historicalNotice)}</p></aside><article class="document"><p class="eyebrow">Histórias opcionais · planejamento</p><h3>Joice pede ajuda. A cidade tem outros projetos.</h3><p>As 14 histórias e a seção de memórias continuam propostas, sem implementação. Incluem um favor pessoal de Joice e projetos pequenos de arte, loja, academia, voluntariado e cuidado animal, compartilhando lugares e respeitando as três rotas.</p><ul class="bullet-list">${list(products.proposalLinks).map(l=>`<li>${sourceLink(l,l.title)} — ${esc(l.status)}</li>`).join('')}</ul></article></section>`);
 $('.chapters a[href="#revisao10"]')?.insertAdjacentHTML('afterend','<a href="#produtos">Identidades dos produtos</a>');
 const proposals=$('a[href="sidequests.html"]');if(proposals)proposals.textContent='Histórias além do estágio · roteiros e evidências dos 14 favores ↗';
}
$('#city-public-captures').innerHTML=captures.filter(c=>c.path.includes('/capturas/cidade-aberta/')).map(assetCard).join('')||'<p class="empty">As capturas da cidade ainda não foram incluídas nesta fotografia rastreada.</p>';
$('#living-artifacts-captures').innerHTML=captures.filter(c=>c.path.includes('/capturas/artefatos-vivos/')).map(assetCard).join('')||'<p class="empty">As capturas dos artefatos ainda não foram incluídas nesta fotografia rastreada.</p>';
const observer=new IntersectionObserver(entries=>{for(const e of entries)if(e.isIntersecting){$$('.chapters a').forEach(a=>a.classList.toggle('current',a.getAttribute('href')==='#'+e.target.id));}},{rootMargin:'-10% 0px -65% 0px'});$$('main>section').forEach(s=>observer.observe(s));
})();
