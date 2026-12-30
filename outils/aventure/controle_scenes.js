// Contrôle de toutes les scènes animées de l'aventure : chaque image dessinée doit être une vraie image de sa planche, sans décalage vers le haut ou le bas.
// Demande Playwright et le site servi en local : python3 -m http.server 8101, puis (quatre parts en même temps)
//   for i in 0 1 2 3; do node outils/aventure/controle_scenes.js $i 4 & done; wait
// « faux » doit rester vide.
const {chromium}=require('playwright');(async()=>{const [,,P,T]=process.argv;const b=await chromium.launch(),p=await b.newPage({viewport:{width:1512,height:830}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://localhost:8101/#/aventure/1');await p.waitForTimeout(1500);
const r=await p.evaluate(async([P,T])=>{const o={faux:[],scenes:0,images:0,depasse:[]};document.getElementById('avDialogue').hidden=true;const L=Object.entries(RECIT.decors).filter(([,d])=>d.film&&!d.tourne).concat(Object.entries(RECIT.decors).filter(([n,d])=>d.film&&d.tourne&&!n.endsWith('-la'))).filter((x,i)=>i%T==P);
const D=CanvasRenderingContext2D.prototype.drawImage;let der=null;CanvasRenderingContext2D.prototype.drawImage=function(...a){if(a.length===9&&a[7]>=200&&this.canvas.parentNode&&this.canvas.parentNode.id==='avDecor')der=a;return D.apply(this,a)};
for(const [nom,d] of L){const q=FILMS[d.film]||RECIT.films[d.film],sous=q.sol?q.sous||d.sous||56:0,G=q.hauteur+sous;const src=q.planche.replace('#',1),i=new Image();i.src=src;await i.decode();
Tableau.vider();der=null;Tableau.preparer([d]);await new Promise(r=>setTimeout(r,350));Tableau.montrer({...d,boucle:[0,Math.min(q.images,q.tranche||1e9)-1],tourne:true,debut:0});der=null;const vus=new Set();const t0=performance.now();
const N=Math.min(q.images,q.tranche||1e9),ta=document.createElement('canvas');ta.width=q.largeur;ta.height=G;const c=ta.getContext('2d',{willReadFrequently:true});
let rg=0;while(performance.now()-t0<1900){await new Promise(r=>requestAnimationFrame(r));if(!der)continue;const [s,sx,sy,w,h]=der;const cl=sx+','+sy+','+s.height;if(vus.has(cl))continue;vus.add(cl);o.images++;if(h!==G||sy%G||(s.height!==G&&s.height!==i.naturalHeight)){if(!o.faux.includes(nom))o.faux.push(nom+' '+s.height+'/'+G)}
if(s.height===G&&vus.size%9===2){ // contenu : cherche cette image dans la planche, bonne rangée
 c.clearRect(0,0,w,G);D.call(c,s,sx,0,w,G,0,0,w,G);const A=c.getImageData(0,0,w,G).data;let ok=false;for(let y=0;y<i.naturalHeight&&!ok;y+=G){c.clearRect(0,0,w,G);D.call(c,i,sx,y,w,G,0,0,w,G);const B=c.getImageData(0,0,w,G).data;let e=0;for(let k=0;k<A.length;k+=404)e+=Math.abs(A[k]-B[k]);if(e<200)ok=true}rg++;if(!ok)o.faux.push(nom+' contenu')}}
o.scenes++;if(!vus.size)o.faux.push(nom+' rien')}
return o},[+P,+T]);console.log(P,JSON.stringify(r));await b.close()})()
