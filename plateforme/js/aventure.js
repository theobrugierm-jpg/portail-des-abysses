// Aventure à choix : lit les étapes écrites dans plateforme/aventures/, affiche décor, personnages, dialogues et choix.
// La partie en cours (étape, choix retenus, cahier) est gardée dans le navigateur, sur cet appareil.
const RECIT = { etapes: {} };
function AVENTURE(a) { Object.assign(RECIT, a); }
function ETAPE(e) { RECIT.etapes[e.id] = e; }

const Aventure = (() => {
  const CLE = 'varennes.aventure.v1';
  const $ = id => document.getElementById(id);
  const boite = $('aventure'), decor = $('avDecor'), persos = $('avPersos'), carte = $('avCarte'), dialogue = $('avDialogue');
  const nom = $('avNom'), texte = $('avTexte'), choix = $('avChoix'), suite = $('avSuite'), cahier = $('avCahier');
  let p = null;            // la partie : { etape, pas, retient, notes, pile }
  let ecrans = [];         // écrans de l'étape en cours, une fois les conditions résolues
  let decorActuel = '', enFilm = false;
  let passage = 0;         // passage au noir en cours : on attend avant de répondre aux clics
  const voile = $('avVoile'), calme = matchMedia('(prefers-reduced-motion: reduce)');

  const neuve = () => ({ etape: RECIT.debut, pas: 0, retient: {}, notes: [], pile: [] });
  function lire() {
    try { const q = JSON.parse(localStorage.getItem(CLE)); if (q && RECIT.etapes[q.etape] && Array.isArray(q.pile)) return q; } catch (e) { /* partie illisible : on recommence */ }
    return neuve();
  }
  function garder() { try { localStorage.setItem(CLE, JSON.stringify(p)); } catch (e) { /* navigation privée : on joue sans garder */ } }
  const etape = () => RECIT.etapes[p.etape];

  // ---------- lecture du texte ----------
  // « loup=sauve » : ce choix a été fait ; « vu-halle » : cette étape a été vue
  function vrai(condition) {
    const [cle, valeur] = condition.split('=').map(s => s.trim());
    return valeur === undefined ? !!p.retient[cle] : p.retient[cle] === valeur;
  }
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
    decor.innerHTML = '<picture>' + (d.animee ? `<source srcset="${echapper(d.animee)}" type="image/webp" media="(prefers-reduced-motion: no-preference)">` : '') +
      `<img src="${echapper(d.fond || d.image)}" alt="" draggable="false" style="transform-origin:${x}% ${y}%;transform:scale(${k})"></picture>`;
    const pose = d.film || d.places || d.dedans; // les personnages font partie de l'image
    decor.classList.toggle('en-scene', !!pose);
    if (pose) Tableau.montrer(d); else Tableau.cacher();
  }
  // Elodie à gauche, les autres à droite, tournés vers elle
  function poserPersos(liste, doux) {
    const d = RECIT.decors[decorActuel];
    if (d.film || d.places || d.dedans) { // décor tiré d'une scène animée, ou gros plan : certains personnages y sont déjà dessinés
      const places = d.places || {};
      Tableau.ajouter(liste.filter(n => places[n]).map(n => ({ nom: n, img: RECIT.persos[n].img, pied: RECIT.persos[n].pied, ...(d.poses || {})[n], place: places[n] })), doux);
      liste = liste.filter(n => !places[n] && !(d.dedans || []).includes(n));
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
    const trace = id !== decorActuel && !RECIT.decors[id].film && !calme.matches && Tableau.copie();
    poserDecor(id);
    if (!trace) return;
    decor.append(trace);
    const limite = performance.now() + 1500, guetter = () => { if (Tableau.pret() || performance.now() > limite) { trace.classList.add('part'); setTimeout(() => trace.remove(), 520); } else setTimeout(guetter, 40); };
    requestAnimationFrame(guetter);
  }
  // images des décors qui peuvent venir ensuite, chargées d'avance pour que le fondu ne tombe jamais sur du vide
  function prevoir(e) {
    const suivantes = [e.vers, ...(e.choix || []).map(c => c.vers)].map(v => (RECIT.etapes[v] || {}).decor);
    for (const id of [...ecrans.filter(x => x.ordre === 'decor').map(x => x.valeur), ...suivantes]) if (RECIT.decors[id]) Tableau.charger(RECIT.decors[id]);
  }

  // Rejoue décor et personnages jusqu'au pas courant, puis affiche ce pas.
  function afficher() {
    const e = etape();
    let d = e.decor, qui = e.persos || [];
    for (const x of ecrans.slice(0, p.pas + 1)) {
      if (x.ordre === 'decor') d = x.valeur;
      if (x.ordre === 'persos') qui = x.valeur.split(',').map(s => s.trim()).filter(Boolean);
    }
    if (memeLieu(decorActuel, d)) { enDouceur(d); montrerPas(e, qui, true); }
    else auNoir(() => { poserDecor(d); montrerPas(e, qui, false); prevoir(e); });
  }
  function montrerPas(e, qui, doux) {
    poserPersos(qui, doux);
    $('avTitre').textContent = e.titre;
    $('avRetour').disabled = !p.pile.length;
    dialogue.classList.toggle('promenade', !!e.carte); carte.hidden = true; $('avFin').hidden = true; montrerChoix([]);
    if (e.fin) return montrerFin();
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
    ecrans = decouper(e.corps); sauterOrdres(); garder(); afficher();
  }
  // les changements de décor ou de personnages ne sont pas des écrans : on passe au suivant
  function sauterOrdres() { while (ecrans[p.pas] && ecrans[p.pas].ordre && ecrans[p.pas].ordre !== 'film') p.pas++; }
  function avancer() {
    const e = etape();
    if (passage || enFilm || e.fin || e.carte || !cahier.hidden) return;
    if (p.pas < ecrans.length - 1) { p.pas++; sauterOrdres(); garder(); afficher(); }
    else if (e.vers) entrer(e.vers);
  }
  function noter(n) { if (!p.notes.includes(n)) p.notes.push(n); }
  // avant chaque décision, on garde une copie de la partie pour pouvoir revenir en arrière
  function marquer() { const { pile, ...photo } = p; pile.push(JSON.stringify(photo)); }
  function choisir(c) {
    marquer(); Object.assign(p.retient, c.retient);
    if (c.note) noter(c.note);
    entrer(c.vers);
  }
  function revenir() {
    if (!p.pile.length) return;
    const pile = p.pile; p = { ...JSON.parse(pile.pop()), pile };
    reprendre(); garder();
  }
  function recommencer() { p = neuve(); entrer(p.etape); }
  function reprendre() {
    fermerFilm(); cahier.hidden = true;
    ecrans = decouper(etape().corps); p.pas = Math.max(0, Math.min(p.pas, ecrans.length - 1)); afficher();
  }
  function fermerFilm() { if (enFilm) { enFilm = false; boite.classList.remove('projection', 'fixe'); Tableau.arreter(); Film.fermer(); } }

  // ---------- promenade ----------
  const vus = c => c.lieux.filter(l => p.retient['vu-' + l.vers]);
  function montrerCarte(c) {
    const restants = c.lieux.filter(l => !vus(c).includes(l));
    const actions = restants.map(l => ({ texte: l.nom, faire: () => { marquer(); entrer(l.vers); } }));
    carte.innerHTML = restants.map((l, i) => `<button class="bat" data-i="${i}" style="left:${l.zone[0]}%;top:${l.zone[1]}%;width:${l.zone[2]}%;height:${l.zone[3]}%"><span class="bat-nom">${echapper(l.nom)}</span></button>`).join('');
    carte.hidden = false;
    montrerTexte({ texte: vus(c).length ? c.encore : c.invite }); montrerChoix(actions);
  }

  // ---------- fin et cahier ----------
  const lignes = () => p.notes.map(n => `<li>${enLigne(n)}</li>`).join('');
  function montrerFin() {
    dialogue.hidden = true; $('avFin').hidden = false;
    $('avFinNotes').innerHTML = lignes();
  }
  function ouvrirCahier(oui) {
    if (enFilm) return;
    $('avNotes').innerHTML = lignes() || '<li class="vide">Les pages sont encore blanches.</li>';
    cahier.hidden = !oui; (oui ? $('avCahierFermer') : $('avCahierOuvrir')).focus();
  }

  // ---------- commandes ----------
  boite.addEventListener('click', e => {
    if (passage) return;
    const b = e.target.closest('button');
    if (b && b.dataset.i !== undefined) { choix.actions[+b.dataset.i](); return; }
    if (b && b.dataset.av) { ({ cahier: () => ouvrirCahier(true), fermer: () => ouvrirCahier(false), passer: Tableau.passer, revenir, recommencer: () => { cahier.hidden = true; recommencer(); } })[b.dataset.av](); return; }
    if (e.target === cahier) { ouvrirCahier(false); return; }
    if (e.target.closest('#avCahier, #avFin, .av-barre')) return;
    if (choix.hidden) avancer();
  });
  document.addEventListener('keydown', e => {
    if (boite.hidden || e.repeat || passage) return;
    if (Tableau.enCours() && e.key === 'Escape') { e.stopImmediatePropagation(); Tableau.passer(); return; }
    if (enFilm) return;
    if (!cahier.hidden) { if (e.key === 'Escape') ouvrirCahier(false); return; }
    if (/^[1-9]$/.test(e.key) && !choix.hidden && choix.actions[+e.key - 1]) choix.actions[+e.key - 1]();
    else if ((e.key === ' ' || e.key === 'Enter' || e.key === 'ArrowRight') && choix.hidden && !e.target.closest('.av-barre button, .av-fin button, a')) { e.preventDefault(); avancer(); }
  });

  return {
    montrer() {
      boite.hidden = false;
      if (!p) { p = lire(); if (p.etape === RECIT.debut && !p.pas && !p.pile.length) entrer(p.etape); else reprendre(); }
      else reprendre();
    },
    cacher() { if (!boite.hidden) { arreterPassage(); fermerFilm(); Tableau.cacher(); decorActuel = ''; cahier.hidden = true; boite.hidden = true; } }
  };
})();
