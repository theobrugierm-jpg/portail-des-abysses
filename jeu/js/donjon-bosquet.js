/* ========== DONJON 1 : LE BOSQUET (ennemis, étages, récompenses, dialogues) ========== */
// Monstres du Bosquet (stats = hypothèses à équilibrer)
const FOES={
 ecu:{m:'noisetin',n:'Noisetin',e:2,hp:560,atk:270,def:110},
 her:{m:'piquerond',n:'Piquerond',e:2,hp:740,atk:220,def:170},
 gre:{m:'rainette',n:'Rainette',e:1,hp:720,atk:280,def:140},
 sca:{m:'lucicorne',n:'Lucicorne',e:3,hp:680,atk:330,def:150},
 ren:{m:'roussard',n:'Roussard',e:0,hp:860,atk:360,def:160},
 hib:{m:'hulotte',n:'Hulotte',e:5,hp:820,atk:340,def:170},
 s1:{m:'groin_moussu',n:'Groin-Moussu',e:2,hp:4600,atk:400,def:200,boss:true}};
const DG={k:'bosquet',n:'Le Bosquet',
 floors:[{n:'L\'orée du bois',f:['ecu','her']},{n:'La mare aux fougères',f:['gre','sca']},{n:'Le sous-bois sombre',f:['ren','hib']},{n:'Le cœur du bosquet',f:['s1'],boss:1}],
 rew:{floor:{coins:300,mana:50},boss:{coins:1000,mana:200,keys:5}}};
const foeImg=k=>cache['m'+k]||(cache['m'+k]=paintC(MON[FOES[k].m+'_c'].g,MON[FOES[k].m+'_c'].p));   // bête sous l'emprise de l'ombre
const freeImg=k=>cache['w'+k]||(cache['w'+k]=paintC(MON[FOES[k].m].g,MON[FOES[k].m].p));          // la même, libérée

const TALK={
 avantBoss:[
  ['lisa',"Hé, toi ! Tu n'aurais pas croisé une fille avec une grosse hache ? Cheveux noirs, l'air têtu ?"],
  ['lisa',"Elle s'appelle Elodie. Je la cherche depuis l'aube… J'ai des nouvelles qui ne peuvent pas attendre."],
  ['lisa',"Attends… tu entends ? C'est le vieux Groin-Moussu. Ses yeux brillent de violet, comme les autres bêtes d'ici."],
  ['lisa',"Il n'est pas méchant, il est sous l'emprise de quelque chose. Libère-le, je couvre tes arrières !"]],
 apresBoss:[
  ['elodie',"Lisa ? Qu'est-ce que tu fais si loin de tes montagnes ?"],
  ['lisa',"Elodie ! Enfin ! Cette nuit, des bêtes de la forêt ont attaqué les abords de mon village."],
  ['lisa',"Et un messager blessé est arrivé de l'autre côté des monts. Il parlait d'une porte qui s'ouvre dans la forêt."],
  ['elodie',"Une porte… Comme dans les rumeurs qu'on entend au marché ?"],
  ['lisa',"Ce ne sont plus des rumeurs. Tu as vu le sanglier : il a retrouvé ses esprits, mais il était comme possédé."],
  ['elodie',"Alors on ne s'en sortira pas seules. Toi, tu as su les libérer… D'autres jeunes gens sont venus voir ce qui se passe."],
  ['elodie',"Viens, je vais te les présenter."]]};
const WHO={lisa:{n:'Lisa',img:()=>animSrc('lisa:attente'),anim:'lisa:attente',side:'',hd:true},elodie:{n:'Elodie',img:()=>animSrc('elo:attente'),anim:'elo:attente',side:'r',hd:true}};
