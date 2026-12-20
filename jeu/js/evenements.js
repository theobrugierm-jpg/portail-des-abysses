/* ========== 7. ÉVÉNEMENTS (un seul écouteur pour tout le jeu) ========== */
let pendingSlot=null;
document.addEventListener('click',ev=>{
  const t=ev.target.closest('button');if(!t)return;
  if(t.closest('#bt')){if(B)battleClick(t);return}
  if(t.id==='enter'){startDungeon();return}
  if(t.closest('#nav')){pendingSlot=null;view=t.dataset.v;render();$('view').scrollTop=0;return}
  if(t.dataset.go){view=t.dataset.go;render();return}
  if(t.dataset.sum){$('ov').hidden=true;summon(+t.dataset.sum);return}
  if(t.id==='skip'){$('ov')._reveal&&$('ov')._reveal();return}
  if(t.id==='ovClose'){$('ov').hidden=true;render();return}
  if(t.closest('#ov'))return;
  if(t.id==='gift'){S.keys+=10;S.daily=today();save();renderTop();render();toast('+10 clés d\'invocation');return}
  if(t.id==='reset'){confirmReset();return}
  if(t.id==='doReset'){S=fresh();save();$('modal').hidden=true;view='home';renderTop();render();toast('Nouvelle partie');return}
  if('close' in t.dataset){closeModal();return}
  if(t.dataset.slot!=null){pendingSlot=+t.dataset.slot;pickFor(pendingSlot);return}
  if(t.dataset.place!=null){
    const i=+t.dataset.place,uid=+t.dataset.uid,old=S.team.indexOf(uid);
    if(old>=0)S.team[old]=S.team[i];S.team[i]=uid;
    save();closeModal();toast(i===0?'Nouveau chef d\'équipe':'Équipe mise à jour');return}
  if(t.dataset.lvup){levelUp(+t.dataset.lvup);return}
  if(t.dataset.remove){const p=S.team.indexOf(+t.dataset.remove);if(p>=0)S.team[p]=null;save();closeModal();toast('Retiré de l\'équipe');return}
  if(t.dataset.tab){unitTab=t.dataset.tab;render();return}
  if(t.dataset.f!=null){filt=+t.dataset.f;render();return}
  if(t.dataset.sp!=null){openSpecies(+t.dataset.sp);return}
  if(t.dataset.u){
    const uid=+t.dataset.u;
    if(pendingSlot!=null&&view==='units'){const old=S.team.indexOf(uid);if(old>=0)S.team[old]=S.team[pendingSlot];S.team[pendingSlot]=uid;pendingSlot=null;save();view='home';render();toast('Équipe mise à jour');return}
    openUnit(uid);return}
});
document.addEventListener('change',ev=>{if(ev.target.id==='sort'){sort=ev.target.value;render()}});
$('modal').addEventListener('click',ev=>{if(ev.target.id==='modal')closeModal()});
document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&$('bt').hidden){if(!$('modal').hidden)closeModal();else if(!$('ov').hidden){$('ov')._reveal?$('ov')._reveal():($('ov').hidden=true,render())}}});

