/* ========== 9. COMBAT ========== */
const fast=matchMedia('(prefers-reduced-motion: reduce)').matches;
const sleep=ms=>new Promise(r=>setTimeout(r,fast?Math.min(ms,120):ms));
const alive=a=>a.filter(f=>f.hp>0);
let B=null;

function elemMod(a,d){if(STRONG[a].includes(d))return 1.5;if(STRONG[d].includes(a))return 0.67;return 1}
function hitCalc(a,d,mult){const em=elemMod(a.e,d.e),v=0.92+Math.random()*0.16;return {dmg:Math.max(1,Math.round(a.atk*mult*em*v*300/(300+d.def))),em}}
const effTxt=em=>em>1?' : efficace !':em<1?' : peu efficace…':'';

function startDungeon(){
  const team=S.team.map(id=>id!=null&&unit(id)).filter(Boolean);
  if(!team.length){toast('Place au moins un monstre dans ton équipe');return}
  B={floor:0,turn:1,target:0,busy:false,auto:false,screen:'fight',earned:{coins:0,mana:0,keys:0},
    team:team.map((u,i)=>{const s=SPECIES[u.s],st=ustats(u);return {id:'p'+i,n:s.n,e:s.e,sp:u.s,hits:HITS[s.r],img:sprite(u.s),max:st.hp,hp:st.hp,atk:st.atk,def:st.def,g:0,acted:false}})};
  loadFloor();$('bt').hidden=false;drawB();
}
function loadFloor(){
  const fl=DG.floors[B.floor];
  B.foes=fl.f.map((k,i)=>{const f=FOES[k];return {id:'f'+i,k,n:f.n,e:f.e,img:foeImg(k),boss:!!f.boss,max:f.hp,hp:f.hp,atk:f.atk,def:f.def}});
  B.target=0;B.turn=1;B.fx=null;B.team.forEach(p=>p.acted=false);
  B.log=fl.boss?'Le Groin-Moussu surgit des fougères !':'Étage '+(B.floor+1)+' : '+fl.n+'. Touche un monstre de ton équipe pour attaquer.';
}
async function act(i){
  if(!B||B.busy||B.screen!=='fight')return;
  const p=B.team[i];if(!p||p.hp<=0||p.acted)return;
  B.busy=true;
  let t=B.foes[B.target];if(!t||t.hp<=0){t=alive(B.foes)[0];B.target=B.foes.indexOf(t)}
  const sp=p.g>=100,{dmg,em}=hitCalc(p,t,sp?2.5:1);
  p.acted=true;p.g=sp?0:Math.min(100,p.g+34);
  B.log=(sp?p.n+' lance son coup spécial sur ':p.n+' attaque ')+t.n+effTxt(em);
  // L'attaque est découpée en plusieurs coups (voir HITS dans donnees.js)
  const parts=sp?HITS_SP:p.hits;let left=dmg;
  // Unité animée (nouvelle DA) : on joue l'attaque, les dégâts tombent à l'image d'impact
  const anim=HD[p.sp]&&ANIM[HD[p.sp].anim].attaque;
  if(anim){B.fx={a:p.id,hits:[],t0:animT};drawB();await sleep(ATK_IMPACT)}
  for(let k=0;k<parts.length&&t.hp>0;k++){
    const n=k===parts.length-1?left:Math.max(1,Math.round(dmg*parts[k]/100));left-=n;
    t.hp=Math.max(0,t.hp-n);B.fx={a:p.id,hits:[{t:t.id,n,em}],t0:anim?B.fx.t0:null};drawB();await sleep(k===parts.length-1?450:170);
  }
  if(t.hp<=0){t.img=freeImg(t.k);B.log=t.n+(t.boss?' reprend ses esprits !':' est libéré de l\'emprise !');const nx=alive(B.foes)[0];if(nx)B.target=B.foes.indexOf(nx);B.fx=null;drawB();await sleep(300)}
  B.busy=false;
  if(!B)return;
  if(!alive(B.foes).length)return floorWon();
  if(alive(B.team).every(q=>q.acted))return enemyPhase();
  if(B.auto)autoStep();
}
async function autoStep(){
  if(!B||!B.auto||B.busy||B.screen!=='fight')return;
  const i=B.team.findIndex(p=>p.hp>0&&!p.acted);if(i<0)return;
  await sleep(250);if(B&&B.auto&&!B.busy)act(i);
}
async function enemyPhase(){
  B.busy=true;
  for(const f of B.foes){
    if(f.hp<=0||!alive(B.team).length)continue;
    await sleep(350);if(!B)return;
    if(f.boss&&B.turn%3===0){
      B.fx={a:f.id,hits:alive(B.team).map(p=>{const {dmg,em}=hitCalc(f,p,1.3);p.hp=Math.max(0,p.hp-dmg);p.g=Math.min(100,p.g+20);return {t:p.id,n:dmg,em}})};
      B.log='Charge du Groin-Moussu ! Toute l\'équipe est touchée.';
    }else{
      const al=alive(B.team),p=al[Math.floor(Math.random()*al.length)],{dmg,em}=hitCalc(f,p,1);
      p.hp=Math.max(0,p.hp-dmg);p.g=Math.min(100,p.g+20);
      B.fx={a:f.id,hits:[{t:p.id,n:dmg,em}]};B.log=f.n+' attaque '+p.n+effTxt(em);
    }
    drawB();await sleep(600);if(!B)return;
  }
  B.busy=false;B.fx=null;
  if(!alive(B.team).length){B.screen='lose';drawB();return}
  B.turn++;B.team.forEach(p=>p.acted=false);
  B.log=B.foes.some(f=>f.boss&&f.hp>0)&&B.turn%3===0?'Le Groin-Moussu gratte le sol… il prépare une charge !':'Tour '+B.turn+' : à toi de jouer.';
  drawB();if(B.auto)autoStep();
}
function floorWon(){
  const fl=DG.floors[B.floor],r=fl.boss?DG.rew.boss:DG.rew.floor;
  for(const k in r)B.earned[k]+=r[k];
  S.coins+=r.coins||0;S.mana+=r.mana||0;S.keys+=r.keys||0;S.xp+=fl.boss?60:20;
  if(fl.boss){S.dg.bosquet=(S.dg.bosquet||0)+1;B.screen='win'}
  else{B.screen='floor';B.team.forEach(p=>p.hp=Math.min(p.max,p.hp+Math.round(p.max*0.3)))}
  save();renderTop();B.fx=null;B.auto=false;drawB();
}
function chooseHero(){
  const h=HEROES[B.pick];if(S.hero!=null)return;
  const u=addUnit(S,h.id);S.hero=h.id;
  S.team=[u.u,S.team[0],S.team[1]];   // le héros devient Chef, les autres glissent d'une place
  save();B.screen='heroDone';drawB();
}
// --- Dialogues (1re traversée du Bosquet) ---
function talk(key,then){B.talk={l:TALK[key],i:0,then,back:B.screen};B.screen='talk';B.auto=false;drawB()}
function talkHtml(){const[w,t]=B.talk.l[B.talk.i],p=WHO[w],last=B.talk.i===B.talk.l.length-1;
  return `<div class="talk"><div class="who ${p.side}"><img src="${p.img()}" alt=""${p.hd?' class="hd"':''}${p.anim?` data-anim="${p.anim}"`:''}></div><div class="bub"><b>${p.n}</b>${esc(t)}</div><button class="big btn-acc" id="bTalk">${last?'Continuer':'Suite'}</button></div>`}
function leaveDungeon(){$('bt').hidden=true;B=null;renderTop();render()}

/* --- Affichage du combat --- */
function drawB(){
  if(!B)return;const el=$('bt'),fl=DG.floors[B.floor],fx=B.fx||{},hits=fx.hits||[];
  if(B.screen==='hero'||B.screen==='heroDone'){el.innerHTML=heroScreen();return}
  const num=id=>{const m=hits.find(z=>z.t===id);return m?`<span class="dmg ${m.em>1?'up':m.em<1?'down':''}">${m.n}${m.em>1?' !':''}</span>`:''};
  const ft=(f,side,i)=>{
    const tg=side==='f'&&B.target===i&&f.hp>0&&B.screen==='fight';
    const cls=`ft ${side} ${f.boss?'boss':''} ${f.hp<=0?(side==='f'?'freed':'ko'):''} ${fx.a===f.id?'atk':''} ${hits.some(z=>z.t===f.id)?'hit':''}`;
    const hd=side==='p'&&HD[f.sp],atk=hd&&fx.a===f.id&&fx.t0!=null,an=hd&&HD[f.sp].anim+(atk?':attaque':':attente');
    const im=hd?`<img class="px spr hd" src="${animSrc(an,atk?fx.t0:0)}" data-anim="${an}"${atk?` data-t0="${fx.t0}"`:''} alt="">`:`<img class="px spr" src="${f.img}" alt="">`;
    const inner=`${tg?'<span class="mark">▼</span>':''}<span class="stand">${im}</span>${num(f.id)}<span class="hpb"><i style="width:${f.hp/f.max*100}%"></i></span><small><img class="px" src="${elIcon(f.e)}" alt="">${esc(f.n)}</small>`;
    return side==='f'?`<button class="${cls}" data-tg="${i}" aria-label="Cibler ${esc(f.n)}">${inner}</button>`:`<div class="${cls}">${inner}</div>`;
  };
  const dots=DG.floors.map((f,i)=>`<i class="${i<B.floor?'done':i===B.floor?'on':''}"></i>`).join('');
  const earned=`${B.earned.coins} pièces · ${B.earned.mana} mana${B.earned.keys?' · '+B.earned.keys+' clés':''}`;
  let pan='';
  if(B.screen==='talk')pan=talkHtml();
  if(B.screen==='floor')pan=`<div class="res-pan"><h3>Étage ${B.floor+1} terminé !</h3><p>+${DG.rew.floor.coins} pièces · +${DG.rew.floor.mana} mana</p><p class="hint">Ton équipe reprend son souffle : +30 % de PV, les monstres KO se relèvent.</p><button class="big btn-acc" id="bNext">${B.floor===2?'Affronter le boss':'Étage suivant'}</button></div>`;
  if(B.screen==='win')pan=`<div class="res-pan"><h3>Le Bosquet est libéré !</h3><p>Libéré de l'emprise, le Groin-Moussu s'éloigne dans les fougères.</p><p class="hint">Gagné : ${earned}</p>${S.hero==null?`<button class="big btn-gold" id="bHero">Des apprentis t'attendent…</button>`:`<button class="big btn-acc" id="bLeave">Retour au donjon</button>`}</div>`;
  if(B.screen==='lose')pan=`<div class="res-pan"><h3>Défaite…</h3><p class="hint">Ton équipe est KO à ${fl.boss?'l\'antre du boss':'l\'étage '+(B.floor+1)}. Tu gardes ce que tu as gagné : ${earned}.</p><div class="row" style="justify-content:center"><button class="big btn-dim" id="bLeave">Quitter</button><button class="big btn-acc" id="bRetry">Réessayer</button></div></div>`;
  if(B.screen==='flee')pan=`<div class="res-pan"><h3>Quitter le donjon ?</h3><p class="hint">Tu gardes ce que tu as déjà gagné : ${earned}.</p><div class="row" style="justify-content:center"><button class="big btn-dim" id="bStay">Continuer</button><button class="big btn-acc" id="bLeave">Quitter</button></div></div>`;
  const cards=B.team.map((p,i)=>`<button class="bc ${p.hp<=0?'ko':p.acted?'done':''} ${p.g>=100&&p.hp>0&&!p.acted?'full':''}" data-act="${i}" style="${cardVars(p.sp)}" ${p.hp<=0?'disabled':''}>
     <img class="px" src="${p.img}" alt=""><span><b>${esc(p.n)}</b><span class="hpb"><i style="width:${p.hp/p.max*100}%"></i></span><span class="gb"><i style="width:${p.g}%"></i></span>
     <em>${p.hp<=0?'KO':p.acted?'A agi':p.g>=100?'Spécial prêt !':Math.ceil(p.hp)+' PV'}</em></span></button>`).join('');
  el.innerHTML=`<div class="bhead"><b>${DG.n} · ${fl.boss?'Boss':'Étage '+(B.floor+1)}</b><span class="dots">${dots}</span><button class="linkish" id="bFlee" ${B.busy||B.screen!=='fight'?'disabled':''}>Fuir</button></div>
   <div class="field ${fl.boss?'bossfl':''}"><div class="side">${B.team.map((p,i)=>ft(p,'p',i)).join('')}</div>${fl.boss?guestHtml():''}<div class="side">${B.foes.map((f,i)=>ft(f,'f',i)).join('')}</div>${pan}</div>
   <div class="blog" aria-live="polite">${esc(B.log)}</div>
   <div class="bcards">${cards}</div>
   <div class="bctl"><span class="hint">Tour ${B.turn}</span><button class="big ${B.auto?'btn-gold':'btn-dim'}" id="bAuto" ${B.screen!=='fight'?'disabled':''}>Auto ${B.auto?'activé':'désactivé'}</button></div>`;
}
// Lisa « couvre tes arrières » pendant le boss : elle ne joue pas, elle sert à montrer l'animation d'attente
function guestHtml(){return `<div class="ft guest"><span class="stand"><img class="spr hd" src="${animSrc('lisa:attente')}" data-anim="lisa:attente" alt="Lisa"></span><small>Lisa</small></div>`}
function heroScreen(){
  if(B.screen==='heroDone'){const h=HEROES[B.pick];
    return `<div class="hero-pick done"><img class="px big-h" src="${sprite(h.id)}" alt=""><h3>${h.f} rejoint ton équipe !</h3><p class="hint">${h.n} devient ton Chef d'équipe. Tu le retrouves dans Unités, et ses évolutions viendront plus tard.</p><button class="big btn-acc" id="bLeave">Continuer</button></div>`}
  const h=B.pick!=null?HEROES[B.pick]:null;
  return `<div class="hero-pick"><h3>Six apprentis t'attendent</h3><p class="hint">Elodie te présente les apprentis venus voir ce qui se passe dans la forêt. Ils t'ont vu libérer le Bosquet et veulent te suivre. Un seul rejoindra ton équipe : ce choix est définitif.</p>
   <div class="hgrid">${HEROES.map((x,i)=>`<button class="hc ${B.pick===i?'sel':''}" data-pick="${i}" style="${cardVars(x.id)}"><img class="px" src="${sprite(x.id)}" alt=""><b>${x.n}</b><span><img class="px" src="${elIcon(x.e)}" alt="">${EL[x.e].n}</span></button>`).join('')}</div>
   ${h?`<div class="panel hdesc"><b>${h.f}</b><p class="hint">${h.d}</p><button class="big btn-gold" id="bHeroOk">${B.confirm?'Oui, je choisis '+h.n+' (définitif)':'Choisir '+h.n}</button></div>`:'<p class="hint" style="text-align:center">Touche un apprenti pour le découvrir.</p>'}</div>`;
}
function battleClick(t){
  if(t.dataset.act!=null){act(+t.dataset.act);return}
  if(t.dataset.tg!=null){const i=+t.dataset.tg;if(B.foes[i]&&B.foes[i].hp>0&&B.screen==='fight'){B.target=i;drawB()}return}
  if(t.dataset.pick!=null){B.pick=+t.dataset.pick;B.confirm=false;drawB();return}
  switch(t.id){
    case 'bAuto':B.auto=!B.auto;drawB();if(B.auto)autoStep();break;
    case 'bFlee':if(!B.busy){B.auto=false;B.screen='flee';drawB()}break;
    case 'bStay':B.screen='fight';drawB();break;
    case 'bNext':B.floor++;B.screen='fight';loadFloor();if(DG.floors[B.floor].boss&&!S.dg.bosquet&&S.hero==null)talk('avantBoss',()=>{B.screen='fight';drawB()});else drawB();break;
    case 'bTalk':if(B.talk.i<B.talk.l.length-1){B.talk.i++;drawB()}else{const f=B.talk.then;B.talk=null;f()}break;
    case 'bRetry':startDungeon();break;
    case 'bLeave':leaveDungeon();break;
    case 'bHero':talk('apresBoss',()=>{B.screen='hero';B.pick=null;B.confirm=false;drawB()});break;
    case 'bHeroOk':if(!B.confirm){B.confirm=true;drawB()}else chooseHero();break;
  }
}

