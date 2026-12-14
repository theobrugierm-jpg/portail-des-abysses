/* ========== 6. INTERFACE ========== */
const $=id=>document.getElementById(id);
let view='home',unitTab='mine',filt=-1,sort='rar';
const stars=r=>'★'.repeat(r+1);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function unit(uid){return S.units.find(u=>u.u===uid)}
function cardVars(sp){const s=SPECIES[sp],e=EL[s.e];return `--c1:${e.c1};--c2:${e.c2};--rc:${RHEX[s.r]}`}
function card(u,opt={}){
  const s=SPECIES[u.s],inTeam=S.team.indexOf(u.u);
  return `<button class="card r${s.r}" style="${cardVars(u.s)};${opt.delay!=null?'animation-delay:'+opt.delay+'ms':''}" data-u="${u.u}" aria-label="${esc(s.n)}, ${RAR[s.r].n}, ${EL[s.e].n}">
   <img class="px el" src="${elIcon(s.e)}" alt="">
   ${inTeam>=0&&!opt.noTeam?`<span class="in">${inTeam===0?'Chef':'Éq.'}</span>`:''}
   ${opt.showNew&&u.isNew?'<span class="new">Nouveau</span>':''}
   <img class="px" src="${sprite(u.s)}" alt="">
   <span class="st">${stars(s.r)}</span><span class="nm">${esc(s.n)}</span></button>`;
}
function renderTop(){
  $('vCoins').textContent=S.coins.toLocaleString('fr-FR');
  $('vMana').textContent=S.mana.toLocaleString('fr-FR');
  $('vKeys').textContent=S.keys;
  const lvl=1+Math.floor(S.xp/100);$('plvl').textContent='Niveau '+lvl;$('pxp').style.width=(S.xp%100)+'%';
}

function render(){
  document.querySelectorAll('#nav button').forEach(b=>{if(b.dataset.v===view)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current')});
  $('view').innerHTML=({home,units,summonView,dungeon})[view==='summon'?'summonView':view]();
}

function home(){
  const slots=S.team.map((uid,i)=>{
    const u=uid!=null&&unit(uid);
    if(!u)return `<button class="slot empty ${i===0?'lead':''}" data-slot="${i}"><span class="tag">${i===0?'Chef':'Membre '+(i+1)}</span><span class="plus">+</span>Choisir un monstre</button>`;
    const s=SPECIES[u.s];
    return `<button class="slot ${i===0?'lead':''}" data-u="${u.u}" style="${cardVars(u.s)}"><span class="tag">${i===0?'Chef':'Membre '+(i+1)}</span>
      <img class="px el" src="${elIcon(s.e)}" alt="${EL[s.e].n}" style="width:20px;height:20px">
      <span class="mon"><img class="px" src="${sprite(u.s)}" alt=""></span><span class="ped"></span>
      <b>${esc(s.n)}</b><span class="rlabel" style="--rc:${RHEX[s.r]};font-size:12px">${stars(s.r)}</span></button>`;
  }).join('');
  const pow=S.team.reduce((t,uid)=>{const u=uid!=null&&unit(uid);return t+(u?ustats(u).pow:0)},0);
  const canGift=S.daily!==today();
  const seen=Object.keys(S.seen).length;
  return `<section class="panel"><div class="row" style="justify-content:space-between;margin-bottom:8px"><h2 style="margin:0">Équipe active</h2><span class="hint">Puissance <b style="color:var(--acc)">${pow.toLocaleString('fr-FR')}</b></span></div>
    <div class="team">${slots}</div></section>
   <button class="portal-btn" data-go="summon"><span class="vortex"></span><span><b>Portail d'invocation</b><span>Une clé, une bête d'Erigne. Jusqu'au Très rare à 10 %.</span></span></button>
   <section class="panel gift"><img class="px" src="${icon('gift')}" alt=""><div><b>Offrande du jour</b><p class="hint">${canGift?'+10 clés d\'invocation à récupérer.':'Déjà récupérée. Reviens demain.'}</p></div>
     <button class="big btn-gold" id="gift" ${canGift?'':'disabled'}>Prendre</button></section>
   <section class="panel"><div class="stats3"><div><b>${S.units.length}</b><span>unités</span></div><div><b>${seen}/${NSP}</b><span>bestiaire</span></div><div><b>${S.pulls}</b><span>invocations</span></div></div></section>
   <div style="text-align:center"><button class="linkish" id="reset">Recommencer une partie</button></div>`;
}

function units(){
  const seg=`<div class="seg"><button data-tab="mine" aria-pressed="${unitTab==='mine'}">Mes unités (${S.units.length})</button><button data-tab="dex" aria-pressed="${unitTab==='dex'}">Bestiaire (${Object.keys(S.seen).length}/${NSP})</button></div>`;
  const chips=`<div class="chips"><button class="chip" data-f="-1" aria-pressed="${filt===-1}">Tous</button>${EL.map((e,i)=>`<button class="chip" data-f="${i}" aria-pressed="${filt===i}"><img class="px" src="${elIcon(i)}" alt="">${e.n}</button>`).join('')}</div>`;
  if(unitTab==='dex'){
    const list=SPECIES.filter(s=>!s.hero&&(filt<0||s.e===filt)).sort((a,b)=>b.r-a.r||a.e-b.e);
    return seg+chips+`<div class="grid">${list.map(s=>{const got=S.seen[s.id];
      return `<button class="card r${s.r} ${got?'':'locked'}" style="${cardVars(s.id)}" data-sp="${s.id}" aria-label="${got?esc(s.n):'Inconnu'}"><img class="px el" src="${elIcon(s.e)}" alt=""><img class="px" src="${sprite(s.id)}" alt=""><span class="st">${stars(s.r)}</span><span class="nm">${got?esc(s.n):'???'}</span></button>`}).join('')}</div>`;
  }
  let list=S.units.filter(u=>filt<0||SPECIES[u.s].e===filt);
  list.sort(sort==='rar'?(a,b)=>SPECIES[b.s].r-SPECIES[a.s].r||b.t-a.t:sort==='new'?(a,b)=>b.t-a.t||b.u-a.u:(a,b)=>ustats(b).pow-ustats(a).pow);
  const tools=`<div class="row" style="justify-content:space-between;margin-bottom:10px"><span class="hint">Touche un monstre pour le voir ou l'ajouter à l'équipe.</span>
    <select id="sort" aria-label="Trier"><option value="rar" ${sort==='rar'?'selected':''}>Rareté</option><option value="new" ${sort==='new'?'selected':''}>Plus récents</option><option value="pow" ${sort==='pow'?'selected':''}>Puissance</option></select></div>`;
  return seg+chips+tools+(list.length?`<div class="grid">${list.map(u=>card(u,{showNew:true})).join('')}</div>`:`<p class="empty-msg">Aucun monstre de cet élément pour l'instant.</p>`);
}

function summonView(){
  return `<section class="sum-hero"><h2 style="margin:0">Portail des Abysses</h2><p class="hint">Chaque clé basique tire une rareté, puis une bête d'Erigne de cette rareté.</p>
    <span class="vortex"></span>
    <div class="sum-btns"><button class="big btn-acc" data-sum="1" ${S.keys<1?'disabled':''}>Invoquer ×1<small><img class="px" src="${icon('key')}" alt="">1 clé</small></button>
    <button class="big btn-gold" data-sum="10" ${S.keys<10?'disabled':''}>Invoquer ×10<small><img class="px" src="${icon('key')}" alt="">10 clés</small></button></div>
    <p class="hint" style="margin-top:8px">Tu as <b style="color:var(--ink)">${S.keys}</b> clé${S.keys>1?'s':''}.${S.keys<10?' Récupère l\'offrande du jour dans l\'Accueil.':''}</p></section>
   <section class="panel"><h2 style="font-size:18px">Taux d'apparition</h2><div class="rates">${RAR.map((r,i)=>`<div class="rate"><span style="color:${RHEX[i]}">${r.n}</span><div class="bar"><i style="width:${Math.max(r.w,1)}%;background:${RHEX[i]}"></i></div><em>${String(r.w).replace('.',',')} %</em></div>`).join('')}</div></section>
   <section class="panel spec"><div class="row" style="justify-content:space-between"><h2 style="margin:0;font-size:18px">Clé spéciale</h2><span class="soon">Bientôt</span></div>
    <p class="hint">Les clés spéciales feront venir les personnages importants de l'histoire. Elles arriveront quand ils seront assez nombreux.</p>
    <button class="big btn-dim" disabled style="width:100%">Invocation spéciale</button></section>`;
}

function dungeon(){
  const done=S.dg.bosquet||0;
  return `<section class="panel"><div class="dg-top"><div><h2 style="margin:0">Le Bosquet</h2><p class="hint">Donjon 1 · 3 étages et un boss</p></div>${done?`<span class="okb">Terminé ×${done}</span>`:''}</div>
   <div class="dg-steps">${DG.floors.map((f,i)=>`<div class="dgs ${f.boss?'b':''}"><span class="foes">${f.f.map(k=>`<img class="px" src="${foeImg(k)}" alt="${FOES[k].n}">`).join('')}</span><b>${f.boss?'Boss':'Étage '+(i+1)}</b><small>${f.n}</small></div>`).join('')}</div>
   <p class="hint">Les bêtes du Bosquet sont sous l'emprise d'une ombre venue d'ailleurs : bats-les pour les libérer. Le boss est de Terre : le Feu lui fait plus de dégâts, la Foudre moins.</p>
   <button class="big btn-acc" id="enter" style="width:100%;margin-top:10px">Entrer dans le Bosquet</button>
   <p class="hint" style="margin-top:8px">Récompenses : 300 pièces et 50 mana par étage, puis 1 000 pièces, 200 mana et 5 clés pour le boss.${S.hero==null?' <b style="color:var(--gold)">À la première victoire, un apprenti rejoindra ton équipe.</b>':''}</p></section>
   <section class="panel"><h2 style="font-size:18px">Forces des éléments</h2>${wheel()}
    <p class="hint">Une flèche va du plus fort vers le plus faible : ×1,5 de dégâts dans le bon sens, ×0,67 dans le mauvais.</p></section>
   <section class="panel"><h2 style="font-size:18px">Feuille de route</h2><ol class="steps">
    <li class="ok"><i>1</i><span>Menu, invocations, collection et équipe</span></li>
    <li class="ok"><i>2</i><span>Combat au tour par tour et premier donjon</span></li>
    <li><i>3</i><span>Évolutions des apprentis avec objets et pièces</span></li>
    <li class="ok"><i>4</i><span>Montée de niveau avec le mana</span></li>
    <li><i>5</i><span>Nouveaux donjons</span></li></ol></section>`;
}
function wheel(){
  // Cycle à 4 : Feu(haut) > Terre(droite) > Foudre(bas) > Eau(gauche) > Feu ; Lumière <> Ténèbres à droite
  const P={0:[90,40],2:[150,100],3:[90,160],1:[30,100],4:[240,70],5:[300,70]};
  const arr=(a,b,col)=>{const[x1,y1]=P[a],[x2,y2]=P[b],dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy),ux=dx/L,uy=dy/L;
    return `<line x1="${x1+ux*22}" y1="${y1+uy*22}" x2="${x2-ux*26}" y2="${y2-uy*26}" stroke="${col}" stroke-width="4" marker-end="url(#ah)"/>`};
  const node=i=>`<image href="${elIcon(i)}" x="${P[i][0]-18}" y="${P[i][1]-18}" width="36" height="36" style="image-rendering:pixelated"/><text x="${P[i][0]}" y="${P[i][1]+(i===3||i>3?32:i===0?-24:32)}" text-anchor="middle" fill="#f7ead2" font-size="13" font-family="Pixelify Sans,sans-serif">${EL[i].n}</text>`;
  return `<svg class="wheel" viewBox="0 0 340 200" role="img" aria-label="Feu bat Terre, Terre bat Foudre, Foudre bat Eau, Eau bat Feu. Lumière et Ténèbres se battent mutuellement.">
   <defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="#f7ead2"/></marker></defs>
   ${arr(0,2,'#e2522b')}${arr(2,3,'#9a7440')}${arr(3,1,'#f2c418')}${arr(1,0,'#2f8fe0')}
   <path d="M${P[4][0]+20} ${P[4][1]-8}L${P[5][0]-26} ${P[5][1]-8}" stroke="#efe4c6" stroke-width="4" marker-end="url(#ah)"/>
   <path d="M${P[5][0]-20} ${P[5][1]+8}L${P[4][0]+26} ${P[4][1]+8}" stroke="#9a7ade" stroke-width="4" marker-end="url(#ah)"/>
   ${[0,1,2,3,4,5].map(node).join('')}</svg>`;
}

/* --- Fenêtre de détail d'une unité --- */
function openUnit(uid){
  const u=unit(uid);if(!u)return;u.isNew=false;save();
  const s=SPECIES[u.s],e=EL[s.e],st=ustats(u),MAX=maxStats(),lv=u.lv||1,lm=lvMax(u.s),pos=S.team.indexOf(uid);
  const strong=STRONG[s.e].map(i=>EL[i].n).join(', '),weak=Object.keys(STRONG).filter(k=>STRONG[k].includes(s.e)).map(k=>EL[k].n).join(', ');
  const bar=(lab,v,m)=>`<div class="sb"><span>${lab}</span><div class="bar"><i style="width:${Math.round(v/m*100)}%"></i></div><em>${v.toLocaleString('fr-FR')}</em></div>`;
  $('sheet').innerHTML=`<button class="close" data-close aria-label="Fermer">×</button>
   <div class="det-top" style="${cardVars(u.s)}"><div class="det-art"><img class="px" src="${sprite(u.s)}" alt="${esc(s.n)}"></div>
    <div><h3>${esc(s.full||s.n)}</h3><div class="rlabel">${stars(s.r)} ${RAR[s.r].n}${s.hero?' · Héros':''}</div><div class="elline"><img class="px" src="${elIcon(s.e)}" alt="">${e.n}</div>
    <div class="hint" style="margin-top:6px">Niveau ${lv} / ${lm} · Puissance <b style="color:var(--acc)">${st.pow.toLocaleString('fr-FR')}</b></div></div></div>
   <div class="sbars">${bar('PV',st.hp,MAX.hp)}${bar('Attaque',st.atk,MAX.atk)}${bar('Défense',st.def,MAX.def)}</div>
   ${lv<lm?`<button class="big btn-gold" style="width:100%;margin-bottom:10px" data-lvup="${uid}" ${S.mana<lvCost(u)?'disabled':''}>Niveau ${lv+1} · ${lvCost(u).toLocaleString('fr-FR')} mana</button>`:'<p class="hint" style="text-align:center;margin-bottom:10px">Niveau maximum. Pour aller plus loin, il faudra évoluer.</p>'}
   <p class="matchup">Fort contre <b>${strong}</b> · Faible contre <b>${weak}</b></p>
   <p class="hint" style="margin-bottom:6px">${pos>=0?'Dans l\'équipe. Change sa place ou retire-le :':'Placer dans l\'équipe :'}</p>
   <div class="slots3">${[0,1,2].map(i=>`<button class="big ${pos===i?'btn-acc':'btn-dim'}" data-place="${i}" data-uid="${uid}">${i===0?'Chef':'Membre '+(i+1)}</button>`).join('')}</div>
   ${pos>=0?`<button class="big btn-dim" style="width:100%;margin-top:10px" data-remove="${uid}">Retirer de l'équipe</button>`:''}`;
  $('modal').hidden=false;
}
function openSpecies(sp){
  if(!S.seen[sp]){toast('Pas encore invoqué');return}
  const mine=S.units.filter(u=>u.s===sp).sort((a,b)=>a.t-b.t);
  if(mine.length)openUnit(mine[0].u);
}
function pickFor(slot){
  view='units';unitTab='mine';render();toast('Choisis un monstre pour l\'emplacement '+(slot+1));
}
function closeModal(){$('modal').hidden=true;render()}

/* --- Animation d'invocation --- */
let ovTimer;
function showSummon(got,n){
  const best=Math.max(...got.map(u=>SPECIES[u.s].r));
  const ov=$('ov');ov.style.setProperty('--pc',RHEX[best]);
  $('ovBody').innerHTML=`<span class="vortex"></span><button class="skip" id="skip">Passer ›</button>`;
  ov.hidden=false;ov.className='ov';void ov.offsetWidth;ov.classList.add('charge');
  const fast=matchMedia('(prefers-reduced-motion: reduce)').matches;
  clearTimeout(ovTimer);ovTimer=setTimeout(()=>reveal(got,n,best),fast?50:1500);
  ov._reveal=()=>{clearTimeout(ovTimer);reveal(got,n,best)};
}
function reveal(got,n,best){
  const ov=$('ov');ov.className='ov boom';ov._reveal=null;
  const news=got.filter(u=>u.isNew).length;
  $('ovBody').innerHTML=`<div class="res"><h3>${n===1?'Invocation réussie':'Invocation ×10'}</h3>
    <p class="hint" style="text-align:center;margin-bottom:14px">Meilleur tirage : <span class="best">${RAR[best].n}</span>${news?` · ${news} nouvelle${news>1?'s':''} espèce${news>1?'s':''}`:''}</p>
    <div class="grid ${n===1?'one':''}">${got.map((u,i)=>card(u,{showNew:true,noTeam:true,delay:i*90})).join('')}</div>
    <div class="acts"><button class="big btn-dim" id="ovClose">Continuer</button><button class="big btn-acc" data-sum="${n}" ${S.keys<n?'disabled':''}>Encore ×${n}</button></div></div>`;
}

/* --- Petits utilitaires --- */
let tt;function toast(m){const t=$('toast');t.textContent=m;t.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>t.classList.remove('on'),1800)}
function confirmReset(){
  $('sheet').innerHTML=`<button class="close" data-close aria-label="Fermer">×</button><h3 style="font-size:22px;margin:0 0 6px">Recommencer ?</h3>
   <p class="hint" style="margin-bottom:14px">Tous tes monstres et tes clés seront effacés de ce navigateur.</p>
   <div class="row"><button class="big btn-dim" data-close style="flex:1">Annuler</button><button class="big" style="flex:1;background:#ff5f5f;color:#2a0808" id="doReset">Tout effacer</button></div>`;
  $('modal').hidden=false;
}

