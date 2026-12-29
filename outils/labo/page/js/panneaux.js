// Les trois onglets de droite : Couleurs, Calques, Étude.
const Panneaux = {
  onglet: 'couleurs', pris: new Set(), attente: 0, reglage: null,
  bientot() { clearTimeout(this.attente); this.attente = setTimeout(() => this.tout(), 120); },
  tout() {
    if (!Atelier.ouvert) return; if (document.activeElement && $('cote').contains(document.activeElement) && /TEXTAREA|text|number/.test(document.activeElement.type || '') ) return this.bientotApres();
    for (const b of document.querySelectorAll('.onglets button')) { b.setAttribute('aria-selected', b.dataset.o === this.onglet); $('o-' + b.dataset.o).hidden = b.dataset.o !== this.onglet; }
    const haut = $('cote').scrollTop; this[this.onglet](); $('cote').scrollTop = haut;
  },
  bientotApres() { document.activeElement.addEventListener('blur', () => this.bientot(), { once: true }); },
  aller(o) { this.onglet = o; this.tout(); },
  prendreCouleur(n) { Atelier.couleur = n; if (Atelier.outil === 'pipette') Atelier.choisirOutil('crayon'); this.onglet = 'couleurs'; this.tout(); },

  // ---------- Couleurs ----------
  couleurs() {
    const A = Atelier, compte = A.compte(), groupes = matieres(compte); for (const n of this.pris) if (!compte.has(n)) this.pris.delete(n); this.reglage = null;
    const total = groupes.reduce((s, g) => s + g.length, 0), zone = A.sel || A.flot;
    const pastille = n => el('button', { classe: 'teinte' + (n === A.couleur ? ' ici' : '') + (this.pris.has(n) ? ' pris' : ''), style: 'background:' + hexa(n), title: hexa(n) + ' · ' + compte.get(n) + ' px', 'aria-label': 'Couleur ' + hexa(n), onclick: e => { if (e.shiftKey || this.pris.size) { this.pris.has(n) ? this.pris.delete(n) : this.pris.add(n); A.couleur = n; } else A.couleur = n; this.tout(); } });
    const hex = el('input', { value: hexa(A.couleur), 'aria-label': 'Code de la couleur', spellcheck: false, onchange: e => { const v = e.target.value.trim(); if (/^#?[0-9a-f]{6}$/i.test(v)) { A.couleur = deHexa('#' + v.replace('#', '')); this.tout(); } else e.target.value = hexa(A.couleur); } });
    const o = $('o-couleurs');
    remplir(o,
      el('div', { classe: 'bloc' }, el('div', { id: 'active' }, el('input', { type: 'color', value: hexa(A.couleur), 'aria-label': 'Couleur du crayon', oninput: e => { A.couleur = deHexa(e.target.value); hex.value = e.target.value; } }), hex,
        el('button', { disabled: !compte.has(A.couleur), title: 'Change partout les pixels de cette couleur', onclick: () => { this.pris = new Set([A.couleur]); this.tout(); } }, 'Changer partout')),
        el('div', { classe: 'ligne', style: 'margin-top:10px' }, el('span', { classe: 'doux' }, 'Crayon'), ...[1, 2, 3, 4].map(t => el('button', { 'aria-pressed': A.taille === t, style: 'min-height:30px;padding:2px 10px', 'aria-label': t + ' pixel', onclick: () => { A.taille = t; this.tout(); } }, t)), el('label', {}, el('input', { type: 'checkbox', checked: A.miroir, onchange: e => { A.miroir = e.target.checked; A.dessiner(); } }), ' Miroir'), el('label', {}, el('input', { type: 'checkbox', checked: A.grille, onchange: e => { A.grille = e.target.checked; A.dessiner(); } }), ' Grille'))),
      this.pris.size ? this.regler(compte) : null,
      el('div', { classe: 'bloc' }, el('h3', {}, zone ? 'Couleurs de la sélection' : 'Couleurs par matière'), el('p', { classe: 'doux' }, total > 400 ? `${total} couleurs : les plus présentes seulement. Sélectionne une zone pour voir les siennes.` : 'Clique une couleur pour dessiner avec. « Teinter » change toute la matière d’un coup.'),
        ...groupes.slice(0, 14).map(g => el('div', { classe: 'matiere' }, el('div', {}, ...(g.length > 40 ? [...g].sort((a, b) => b.nb - a.nb).slice(0, 40).sort((a, b) => a.l - b.l) : g).map(k => pastille(k.n))), el('button', { onclick: () => { this.pris = new Set(g.map(k => k.n)); this.tout(); } }, 'Teinter')))));
  },
  regler(compte) {                             // teinter une matière : curseurs, couleur visée ou rampe toute prête
    const A = Atelier, choix = [...this.pris], lch = new Map(choix.map(n => [n, versLch(n)])), R = this.reglage = { t: 0, c: 100, l: 0, base: A.calques.map(c => c.d), flot: A.flot?.d, note: false };
    const milieu = choix.map(n => [n, compte.get(n) || 0]).sort((a, b) => b[1] - a[1])[0][0];
    const appliquer = table => {
      if (!R.note) { A.calques.forEach((c, k) => c.d = R.base[k]); if (A.flot) A.flot.d = R.flot; A.noter(); R.note = true; }
      A.flotBase = R.flot; A.recolorer(table, R.base); A.flotBase = null; A.composer(); A.dessiner();
    };
    const curseurs = () => { const t = new Map(); for (const [n, [l, c, h]] of lch) t.set(n, deLch(l + R.l / 100, c * R.c / 100, h + R.t, n >>> 24)); this.derniere = t; appliquer(t); };
    const finir = () => { if (!R.note) return; const t = this.derniere; this.pris = new Set(choix.map(n => t.get(n) ?? n)); if (t.has(A.couleur)) A.couleur = t.get(A.couleur); this.derniere = null; A.change(); };
    const curseur = (nom, k, min, max, u) => { const v = el('span', {}, R[k] + u); return el('label', { classe: 'reglage' }, nom, el('input', { type: 'range', min, max, value: R[k], oninput: e => { R[k] = +e.target.value; v.textContent = R[k] + u; curseurs(); }, onchange: finir }), v); };
    const viser = (l2, c2, h2) => { const [l, c, h] = versLch(milieu), t = new Map(); for (const [n, [a, b, d]] of lch) t.set(n, deLch(a + l2 - l, c < .02 ? c2 * (b > 0 ? 1 : 1) : b * c2 / c, c < .02 ? h2 : d + h2 - h, n >>> 24)); this.derniere = t; appliquer(t); };
    const rampe = r => { const tri = [...choix].sort((a, b) => lch.get(a)[0] - lch.get(b)[0]), ls = tri.map(n => lch.get(n)[0]), a = ls[0], z = ls.at(-1), rr = r.map(h => versLch(deHexa(h))), t = new Map();
      tri.forEach((n, i) => { const p = tri.length === 1 ? 2 : z > a ? (ls[i] - a) / (z - a) * 4 : 2, k = Math.min(3, Math.floor(p)), u = p - k, [x, y] = [rr[k], rr[k + 1]]; let d = y[2] - x[2]; if (d > 180) d -= 360; if (d < -180) d += 360; t.set(n, deLch(x[0] + (y[0] - x[0]) * u, x[1] + (y[1] - x[1]) * u, x[2] + d * u, n >>> 24)); }); this.derniere = t; appliquer(t); finir(); };
    const NOMS = { skin: 'Peau', hair: 'Roux', leather: 'Cuir', plank: 'Bois', iron: 'Fer', gold: 'Or', green: 'Vert', blue: 'Bleu' };
    return el('div', { classe: 'bloc' }, el('div', { classe: 'ligne', style: 'justify-content:space-between' }, el('h3', {}, `Teinter ${choix.length} couleur${choix.length > 1 ? 's' : ''}`), el('button', { style: 'min-height:30px;padding:2px 10px', onclick: () => { this.pris.clear(); this.tout(); } }, 'Terminé')),
      el('p', { classe: 'doux' }, 'Clique des pastilles plus bas pour en ajouter ou en retirer.' + (Atelier.sel || Atelier.flot ? ' Seule la sélection change.' : '')),
      curseur('Teinte', 't', -180, 180, '°'), curseur('Vivacité', 'c', 0, 200, ' %'), curseur('Clarté', 'l', -40, 40, ''),
      el('label', { classe: 'ligne', style: 'margin:8px 0;font-size:14px' }, el('input', { type: 'color', value: hexa(milieu), style: 'width:44px;height:32px;padding:1px', oninput: e => viser(...versLch(deHexa(e.target.value))), onchange: finir }), ' Viser une couleur, en gardant ombres et reflets'),
      el('div', { classe: 'ligne', style: 'gap:4px' }, ...Object.entries(Donnees.rampes).map(([k, r]) => el('button', { classe: 'rampe', title: NOMS[k] || k, 'aria-label': 'Rampe ' + (NOMS[k] || k), onclick: () => rampe(r) }, ...r.map(c => el('i', { style: 'background:' + c }))))));
  },

  // ---------- Calques ----------
  calques() {
    const A = Atelier, ligne = (c, i) => {
      const m = toileDe({ l: A.l, h: A.h, d: A.flot && i === A.actif ? A.poser(c.d) : c.d }), faire = f => { A.noter(); A.lacher(); f(); A.change(); };
      return el('div', { classe: 'calque' + (i === A.actif ? ' actif' : ''), onclick: () => { if (i !== A.actif) { A.lacher(); A.actif = i; A.sel = null; A.dessiner(); this.tout(); } } },
        el('input', { type: 'checkbox', checked: c.vu, 'aria-label': 'Montrer ' + c.nom, onclick: e => e.stopPropagation(), onchange: e => { const v = e.target.checked; faire(() => A.calques[i].vu = v); } }), m,
        el('input', { value: c.nom, 'aria-label': 'Nom du calque', type: 'text', onchange: e => { A.calques[i].nom = e.target.value || 'Calque'; A.salir(); } }),
        el('span', {}, el('button', { title: 'Monter', 'aria-label': 'Monter', disabled: i === A.calques.length - 1, onclick: e => { e.stopPropagation(); faire(() => { [A.calques[i], A.calques[i + 1]] = [A.calques[i + 1], A.calques[i]]; A.actif = i + 1; }); } }, '↑'), el('button', { title: 'Descendre', 'aria-label': 'Descendre', disabled: !i, onclick: e => { e.stopPropagation(); faire(() => { [A.calques[i], A.calques[i - 1]] = [A.calques[i - 1], A.calques[i]]; A.actif = i - 1; }); } }, '↓')));
    };
    const l = el('input', { type: 'number', min: 1, max: 2048, value: A.l, style: 'width:78px', 'aria-label': 'Largeur' }), h = el('input', { type: 'number', min: 1, max: 2048, value: A.h, style: 'width:78px', 'aria-label': 'Hauteur' }), zone = A.sel || A.flot;
    remplir($('o-calques'),
      el('div', { classe: 'bloc' }, ...A.calques.map(ligne).reverse(),
        el('div', { classe: 'ligne', style: 'margin-top:8px' }, el('button', { classe: 'fort', onclick: () => this.piocher() }, 'Ajouter une pièce'), el('button', { onclick: () => A.ajouterCalque('Calque ' + (A.calques.length + 1)) }, 'Calque vide'),
          el('button', { disabled: !A.actif, onclick: () => { A.noter(); A.lacher(); const i = A.actif, a = A.calques[i - 1], b = A.calques[i]; A.calques.splice(i - 1, 2, { nom: a.nom, vu: true, d: aplatir([{ ...a, vu: true }, { ...b, vu: true }], A.l, A.h).d }); A.actif = i - 1; A.change(); } }, 'Fondre dessous'),
          el('button', { disabled: A.calques.length < 2, onclick: () => { A.noter(); A.flot = null; A.calques.splice(A.actif, 1); A.actif = Math.max(0, A.actif - 1); A.change(); } }, 'Supprimer'))),
      el('div', { classe: 'bloc' }, el('h3', {}, 'Décomposer'), el('p', { classe: 'doux' }, zone ? 'Ta sélection peut devenir une pièce à part.' : 'Entoure une partie au lasso (cheveux, épée, cape…), puis reviens ici.'),
        el('div', { classe: 'ligne' }, el('button', { disabled: !zone, onclick: () => { A.noter(); if (!A.soulever()) { A.passe.pop(); return; } const F = A.flot; A.flot = null; const s = nouveau(A.l, A.h); A.calques.splice(A.actif + 1, 0, { nom: 'Pièce', vu: true, d: s.d }); A.actif++; A.flot = F; A.change(); } }, 'Mettre sur son calque'), el('button', { disabled: !zone, onclick: () => this.garderPiece() }, 'Garder comme pièce'))),
      el('div', { classe: 'bloc' }, el('h3', {}, zone ? 'Tourner la sélection' : 'Tourner le calque'), el('div', { classe: 'ligne' }, el('button', { onclick: () => A.tourner('h') }, 'Gauche-droite'), el('button', { onclick: () => A.tourner('v') }, 'Haut-bas'), el('button', { onclick: () => A.tourner('quart') }, 'Quart de tour'))),
      el('div', { classe: 'bloc' }, el('h3', {}, 'Taille de la toile'), el('div', { classe: 'ligne' }, l, '×', h, el('button', { onclick: () => A.retailler(+l.value, +h.value) }, 'Appliquer')), el('p', { classe: 'doux', style: 'margin-top:6px' }, 'Les pieds restent en bas, au milieu.')));
  },
  piocher() {
    const zone = el('div', { style: 'height:62vh;overflow:auto;margin:0 -20px' }), F = Galerie.filtre; Galerie.filtre = { coll: 'pieces', famille: '', mot: '', coeur: false }; Galerie.montre = 120;
    const finir = () => { Galerie.choisir = null; Galerie.filtre = F; };
    Galerie.choisir = async f => { App.fermer(); try { let s = await Donnees.pixels(f); if (f.case) s = couper(s, { x: 0, y: 0, l: f.case[0], h: f.case[1] }); s = rogner(s); if (s.l > Atelier.l * 2 || s.h > Atelier.h * 2) return dire('Cette image est trop grande pour ce sprite.'); Atelier.ajouterCalque(f.nom, s); if (/inconnu|redistribuer/i.test(f.licence || '')) dire('Image d’origine réservée à l’étude : ce mélange ne pourra pas aller dans le jeu.'); } catch { dire('Image illisible, réessaie.'); } };
    zone.append(...Galerie.bibliotheque()); App.fenetre(el('div', { classe: 'ligne', style: 'justify-content:space-between' }, el('h2', { id: 'fen-titre' }, 'Choisir une pièce'), el('button', { onclick: () => App.fermer() }, 'Fermer')), zone); App.surFermer = finir;
  },
  garderPiece() {
    const A = Atelier; let F = A.flot; if (!F) { const s = nouveau(A.l, A.h); A.sel.forEach((v, i) => { if (v) s.d[i] = A.calques[A.actif].d[i]; }); F = rogner(s); if (!cadre(s)) return dire('Sélection vide.'); }
    const nom = el('input', { value: A.f.groupe + ', pièce' }), fam = el('select', {}, ...['cheveux', 'visage', 'armes', 'armure', 'tissus', 'mains', 'jambes', 'pieds', 'coiffes', 'accessoires', 'effets', 'creatures'].map(k => el('option', {}, k)));
    App.fenetre(el('h2', { id: 'fen-titre' }, 'Garder cette pièce'), el('div', { classe: 'ligne', style: 'margin:14px 0' }, agrandir(F, Math.max(1, Math.min(6, Math.floor(200 / Math.max(F.l, F.h)))))), el('label', { classe: 'champ' }, 'Nom', nom), el('label', { classe: 'champ' }, 'Famille', fam),
      el('div', { classe: 'ligne' }, el('button', { classe: 'fort', onclick: async () => { const id = nouvelId('p'), t = Date.now(); try { const d = { nom: nom.value || 'Pièce', famille: fam.value, piece: true, l: F.l, h: F.h, calques: await Memoire.ranger(id, [{ nom: 'Pièce', vu: true, l: F.l, h: F.h, d: F.d }]), source: A.cle(), statut: 'brouillon', cree: t, maj: t }; if (A.f.licence) d.licence = A.f.licence; await Memoire.ecrire('versions', id, d); App.fermer(); dire('Pièce gardée dans « Mes retouches ».'); } catch { dire('Pas enregistré, réessaie.'); } } }, 'Garder'), el('button', { onclick: () => App.fermer() }, 'Annuler')));
  },

  // ---------- Étude ----------
  mesures(s, f) {                              // mêmes repères que outils/sprites-ia/verif_style.py (sprites 64×64)
    const r = cadre(s); if (!r) return []; let or = 0, noir = 0, bord = 0, n = 0, seuls = 0; const c = compter(s), P = (x, y) => x >= 0 && y >= 0 && x < s.l && y < s.h ? s.d[y * s.l + x] : 0;
    const L = k => { const [a, b, d] = rvba(k); return .299 * a + .587 * b + .114 * d; };
    for (let y = r.y; y < r.y + r.h; y++) for (let x = r.x; x < r.x + r.l; x++) {
      const k = P(x, y); if (!k) continue; n++; const [a, b, d] = rvba(k), M = Math.max(a, b, d), m = Math.min(a, b, d), t = M === m ? 0 : M === a ? ((b - d) / (M - m) + 6) % 6 * 60 : M === b ? ((d - a) / (M - m) + 2) * 60 : ((a - b) / (M - m) + 4) * 60;
      if (t > 36 && t < 61 && (M - m) / M > .45 && M > 140) or++; if (!P(x - 1, y) || !P(x + 1, y) || !P(x, y - 1) || !P(x, y + 1)) { bord++; if (L(k) < 30) noir++; }
      let proche = false; for (let v = -1; v < 2 && !proche; v++) for (let u = -1; u < 2; u++) if (u || v) { const q = P(x + u, y + v); if (q) { const e = rvba(q); if (Math.abs(e[0] - a) + Math.abs(e[1] - b) + Math.abs(e[2] - d) <= 40) { proche = true; break; } } } if (!proche) seuls++;
    }
    const pc = v => Math.round(v * 100) + ' %', perso = f.famille === 'personnage' && s.h <= 64;
    return [['Taille dessinée', `${r.l} × ${r.h} px`, perso ? r.h < 45 ? 'petit' : r.h > 54 ? 'grand' : 'bien' : ''], ['Couleurs', c.size, perso ? c.size < 30 ? 'peu' : c.size > 48 ? 'beaucoup' : 'bien' : ''], ['Or', pc(or / n), perso ? or / n > .1 ? 'beaucoup' : 'bien' : ''], ['Contour presque noir', pc(noir / bord), perso ? noir / bord > .37 ? 'dur' : 'bien' : ''], ['Pixels isolés', seuls, perso ? seuls / n > .06 ? 'du bruit ?' : 'bien' : '']];
  },
  etude() {
    const A = Atelier, f = A.f, o = f.source ? Donnees.par.get(f.source) : f, avis = Memoire.avis(A.cle()), cs = f.case && A.l === f.l ? f.case : null, un = cs ? couper(A.plat, { x: 0, y: 0, l: cs[0], h: cs[1] }) : A.plat, petit = un.l <= 200 && un.h <= 200;
    const bout = (k, v, t, faire) => el('button', { 'aria-pressed': v === k, onclick: () => { faire(k); this.tout(); } }, t), liens = (o?.anims || []).map(i => Donnees.par.get(i)).filter(Boolean);
    let film = null; if (cs && f.images > 1) { film = el('canvas', { width: cs[0], height: cs[1], style: `width:${cs[0] * Math.max(1, Math.floor(250 / cs[0]))}px;max-width:100%;background:${Galerie.FONDS.foret};display:block` }); const cols = Math.floor(A.l / cs[0]), x = film.getContext('2d'); let i = 0, de = 0; const jouer = m => { if (!film.isConnected) return; const d = Array.isArray(f.duree) ? f.duree[i] : f.duree || 120; if (m - de >= d) { de = m; x.clearRect(0, 0, cs[0], cs[1]); x.drawImage(A.tampon, i % cols * cs[0], Math.floor(i / cols) * cs[1], cs[0], cs[1], 0, 0, cs[0], cs[1]); i = (i + 1) % f.images; } requestAnimationFrame(jouer); }; requestAnimationFrame(jouer); }
    const note = el('textarea', { id: 'note', placeholder: 'Ce que tu aimes, ce qui te gêne, ce que tu voudrais…', value: avis.note || '', onchange: e => Memoire.donnerAvis(A.cle(), { note: e.target.value, nom: o?.nom || f.nom }) });
    remplir($('o-etude'),
      film && el('div', { classe: 'bloc' }, el('h3', {}, `Animation, ${f.images} images`), film),
      el('div', { classe: 'bloc' }, el('h3', {}, 'Voir en'), el('div', { classe: 'ligne' }, ...[['normal', 'Couleurs'], ['gris', 'Gris'], ['silhouette', 'Silhouette']].map(([k, t]) => bout(k, A.mode, t, v => { A.mode = v; A.composer(); A.dessiner(); }))), el('div', { classe: 'fonds', style: 'margin-top:8px' }, ...Object.entries(Galerie.FONDS).map(([k, c]) => el('button', { 'aria-pressed': A.fond === k, 'aria-label': 'Fond ' + k, title: 'Fond ' + k, style: c ? 'background:' + c + (A.fond === k ? ';outline:3px solid var(--rouge)' : '') : 'background:repeating-conic-gradient(var(--damier1) 0 25%,var(--damier2) 0 50%) 0 0/12px 12px' + (A.fond === k ? ';outline:3px solid var(--rouge)' : ''), onclick: () => { A.fond = k; A.dessiner(); this.tout(); } })))),
      petit && el('div', { classe: 'bloc' }, el('h3', {}, 'À la taille du jeu'), el('div', { classe: 'tailles' }, ...['foret', 'neige', 'nuit'].map(k => el('div', { style: 'background:' + Galerie.FONDS[k] }, toileDe(un))))),
      el('div', { classe: 'bloc' }, el('h3', {}, 'Mesures'), el('div', { classe: 'mesures' }, ...(A.l * A.h > 400000 ? [['Taille', `${A.l} × ${A.h} px`, '']] : this.mesures(un, o || f)).flatMap(([a, b, c]) => [el('span', {}, a), el('b', {}, b), el('span', { classe: c && c !== 'bien' ? 'signal' : 'doux' }, c)])), (o || f).famille === 'personnage' && el('p', { classe: 'doux', style: 'margin-top:6px' }, 'Repères de notre guide pour un personnage de base. Une forme évoluée peut les dépasser.')),
      el('div', { classe: 'bloc' }, el('h3', {}, 'Ton avis'), note),
      liens.length > 0 && el('div', { classe: 'bloc' }, el('h3', {}, `Aussi dans ${liens.length} animation${liens.length > 1 ? 's' : ''}`), el('p', { classe: 'doux' }, 'Un changement de couleur peut s’y reporter. Un pixel déplacé demande de reprendre chaque image.'), el('div', { classe: 'ligne', style: 'gap:4px' }, ...liens.slice(0, 30).map(g => el('button', { style: 'min-height:28px;padding:1px 8px;font-size:13px', onclick: () => App.aller(g.id) }, g.nom)))),
      el('div', { classe: 'bloc doux' }, el('h3', {}, 'Provenance'), o && f.source ? el('p', {}, 'Version de ', el('a', { href: '#' + o.id }, o.nom)) : null, el('p', { style: 'overflow-wrap:anywhere' }, [f.groupe, f.fichier, f.licence || (f.tiroir ? '' : 'Notre dessin'), f.auteurs].filter(Boolean).join(' · ')), (f.note && f.note !== avis.note) && el('p', {}, f.note), /^https:/.test(f.lien || '') && el('a', { href: f.lien }, 'Page de l’auteur')));
  }
};
