/* ========== 1. DONNÉES DU JEU ========== */
const RAR=[
 {n:'Commun',w:60,c:'var(--r0)'},{n:'Rare',w:30,c:'var(--r1)'},{n:'Très rare',w:10,c:'var(--r2)'}];
// Progression par rareté (Commun → Mystique) :
// LVMAX = niveau maximum ; GROW = stats au niveau max ÷ stats au niveau 1 ;
// HITS = découpage d'une attaque normale en coups (% des dégâts)
const LVMAX=[20,30,40,60,80,100];
const GROW=[1.6,1.5,1.45,1.4,1.35,1.3];
const HITS=[[60,40],[50,30,20],[40,30,30],[30,25,25,20],[25,25,25,25],[20,20,20,20,20]];
const HITS_SP=[25,25,20,30];   // coup spécial : 4 coups pour tout le monde
// Animations image par image : clés de sprites (MON, voir js/sprites-da.js) et durée de chaque image.
// ms = même durée pour toutes les images (boucle) ; d = durée de chaque image ; once = jouée une seule fois.
// L'attente boucle sur 4 images de 0,2 s. L'attaque d'Elodie suit le rythme du genre :
// anticipation courte, pose armée tenue, coup très rapide, impact tenu, retour.
const ANIM={
  lisa:{attente:{k:['lisa','lisa_a1','lisa_a2','lisa_a3'],ms:200}},
  tob:{attente:{k:['tobie','tobie_a1','tobie_a2','tobie_a3'],ms:200}},
  elo:{attente:{k:['elo_a0','elo_a1','elo_a2','elo_a3'],ms:200},
       attaque:{k:['elo_k0','elo_k1','elo_k2','elo_k3','elo_k4','elo_k5','elo_k6','elo_k7','elo_k8','elo_k9','elo_k10','elo_k11'],
                d:[100,67,67,300,50,33,300,100,67,67,133,200],once:true}}};
const ATK_IMPACT=617;   // ms entre le début de l'attaque d'Elodie et l'image d'impact (6+4+4+18+3+2 /60 s)
// Unités dessinées dans la nouvelle DA (64x64) : image fixe (MON) et animations de combat (ANIM)
const HD={100:{k:'tobie_f1',anim:'tob'},102:{k:'elodie_f1',anim:'elo'}};
const RHEX=['#a7adb5','#4fb3ff','#b07bff','#ff5fa2','#ffc533','#7dffe0'];
// Éléments : palette pixel (b=base, l=clair, d=ombre, a=accent) + fond des cartes
const EL=[
 {k:'feu',n:'Feu',b:'#e2522b',l:'#ffa24a',d:'#9c2a1a',a:'#ffd84a',c1:'#7a2a18',c2:'#3a120b'},
 {k:'eau',n:'Eau',b:'#2f8fe0',l:'#7fd3ff',d:'#1c4f9a',a:'#e8fbff',c1:'#1b4d7d',c2:'#0d2440'},
 {k:'terre',n:'Terre',b:'#4f9a3a',l:'#8fd060',d:'#2c5e22',a:'#e0b84a',c1:'#2f5a24',c2:'#12240e'},
 {k:'foudre',n:'Foudre',b:'#f2c418',l:'#fff27a',d:'#b0820b',a:'#6ad8ff',c1:'#6e5a12',c2:'#2e2506'},
 {k:'lumiere',n:'Lumière',b:'#efe4c6',l:'#ffffff',d:'#c4b27e',a:'#ffcf40',c1:'#7c7458',c2:'#3a3524'},
 {k:'tenebres',n:'Ténèbres',b:'#6a47a3',l:'#9a7ade',d:'#33205a',a:'#ff4f9a',c1:'#3e2766',c2:'#1a0f2e'}];
// Cycle : Feu > Terre > Foudre > Eau > Feu ; Lumière <> Ténèbres
const STRONG={0:[2],2:[3],3:[1],1:[0],4:[5],5:[4]};
// Bêtes d'Erigne invocables avec les clés basiques (raretés 1 à 3). k = sprite (version sauvage)
const BEASTS=[
 {k:'marmotte',n:'Siffleuse',e:2,r:0},{k:'corbeau',n:'Freux-Noir',e:5,r:0},{k:'loutre',n:'Glissonde',e:1,r:0},
 {k:'noisetin',n:'Noisetin',e:2,r:0},{k:'piquerond',n:'Piquerond',e:2,r:0},{k:'rainette',n:'Rainette',e:1,r:0},{k:'lucicorne',n:'Lucicorne',e:3,r:0},
 {k:'cerf',n:'Brame-Chêne',e:2,r:1},{k:'loup',n:'Croc-Gris',e:2,r:1},{k:'bouquetin',n:'Cornebrune',e:2,r:1},{k:'roussard',n:'Roussard',e:0,r:1},{k:'hulotte',n:'Hulotte',e:5,r:1},
 {k:'aigle',n:'Serre-Orage',e:3,r:2},{k:'cerf_blanc',n:'Blanche-Ramure',e:4,r:2}];
const SPECIES=[];
BEASTS.forEach((b,i)=>SPECIES.push({id:i,e:b.e,r:b.r,n:b.n,k:b.k}));
const NSP=BEASTS.length;


// Les 6 apprentis : un seul peut être choisi, après la 1re victoire au Bosquet
const HEROES=[
 {id:100,e:0,n:'Tobie',f:'Tobie, cadet d\'Ardance',g:'tobie',d:'Cadet de l\'académie d\'Ardance, escrimeur brillant malgré lui. Il aurait préféré les livres : un carnet ne quitte jamais sa ceinture.'},
 {id:101,e:1,n:'Théo',f:'Théo, le pêcheur',g:'theo',d:'Garçon du port, lancier patient. Sa lance en bois ne quitte jamais sa gourde.'},
 {id:102,e:2,n:'Elo',f:'Elo, la fermière',g:'elo',d:'Fermière robuste qui manie déjà une grosse hache. Rien ne l\'arrête.'},
 {id:103,e:3,n:'Robin',f:'Robin, le fromager',g:'robin',d:'Apprenti sorcier passionné de fromage. Son bâton crépite d\'étincelles.'},
 {id:104,e:5,n:'Léna',f:'Léna, la brigand',g:'lena',d:'Brigand masquée, rapide et silencieuse, dague à la main.'},
 {id:105,e:4,n:'Elise',f:'Elise, la studieuse',g:'elise',d:'Timide et studieuse, elle ne lâche jamais son grimoire. Un jour, elle invoquera.'}];
HEROES.forEach(h=>SPECIES[h.id]={id:h.id,e:h.e,r:0,n:h.n,full:h.f,hero:true,g:h.g,d:h.d});

