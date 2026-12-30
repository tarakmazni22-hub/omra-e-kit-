/* omrae-Kit — « Questions aux savants » : fatwas audio de grands savants, traduites en français.
   Les audios sont des fichiers séparés (savants/<id>.mp3), chargés à la demande puis gardés pour le hors-ligne. */
(function(){
 const D=window.SAVANTS_DATA;if(!D)return;
 const CAT=Object.fromEntries(D.cats);
 const STEP={ihram:'ihram',talbiya:'ihram',voyage:'ihram',entree:'mecque',kaaba:'mecque',tawaf:'tawaf',maqam:'tawaf',zamzam:'mecque',say:'sai',taqsir:'sai',fin:'sai',nabawi:'medine',baqi:'medine',quba:'medine',uhud:'medine'};
 const esc=t=>String(t||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])).replace(/ﷺ/g,'<span class="saw">ﷺ</span>');
 const norm=s=>String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[‘’'ʿʾ]/g,'');
 const fmt=s=>{s=Math.max(0,Math.round(s||0));return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
 const SV={
  play:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.2-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z" fill="currentColor"/></svg>',
  pause:'<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6.5" y="5" width="4" height="14" rx="1.3" fill="currentColor"/><rect x="13.5" y="5" width="4" height="14" rx="1.3" fill="currentColor"/></svg>',
  back:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M11 7 6 12l5 5M6 12h9a3 3 0 0 1 0 6"/></svg>',
  mic:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/></svg>',
  chev:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>',
  dl:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M12 4v11m-4.5-4.5L12 15l4.5-4.5M5 19.5h14"/></svg>',
  ext:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M14 5h5v5M19 5l-8 8M17 14v4a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V8a1 1 0 0 1 1-1h4"/></svg>',
  x:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
  search:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>'
 };
 const SCH=Object.fromEntries(D.scholars.map(x=>[x.who,x]));
 const mono=w=>`<span class="sv-av ${w}" aria-hidden="true">${SCH[w].letter}</span>`;
 const short=w=>SCH[w].short;const hon=w=>`<bdi lang="ar">${SCH[w].hon}</bdi>`;
 /* ---------- lecteur partagé ---------- */
 const A=new Audio();A.preload='auto';let cur=null,rate=1;const URLS={};
 async function urlOf(id){if(URLS[id])return URLS[id];const r=await fetch((/\/demo-agences\//.test(location.pathname)?'../':'')+'savants/'+id+'.mp3');if(!r.ok)throw new Error(r.status);URLS[id]=URL.createObjectURL(await r.blob());return URLS[id]}
 async function toggle(id){
  if(cur===id&&!A.paused){A.pause();return}
  if(cur!==id){try{window.OEK&&OEK.pause()}catch(e){}cur=id;sync();try{A.src=await urlOf(id)}catch(e){cur=null;sync();toast('Audio indisponible hors connexion pour l’instant.');return}if(cur!==id)return;A.playbackRate=rate}
  A.play().catch(()=>{})}
 function toast(t){const n=document.createElement('div');n.className='sv-toast';n.textContent=t;document.body.appendChild(n);setTimeout(()=>n.remove(),2600)}
 ['play','pause','ended','loadedmetadata'].forEach(e=>A.addEventListener(e,sync));A.addEventListener('timeupdate',prog);
 function item(id){return D.items.find(x=>x.id===id)}
 function prog(){if(!cur)return;const d=A.duration||item(cur).dur,p=d?A.currentTime/d:0;
  document.querySelectorAll(`[data-sv-bar="${cur}"]`).forEach(b=>b.style.setProperty('--p',p));
  document.querySelectorAll(`[data-sv-t="${cur}"]`).forEach(t=>t.textContent=fmt(A.currentTime)+' / '+fmt(d));
  const m=document.querySelector('.sv-mini .sv-mbar');if(m)m.style.setProperty('--p',p)}
 function sync(){const on=cur&&!A.paused;
  document.querySelectorAll('[data-sv-play]').forEach(b=>{const me=b.dataset.svPlay===cur&&on;b.innerHTML=me?SV.pause:SV.play;b.setAttribute('aria-label',me?'Pause':'Écouter la réponse');b.classList.toggle('on',me)});
  document.querySelectorAll('.sv-card').forEach(c=>c.classList.toggle('playing',c.dataset.id===cur));
  mini();prog()}
 function mini(){let m=document.querySelector('.sv-mini');if(!cur||!location.hash.startsWith('#savants')){if(m)m.remove();return}
  const it=item(cur);if(!m){m=document.createElement('div');m.className='sv-mini';document.body.appendChild(m)}
  m.innerHTML=`${mono(it.who)}<button type="button" class="sv-mtx" data-sv-open="${it.id}"><strong>${esc(it.q)}</strong><small>${short(it.who)} · ${hon(it.who)}</small></button><button type="button" class="sv-mpl" data-sv-play="${it.id}" aria-label="Lecture">${!A.paused?SV.pause:SV.play}</button><button type="button" class="sv-mx" data-sv-close aria-label="Fermer le lecteur">${SV.x}</button><i class="sv-mbar"></i>`}
 window.addEventListener('hashchange',()=>{if(!location.hash.startsWith('#savants')){A.pause();const m=document.querySelector('.sv-mini');if(m)m.remove()}});
 /* ---------- rendu ---------- */
 let cat='',q='',open=null;
 function cardHTML(it){const isO=open===it.id;
  return `<article class="sv-card ${isO?'open':''} ${cur===it.id?'playing':''}" data-id="${it.id}" id="sv-${it.id}">
  <div class="sv-top"><button type="button" class="sv-pl" data-sv-play="${it.id}" aria-label="Écouter la réponse">${cur===it.id&&!A.paused?SV.pause:SV.play}</button>
   <button type="button" class="sv-qb" data-sv-open="${it.id}" aria-expanded="${isO}"><small>${esc(CAT[it.cat])}</small><strong>${esc(it.q)}</strong><span class="sv-who">${short(it.who)} ${hon(it.who)} · ${fmt(it.dur)}</span></button></div>
  <div class="sv-bar" data-sv-bar="${it.id}" aria-hidden="true"><i></i></div>
  ${isO?`<div class="sv-body"><div class="sv-ctl"><span class="sv-t" data-sv-t="${it.id}">0:00 / ${fmt(it.dur)}</span><div class="sv-spd" role="group" aria-label="Vitesse">${[1,0.8].map(r=>`<button type="button" data-sv-rate="${r}" aria-pressed="${rate===r}">${r===1?'Normale':'Lente'}</button>`).join('')}</div></div>
   <p class="sv-k">Réponse du Cheikh · traduction</p><p class="sv-fr">${esc(it.fr)}</p>${it.note?`<p class="sv-note">${esc(it.note)}</p>`:''}
   <details class="sv-ar"><summary>${esc(it.arl||'Texte arabe original')}</summary><p lang="ar" dir="rtl">${esc(it.ar)}</p></details>
   <p class="sv-src">${esc(it.name)} ${hon(it.who)}<br>${esc(it.src)} · <a href="${esc(it.url)}" target="_blank" rel="noopener">voir la source ${SV.ext}</a></p></div>`:''}
 </article>`}
 function list(){const n=norm(q).trim();return D.items.filter(x=>(!cat||x.cat===cat)&&(!n||norm(x.q+' '+x.fr+' '+CAT[x.cat]+' '+x.name).includes(n)))}
 function renderList(){const el=document.getElementById('sv-list');if(!el)return;const L=list();
  el.innerHTML=L.length?L.map(cardHTML).join(''):`<p class="sv-empty">Aucune réponse pour « ${esc(q)} ». Essaie « parfum », « règles », « Zamzam »…</p>`;
  document.querySelectorAll('.sv-cats button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.svCat===cat));sync()}
 function render(view,header,renderDock,h){renderDock('savants');header('Questions aux savants');
  const c=h.slice(7).replace(/^-/,'');cat=CAT[c]?c:'';if(cat)q='';open=null;
  view.innerHTML=`<section class="sv-hero"><div class="sv-glow" aria-hidden="true"></div>
   <span class="sv-eb">Questions aux savants</span>
   <h1>Les réponses <span>des savants</span>, à écouter.</h1>
   <p><b>La voix originale, traduite en français.</b><br>Des réponses courtes aux questions que se pose chaque pèlerin, de l’iḥrām à Médine.</p>
   <div class="sv-sch">${D.scholars.map(x=>`<span>${mono(x.who)}<b>${x.short}</b><small>${D.items.filter(i=>i.who===x.who).length} réponses audio</small></span>`).join('')}</div>
   <button type="button" class="sv-dl" data-sv-dlall>${SV.dl}<span>Tout garder pour le hors-ligne · ${(D.items.reduce((a,x)=>a+x.dur,0)/60|0)} min</span></button></section>
  <label class="sv-search">${SV.search}<input id="sv-q" type="search" placeholder="Parfum, règles, Zamzam, Rawḍa…" value="${esc(q)}" autocomplete="off" aria-label="Rechercher une question"></label>
  <div class="sv-cats" role="group" aria-label="Thèmes"><button type="button" data-sv-cat="" aria-pressed="${!cat}">Tout</button>${D.cats.map(([k,l])=>`<button type="button" data-sv-cat="${k}" aria-pressed="${cat===k}">${l}</button>`).join('')}</div>
  <div id="sv-list" class="sv-list"></div>
  <p class="sv-disc">Chaque fiche indique la source de l’audio. Traduction omrae-Kit, à titre indicatif : en cas de doute, demande à un savant de confiance.</p>`;
  const inp=document.getElementById('sv-q');inp.addEventListener('input',()=>{q=inp.value;renderList()});
  renderList()}
 document.addEventListener('click',async e=>{const t=e.target.closest('[data-sv-play],[data-sv-open],[data-sv-cat],[data-sv-rate],[data-sv-close],[data-sv-dlall]');if(!t)return;
  if(t.dataset.svPlay){e.preventDefault();if(open!==t.dataset.svPlay&&t.classList.contains('sv-pl')){open=t.dataset.svPlay;renderList()}toggle(t.dataset.svPlay)}
  else if(t.dataset.svOpen){open=open===t.dataset.svOpen?null:t.dataset.svOpen;if(t.closest('.sv-mini')){open=t.dataset.svOpen;cat='';q='';const i=document.getElementById('sv-q');if(i)i.value=''}renderList();const c=document.getElementById('sv-'+t.dataset.svOpen);if(c&&t.closest('.sv-mini'))c.scrollIntoView({behavior:'smooth',block:'center'})}
  else if('svCat' in t.dataset){cat=t.dataset.svCat;open=null;renderList()}
  else if(t.dataset.svRate){rate=+t.dataset.svRate;A.playbackRate=rate;document.querySelectorAll('[data-sv-rate]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.svRate===rate))}
  else if('svClose' in t.dataset){A.pause();cur=null;sync()}
  else if('svDlall' in t.dataset){const s=t.querySelector('span');let n=0;t.disabled=true;
   for(const it of D.items){try{await urlOf(it.id)}catch(x){}n++;s.textContent=`Téléchargement… ${n}/${D.items.length}`}
   s.textContent='Disponible hors connexion ✓'}});
 /* lien « Questions sur cette étape » */
 function stepLink(stepId){const c=STEP[stepId];if(!c)return '';const n=D.items.filter(x=>x.cat===c).length;if(!n)return '';
  return `<a class="sv-step" href="#savants-${c}">${mono(D.scholars[0].who)}<span><small>Questions aux savants</small><strong>${esc(CAT[c])} · ${n} réponse${n>1?'s':''} audio</strong></span>${SV.chev}</a>`}
 const homeCard=()=>`<a class="sv-home" href="#savants"><span class="sv-hi">${SV.mic}</span><span class="sv-ht"><small>Nouveau · audio traduit</small><strong>Questions aux savants</strong><span>${D.scholars.length>1?D.scholars.map(x=>x.short).join(', ').replace(/, ([^,]*)$/,' et $1')+' répondent':'Cheikh '+D.scholars[0].short+' répond'} à tes questions</span></span>${SV.chev}</a>`;
 const dockIcon='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v7.5a2 2 0 0 1-2 2H11l-4 3.5V16H6.5a2 2 0 0 1-2-2z"/><path d="M10 8.6a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6.9v.4M12 13.6h.01"/></svg>';
 window.SAV={render,stepLink,homeCard,dockIcon};
})();
