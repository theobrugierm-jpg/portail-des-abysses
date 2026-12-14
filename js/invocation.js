/* ========== 4. STATS ========== */
function hash(n){let x=Math.sin(n*99.13+7.7)*43758.5;return x-Math.floor(x)}
function stats(sp){
  const r=SPECIES[sp].hero?1:SPECIES[sp].r,v=k=>0.9+hash(sp*3+k)*0.2;
  const hp=Math.round([900,1200,1600,2200,3000,4000][r]*v(1)),atk=Math.round([300,400,520,680,880,1150][r]*v(2)),def=Math.round([250,330,430,560,720,950][r]*v(3));
  return {hp,atk,def,pow:Math.round(hp/5+atk+def)};
}
const MAX={hp:4400,atk:1265,def:1045};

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

