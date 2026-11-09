(() => {
'use strict';
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const escape = value => String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const money = cents => (cents/100).toLocaleString('pt-BR',{style:'currency',currency:'BRL'});

let selectedWord = null;
const criteria = {
 nome:'<strong>Dado</strong> um formulário com o nome obrigatório ausente, <strong>quando</strong> a pessoa tenta concluir o cadastro, <strong>então</strong> o sistema não grava a ficha e informa qual campo precisa ser preenchido.',
 duplicado:'<strong>Dado</strong> um documento já associado a uma ficha da amostra, <strong>quando</strong> a pessoa tenta cadastrar outra ficha com o mesmo documento, <strong>então</strong> o sistema recusa a duplicidade sem gravar uma nova ficha.'
};
$$('[data-ambiguity]').forEach(button=>button.addEventListener('click',()=>{
 selectedWord=button.dataset.ambiguity;
 $$('[data-ambiguity]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
 $('#health-review-title').textContent=selectedWord==='validacao'?'O que precisa ser conferido?':'O que a pessoa precisa saber?';
 $('#health-review-copy').textContent=selectedWord==='validacao'?'“Corretamente” não especifica quais entradas aceitar ou recusar. Escolha um caso e descreva o estado que deve permanecer depois da tentativa.':'“De forma adequada” não informa qual orientação aparece nem se uma ficha foi gravada. O critério precisa ligar mensagem e comportamento.';
 $('#health-apply').disabled=false;
 $('#health-feedback').textContent='Expressão selecionada. Escolha o caso e escreva seu critério observável.';
}));
$('#health-case').addEventListener('change',()=>{
 $('#health-criterion').innerHTML='<span class="empty-marker">CASO ALTERADO · REVISÃO PENDENTE</span><p>Aplique o critério para este novo caso de ensaio.</p>';
 $('#health-feedback').textContent='O caso mudou. O critério anterior não vale como evidência deste caso.';
});
$('#health-apply').addEventListener('click',()=>{
 if(!selectedWord)return;
 $('#health-criterion').innerHTML=`<span class="empty-marker">PROPOSTA OBSERVÁVEL · AMOSTRA FICTÍCIA</span><p>${criteria[$('#health-case').value]}</p>`;
 $('#health-feedback').textContent='Critério escrito no documento demonstrativo. Ele permite comparar entrada, ação e resultado; não implementa a validação.';
});

const modules={total:['Total do período','Saldo visível antes ou depois da lista'],lista:['Lançamentos','Identidade e valor de cada gasto'],adicionar:['Novo lançamento','Entrada local de um gasto de exemplo']};
let order=['total','lista','adicionar'],selected='total',nextId=4,pending=false,undo=null;
let expenses=[];
const initialExpenses=()=>[{id:'almoco',name:'Almoço',category:'Alimentação',cents:2000,icon:'◒'},{id:'transporte',name:'Transporte',category:'Deslocamento',cents:2000,icon:'↗'},{id:'livros',name:'Livros',category:'Estudo',cents:6000,icon:'▤'}];
const total=()=>expenses.reduce((sum,row)=>sum+row.cents,0);
function addHistory(text){const li=document.createElement('li');li.textContent=text;$('#startup-history').append(li);}
function renderOrder(){
 $('#module-order').innerHTML=order.map((id,index)=>`<button class="module-choice" data-module="${id}" aria-pressed="${id===selected}"><span>${index+1}</span><span>${modules[id][0]}<small>${modules[id][1]}</small></span></button>`).join('');
 $$('[data-module]').forEach(b=>b.addEventListener('click',()=>{selected=b.dataset.module;renderOrder();$(`[data-module="${selected}"]`).focus();}));
 $('#move-up').disabled=order.indexOf(selected)===0;
 $('#move-down').disabled=order.indexOf(selected)===order.length-1;
 $('#order-feedback').textContent=`Primeiro: ${modules[order[0]][0]}. A ordem não altera os valores.`;
}
function move(direction){const index=order.indexOf(selected),target=index+direction;if(target<0||target>=order.length)return;[order[index],order[target]]=[order[target],order[index]];renderOrder();renderPhone();addHistory(`${modules[selected][0]} movido para a posição ${target+1}. Total mantido em ${money(total())}.`);const button=direction<0?$('#move-up'):$('#move-down');if(button.disabled)$(`[data-module="${selected}"]`).focus();}
$('#move-up').addEventListener('click',()=>move(-1));$('#move-down').addEventListener('click',()=>move(1));
function renderPhone(){
 const content={
 total:`<section class="phone-module"><p class="module-label">Total do período</p><p class="phone-total"><small>R$</small> ${(total()/100).toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:2})}</p><p class="module-hint">Somente lançamentos desta amostra</p></section>`,
 lista:`<section class="phone-module"><p class="module-label">Lançamentos · ${expenses.length}</p>${expenses.map(row=>`<div class="expense-row"><span class="expense-icon" aria-hidden="true">${row.icon}</span><div><strong>${escape(row.name)}</strong><small>${escape(row.category)}</small></div><span>${money(row.cents)}</span>${row.id==='almoco'?'<button class="expense-delete" id="delete-lunch" aria-label="Excluir Almoço de R$ 20,00">Excluir</button>':''}</div>`).join('')}${undo?'<button id="undo-expense" class="undo-button">Desfazer exclusão do Almoço</button>':''}</section>`,
 adicionar:'<section class="phone-module"><p class="module-label">Novo lançamento de exemplo</p><form id="add-expense" class="quick-add" novalidate><div class="field"><label for="new-expense-value">Valor em reais</label><input id="new-expense-value" inputmode="decimal" placeholder="5,00" maxlength="9" autocomplete="off"></div><button type="submit">Adicionar</button></form><p id="new-expense-feedback" class="module-hint" role="status">Lançamento fictício, sem conta real.</p></section>'
 };
 $('#phone-modules').innerHTML=order.map(id=>content[id]).join('');
 $('#ledger-total').textContent=money(total());$('#transport-preserved').textContent=expenses.some(r=>r.id==='transporte'&&r.cents===2000)?'Preservado · R$ 20':'Ausente';
 if($('#delete-lunch'))$('#delete-lunch').addEventListener('click',()=>{pending=true;$('#expense-confirmation').hidden=false;addHistory(`Abrir confirmação: total continua ${money(total())}.`);$('#expense-cancel').focus();});
 if($('#undo-expense'))$('#undo-expense').addEventListener('click',()=>{expenses=undo.map(r=>({...r}));undo=null;renderPhone();addHistory(`Exclusão desfeita: lista e ordem restauradas; total ${money(total())}.`);$('#delete-lunch')?.focus();});
 $('#add-expense').addEventListener('submit',event=>{event.preventDefault();const value=$('#new-expense-value').value.trim();if(!/^\d{1,5}([,.]\d{1,2})?$/.test(value)){ $('#new-expense-feedback').textContent='Use um valor positivo, como 5,00.';return;}const [whole,fraction='']=value.replace(',','.').split('.'),cents=Number(whole)*100+Number(fraction.padEnd(2,'0'));if(cents<=0){$('#new-expense-feedback').textContent='Informe um valor maior que zero.';return;}expenses.push({id:`exemplo-${nextId++}`,name:'Gasto de exemplo',category:'Amostra local',cents,icon:'+'});undo=null;renderPhone();addHistory(`Gasto fictício de ${money(cents)} adicionado. Total ${money(total())}.`);$('#new-expense-value').focus();});
}
$('#expense-cancel').addEventListener('click',()=>{if(!pending)return;pending=false;$('#expense-confirmation').hidden=true;addHistory(`Exclusão cancelada: Almoço e Transporte permanecem. Total ${money(total())}.`);$('#delete-lunch')?.focus();});
$('#expense-confirm').addEventListener('click',()=>{if(!pending)return;undo=expenses.map(r=>({...r}));expenses=expenses.filter(r=>r.id!=='almoco');pending=false;$('#expense-confirmation').hidden=true;renderPhone();addHistory(`Exclusão confirmada somente para Almoço. Total ${money(total())}; Transporte preservado.`);$('#undo-expense')?.focus();});
$('#expense-confirmation').addEventListener('keydown',event=>{if(event.key==='Escape'){event.preventDefault();$('#expense-cancel').click();}});
function resetStartup(){expenses=initialExpenses();nextId=4;undo=null;pending=false;$('#expense-confirmation').hidden=true;$('#startup-history').innerHTML='<li>Exemplo iniciado com três lançamentos: Almoço 20, Transporte 20 e Livros 60.</li>';renderPhone();}
$('#startup-reset').addEventListener('click',resetStartup);renderOrder();resetStartup();

let ticketState='Em atendimento',solution='',agent='Atendente de ensaio',view='internal',events=[];
function renderTicket(){
 const resolved=ticketState==='Resolvido';
 $('#ticket-state-heading').textContent=ticketState;$('#ticket-state-small').textContent=ticketState;$('#ticket-agent').textContent=agent;$('#public-solution').textContent=solution||'Ainda não registrada.';
 $('#count-active').textContent=resolved?'0':'1';$('#count-resolved').textContent=resolved?'1':'0';
 $(resolved?'#lane-resolved':'#lane-active').append($('#ticket-card'));
 $('#ticket-events').innerHTML=events.map((e,index)=>`<li><span>Evento ${index+1} · cronologia fictícia</span><strong>${escape(e.actor)} · ${escape(e.action)}</strong><p>${escape(e.text)}</p></li>`).join('');
 $('#internal-section').hidden=view!=='internal';$('#public-explanation').hidden=view!=='public';
 $('#view-badge').textContent=view==='internal'?'Visão interna · amostra':'Solicitante · consulta';
 $$('[data-view]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.view===view)));
 $('#run-routine').disabled=resolved||view==='public';$('#resolve-ticket').disabled=resolved;$('#try-empty').disabled=resolved;
 $('#resolution-text').disabled=resolved;
}
function ticketFeedback(text,warning=false){$('#ticket-feedback').textContent=text;$('#ticket-feedback').classList.toggle('warning',warning);}
$$('[data-view]').forEach(b=>b.addEventListener('click',()=>{view=b.dataset.view;renderTicket();ticketFeedback(view==='public'?'Visão de consulta: a nota interna está oculta. Isso demonstra apresentação, sem testar permissão de servidor.':'Visão interna: descrição pública e nota interna têm finalidades diferentes.');}));
function resolveTicket(){const text=$('#resolution-text').value;if(!text.trim()){ticketFeedback('Descrição vazia ou só com espaços: o chamado continua Em atendimento. Estado, solução e histórico permanecem iguais.',true);$('#resolution-text').setAttribute('aria-invalid','true');$('#resolution-text').focus();return;}$('#resolution-text').removeAttribute('aria-invalid');solution=text;agent='Atendente de ensaio';ticketState='Resolvido';events.push({actor:agent,action:'Resolução manual',text:'Solução pública registrada: '+solution});renderTicket();ticketFeedback('Resolução aplicada à amostra: estado, responsável e solução mudaram juntos. A nota interna não foi publicada.');}
$('#resolve-ticket').addEventListener('click',resolveTicket);$('#try-empty').addEventListener('click',()=>{$('#resolution-text').value='   ';resolveTicket();});$('#resolution-text').addEventListener('input',()=>$('#resolution-text').removeAttribute('aria-invalid'));
$('#run-routine').addEventListener('click',()=>{if(ticketState==='Resolvido'||view!=='internal')return;ticketState='Resolvido';agent='sistema';solution='Resolução automática após 72 h sem retorno — texto padrão fictício desta amostra.';events.push({actor:'sistema',action:'Rotina RN-07 · 72 h',text:solution});renderTicket();ticketFeedback('Rotina ensaiada: Resolvido com descrição padrão e autor sistema. O evento anterior foi preservado.');});
function resetTicket(){ticketState='Em atendimento';solution='';agent='Atendente de ensaio';events=[{actor:'Amostra de ensaio',action:'Chamado preparado',text:'Categoria Reset de senha. Para ensaiar RN-07, considere 72 h sem retorno. Este conteúdo não é um chamado real.'}];$('#resolution-text').value='';$('#resolution-text').removeAttribute('aria-invalid');renderTicket();ticketFeedback('Exemplo restaurado. Nenhum dado do jogo foi alterado.');}
$('#ticket-reset').addEventListener('click',resetTicket);resetTicket();
})();
