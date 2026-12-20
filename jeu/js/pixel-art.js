/* ========== 2. PIXEL ART (dessiné en code) ========== */
// o=contour, b=base, l=clair, d=ombre, a=accent, w=blanc, k=noir, .=vide
const SHAPES=[
[ // 0 Gelée
"................","................","................",".......oo.......","......olbo......",".....olllbo.....","....olbbbbbo....","...olbbbbbbbo...",
"..olbwkbbwkbbo..","..obbwkbbwkbbo..",".obbbbbbbbbbbdo.",".obabbbddbbbado.",".obbbbbbbbbbddo.","..odbbbbbbbddo..","...oodddddddo...","....oooooooo...."],
[ // 1 Oiseau
"................","......oooo......",".....ollllo.....","....olbbbbbo....","...olbwkbbbbo...",".aaaobbbbbbbo...","..aaobbbbbbbo...","....obbbbbbbbo..",
"...obllllddbbbo.","..obllllldddbbo.","..obblllddbbbbdo","...obbbbbbbbdoao","....odbbbbbddoa.",".....oddddddo...","......oa..oa....",".....oaa.oaa...."],
[ // 2 Bête
"................","................",".o..o...........",".oaoao..........","obbbbbo.........","obwkbbbo.....oa.","obbbbbbbooooooa.","oddbbbbblllllbo.",
".oobbbbbbbbbbbdo","...obbbbbbbbbbdo","...odbbbbbbbbddo","...oddddddddddo.","...obo.obo..obo.","...obo.obo..obo.","...oao.oao..oao.","...ooo.ooo..ooo."],
[ // 3 Golem
"................",".....oooooo.....","....olllllbo....","....obabbabo....","....obbddbbo....","..oooddddddooo..",".ollobbbbbbollo.",".obbobbaabbobbo.",
".obbobbaabbobbo.",".oddobbbbbbobdo.",".oaaoddddddoaao.","..ooo.obbo.ooo..","....obbbbbbo....","....obbo.obbo...","....oddo.oddo...","....oooo.oooo..."],
[ // 4 Dragon
"................","......o..o......","......oaao......",".o...obbbbo...o.","olo..owbbwo..olo","ollo.obddbo.ollo","olllo.obbo.olllo","ollllobbbbollllo",
"ollldobllbodlllo",".odd.obllbo.ddo.","..o..obllbo..o..","....obbllbbo....","....obbbbbbo....","....odo..odo....","....oao..oao....","....ooo..ooo...."],
[ // 5 Esprit
"......oooo......",".....oaaaao.....","......oooo......",".....olllbo.....","....olbbbbbo....","....obwkbwkbo...","....obbbbbbbo...","...olbbddbbbbo..",
"..olbbbbbbbbbbo.",".oaolbbbbbbbbbdo",".oaoblllbbbbbbdo","..o.obbbbbbbbddo","....obbbbbbbbdo.",".....obdbbdbdo..","......obo.odo...",".......o...o...."]];
const ICONS={
 coin:{p:{o:'#3a2208',y:'#ffc94a',w:'#fff3b0',d:'#c07a1a'},g:["..oooo..",".oywyyo.","oywyyydo","oyyyyydo","oyyyyydo","oyyyyddo",".oyyddo.","..oooo.."]},
 mana:{p:{o:'#0b2240',m:'#4fb3ff',w:'#e8fbff',n:'#1c5aa8'},g:["...oo...","..owmo..",".owmmmo.","owmmmmno","ommmmnno",".ommnno.","..onno..","...oo..."]},
 key:{p:{o:'#3a2208',y:'#ffc94a',d:'#c07a1a'},g:[".ooo....","oyyyo...","oy.yo...","oyyyoooo",".ooyyyyo","...oyoyo","...o.o.o","........"]},
 gift:{p:{o:'#120705',r:'#e2522b',y:'#ffc94a',d:'#9c2a1a'},g:["..o..o..",".oyooyo.","oooyyooo","orryyrro","orryyrro","oddyyddo","oddyyddo","oooooooo"]},
 home:{p:{o:'#120705',r:'#e2522b',w:'#f3e2c0',d:'#9c2a1a',b:'#6a3a20'},g:["...oo...","..orro..",".orrrro.","orrrrrro",".owwwwo.",".owbbwo.",".owbbwo.",".oooooo."]},
 units:{p:{o:'#120705',s:'#c9d3dc',d:'#7d8a96',y:'#ffc94a',b:'#6a3a20'},g:[".......o","......os","..o..osd","..yoosd.","...ysd..","..oyyo..",".ob.oo..","ob......"]},
 summon:{p:{o:'#06302e',c:'#3fd0c9',w:'#e9fffd',d:'#1f8f8a'},g:["..oooo..",".occcco.","occwwcco","ocwddwco","ocwddwco","occwwcco",".occcco.","..oooo.."]},
 dungeon:{p:{o:'#120705',g:'#7d6a5a',d:'#4a3b30',k:'#1b0c09',y:'#ffc94a'},g:[".oooooo.","oggggggo","oggkkggo","ogkkkkgo","ogkkkkdo","ogkkkydo","odkkkkdo","oooooooo"]}};
const GLYPH=[
 ["...x...","..xx...","..xxx..",".xxxxx.",".xx.xx.",".xx.xx.","..xxx.."],
 ["...x...","..xxx..",".xxxxx.",".xxxxx.","xxxxxxx",".xxxxx.","..xxx.."],
 [".......","...x...","..xxx..","..xxxx.",".xxxxxx","xxxxxxx","......."],
 ["...xxx.","..xxx..",".xxx...",".xxxxx.","...xx..","..xx...",".x....."],
 ["x..x..x",".xxxxx.",".xxxxx.","xxxxxxx",".xxxxx.",".xxxxx.","x..x..x"],
 ["..xxx..",".xx....","xx.....","xx.....","xx.....",".xx....","..xxx.."]];

function draw(grid,pal,scale=1,bg){
  const h=grid.length,w=grid[0].length,c=document.createElement('canvas');
  c.width=w*scale;c.height=h*scale;const x=c.getContext('2d');
  if(bg){x.fillStyle=bg.fill;x.beginPath();x.arc(c.width/2,c.height/2,c.width/2,0,7);x.fill()}
  grid.forEach((row,y)=>[...row].forEach((ch,i)=>{const col=pal[ch];if(col){x.fillStyle=col;x.fillRect(i*scale+(bg?bg.off:0),y*scale+(bg?bg.off:0),scale,scale)}}));
  return c.toDataURL();
}
const cache={};
function sprite(sp){
  if(cache[sp])return cache[sp];
  const s=SPECIES[sp],e=EL[s.e];
  if(HD[sp]){const m=MON[HD[sp].k];return cache[sp]=paintC(fitGrid(m.g),m.p)}
  if(s.hero)return cache[sp]=paintC(XD.H[s.g]);
  return cache[sp]=paintC(MON[s.k].g,MON[s.k].p);
}
function icon(k){return cache['i'+k]||(cache['i'+k]=draw(ICONS[k].g,ICONS[k].p))}
function elIcon(i){
  if(cache['e'+i])return cache['e'+i];
  const g=GLYPH[i].map(r=>'.'+r+'.');g.unshift('.........');g.push('.........');
  const col=i===4?'#7a5a10':'#ffffff';
  return cache['e'+i]=draw(g,{x:col},4,{fill:EL[i].b,off:0});
}


const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
// Style C : contour teinté par la couleur voisine
// Recadre un sprite 64x64 sur le personnage (carré, pieds en bas, centré) pour qu'il remplisse
// les cartes et vignettes comme les anciens sprites 32x32. Le combat garde le cadre 64x64 entier.
function fitGrid(g){
  let x0=1e9,x1=-1,y0=1e9,y1=-1;
  g.forEach((r,y)=>{for(let x=0;x<r.length;x++)if(r[x]!=='.'){x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}});
  const w=x1-x0+1,h=y1-y0+1,n=Math.max(w,h)+4,ox=x0-Math.floor((n-w)/2),oy=y1+2-n+1;
  const out=[];for(let y=oy;y<oy+n;y++){let r='';for(let x=ox;x<ox+n;x++)r+=(g[y]&&g[y][x])||'.';out.push(r)}
  return out;
}
function paintC(g,pal){
  const h=g.length,w=g[0].length,c=document.createElement('canvas');c.width=w;c.height=h;
  const x=c.getContext('2d'),im=x.createImageData(w,h),P=pal||XD.P;
  for(let y=0;y<h;y++)for(let i=0;i<w;i++){
    const ch=g[y][i];if(ch==='.')continue;let col;
    if(ch==='o'){let best=null,lum=1e9;
      for(const[dx,dy]of[[1,0],[-1,0],[0,1],[0,-1]]){const n=(g[y+dy]||'')[i+dx];if(n&&n!=='.'&&n!=='o'&&P[n]){const v=hx(P[n]),l=v[0]+v[1]+v[2];if(l<lum){lum=l;best=v}}}
      col=best?best.map(v=>Math.round(v*.42)):[26,16,18];
    }else col=hx(P[ch]||'#ff00ff');
    const k=(y*w+i)*4;im.data[k]=col[0];im.data[k+1]=col[1];im.data[k+2]=col[2];im.data[k+3]=255}
  x.putImageData(im,0,0);return c.toDataURL();
}

/* --- Animations image par image ---
   Une image <img data-anim="lisa:attente"> change toute seule d'image (voir ANIM dans donnees.js).
   data-t0 = instant de départ (pour une animation jouée une fois, comme une attaque).
   On peut redessiner l'écran à tout moment : la nouvelle <img> reprend l'image en cours. */
let animT=0;
function animSrc(spec,t0){
  const[k,a]=spec.split(':'),A=ANIM[k][a],t=animT-(+t0||0);let i;
  if(A.d){const tot=A.d.reduce((s,v)=>s+v,0);let r=A.once?Math.min(t,tot-1):t%tot;i=0;while(i<A.d.length-1&&r>=A.d[i]){r-=A.d[i];i++}}
  else i=Math.floor(t/A.ms)%A.k.length;
  const key=A.k[i];return cache[key]||(cache[key]=paintC(MON[key].g,MON[key].p));
}
setInterval(()=>{
  if(document.hidden)return;animT+=33;
  document.querySelectorAll('img[data-anim]').forEach(im=>{const src=animSrc(im.dataset.anim,im.dataset.t0);if(im.src!==src)im.src=src});
},33);
