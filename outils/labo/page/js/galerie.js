// Vitrine, bibliothèque, retouches et collés. Une image n'est lue que lorsque sa case arrive à l'écran.
const Galerie = {
  choix: [], choisir: null, filtre: { coll: '', famille: '', mot: '', coeur: false }, montre: 120,
  veille: new IntersectionObserver(v => v.forEach(e => { if (e.isIntersecting) { Galerie.veille.unobserve(e.target); e.target.peindre(); } }), { rootMargin: '500px' }),
  // Une case : le sprite au bon grossissement, animé s'il a plusieurs images.
  image(f, zoom, serre) {                      // serre : sans le vide autour, pour poser les pieds au sol
    const r = serre && f.plein, [l, h] = r ? r.slice(2) : f.case || [f.l, f.h], c = el('canvas', { width: l, height: h });
    c.style.width = l * zoom + 'px'; if (zoom < 1) c.style.height = 'auto'; else c.style.height = h * zoom + 'px';
    c.peindre = async () => {
      try {
        let s = await Donnees.pixels(f); if (r) s = couper(s, { x: r[0], y: r[1], l, h }); const x = c.getContext('2d'), t = toileDe(s);
        if (!f.images || CALME.matches) { x.drawImage(t, 0, 0); return; }
        const cols = Math.floor(f.l / l); let i = 0, de = 0;
        const jouer = m => { if (!c.isConnected && de) return; const d = Array.isArray(f.duree) ? f.duree[i] : f.duree || 120; if (m - de >= d) { de = m; x.clearRect(0, 0, l, h); x.drawImage(t, i % cols * l, Math.floor(i / cols) * h, l, h, 0, 0, l, h); i = (i + 1) % f.images; } requestAnimationFrame(jouer); };
        requestAnimationFrame(jouer);
      } catch { c.title = 'Image illisible'; }
    };
    this.veille.observe(c); return c;
  },
  carte(f, zoom) {
    const [l, h] = f.case || [f.l, f.h], z = zoom || Math.max(l, h) > 130 ? zoom || Math.min(1, 220 / l) : Math.max(1, Math.min(6, Math.floor(132 / Math.max(l, h))));
    const pris = this.choix.includes(f.id);
    return el('div', { classe: 'sprite' },
      el('button', { title: 'Ouvrir ' + f.nom, 'aria-label': 'Ouvrir ' + f.nom, onclick: () => this.choisir ? this.choisir(f) : App.aller(f.id) }, this.image(f, z, !!zoom)),
      el('span', { classe: 'nom' }, zoom && f.court || f.nom, f.statut === 'pret' ? el('span', { classe: 'signal' }, ' · prêt pour Claude') : '', f.statut === 'repris' ? ' · dans le jeu' : '', f.etat ? el('span', { classe: 'doux' }, ' · ' + f.etat) : ''),
      !this.choisir && el('button', { classe: 'plus', title: 'Ajouter à la comparaison', 'aria-label': 'Comparer ' + f.nom, 'aria-pressed': pris, onclick: e => this.mettre(f.id, e.currentTarget) }, 'Comparer'),
      f.tiroir && !this.choisir && el('button', { style: 'min-height:28px;padding:0 8px;font-size:13px', onclick: () => this.effacer(f) }, 'Supprimer'));
  },
  groupes(liste) { const g = new Map(); for (const f of liste) g.set(f.groupe, [...g.get(f.groupe) || [], f]); return g; },
  vitrine() {
    const persos = Donnees.fiches.filter(f => f.coll === 'persos'), g = this.groupes(persos);
    const rang = el('div', { id: 'rang' });
    for (const n of ['Robin', 'Christine', "Le père d'Elodie", 'Ormond', 'Mâchefer', 'Elodie', 'Lisa', 'Tobie', 'Samson', "L'étranger", 'Eris', 'Gérard']) { const f = g.get(n)?.[0]; if (f) rang.append(el('button', { title: n, 'aria-label': 'Ouvrir ' + n, onclick: () => App.aller(f.id) }, this.image(f, 2.5, true))); }
    const zone = [el('section', { id: 'famille' }, el('h1', {}, 'Les nôtres'), el('p', {}, `${persos.length} sprites de personnages, puis tout le reste : animations, pièces et ${Donnees.fiches.length.toLocaleString('fr')} images rangées dans la bibliothèque.`), rang)];
    for (const [n, l] of g) zone.push(el('section', { classe: 'etagere' }, el('div', { classe: 'ligne' }, el('h2', {}, n), l[0].anims && el('button', { style: 'min-height:28px;padding:0 10px;font-size:14px', onclick: () => this.montrer({ coll: 'anims', mot: n }) }, `${l[0].anims.length} animation${l[0].anims.length > 1 ? 's' : ''}`)), el('div', { classe: 'planchette' }, ...l.map(f => this.carte(f, 2)))));
    const b = Donnees.fiches.filter(f => f.coll === 'betes');
    for (const [n, l] of this.groupes(b)) zone.push(el('section', { classe: 'etagere' }, el('h2', {}, n), el('div', { classe: 'planchette' }, ...l.map(f => this.carte(f, 2)))));
    zone.push(el('div', { style: 'height:90px' })); return zone;
  },
  montrer(f) { this.filtre = { coll: '', famille: '', mot: '', coeur: false, ...f }; this.montre = 120; location.hash === '#bibliotheque' ? App.afficher() : location.hash = 'bibliotheque'; },
  COLLS: { '': 'Tout', persos: 'Personnages', anims: 'Animations', pieces: 'Nos pièces', betes: 'Bêtes et apprentis', decors: 'Décors', libre: 'Bibliothèque libre', prive: 'Références privées', versions: 'Mes retouches', colles: 'Collés' },
  bibliotheque() {
    const F = this.filtre, puces = el('div', { id: 'puces' }), grille = el('div', { classe: 'grille' }), pied = el('div', { style: 'text-align:center;padding:0 0 100px' }), compte = el('span', { classe: 'doux', role: 'status' });
    const lister = () => {
      const mots = sansAccents(F.mot).split(/\s+/).filter(Boolean), tout = [...Memoire.fiches('versions'), ...Memoire.fiches('colles'), ...Donnees.fiches];
      const base = tout.filter(f => (!F.coll || f.coll === F.coll) && (!F.coeur || Memoire.avis(f.id).coeur) && mots.every(m => f.mots.includes(m) || m.length > 3 && /[sx]$/.test(m) && f.mots.includes(m.slice(0, -1))));
      const n = new Map(); for (const f of base) { const k = f.coll === 'libre' || f.tiroir ? f.famille : f.groupe; n.set(k, (n.get(k) || 0) + 1); }
      if (F.famille && !n.has(F.famille)) F.famille = '';
      puces.replaceChildren(...n.size > 1 ? [...n].sort((a, b) => a[0].localeCompare(b[0], 'fr')).map(([k, v]) => el('button', { 'aria-pressed': F.famille === k, onclick: () => { F.famille = F.famille === k ? '' : k; this.montre = 120; lister(); } }, `${k} (${v})`)) : []);
      const l = base.filter(f => !F.famille || (f.coll === 'libre' || f.tiroir ? f.famille : f.groupe) === F.famille);
      compte.textContent = l.length.toLocaleString('fr') + (l.length > 1 ? ' images' : ' image');
      grille.replaceChildren(...l.slice(0, this.montre).map(f => this.carte(f)));
      pied.replaceChildren(l.length > this.montre ? el('button', { onclick: () => { this.montre += 240; lister(); } }, `En montrer plus (${(l.length - this.montre).toLocaleString('fr')} restantes)`) : l.length ? '' : el('p', {}, 'Rien ne correspond. Essaie un mot plus court, ou « Tout ».'));
    };
    let t = 0;
    const barre = el('div', { id: 'filtres' },
      el('input', { type: 'search', id: 'mot', placeholder: 'Chercher : épée, tonneau, Lisa…', 'aria-label': 'Chercher', value: F.mot, oninput: e => { F.mot = e.target.value; clearTimeout(t); t = setTimeout(() => { this.montre = 120; lister(); }, 200); } }),
      el('select', { id: 'coll', 'aria-label': 'Collection', onchange: e => { F.coll = e.target.value; F.famille = ''; this.montre = 120; lister(); } }, ...Object.entries(this.COLLS).map(([k, v]) => el('option', { value: k, selected: k === F.coll }, v))),
      el('button', { 'aria-pressed': F.coeur, onclick: e => { F.coeur = !F.coeur; e.currentTarget.setAttribute('aria-pressed', F.coeur); lister(); } }, 'Coups de cœur'), compte);
    lister(); return [barre, puces, grille, pied];
  },
  tiroir(t) {
    const l = Memoire.fiches(t);
    const texte = t === 'versions' ? ['Mes retouches', 'Tes versions sont ici. L’original n’est jamais modifié. Quand l’une te plaît, ouvre-la et appuie sur « Prêt pour Claude ».', 'Aucune retouche pour l’instant. Ouvre un sprite de la vitrine et dessine dessus : ta version s’enregistre toute seule.']
      : ['Collés', 'Les sprites que tu as apportés, nettoyés et à leur vraie taille. Je les lis pour m’en inspirer et les découper.', 'Rien de collé pour l’instant. Copie une image n’importe où puis fais Cmd + V ici, ou glisse un fichier sur la page.'];
    return [el('section', { classe: 'bande' }, el('h1', {}, texte[0]), el('p', { style: 'margin-top:8px;max-width:64ch' }, l.length ? texte[1] : texte[2]), !l.length && el('button', { classe: 'fort', onclick: () => t === 'versions' ? App.aller('vitrine') : Coller.demander() }, t === 'versions' ? 'Ouvrir la vitrine' : 'Choisir une image')), el('div', { classe: 'grille' }, ...l.map(f => this.carte(f)))];
  },
  effacer(f) {
    App.fenetre(el('h2', { id: 'fen-titre' }, 'Supprimer « ' + f.nom + ' » ?'), el('p', { style: 'margin-top:10px' }, 'Cette version disparaît du labo pour de bon. Le sprite du jeu, lui, ne bouge pas.'),
      el('div', { classe: 'ligne' }, el('button', { classe: 'fort', onclick: async () => { App.fermer(); try { await Memoire.ecrire(f.tiroir, f.id, null); await Memoire.oublier(f.doc); dire('Supprimé.'); } catch { dire('Suppression impossible, réessaie.'); } } }, 'Supprimer'), el('button', { onclick: () => App.fermer() }, 'Garder')));
  },
  // ---------- comparer ----------
  mettre(id, bouton) {
    const i = this.choix.indexOf(id); if (i >= 0) this.choix.splice(i, 1); else if (this.choix.length < 8) this.choix.push(id); else return dire('Huit sprites au maximum.');
    bouton?.setAttribute('aria-pressed', this.choix.includes(id)); this.plateau();
  },
  plateau() { $('plateau').hidden = !this.choix.length; $('plateau-liste').replaceChildren(...this.choix.map(i => Donnees.trouver(i)).filter(Boolean).map(f => { const c = this.image(f, 1); c.style.cssText = ''; return c; })); $('comparer').disabled = this.choix.length < 2; },
  FONDS: { damier: '', foret: '#3f5a3a', neige: '#dfe8ee', nuit: '#1c2036', terre: '#8a6a4c' },
  async comparer() {
    const fs = this.choix.map(i => Donnees.trouver(i)).filter(Boolean), ss = await Promise.all(fs.map(async f => { const s = await Donnees.pixels(f); return rogner(f.case ? couper(s, { x: 0, y: 0, l: f.case[0], h: f.case[1] }) : s); }));
    let mode = 'normal', z = Math.max(1, Math.min(5, Math.floor(330 / Math.max(...ss.map(s => s.h))))), fond = 'foret';
    const sol = el('div', { id: 'sol' }), peindre = () => { sol.style.background = this.FONDS[fond]; sol.replaceChildren(...ss.map((s, i) => { const c = toileDe(vue(s, mode)); c.style.cssText = `width:${s.l * z}px;height:${s.h * z}px`; return el('figure', {}, c, el('figcaption', {}, `${fs[i].groupe} · ${s.h} px`)); })); };
    const modes = el('div', { classe: 'ligne' }, ...[['normal', 'Couleurs'], ['gris', 'Gris'], ['silhouette', 'Silhouette']].map(([k, v]) => el('button', { 'aria-pressed': k === mode, onclick: e => { mode = k; for (const b of modes.children) b.setAttribute?.('aria-pressed', b === e.currentTarget); peindre(); } }, v)),
      el('label', {}, 'Zoom ', el('input', { type: 'range', min: 1, max: 8, value: z, style: 'width:130px;vertical-align:middle', oninput: e => { z = +e.target.value; peindre(); } })), el('span', { classe: 'fonds' }, ...['foret', 'neige', 'nuit', 'terre'].map(k => el('button', { style: 'background:' + this.FONDS[k], 'aria-label': 'Fond ' + k, onclick: () => { fond = k; peindre(); } }))));
    peindre(); App.fenetre(el('div', { classe: 'ligne', style: 'justify-content:space-between' }, el('h2', { id: 'fen-titre' }, 'Côte à côte'), el('button', { onclick: () => App.fermer() }, 'Fermer')), sol, modes, el('p', { classe: 'doux', style: 'margin-top:10px' }, 'Tous à la même échelle, les pieds au sol. En silhouette, deux personnages doivent rester faciles à distinguer.'));
  }
};
const CALME = matchMedia('(prefers-reduced-motion: reduce)');
