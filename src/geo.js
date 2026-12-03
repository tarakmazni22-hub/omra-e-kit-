/* omrae-Kit — Localisation du groupe (offre Pro, démo agences).
   Vue pèlerin : partage de position (consentement), retour à l'hôtel.
   Vue guide : carte radar du groupe, pèlerins éloignés / sans signal.
   Partage réel via le stockage partagé de l'artifact (db) quand il est disponible ; sinon, simulation de démonstration. */
window.GEO=(function(){
 const R_LAT=110574;
 const SITES={
  med:{name:'Médine',c:[24.4672,39.6112],
   hotel:{t:'Hôtel Al-Nour (démo)',x:-330,y:-140},meet:{t:'Point de rendez-vous · Porte 25',x:-215,y:-60},zone:330,
   draw:`<rect x="-260" y="-275" width="540" height="540" rx="6" class="g-plaza"/>
    <rect x="-190" y="-200" width="380" height="400" rx="4" class="g-bld"/>
    <rect x="-155" y="-55" width="80" height="100" class="g-court"/><rect x="-15" y="-55" width="80" height="100" class="g-court"/>
    <rect x="-85" y="85" width="185" height="115" class="g-old"/>
    <circle cx="77" cy="182" r="13" class="g-dome"/>
    <polygon points="310,235 515,255 550,70 525,-70 350,-95 303,40" class="g-baqi"/>
    <text x="430" y="85" class="g-lbl">Al-Baqī‘</text><text x="0" y="-215" class="g-lbl">Masjid an-Nabawi</text><text x="77" y="215" class="g-lbl sm">Dôme vert</text>`},
  mec:{name:'La Mecque',c:[21.4225,39.8262],
   hotel:{t:'Hôtel Al-Ṣafā (démo)',x:-250,y:260},meet:{t:'Point de rendez-vous · Porte du roi Abdelaziz',x:-60,y:200},zone:320,
   draw:`<path d="M-200,-430 L200,-430 L200,-150 A180,180 0 1 1 -200,-150 Z" class="g-bld"/>
    <circle cx="0" cy="0" r="105" class="g-plaza"/><circle cx="0" cy="0" r="58" class="g-court"/>
    <rect x="-7" y="-7" width="14" height="14" class="g-kaaba" transform="rotate(45)"/>
    <rect x="130" y="-330" width="40" height="450" rx="4" class="g-old"/>
    <text x="150" y="140" class="g-lbl sm">Ṣafā</text><text x="150" y="-342" class="g-lbl sm">Marwa</text>
    <text x="0" y="-445" class="g-lbl">Masjid al-Ḥarām</text><text x="0" y="-70" class="g-lbl sm">Kaaba</text>`}};
 const toLL=(s,x,y)=>[s.c[0]-y/R_LAT,s.c[1]+x/(111320*Math.cos(s.c[0]*Math.PI/180))];
 const toXY=(s,lat,lon)=>[(lon-s.c[1])*111320*Math.cos(s.c[0]*Math.PI/180),(s.c[0]-lat)*R_LAT];
 const dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
 const fmtD=m=>m<1000?Math.round(m/10)*10+' m':(m/1000).toFixed(m<10000?1:0).replace('.',',')+' km';
 const dirFr=(dx,dy)=>{const a=(Math.atan2(dx,-dy)*180/Math.PI+360)%360;return['au nord','au nord-est','à l’est','au sud-est','au sud','au sud-ouest','à l’ouest','au nord-ouest'][Math.round(a/45)%8]};
 const ago=t=>{const s=Math.max(0,(Date.now()-t)/1000);return s<60?'à l’instant':s<3600?`il y a ${Math.round(s/60)} min`:`il y a ${Math.round(s/3600)} h`};
 const esc=v=>String(v==null?'':v).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const st={site:null,view:'guide',filter:'all',sel:null,share:false,me:null,meReal:null,err:'',watch:null,tm:null,zoom:1.25,pan:[180,20],real:{},db:null,user:null,uid:null,canGuide:false,lastSent:0};
 try{st.share=localStorage.getItem('oek3:geo-share')==='1'}catch(e){}
 // ---- pèlerins simulés (démo) ----
 const NAMES=['Fatima','Ahmed','Khadija','Youssef','Aïcha','Bilal','Maryam','Ibrahim','Sara','Omar','Nadia','Hamza','Leïla','Karim','Samia','Rachid','Salma','Mehdi','Amina','Ilyes','Zineb','Nabil','Hafsa','Walid','Imane','Sofiane','Houda','Anis','Yasmina','Farid','Asma','Malik','Hind','Tarek','Rania','Samir','Lina','Adel','Kenza','Riad','Nour','Hakim'];
 let SIM=null;
 function simInit(s){let seed=s===SITES.med?13:29;const r=()=>(seed=(seed*16807)%2147483647)/2147483647;const L='ABCDEFGHKLMNRSTZ';
  SIM=NAMES.map((n,i)=>{let x,y,t=Date.now()-r()*60e3;
   if(i===7){x=s===SITES.med?430:150;y=s===SITES.med?60:-200}           // éloigné (Al-Baqī‘ / Marwa)
   else if(i===19){x=s===SITES.med?-620:-560;y=s===SITES.med?-380:-480;t=Date.now()-17*60e3} // sans signal
   else if(i===31){x=s.meet.x+520;y=s.meet.y+330}                        // éloigné
   else if(i<6){x=s.hotel.x+(r()-.5)*40;y=s.hotel.y+(r()-.5)*40}
   else{x=s.meet.x+(r()-.5)*220;y=s.meet.y+(r()-.5)*200}
   return{id:'sim'+i,name:n+' '+L[i%L.length]+'.',x,y,t,vx:(r()-.5)*.6,vy:(r()-.5)*.6,acc:6+r()*20,stale:i===19}})}
 function simStep(dt){if(!SIM)return;const now=Date.now();SIM.forEach(p=>{if(p.stale)return;p.vx+=(Math.random()-.5)*.25;p.vy+=(Math.random()-.5)*.25;p.vx*=.92;p.vy*=.92;p.x+=p.vx*dt*6;p.y+=p.vy*dt*6;if(Math.random()<.2)p.t=now})}
 // ---- stockage partagé (positions réelles) ----
 async function initDB(){if(st.db!==null||!window.claude||!claude.use)return;st.db=false;
  try{const [db,user]=await Promise.all([claude.use('db'),claude.use('user')]);if(!db||!user)return;st.db=db;st.user=user;
   st.uid=await user.id();st.canGuide=!!(await user.canEdit());
   if(st.canGuide){db.collection('positions').onSnapshot(snap=>{const o={};(snap.docs||snap||[]).forEach(d=>{const v=d.data?d.data():d;const id=d.id||v.id;if(v&&v.lat)o[id]=v});st.real=o;paint()},()=>{})}}catch(e){st.db=false}}
 async function sendReal(p){if(!st.db||!st.uid||!st.share)return;const now=Date.now();if(now-st.lastSent<15000)return;st.lastSent=now;
  try{await st.db.doc('positions/'+st.uid).set({lat:+p[0].toFixed(6),lon:+p[1].toFixed(6),acc:Math.round(p[2]||0),t:now})}catch(e){}}
 async function stopReal(){if(st.db&&st.uid){try{await st.db.doc('positions/'+st.uid).delete()}catch(e){}}}
 // ---- ma position ----
 function startWatch(){if(st.watch!=null||!navigator.geolocation)return;
  try{st.watch=navigator.geolocation.watchPosition(p=>{st.meReal=[p.coords.latitude,p.coords.longitude,p.coords.accuracy,Date.now()];st.err='';sendReal(st.meReal);paint()},e=>{st.err=e.code===1?'refus':'indispo';paint()},{enableHighAccuracy:true,maximumAge:10000,timeout:20000})}catch(e){st.err='indispo'}}
 function stopWatch(){if(st.watch!=null&&navigator.geolocation){navigator.geolocation.clearWatch(st.watch)}st.watch=null}
 function setShare(on){st.share=on;try{localStorage.setItem('oek3:geo-share',on?'1':'0')}catch(e){}if(on){startWatch()}else{stopWatch();stopReal()}paint()}
 function myXY(s){if(st.meReal){const xy=toXY(s,st.meReal[0],st.meReal[1]);if(Math.hypot(xy[0],xy[1])<3000)return{xy,real:true,far:false};return{xy:[s.meet.x+40,s.meet.y-30],real:true,far:Math.hypot(xy[0],xy[1])}}return{xy:[s.meet.x+40,s.meet.y-30],real:false,far:false}}
 // ---- rendu ----
 const ICON={pin:'<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>',
  plus:'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>',
  minus:'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M5 12h14"/></svg>',
  ctr:'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/></svg>',
  wa:'<svg viewBox="0 0 24 24" width="17" height="17" fill="currentColor"><path d="M12 2.2a9.7 9.7 0 0 0-8.4 14.6L2.3 21.7l5-1.3A9.7 9.7 0 1 0 12 2.2zm0 17.7c-1.5 0-3-.4-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 1 1 12 19.9z"/></svg>',
  nav:'<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M3 11l18-8-8 18-2-8z"/></svg>',
  phone:'<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h3l1.6 4.2-2 1.3a11 11 0 0 0 6.9 6.9l1.3-2L20 16v3a1.5 1.5 0 0 1-1.6 1.5A16.5 16.5 0 0 1 3.5 5.6 1.5 1.5 0 0 1 5 4z"/></svg>'};
 function people(s){const out=[];const now=Date.now();
  (SIM||[]).forEach(p=>out.push(Object.assign({},p,{sim:true})));
  Object.entries(st.real).forEach(([id,v])=>{const xy=toXY(s,v.lat,v.lon);out.push({id,name:'Pèlerin connecté',x:xy[0],y:xy[1],t:v.t,acc:v.acc,realP:true,stale:now-v.t>10*60e3})});
  out.forEach(p=>{p.d=dist([p.x,p.y],[s.meet.x,s.meet.y]);p.state=(p.stale||now-p.t>10*60e3)?'off':p.d>s.zone?'far':'ok'});return out}
 function mapSVG(s,ps){const me=st.view==='pelerin'?myXY(s):null;
  const pts=ps.map(p=>`<g class="g-p ${p.state}${st.sel===p.id?' sel':''}${p.realP?' rl':''}" data-pid="${esc(p.id)}" transform="translate(${p.x.toFixed(1)},${p.y.toFixed(1)})"><circle r="30" class="hit"/>${p.state==='far'?'<circle r="22" class="ring"/>':''}<circle r="${p.realP?15:12}"/></g>`).join('');
  const mePt=me?`<g class="g-me" transform="translate(${me.xy[0].toFixed(1)},${me.xy[1].toFixed(1)})"><circle r="40" class="pulse"/><circle r="16"/></g>`:'';
  const route=me?`<line x1="${me.xy[0]}" y1="${me.xy[1]}" x2="${s.hotel.x}" y2="${s.hotel.y}" class="g-route"/>`:'';
  return `<svg class="g-map" viewBox="-520 -520 1040 1040" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Carte du groupe : ${esc(s.name)}">
   <defs><pattern id="ggrid" width="100" height="100" patternUnits="userSpaceOnUse"><path d="M100 0H0V100" fill="none" class="g-gl"/></pattern>
   <radialGradient id="gfade"><stop offset=".55" stop-color="#03120D" stop-opacity="0"/><stop offset="1" stop-color="#03120D" stop-opacity=".9"/></radialGradient></defs>
   <g class="g-cam" transform="scale(${st.zoom}) translate(${st.pan[0]},${st.pan[1]})">
    <rect x="-3000" y="-3000" width="6000" height="6000" fill="url(#ggrid)"/>
    ${[200,400,600].map(r=>`<circle r="${r}" class="g-rr"/>`).join('')}
    ${s.draw}
    <circle cx="${s.meet.x}" cy="${s.meet.y}" r="${s.zone}" class="g-zone"/>
    <g transform="translate(${s.hotel.x},${s.hotel.y})" class="g-ho"><rect x="-24" y="-24" width="48" height="48" rx="13"/><path d="M-12 9V-9M-12 2h24v7M12 2a6 6 0 0 0-6-6h-6v6" /></g>
    <text x="${s.hotel.x}" y="${s.hotel.y+52}" class="g-lbl sm">Hôtel</text>
    <g transform="translate(${s.meet.x},${s.meet.y})" class="g-mt"><circle r="18"/><circle r="7" class="c"/></g>
    ${route}${pts}${mePt}
   </g>
   <rect x="-520" y="-520" width="1040" height="1040" fill="url(#gfade)" pointer-events="none"/>
   
  </svg>`}
 function render(view,header){header('Localisation du groupe','groupe');
  const AG=window.AGENCY||{};const day=(()=>{try{const g=AG.group;const D=864e5,t0=new Date();t0.setHours(0,0,0,0);const st0=g.start?new Date(g.start+'T00:00:00'):new Date(t0.getTime()+(g.startOffsetDays||0)*D);return Math.floor((t0-st0)/D)+1}catch(e){return 3}})();
  if(!st.site)st.site=day>=6?'mec':'med';
  simInit(SITES[st.site]);initDB();if(st.share)startWatch();
  view.innerHTML=`<section id="geo" class="geo">
   <div class="g-seg" role="tablist" aria-label="Vue"><button type="button" role="tab" data-gv="guide" aria-selected="${st.view==='guide'}">Vue guide</button><button type="button" role="tab" data-gv="pelerin" aria-selected="${st.view==='pelerin'}">Vue pèlerin</button></div>
   <div class="g-card"><div class="g-top"><div class="g-site" role="tablist" aria-label="Ville"><button type="button" data-gs="med" aria-selected="${st.site==='med'}">Médine</button><button type="button" data-gs="mec" aria-selected="${st.site==='mec'}">La Mecque</button></div><span class="g-live"><i></i>En direct</span></div>
    <div class="g-wrap" id="gwrap"></div>
    <div class="g-tools"><button type="button" data-gz="1" aria-label="Zoomer">${ICON.plus}</button><button type="button" data-gz="-1" aria-label="Dézoomer">${ICON.minus}</button><button type="button" data-gz="0" aria-label="Recentrer">${ICON.ctr}</button></div>
   </div>
   <div id="gpanel"></div>
   <p class="g-note" id="gnote"></p></section>`;
  const v=view.querySelector('#geo');
  v.addEventListener('click',e=>{const b=e.target.closest('button,[data-pid]');if(!b)return;const d=b.dataset;
   if(d.gv){st.view=d.gv;st.sel=null;render(view,header);return}
   if(d.gs){st.site=d.gs;st.sel=null;st.pan=[-SITES[d.gs].meet.x*0.6,-SITES[d.gs].meet.y*0.6];st.zoom=1.25;render(view,header);return}
   if(d.gz){const z=+d.gz;if(z===0){st.zoom=1.25;st.pan=[-(SITES[st.site].meet.x),-(SITES[st.site].meet.y)+40]}else st.zoom=Math.min(4,Math.max(.5,st.zoom*(z>0?1.4:1/1.4)));paint();return}
   if(d.gf){st.filter=d.gf;paint();return}
   if(d.pid){st.sel=st.sel===d.pid?null:d.pid;if(st.sel){const q=people(SITES[st.site]).find(x=>x.id===st.sel);if(q){st.pan=[-q.x,-q.y];if(st.zoom<1.25)st.zoom=1.25}}paint();if(st.sel&&e.target.closest('.g-list'))document.getElementById('geo').scrollIntoView({behavior:'smooth',block:'start'});return}
   if(d.gshare!=null){setShare(!st.share);return}});
  // déplacement de la carte au doigt
  const wrap=v.querySelector('#gwrap');let drag=null;
  wrap.addEventListener('pointerdown',e=>{if(e.target.closest('[data-pid]'))return;drag={x:e.clientX,y:e.clientY,p:st.pan.slice()};wrap.setPointerCapture(e.pointerId)});
  wrap.addEventListener('pointermove',e=>{if(!drag)return;const k=1040/wrap.clientWidth/st.zoom;st.pan=[drag.p[0]+(e.clientX-drag.x)*k,drag.p[1]+(e.clientY-drag.y)*k];paintMap()});
  wrap.addEventListener('pointerup',()=>{drag=null});wrap.addEventListener('pointercancel',()=>{drag=null});
  let last=performance.now();clearInterval(st.tm);st.tm=setInterval(()=>{if(!document.getElementById('geo')){clearInterval(st.tm);stopWatchIfHidden();return}const n=performance.now();simStep((n-last)/1000);last=n;paint()},1000);
  paint()}
 function stopWatchIfHidden(){/* on garde le partage actif tant que l'option est cochée */}
 function paintMap(){const s=SITES[st.site],w=document.getElementById('gwrap');if(!w)return;w.innerHTML=mapSVG(s,people(s).filter(p=>st.filter==='all'||p.state===st.filter))}
 function paint(){const s=SITES[st.site],w=document.getElementById('gwrap'),pn=document.getElementById('gpanel'),note=document.getElementById('gnote');if(!w)return;
  const ps=people(s);paintMap();
  const n={ok:0,far:0,off:0};ps.forEach(p=>n[p.state]++);
  const realN=Object.keys(st.real).length;
  if(st.view==='guide'){
   const list=ps.filter(p=>st.filter==='all'||p.state===st.filter).sort((a,b)=>({far:0,off:1,ok:2}[a.state]-{far:0,off:1,ok:2}[b.state])||b.d-a.d);
   const sel=ps.find(p=>p.id===st.sel);
   pn.innerHTML=`<div class="g-stats"><button type="button" data-gf="all" aria-pressed="${st.filter==='all'}"><b>${ps.length}</b>pèlerins</button><button type="button" data-gf="ok" aria-pressed="${st.filter==='ok'}" class="ok"><b>${n.ok}</b>dans la zone</button><button type="button" data-gf="far" aria-pressed="${st.filter==='far'}" class="far"><b>${n.far}</b>éloignés</button><button type="button" data-gf="off" aria-pressed="${st.filter==='off'}" class="off"><b>${n.off}</b>sans signal</button></div>
    ${sel?selCard(s,sel):''}
    <ul class="g-list">${list.slice(0,60).map(p=>`<li><button type="button" data-pid="${esc(p.id)}" class="${p.state}${st.sel===p.id?' on':''}"><span class="dot"></span><span class="nm"><strong>${esc(p.name)}</strong><small>${p.state==='off'?'Dernier signal '+ago(p.t):p.state==='far'?'À '+fmtD(p.d)+' du point de rendez-vous':'Dans la zone · '+ago(p.t)}</small></span>${p.state==='far'?'<span class="tg">Éloigné</span>':p.state==='off'?'<span class="tg g">Sans signal</span>':''}</button></li>`).join('')}</ul>`;
   note.textContent=(realN?`${realN} position${realN>1?'s':''} réelle${realN>1?'s':''} partagée${realN>1?'s':''} · `:'')+'Démonstration : les 42 pèlerins sont simulés. Zone du groupe : '+fmtD(s.zone)+' autour du point de rendez-vous.';
  }else{
   const me=myXY(s),dh=dist(me.xy,[s.hotel.x,s.hotel.y]),dm=dist(me.xy,[s.meet.x,s.meet.y]);
   const [hl,ho]=toLL(s,s.hotel.x,s.hotel.y),[ml,mo]=me.real&&!me.far?st.meReal:toLL(s,me.xy[0],me.xy[1]);
   const stat=!st.share?'Partage désactivé':st.err==='refus'?'Accès à la position refusé dans le navigateur':st.err==='indispo'?'Position indisponible pour le moment':st.meReal?`Position envoyée ${ago(st.meReal[3])} · précision ${Math.round(st.meReal[2])} m`:'Recherche de ta position…';
   pn.innerHTML=`<div class="g-share ${st.share?'on':''}"><div><strong>Partager ma position avec le guide</strong><small>${esc(stat)}</small></div><button type="button" class="sw" data-gshare role="switch" aria-checked="${st.share}" aria-label="Partager ma position avec le guide"><i></i></button></div>
    ${me.far?`<p class="g-warn">Tu es à ${fmtD(me.far)} de ${esc(s.name)}. Pour la démonstration, ta position est affichée près du point de rendez-vous.</p>`:''}
    <div class="g-back"><div class="ar" style="transform:rotate(${(Math.atan2(s.hotel.x-me.xy[0],-(s.hotel.y-me.xy[1]))*180/Math.PI).toFixed(0)}deg)">${ICON.nav}</div><div><small>Retour à l’hôtel</small><strong>${esc(s.hotel.t)}</strong><span>${fmtD(dh)} ${dirFr(s.hotel.x-me.xy[0],s.hotel.y-me.xy[1])}</span></div></div>
    <div class="g-acts"><a href="https://www.google.com/maps/dir/?api=1&origin=${ml.toFixed(6)},${mo.toFixed(6)}&destination=${hl.toFixed(6)},${ho.toFixed(6)}&travelmode=walking" target="_blank" rel="noopener">${ICON.nav}Itinéraire à pied</a><a href="https://wa.me/${esc((AGW()||{}).whatsapp||'')}?text=${encodeURIComponent('Salam, je suis du groupe '+((window.AGENCY||{}).group||{}).name+'. Voici ma position : https://maps.google.com/?q='+ml.toFixed(6)+','+mo.toFixed(6))}" target="_blank" rel="noopener" class="wa">${ICON.wa}Envoyer ma position</a></div>
    <p class="g-dm">Point de rendez-vous : ${fmtD(dm)} ${dirFr(s.meet.x-me.xy[0],s.meet.y-me.xy[1])}</p>`;
   note.textContent='Ta position n’est visible que par le guide de ton groupe, uniquement pendant le voyage, et tu peux arrêter le partage à tout moment. Sur téléphone, la position est mise à jour quand l’app est ouverte.';
  }}
 const AGW=()=>(window.AGENCY||{}).guide;
 function selCard(s,p){const [la,lo]=toLL(s,p.x,p.y);const g=AGW()||{};
  return `<div class="g-sel ${p.state}"><div><small>${p.state==='far'?'Éloigné du groupe':p.state==='off'?'Sans signal':'Dans la zone'}</small><strong>${esc(p.name)}</strong><span>${fmtD(p.d)} ${dirFr(p.x-s.meet.x,p.y-s.meet.y)} du point de rendez-vous · ${ago(p.t)} · ±${Math.round(p.acc||10)} m</span></div>
   <div class="g-acts"><a href="https://www.google.com/maps/dir/?api=1&destination=${la.toFixed(6)},${lo.toFixed(6)}&travelmode=walking" target="_blank" rel="noopener">${ICON.nav}Aller le chercher</a><a href="tel:${esc(String(g.phone||'').replace(/[^\d+]/g,''))}">${ICON.phone}Appeler</a></div></div>`}
 // ---- carte d'accès depuis l'onglet Groupe ----
 function card(){const AG=window.AGENCY||{};
  return `<a class="g-entry" href="#carte"><span class="g-radar" aria-hidden="true"><i></i><b></b><b></b><b></b></span><span class="t"><small>Nouveau · Localisation</small><strong>Carte du groupe en direct</strong><span>Le guide voit où se trouve chaque pèlerin. Toi, tu retrouves ton hôtel.</span></span></a>`}
 // ---- carte « Je suis perdu » : ma position ----
 function lostHTML(){return `<div class="lost-box lost-pos"><small>Ma position</small><strong class="lp">Recherche…</strong><a class="lost-wa" target="_blank" rel="noopener" hidden>Envoyer ma position au guide (WhatsApp)</a></div>`}
 function lostInit(d){const el=d.querySelector('.lost-pos');if(!el)return;const out=el.querySelector('.lp'),a=el.querySelector('.lost-wa');const g=AGW()||{};
  const show=(la,lo,acc)=>{out.textContent=`${la.toFixed(5)}, ${lo.toFixed(5)}  (±${Math.round(acc)} m)`;a.href=`https://wa.me/${encodeURIComponent(g.whatsapp||'')}?text=${encodeURIComponent('Salam, je suis perdu. Ma position : https://maps.google.com/?q='+la.toFixed(6)+','+lo.toFixed(6))}`;a.hidden=false};
  if(st.meReal){show(st.meReal[0],st.meReal[1],st.meReal[2])}
  if(!navigator.geolocation){out.textContent='Position indisponible sur cet appareil';return}
  try{navigator.geolocation.getCurrentPosition(p=>show(p.coords.latitude,p.coords.longitude,p.coords.accuracy),()=>{if(!st.meReal)out.textContent='Active la localisation pour afficher ta position'},{enableHighAccuracy:true,timeout:15000,maximumAge:30000})}catch(e){out.textContent='Position indisponible'}}
 return{render,card,lostHTML,lostInit}})();
