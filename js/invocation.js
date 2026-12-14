/* ========== 4. STATS ========== */
function hash(n){let x=Math.sin(n*99.13+7.7)*43758.5;return x-Math.floor(x)}
// Les stats montent en ligne droite du niveau 1 au niveau max (×GROW au max)
function stats(sp,lv=1){
  const s=SPECIES[sp],r=s.hero?1:s.r,v=k=>0.9+hash(sp*3+k)*0.2;
  const g=1+(GROW[s.r]-1)*(Math.min(lv,lvMax(sp))-1)/(lvMax(sp)-1);
  const hp=Math.round([900,1200,1600,2200,3000,4000][r]*v(1)*g),atk=Math.round([300,400,520,680,880,1150][r]*v(2)*g),def=Math.round([250,330,430,560,720,950][r]*v(3)*g);
  return {hp,atk,def,pow:Math.round(hp/5+atk+def)};
}
const lvMax=sp=>LVMAX[SPECIES[sp].r];
const ustats=u=>stats(u.s,u.lv||1);
// Prix en mana pour passer du niveau lv au niveau lv+1
const lvCost=u=>10*(u.lv||1)*(SPECIES[u.s].r+1);
function levelUp(uid){
  const u=unit(uid);if(!u)return;const lv=u.lv||1;
  if(lv>=lvMax(u.s)){toast('Niveau maximum atteint');return}
  const c=lvCost(u);if(S.mana<c){toast('Pas assez de mana');return}
  S.mana-=c;u.lv=lv+1;save();renderTop();openUnit(uid);
}
// Barres de stats : 100 % = la meilleure bête du jeu à son niveau max
function maxStats(){const m={hp:1,atk:1,def:1};SPECIES.forEach(s=>{if(!s)return;const t=stats(s.id,lvMax(s.id));for(const k in m)m[k]=Math.max(m[k],t[k])});return m}

/* ========== 5. INVOCATION (le cœur du gacha) ========== */
function rollRarity(){
  const total=RAR.reduce((t,r)=>t+r.w,0);let x=Math.random()*total;
  for(let i=0;i<RAR.length;i++){if((x-=RAR[i].w)<0)return i}
  return 0;
}
function summon(n){
  if(S.keys<n){toast("Pas assez de clés d'invocation");return}
  S.keys-=n;S.pulls+=n;S.xp+=n*10;
  const got=[];
  for(let i=0;i<n;i++){const r=rollRarity(),pool=SPECIES.filter(s=>s&&!s.hero&&s.r===r);got.push(addUnit(S,pool[Math.floor(Math.random()*pool.length)].id))}
  save();renderTop();showSummon(got,n);
}

