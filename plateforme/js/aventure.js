// Aventure à choix : lit les étapes écrites dans plateforme/aventures/, affiche décor, personnages, dialogues et choix.
// Trois parties (étape, choix retenus, cahier, inventaire) sont gardées dans le navigateur, sur cet appareil, à chaque écran.
const RECIT = { etapes: {}, films: {}, gestes: {}, objets: {}, persos: {}, decors: {}, depart: [], chapitres: {} };
let chapitreEnCours = '';                       // chaque ETAPE appartient au dernier chapitre ouvert par AVENTURE
// Un chapitre ajoute ses décors, personnages et objets à ceux des précédents ; le début de la partie reste celui du premier.
function AVENTURE(a) {
  for (const k of ['persos', 'decors', 'films', 'objets']) Object.assign(RECIT[k], a[k]);
  RECIT.chapitres[a.id] = { nom: a.nom, titre: a.titre }; chapitreEnCours = a.id;
  if (!RECIT.debut) { RECIT.debut = a.debut; RECIT.depart = a.depart || []; }
}
function GESTES(g) { Object.assign(RECIT.gestes, g); }
function ETAPE(e) {
  if (RECIT.etapes[e.id]) console.error('Deux étapes portent le même nom : ' + e.id);      // la seconde effacerait la première
  RECIT.etapes[e.id] = { chapitre: chapitreEnCours, ...e };
}

const Aventure = (() => {
  const CLE = n => 'varennes.aventure.partie' + n, ANCIENNE = 'varennes.aventure.v1', PARTIES = 3;
  let numero = 1, vuA = 0;  // la partie ouverte, et le moment du dernier écran (pour le temps de jeu)
  const $ = id => document.getElementById(id);
  const boite = $('aventure'), decor = $('avDecor'), persos = $('avPersos'), carte = $('avCarte'), dialogue = $('avDialogue');
  const nom = $('avNom'), texte = $('avTexte'), choix = $('avChoix'), suite = $('avSuite'), cahier = $('avCahier');
  let p = null;            // la partie : { etape, pas, retient, notes, pile }
  let ecrans = [];         // écrans de l'étape en cours, une fois les conditions résolues
  let decorActuel = '', enFilm = false;
  let passage = 0;         // passage au noir en cours : on attend avant de répondre aux clics
  const voile = $('avVoile'), calme = matchMedia('(prefers-reduced-motion: reduce)');

  const neuve = () => ({ etape: RECIT.debut, pas: 0, retient: {}, notes: [], pile: [], objets: [...RECIT.depart] });
  // la partie n, null si l'emplacement est vide, 'illisible' si on ne sait plus l'ouvrir (on ne l'écrase jamais sans demander)
  function lire(n) {
    let brut = null;
    try { brut = localStorage.getItem(CLE(n)); } catch (e) { /* sauvegardes bloquées */ }
    if (brut === null) return null;
    // une partie commencée avant l'inventaire reçoit les affaires de départ
    try { const q = JSON.parse(brut); if (q && Object.hasOwn(RECIT.etapes, q.etape) && Array.isArray(q.pile) && Array.isArray(q.notes)) return { objets: [...RECIT.depart, 'hache'], ...q }; } catch (e) { /* texte abîmé */ }
    return 'illisible';
  }
  function garder() {
    const t = Date.now(); p.temps = (p.temps || 0) + Math.min(t - vuA, 120000); p.quand = vuA = t;     // une pause de plus de deux minutes ne compte pas
    try { localStorage.setItem(CLE(numero), JSON.stringify(p)); } catch (e) { /* navigation privée : on joue sans garder */ }
  }
  // la partie unique d'avant les trois emplacements prend la première place libre
  function reprendreAncienne() {
    try {
      const q = localStorage.getItem(ANCIENNE); if (q === null) return;
      for (let n = 1; n <= PARTIES; n++) if (localStorage.getItem(CLE(n)) === null) { localStorage.setItem(CLE(n), q); localStorage.removeItem(ANCIENNE); return; }
    } catch (e) { /* sauvegardes bloquées */ }
  }
  function peutGarder() { try { localStorage.setItem('varennes.essai', '1'); localStorage.removeItem('varennes.essai'); return true; } catch (e) { return false; } }
  const etape = () => RECIT.etapes[p.etape];

  // ---------- lecture du texte ----------
  // « loup=sauve » : ce choix a été fait ; « vu-halle » : cette étape a été vue ; « a-baume » : Elodie possède cet objet
  // « cerf=doux et hache=posee » : les deux à la fois ; « non baume=donne » : le contraire
  function vrai(condition) {
    if (condition.includes(' et ')) return condition.split(' et ').every(vrai);
    if (condition.startsWith('non ')) return !vrai(condition.slice(4).trim());
    if (condition === 'calme') return calme.matches;          // animations réduites : les scènes animées ne se jouent pas
    if (condition.startsWith('a-')) return p.objets.includes(condition.slice(2).trim());
    const [cle, valeur] = condition.split('=').map(s => s.trim());
    return valeur === undefined ? !!p.retient[cle] : p.retient[cle] === valeur;
  }
  // « vers » : le nom d'une étape, ou une liste [[condition, étape], …, étape] ; la première condition vraie l'emporte
  const suivante = vers => Array.isArray(vers) ? vers.map(v => Array.isArray(v) ? vrai(v[0]) && v[1] : v).find(Boolean) : vers;
  function decouper(corps) {
    const sortie = []; let garde = true;
    for (const bloc of (corps || '').trim().replace(/^(\[\[(?:si:[^\]]*|sinon|fin)\]\])$/gm, '\n$1\n').split(/\n\s*\n/)) {
      const b = bloc.trim(), ordre = b.match(/^\[\[(\w+)(?::\s*(.*?))?\s*\]\]$/);
      if (!b) continue;
      if (ordre && ordre[1] === 'si') garde = vrai(ordre[2]);
      else if (ordre && ordre[1] === 'sinon') garde = !garde;
      else if (ordre && ordre[1] === 'fin') garde = true;
      else if (!garde) continue;
      else if (ordre) sortie.push({ ordre: ordre[1], valeur: ordre[2] || '' });
      else {
        const dit = b.match(/^\*\*(.+?)\s*:\*\*\s*([\s\S]+)$/);
        sortie.push(dit ? { nom: dit[1], texte: dit[2] } : { texte: b });
      }
    }
    return sortie;
  }

  // ---------- affichage ----------
  function poserDecor(id) {
    if (id === decorActuel) return;
    decorActuel = id;
    const d = RECIT.decors[id], [x, y, k] = d.cadre;
    decor.dataset.lumiere = d.lumiere || '';
    decor.querySelectorAll('picture, .trace').forEach(x => x.remove());      // la toile des scènes reste en place : son cadrage peut glisser
    decor.insertAdjacentHTML('afterbegin', '<picture>' + (d.animee ? `<source srcset="${echapper(d.animee)}" type="image/webp" media="(prefers-reduced-motion: no-preference)">` : '') +
      `<img src="${echapper(d.fond || d.image)}" alt="" draggable="false" style="transform-origin:${x}% ${y}%;transform:scale(${k})"></picture>`);
    const pose = d.film || d.places || d.dedans; // les personnages font partie de l'image
    decor.classList.toggle('en-scene', !!pose);
    if (pose) Tableau.montrer(d); else Tableau.cacher();
  }
  const sprite = (n, place, d) => ({ nom: n, img: RECIT.persos[n].img, pied: RECIT.persos[n].pied, ...(d.poses || {})[n], place });
  const duree = g => (g.t || 0) + (g.suite || []).length / (g.ips || 8) * 1000 + (g.tenir || 0);
  // le bras bandé d'Elodie se voit à partir de sa blessure
  const dessin = g => `plateforme/img/aventure/gestes/${g.img}${g.img === 'elodie-suite' && p.retient.cerf === 'doux' ? '-bande' : ''}.png?v=${RECIT.foulees[g.img] ? 3 : 2}`;
  const foulee = g => { const f = g.pas && RECIT.foulees[g.img]; return f && f[g.pas.length] || +f || 0; };     // pixels parcourus par un cycle de pas dessiné
  // Enchaîne les gestes de chacun : chaque geste part de là où le précédent s'est arrêté. Ceux de l'écran en cours se jouent, les autres sont déjà
  // finis, sauf s'ils se jouent encore : si on lit vite, une marche se termine au lieu de sauter à l'arrivée.
  function suivre(gestes, places, d) {
    const qui = {}, t = performance.now();
    for (const { id, neuf } of gestes) {
      const vif = !neuf && Tableau.geste(id);
      if (vif) { qui[vif.nom] = { ...vif, neuf: false }; continue; }
      const g = RECIT.gestes[id], la = qui[g.qui], marche = !!(g.a || g.de);
      const ici = la ? (neuf && !la.neuf && marche && Tableau.place(g.qui)) || la.g.a : neuf && Tableau.place(g.qui) || places[g.qui] || g.de || g.a;
      const attend = la && (la.neuf ? la.debut + duree(la.g) : marche ? 0 : la.debut + (la.g.t || 0));     // l'un après l'autre ; rester sur place attend la fin de la marche
      const autre = g.apres && qui[g.apres];                  // « apres » : attend qu'un autre soit arrivé (l'arc se pose quand Lisa s'agenouille)
      const debut = neuf ? Math.max(t, attend || 0, autre && autre.neuf ? autre.debut + (autre.g.t || 0) : 0) + (g.attente || 0) : -1e7;
      const cadrer = p => [Tableau.bord(p[0], (g.cote || [96])[0] / 2 + 4 + (g.retrait || 0)), p[1]];
      const depart = g.reprend ? !la && neuf && Tableau.place(g.qui) || g.a : g.de || ici;
      const complet = { ...g, img: dessin(g), foulee: foulee(g), de: cadrer(depart), a: cadrer(g.a || g.de || ici) };
      if (g.vitesse) complet.t = Math.hypot(complet.a[0] - complet.de[0], complet.a[1] - complet.de[1]) / g.vitesse * 1000;     // pixels par seconde
      const avant = la ? la : places[g.qui] && RECIT.persos[g.qui] ? sprite(g.qui, places[g.qui], d) : { nom: g.qui, place: complet.de };
      qui[g.qui] = { nom: g.qui, id, g: complet, neuf, debut, avant };
    }
    return qui;
  }
  // Elodie à gauche, les autres à droite, tournés vers elle
  function poserPersos(liste, doux, gestes) {
    const d = RECIT.decors[decorActuel];
    if (d.film || d.places || d.dedans) { // décor tiré d'une scène animée, ou gros plan : certains personnages y sont déjà dessinés
      const places = d.places || {};
      const bougent = suivre(gestes || [], places, d);
      const poses = liste.filter(n => places[n] && !bougent[n]).map(n => sprite(n, places[n], d));
      Tableau.ajouter([...poses, ...Object.values(bougent).filter(a => !RECIT.persos[a.nom] || liste.includes(a.nom))], doux);
      liste = liste.filter(n => !places[n] && !bougent[n] && !(d.dedans || []).includes(n));
    }
    persos.innerHTML = liste.filter(n => RECIT.persos[n]).map(n =>
      `<img src="${echapper(RECIT.persos[n].img)}" alt="${echapper(n)}" data-nom="${echapper(n)}" class="${n === 'Elodie' ? 'a-gauche' : 'a-droite'}">`).join('');
  }
  function montrerTexte(e) {
    nom.textContent = e.nom || ''; nom.hidden = !e.nom;
    texte.className = e.nom ? '' : 'recit'; texte.innerHTML = enLigne(e.texte);
    persos.querySelectorAll('img').forEach(i => i.classList.toggle('parle', !e.nom || i.dataset.nom === e.nom));
    Tableau.parler(e.nom); dialogue.hidden = false;
  }
  function montrerChoix(liste) {          // liste de { texte, faire }
    choix.innerHTML = liste.map((c, i) => `<button data-i="${i}"><i>${i + 1}</i><span>${enLigne(c.texte)}</span></button>`).join('');
    choix.hidden = !liste.length; choix.actions = liste.map(c => c.faire);
    suite.hidden = !!liste.length;
  }

  // ---------- passages d'une scène à l'autre ----------
  // Même endroit : rien ne s'éteint, l'image change en fondu léger. Autre endroit ou autre moment : court passage au noir.
  function memeLieu(a, b) {
    const x = RECIT.decors[a], y = RECIT.decors[b];
    return !!x && (a === b || !!y.suite || !!x.film && x.film === y.film || !!x.lieu && x.lieu === y.lieu);
  }
  function arreterPassage() { clearTimeout(passage); passage = 0; voile.className = 'av-voile'; }
  function auNoir(faire) {
    if (calme.matches) return faire();
    clearTimeout(passage);
    voile.className = 'av-voile ferme' + (decorActuel ? '' : ' direct');      // à l'ouverture, on part directement du noir
    passage = setTimeout(() => {
      faire();
      const ouvrir = () => { voile.className = 'av-voile'; passage = 0; };
      const limite = performance.now() + 1500, guetter = () => { passage = setTimeout(() => Tableau.pret() || performance.now() > limite ? ouvrir() : guetter(), 60); };
      guetter();
    }, decorActuel ? 360 : 0);
  }
  function enDouceur(id) {
    // une scène animée part de l'image qu'on regarde : pas de fondu, juste de quoi cacher un brin d'herbe qui n'est pas au même endroit (« vite »)
    const x = RECIT.decors[decorActuel], y = RECIT.decors[id], scene = q => q && q.film && !q.tourne, suit = x && x.film && x.film === y.film || y.suite;
    const vite = scene(y) || scene(x), trace = id !== decorActuel && !(vite && suit) && !calme.matches && Tableau.copie();
    poserDecor(id);
    if (!trace) return;
    trace.classList.toggle('vite', !!vite); decor.append(trace); Tableau.accompagner(trace);
    const limite = performance.now() + 1500, guetter = () => { if (Tableau.pret() || performance.now() > limite) { trace.classList.add('part'); setTimeout(() => trace.remove(), 520); } else setTimeout(guetter, 40); };
    requestAnimationFrame(guetter);
  }
  // images des décors qui peuvent venir ensuite, chargées d'avance pour que le fondu ne tombe jamais sur du vide
  let prevues = null;
  // toutes : même celles dont la condition n'est pas remplie pour l'instant
  const etapesSuivantes = (e, toutes) => [...(toutes ? [e.vers].flat(2) : [suivante(e.vers)]), ...(e.choix || []).map(c => c.vers)].map(v => RECIT.etapes[v]).filter(Boolean);
  function premierDecor(x) { const l = decouper(x.corps), i = l.findIndex(y => !y.ordre || y.ordre === 'film'), d = l.slice(0, i < 0 ? l.length : i).filter(y => y.ordre === 'decor').pop(); return d ? d.valeur : x.decor; }
  function prevoir(e) {
    const suite = ecrans.slice(p.pas + 1).find(x => x.ordre === 'decor');      // le décor suivant, ou ceux des étapes suivantes
    Tableau.preparer((suite ? [suite.valeur] : etapesSuivantes(e).map(premierDecor)).filter((id, i, l) => id !== decorActuel && l.indexOf(id) === i).map(id => RECIT.decors[id]));
    if (prevues === ecrans) return; prevues = ecrans;
    const suivantes = etapesSuivantes(e, true).map(premierDecor);
    for (const id of [...ecrans.filter(x => x.ordre === 'decor').map(x => x.valeur), ...suivantes]) if (RECIT.decors[id]) Tableau.charger(RECIT.decors[id]);
    for (const x of ecrans) if (x.ordre === 'geste') for (const id of x.valeur.split(',')) Tableau.chargerGeste({ img: dessin(RECIT.gestes[id.trim()]) });
    for (const x of ecrans) if (x.ordre === 'musique' || x.ordre === 'decor') Sons.prevoirMusique(x);
    Sons.prevoir(ecrans.filter(x => x.ordre === 'geste').flatMap(x => x.valeur.split(',').map(s => s.trim())), ecrans.flatMap(x => x.ordre === 'film' ? [x.valeur] : x.ordre === 'decor' ? [(RECIT.decors[x.valeur] || {}).film] : []), ecrans.filter(x => x.ordre === 'son').map(x => x.valeur));
  }

  // Rejoue décor et personnages jusqu'au pas courant, puis affiche ce pas.
  function afficher() {
    const e = etape();
    let d = e.decor, qui = e.persos || [], gestes = [], sons = [], air;       // air : musique demandée par le texte ; sinon celle du décor
    Sons.chapitre(etape().chapitre);
    const vus = ecrans.slice(0, p.pas + 1), dernier = vus.slice(0, -1).findLastIndex(x => !x.ordre || x.ordre === 'film');     // l'écran lu juste avant
    for (const [i, x] of vus.entries()) {
      if (x.ordre === 'decor') { d = x.valeur; gestes = []; air = undefined; }
      if (x.ordre === 'musique') air = x.valeur;
      if (x.ordre === 'geste') for (const id of x.valeur.split(',')) gestes.push({ id: id.trim(), neuf: i > dernier });
      if (x.ordre === 'son' && i > dernier) sons.push(x.valeur);
      if (x.ordre === 'persos') qui = x.valeur.split(',').map(s => s.trim()).filter(Boolean);
    }
    p.decor = d; garder();
    if (memeLieu(decorActuel, d)) { enDouceur(d); montrerPas(e, qui, true, gestes); Sons.musique(air, d); sons.forEach(s => Sons.jouer(s, .7)); prevoir(e); }
    else auNoir(() => { poserDecor(d); montrerPas(e, qui, false, gestes); Sons.musique(air, d); sons.forEach(s => Sons.jouer(s, .7)); prevoir(e); });
  }
  function montrerPas(e, qui, doux, gestes) {
    const change = SONS.ecrans[p.etape]; Sons.lieu(change && p.pas >= change[0] ? change[1] : decorActuel);
    poserPersos(qui, doux, gestes);
    $('avTitre').textContent = e.titre;
    $('avRetour').disabled = !p.pile.length;
    dialogue.classList.toggle('promenade', !!e.carte); carte.hidden = true; $('avFin').hidden = fenetre.hidden = true; montrerChoix([]);
    if (e.fin) return montrerFin(e);
    if (e.fenetre) return montrerFenetre(e);
    if (e.carte) return montrerCarte(e.carte);
    const x = ecrans[p.pas];
    if (x.ordre === 'film') return lancerFilm(x.valeur);
    montrerTexte(x);
    if (e.choix && p.pas === ecrans.length - 1) montrerChoix(e.choix.map(c => ({ texte: c.texte, faire: () => choisir(c) })));
  }
  function lancerFilm(id) {
    const ensuite = () => { enFilm = false; boite.classList.remove('projection', 'fixe'); avancer(); };
    if (RECIT.films[id]) { if (calme.matches) return ensuite(); boite.classList.add('fixe'); }   // courte scène : le titre et les boutons restent
    dialogue.hidden = true; enFilm = true;
    if (Tableau.peut(id)) { boite.classList.add('projection'); Tableau.jouer(ensuite); } else Film.ouvrir(id, ensuite);
  }

  // ---------- déroulement ----------
  function entrer(id) {
    p.etape = id; p.pas = 0;
    const e = etape();
    if (e.carte && vus(e.carte).length >= e.carte.combien) return entrer(e.carte.vers);
    if (e.note) noter(e.note);
    p.retient['vu-' + id] = true;
    ecrans = decouper(e.corps); sauterOrdres(); afficher();
  }
  // les changements de décor ou de personnages ne sont pas des écrans : on passe au suivant
  function sauterOrdres() {
    while (ecrans[p.pas] && ecrans[p.pas].ordre && ecrans[p.pas].ordre !== 'film') { const x = ecrans[p.pas]; if (x.ordre === 'objet') ranger(x.valeur); p.pas++; }
  }
  function avancer() {
    const e = etape();
    if (passage || enFilm || e.fin || e.carte || e.fenetre || !ferme()) return;
    if (p.pas < ecrans.length - 1) { p.pas++; sauterOrdres(); afficher(); }
    else if (e.vers) entrer(suivante(e.vers));
  }
  // [[objet: +baume]] : Elodie reçoit un objet ; [[objet: -bois]] : elle ne l'a plus ; [[objet: hache=promise]] : sa description change
  function ranger(valeur) {
    for (const v of valeur.split(',').map(s => s.trim())) {
      const [id, etat] = v.replace(/^[+-]/, '').split('=');
      if (etat) p.retient['objet-' + id] = etat;
      if (v[0] === '-') p.objets = p.objets.filter(o => o !== id);
      else if (!p.objets.includes(id)) { p.objets.push(id); annoncer(id); }
    }
  }
  let annonce = 0;
  function annoncer(id) {
    const o = RECIT.objets[id], a = $('avAnnonce');
    a.innerHTML = `<img src="${echapper(o.img)}" alt=""><span>Ajouté à l’inventaire<b>${echapper(o.nom)}</b></span>`;
    Sons.jouer('sac', .35); a.hidden = false; clearTimeout(annonce); annonce = setTimeout(() => { a.hidden = true; }, 3600);
  }
  function noter(n) { if (!p.notes.includes(n)) p.notes.push(n); }
  // avant chaque décision, on garde une copie de la partie pour pouvoir revenir en arrière
  function marquer() { const { pile, ...photo } = p; pile.push(JSON.stringify(photo)); }
  function choisir(c) {
    marquer(); Object.assign(p.retient, c.retient);
    if (c.note) { noter(c.note); Sons.jouer('page', .3); }
    entrer(c.vers);
  }
  function revenir() {
    if (!p.pile.length) return;
    const pile = p.pile; p = { ...JSON.parse(pile.pop()), pile, temps: p.temps };
    reprendre();
  }
  // toute nouvelle partie s'ouvre sur l'introduction ; l'emplacement reste vide tant qu'elle n'est pas finie ou passée
  function commencer() { Sons.silence(); decorActuel = ''; Ouverture.jouer(() => { p = neuve(); vuA = Date.now(); entrer(p.etape); }); }
  function recommencer() { oublierPartie(numero); commencer(); }
  function oublierPartie(n) { try { localStorage.removeItem(CLE(n)); } catch (e) { /* rien à supprimer */ } }
  // « Recommencer » efface la partie : le premier clic demande confirmation, le second le fait
  function confirmer(b) {
    if (b.dataset.sur) { oublier(b); cahier.hidden = true; recommencer(); return; }
    b.dataset.sur = b.textContent; b.textContent = 'Effacer cette partie ? Clique encore'; b.classList.add('danger');
    b.addEventListener('blur', () => oublier(b), { once: true });
  }
  function oublier(b) { if (b.dataset.sur) { b.textContent = b.dataset.sur; delete b.dataset.sur; b.classList.remove('danger'); } }
  function reprendre() {
    fermerFilm(); cahier.hidden = sac.hidden = $('avAnnonce').hidden = true; Tableau.vider();
    ecrans = decouper(etape().corps); p.pas = Math.max(0, Math.min(p.pas, ecrans.length - 1)); sauterOrdres(); afficher();
  }
  function fermerFilm() { if (enFilm) { enFilm = false; boite.classList.remove('projection', 'fixe'); Tableau.arreter(); Film.fermer(); } }

  // ---------- promenade ----------
  const vus = c => c.lieux.filter(l => p.retient['vu-' + l.vers]);
  function montrerCarte(c) {
    const restants = c.lieux.filter(l => !vus(c).includes(l));
    const scene = !!RECIT.decors[decorActuel].places;      // dans un décor en scène, les zones sont en % de la scène (320 x 180)
    carte.classList.toggle('en-scene', scene); if (!scene) carte.style.cssText = '';
    const actions = restants.map(l => ({ texte: l.nom, faire: () => { marquer(); entrer(l.vers); } }));
    carte.innerHTML = restants.map((l, i) => `<button class="bat" data-i="${i}" style="left:${l.zone[0]}%;top:${l.zone[1]}%;width:${l.zone[2]}%;height:${l.zone[3]}%"><span class="bat-nom">${echapper(l.court || l.nom)}</span></button>`).join('');
    carte.hidden = false;
    montrerTexte({ texte: vus(c).length ? c.encore : c.invite }); montrerChoix(actions); Tableau.caler();
  }

  // ---------- fin et cahier ----------
  const lignes = () => p.notes.map(n => `<li>${enLigne(n)}</li>`).join('');
  function montrerFin(e) {
    dialogue.hidden = true; $('avFin').hidden = false;
    $('avFinTitre').textContent = e.titre; $('avFinTexte').textContent = e.texte || 'Voici ce qu’Elodie a écrit dans son cahier. L’histoire s’en souviendra.';
    const c = e.vers && RECIT.chapitres[RECIT.etapes[e.vers].chapitre], b = $('avFinSuite');
    b.hidden = !c; if (c) b.textContent = `Continuer : ${c.nom}, ${c.titre}`;
    $('avFinNotes').innerHTML = lignes();
  }
  // Une fenêtre propose d'utiliser un objet : son image, une phrase et les choix de l'étape
  const fenetre = $('avFenetre');
  function montrerFenetre(e) {
    const o = RECIT.objets[e.fenetre.objet];
    dialogue.hidden = true; fenetre.hidden = false; choix.actions = e.choix.map(c => () => choisir(c));
    $('avFenetreCorps').innerHTML = `<div class="av-socle"><img src="${echapper(o.img)}" alt="" draggable="false"></div><h2 id="avFenetreTitre">${echapper(e.fenetre.titre)}</h2><p>${enLigne(e.fenetre.texte)}</p>` +
      `<div class="av-boutons">${e.choix.map((c, i) => `<button data-i="${i}">${echapper(c.texte)}</button>`).join('')}</div>`;
    fenetre.querySelector('.av-boutons button').focus({ preventScroll: true });
  }
  // À la fermeture du cahier ou du sac, le bouton ne reprend la main que si on l'avait atteint au clavier :
  // sinon la barre d'espace rappuierait dessus au lieu de lire la suite.
  let venait = null;
  function rendreLaMain() { const b = venait; venait = null; if (b && b.closest('.av-barre')) b.focus(); else if (document.activeElement) document.activeElement.blur(); }
  function ouvrirCahier(oui) {
    if (enFilm) return;
    if (oui === cahier.hidden) Sons.jouer(oui ? 'cahier' : 'cahier-ferme', .4);
    sac.hidden = true; $('avNotes').innerHTML = lignes() || '<li class="vide">Les pages sont encore blanches.</li>';
    if (oui) venait = document.activeElement;
    cahier.hidden = !oui; if (oui) $('avCahierFermer').focus(); else rendreLaMain();
  }

  // ---------- inventaire ----------
  const sac = $('avSac'), ferme = () => cahier.hidden && sac.hidden;
  let choisi = '';
  function ouvrirSac(oui) {
    if (enFilm) return;
    if (oui === sac.hidden) Sons.jouer('sac', .3);
    if (oui) venait = document.activeElement;
    sac.hidden = !oui; if (oui) { cahier.hidden = true; $('avAnnonce').hidden = true; montrerSac(p.objets.includes(choisi) ? choisi : p.objets[0]); }
    if (oui) (sac.querySelector('.choisi') || $('avSacFermer')).focus(); else rendreLaMain();
  }
  function montrerSac(id) {
    choisi = id; const o = RECIT.objets[id], cases = Math.max(9, Math.ceil(p.objets.length / 3) * 3);
    $('avSacGrille').innerHTML = Array.from({ length: cases }, (_, i) => {
      const q = RECIT.objets[p.objets[i]];
      return q ? `<button data-objet="${echapper(p.objets[i])}" class="${p.objets[i] === id ? 'choisi' : ''}" aria-pressed="${p.objets[i] === id}"><img src="${echapper(q.img)}" alt="" draggable="false"><span>${echapper(q.nom)}</span></button>` : '<i></i>';
    }).join('');
    $('avSacObjet').innerHTML = o ? `<div class="av-socle"><img src="${echapper(o.img)}" alt="" draggable="false"></div><h3>${echapper(o.nom)}</h3><p>${enLigne((o.etats || {})[p.retient['objet-' + id]] || o.texte)}</p><p class="origine">${enLigne(o.origine)}</p>` : '<p>Le sac est vide.</p>';
  }

  // ---------- commandes ----------
  boite.addEventListener('click', e => {
    if (passage) return;
    const b = e.target.closest('button');
    if (b && e.detail && b.closest('.av-barre')) b.blur();       // clic à la souris : la barre d'espace reste à la lecture
    if (b && b.dataset.objet) { const id = b.dataset.objet; montrerSac(id); sac.querySelector('.choisi').focus(); return; }
    if (b && b.dataset.i !== undefined) { choix.actions[+b.dataset.i](); return; }
    if (b && b.dataset.av) { ({ cahier: () => ouvrirCahier(true), fermer: () => ouvrirCahier(false), sac: () => ouvrirSac(sac.hidden), son: Sons.basculer, 'fermer-sac': () => ouvrirSac(false), passer: Tableau.passer, continuer: () => entrer(etape().vers), revenir, recommencer: () => confirmer(b) })[b.dataset.av](); return; }
    if (e.target === cahier) { ouvrirCahier(false); return; }
    if (e.target === sac) { ouvrirSac(false); return; }
    if (e.target.closest('#avSac, #avCahier, #avFin, #avFenetre, .av-barre')) return;
    if (choix.hidden) avancer();
  });
  document.addEventListener('keydown', e => {
    if (boite.hidden || e.repeat || passage) return;
    if (Tableau.enCours() && e.key === 'Escape') { e.stopImmediatePropagation(); Tableau.passer(); return; }
    if ((e.key === 'm' || e.key === 'M') && !e.ctrlKey && !e.metaKey && !e.altKey) { Sons.basculer(); return; }
    if (enFilm) return;
    if (!cahier.hidden) { if (e.key === 'Escape') ouvrirCahier(false); return; }
    if ((e.key === 'i' || e.key === 'I') && !e.ctrlKey && !e.metaKey && !e.altKey) { ouvrirSac(sac.hidden); return; }
    if (!sac.hidden) { if (e.key === 'Escape') ouvrirSac(false); return; }
    if (/^[1-9]$/.test(e.key) && !(choix.hidden && fenetre.hidden) && choix.actions[+e.key - 1]) choix.actions[+e.key - 1]();
    else if ((e.key === ' ' || e.key === 'Enter' || e.key === 'ArrowRight') && choix.hidden && fenetre.hidden && !e.target.closest('.av-barre button, .av-fin button, a')) { e.preventDefault(); avancer(); }
  });

  return {
    montrer(n) {
      const q = lire(n);
      if (q === 'illisible') { location.replace('#/aventure'); return; }
      if (!boite.hidden) { fermerFilm(); cahier.hidden = sac.hidden = $('avAnnonce').hidden = true; }      // d'une partie à l'autre par l'adresse
      boite.hidden = false; document.body.classList.add('en-jeu'); decorActuel = ''; numero = n; vuA = Date.now(); boite.querySelectorAll('[data-sur]').forEach(oublier);
      p = q || neuve(); if (q) reprendre(); else commencer();
    },
    // de quoi remplir l'écran des parties
    parties() {
      reprendreAncienne();
      return Array.from({ length: PARTIES }, (_, i) => {
        const n = i + 1, q = lire(n);
        if (!q) return { n, vide: true };
        if (q === 'illisible') return { n, illisible: true };
        const e = RECIT.etapes[q.etape];
        return { n, titre: e.titre, fini: !!e.fin && !e.aSuivre, chapitre: RECIT.chapitres[e.chapitre], decor: RECIT.decors[q.decor] ? q.decor : e.decor, quand: q.quand, temps: q.temps, choix: q.pile.length, objets: q.objets.map(o => RECIT.objets[o]).filter(Boolean) };
      });
    },
    supprimer: oublierPartie,
    peutGarder,
    cacher() { document.body.classList.remove('en-jeu'); if (!boite.hidden) { arreterPassage(); fermerFilm(); Tableau.cacher(); Sons.silence(); decorActuel = ''; cahier.hidden = sac.hidden = $('avAnnonce').hidden = true; boite.hidden = true; } }
  };
})();
