// Sons de l'aventure : une ambiance par décor (en boucle), des petits sons calés sur les gestes et les scènes animées, des pas pendant les marches.
// Ce qui s'entend et quand : plateforme/aventures/sons.js. Les sons eux-mêmes : plateforme/sons/ (outils/sons/sons.py).
// Le site s'ouvre aussi en double-cliquant le fichier : les sons sont donc rangés dans des scripts, chargés seulement quand on en a besoin.
const SONS = { ambiances: {}, sols: {}, battements: {}, gestes: {}, films: {}, variantes: {}, ecrans: {}, volumes: {}, pleins: {}, musiques: {}, airs: {}, chapitres: {}, evenements: {}, creux: {}, fichiers: {} };

const Sons = (() => {
  const DOSSIER = 'plateforme/sons/', CLE = 'varennes.son', MARGE = .1;      // MARGE : secondes ajoutées de chaque côté d'une boucle
  const bouton = document.getElementById('avSon');
  const donnees = {}, durees = {}, prets = {}, demandes = {}, couches = {}, dernier = {}, enJeu = new Set();
  let actif = true, audio = null, sortie = null, plein = null, lits = null, chants = null, maitre = null, minuteur = 0, decor = '', air = '', chant = null;      // air : la musique voulue ; chant : celle qui joue
  try { actif = localStorage.getItem(CLE) !== 'non'; } catch (e) { /* réglage non gardé */ }

  // ---------- chargement ----------
  // un fichier de sons est arrivé : { nom: MP3 en texte }, et la durée de la boucle pour une ambiance
  SONS.recu = (sons, duree) => { Object.assign(donnees, sons); for (const nom in sons) durees[nom] = duree; };
  function demander(fichier) {
    return demandes[fichier] = demandes[fichier] || new Promise((oui, non) => {
      const s = document.createElement('script'); s.src = DOSSIER + fichier + '.js'; s.onload = oui; s.onerror = () => { delete demandes[fichier]; non(new Error(fichier)); }; document.head.append(s);
    });
  }
  function preparer(nom, fichier) {
    return prets[nom] = prets[nom] || demander(fichier).then(() => {
      const brut = atob(donnees[nom]), octets = new Uint8Array(brut.length); for (let i = 0; i < brut.length; i++) octets[i] = brut.charCodeAt(i); delete donnees[nom];      // vite fait : l'image ne doit pas s'arrêter
      return new Promise((oui, non) => audio.decodeAudioData(octets.buffer, oui, non));
    }).catch(e => { delete prets[nom]; throw e; });
  }
  // le navigateur n'autorise le son qu'après un premier clic ou une première touche
  function reveiller() {
    if (!decor || !actif) return;
    if (!audio) {
      const Contexte = window.AudioContext || window.webkitAudioContext; if (!Contexte) return;
      audio = new Contexte(); sortie = audio.createGain(); plein = audio.createGain(); maitre = audio.createGain(); lits = audio.createGain(); chants = audio.createGain(); lits.connect(sortie); chants.connect(plein); plein.connect(maitre); maitre.connect(audio.destination); const garde = audio.createDynamicsCompressor(); sortie.connect(garde); garde.connect(maitre);   // garde : évite la saturation quand tout sonne ensemble
      demander('effets').catch(() => { /* sans effets */ }); accorder(); chanter(); guetter();
    }
    if (audio.state !== 'running' && !document.hidden) audio.resume();
  }
  for (const signal of ['pointerdown', 'click', 'keydown']) document.addEventListener(signal, reveiller, true);
  document.addEventListener('visibilitychange', () => { if (audio) document.hidden ? audio.suspend() : reveiller(); });
  const vif = () => actif && audio && audio.state === 'running' && !!decor;

  // ---------- petits sons ----------
  // « pas-herbe » a plusieurs versions : on en tire une, jamais deux fois la même de suite
  function varier(nom) {
    const n = SONS.variantes[nom]; if (!n) return nom;
    let k = 1 + Math.floor(Math.random() * n); if (k === dernier[nom]) k = k % n + 1;
    dernier[nom] = k; return nom + '-' + k;
  }
  function brancher(tampon, force, vers) {
    const s = audio.createBufferSource(), g = audio.createGain(); s.buffer = tampon; g.gain.value = force; s.connect(g); g.connect(vers); return [s, g];
  }
  let chapitre = '';                                               // un chapitre peut baisser un son sans toucher aux autres
  function jouer(nom, force = .5) {
    if (!vif() || enJeu.size > 14) return;
    const t = audio.currentTime; force *= (SONS.volumes[nom] ?? 1) * ((SONS.chapitres[chapitre] || {})[nom] ?? 1);
    preparer(varier(nom), SONS.fichiers[nom] || 'effets').then(tampon => {
      if (!vif() || audio.currentTime - t > .3) return;            // arrivé trop tard pour l'image : on se tait
      const [s] = brancher(tampon, force, SONS.pleins[nom] ? plein : sortie); enJeu.add(s); s.onended = () => enJeu.delete(s); s.start();
    }).catch(() => { /* son absent : l'histoire continue */ });
  }

  // ---------- ambiances ----------
  function glisser(g, force, duree) { const t = audio.currentTime; g.gain.cancelScheduledValues(t); g.gain.setTargetAtTime(force, t, duree / 3); }
  function accorder() {
    clearInterval(minuteur); minuteur = 0;
    if (!audio) return;
    const voulu = SONS.ambiances[decor] || {}, b = SONS.battements[decor];
    for (const nom of new Set([...Object.keys(voulu), ...Object.keys(couches)])) {
      const force = (voulu[nom] || 0) * (SONS.volumes[nom] ?? 1), c = couches[nom];
      if (c) { c.force = force; if (c.g) glisser(c.g, force, 1.4); clearTimeout(c.fin); if (!force) c.fin = setTimeout(() => { if (c.s) c.s.stop(); delete couches[nom]; }, 4000); continue; }
      const neuve = couches[nom] = { force };
      preparer(nom, nom).then(tampon => {
        if (couches[nom] !== neuve || !neuve.force) return;
        const [s, g] = brancher(tampon, 0, lits); s.loop = true; s.loopStart = MARGE; s.loopEnd = MARGE + durees[nom]; s.start(0, MARGE + Math.random() * durees[nom]);
        Object.assign(neuve, { s, g }); glisser(g, neuve.force, 1.4);
      }).catch(() => { if (couches[nom] === neuve) delete couches[nom]; });
    }
    if (b) minuteur = setInterval(() => jouer(b[1], b[2]), b[0]);
  }

  // ---------- petits événements au hasard : un oiseau, une goutte, un tonnerre lointain (SONS.evenements) ----------
  // Un seul à la fois : on attend la fin du premier avant de tirer le suivant. Place et hauteur changent un peu à chaque fois.
  let attente = 0, precedent = '', encours = null;                 // encours : celui qu'on entend, à faire taire si le décor change
  function guetter() {
    clearTimeout(attente); attente = 0; if (encours) { glisser(encours, 0, .6); encours = null; }
    const l = SONS.evenements[decor]; if (!l || !l.sons.length || !audio) return;
    const ici = decor, [court, long] = l.toutes;
    attente = setTimeout(() => {
      if (decor !== ici) return;
      if (!vif()) { guetter(); return; }
      let choix = l.sons.filter(x => x[0] !== precedent); if (!choix.length) choix = l.sons;                 // jamais deux fois le même de suite
      let tir = Math.random() * choix.reduce((n, x) => n + (x[2] ?? 1), 0); const x = choix.find(c => (tir -= c[2] ?? 1) < 0) || choix[0]; precedent = x[0];
      preparer(varier(x[0]), 'evenements').then(tampon => {
        if (decor !== ici) return;
        if (!vif()) { guetter(); return; }
        const place = audio.createStereoPanner ? audio.createStereoPanner() : audio.createGain(); if (place.pan) place.pan.value = (Math.random() * 2 - 1) * .7; place.connect(lits);
        const [s, g] = brancher(tampon, x[1] * (.7 + Math.random() * .3) * (SONS.volumes[x[0]] ?? 1), place); s.playbackRate.value = .96 + Math.random() * .08;
        enJeu.add(s); encours = g; s.onended = () => { enJeu.delete(s); if (encours === g) { encours = null; guetter(); } }; s.start();
      }).catch(() => { if (decor === ici) guetter(); });
    }, (court + Math.random() * (long - court)) * 1000);
  }

  // ---------- le calme avant un grand coup (SONS.creux, vide tant que rien n'y est réglé) ----------
  // { son: [avance en ms, force restante] } : ambiance et musique se retirent avant le choc, puis reviennent en une seconde environ
  let retour = 0;
  function creuser(avance, reste) {
    if (!vif()) return;
    clearTimeout(retour); for (const g of [lits, chants]) glisser(g, reste, avance / 1000);
    retour = setTimeout(() => { for (const g of [lits, chants]) glisser(g, 1, 1.2); }, avance + 350);
  }

  // ---------- musique ----------
  // un seul morceau à la fois, en boucle, repris du début à chaque entrée ; il passe à côté de la « garde » pour garder ses nuances
  const fichierMusique = nom => 'musique/' + nom;
  function oublier(nom) { delete prets[nom]; delete demandes[fichierMusique(nom)]; }       // deux minutes de musique pèsent lourd en mémoire
  function chanter() {
    if (!audio) return;
    const voulue = decor ? air : '';
    if (chant && chant.nom !== voulue) {
      const c = chant; chant = null; if (c.g) glisser(c.g, 0, 2.4);
      setTimeout(() => { if (c.s) c.s.stop(); if (!chant || chant.nom !== c.nom) oublier(c.nom); }, 5000);
    }
    if (!voulue || chant) return;
    const neuf = chant = { nom: voulue };
    preparer(voulue, fichierMusique(voulue)).then(tampon => {
      if (chant !== neuf) return;
      const [s, g] = brancher(tampon, 0, chants); s.loop = true; s.loopStart = MARGE; s.loopEnd = MARGE + durees[voulue]; s.start(0, MARGE);
      Object.assign(neuf, { s, g }); glisser(g, SONS.airs[voulue] ?? .5, 1.5);
    }).catch(() => { if (chant === neuf) chant = null; });
  }

  function montrer() { bouton.textContent = actif ? 'Son : oui' : 'Son : non'; bouton.setAttribute('aria-pressed', actif); }
  montrer();

  return {
    allume: () => actif,
    chapitre(id) { chapitre = id; },
    jouer,
    lieu(id) { if (id !== decor) { decor = id; accorder(); chanter(); guetter(); } },
    // musique demandée par le texte ([[musique: nom]], ou [[musique]] pour le silence), sinon celle du décor
    musique(demandee, id) { const m = demandee ?? SONS.musiques[id] ?? ''; if (m !== air) { air = m; chanter(); } },
    prevoirMusique(x) { const m = x.ordre === 'decor' ? SONS.musiques[x.valeur] : x.valeur; if (m && vif()) preparer(m, fichierMusique(m)).catch(() => {}); },
    // sons d'un geste : liste de [instant en ms, son, force, répétition en ms, nombre de fois] ; « t » = temps écoulé depuis le début du geste
    geste(id, g, t) {
      const liste = SONS.gestes[id] || SONS.gestes[id.replace(/-g$/, '')]; if (!liste) return;
      g.entendus = g.entendus || liste.map(() => 0);
      liste.forEach(([quand, nom, force, tous, fois = 1], i) => {
        while (g.entendus[i] < fois && t >= quand + g.entendus[i] * (tous || 0)) { const retard = t - quand - g.entendus[i] * (tous || 0); g.entendus[i]++; if (retard < 250) jouer(nom, force); }
      });
    },
    // un pied se pose deux fois par cycle de marche ; tours : cycles parcourus quand l'image suit la distance, le bruit tombe alors sur le pied dessiné
    marche(qui, g, t, tours) {
      const pas = g.pas || []; if (pas.length < 4 || t < 0) return;
      const n = Math.floor(tours === undefined ? t / 1000 * (g.cadence || 9) / (pas.length / 2) : tours * 2 + 1e-6); if (n === g.pose) return;
      const premier = g.pose === undefined; g.pose = n; if (premier && (n > 0 || tours !== undefined)) return;
      if (qui === 'cerf') jouer('pas-lourd', .3); else jouer(SONS.sols[decor] || 'pas-herbe', qui === 'Elodie' || qui === 'Lisa' ? .3 : .24);
    },
    film(id, de, a, ips) { for (const [quand, nom, force] of SONS.films[id] || []) { const c = SONS.creux[nom], m = c && (quand - c[0]) * ips / 1000; if (c && m > de && m <= a) creuser(...c); const n = quand * ips / 1000; if (n > de && n <= a) { if (nom === 'musique') { air = force; chanter(); } else jouer(nom, force); } } },
    // sons des écrans qui viennent, décodés d'avance
    prevoir(gestes, films, seuls = []) {
      if (!vif()) return;
      for (const l of [...gestes.map(id => SONS.gestes[id]), ...films.map(id => SONS.films[id]), seuls.map(nom => [0, nom])]) for (const [, nom] of l || []) if (nom !== 'musique' && !SONS.variantes[nom]) preparer(nom, SONS.fichiers[nom] || 'effets').catch(() => {});
    },
    basculer() {
      actif = !actif; try { localStorage.setItem(CLE, actif ? 'oui' : 'non'); } catch (e) { /* tant pis */ }
      montrer(); if (actif) reveiller(); if (maitre) glisser(maitre, actif ? 1 : 0, .15);
    },
    silence() { decor = ''; clearTimeout(attente); for (const s of enJeu) s.stop(); accorder(); chanter(); air = ''; }
  };
})();
