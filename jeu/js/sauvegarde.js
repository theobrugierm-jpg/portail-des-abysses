/* ========== 3. SAUVEGARDE ========== */
const KEY='portailAbysses.v2';   // v2 : nouveau bestiaire d'Erigne (les anciennes parties repartent à zéro)
const today=()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
function fresh(){
  const st={coins:5000,mana:1200,keys:30,xp:0,pulls:0,units:[],team:[null,null,null],seen:{},daily:'',uid:1,dg:{},hero:null};
  [0,1,2].forEach((sp,i)=>{const u=addUnit(st,sp);u.isNew=false;st.team[i]=u.u});
  return st;
}
function load(){try{const s=JSON.parse(localStorage.getItem(KEY));if(s&&Array.isArray(s.units)){s.dg=s.dg||{};if(s.hero===undefined)s.hero=null;s.units.forEach(u=>{u.lv=u.lv||1});return s}}catch(e){}return null}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function addUnit(st,sp){
  const hero=sp>=100,u={u:st.uid++,s:sp,lv:1,t:Date.now(),isNew:hero||!st.seen[sp]};
  if(!hero)st.seen[sp]=true;st.units.push(u);return u;
}
let S=load()||fresh();

