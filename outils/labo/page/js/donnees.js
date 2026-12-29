// Les images du projet (donnees/), et la mémoire du labo : retouches, sprites collés, coups de cœur.
const Donnees = {
  fiches: [], par: new Map(), rampes: {}, paquets: new Map(),
  async charger() {
    const [c, r] = await Promise.all(['catalogue', 'rampes'].map(f => fetch('donnees/' + f + '.json').then(x => { if (!x.ok) throw new Error('fichier ' + f); return x.json(); })));
    this.fiches = c; this.rampes = r; for (const f of c) { this.par.set(f.id, f); f.mots = sansAccents([f.nom, f.groupe, f.famille, f.note || '', f.auteurs || ''].join(' ')); }
  },
  paquet(n) {
    if (!this.paquets.has(n)) this.paquets.set(n, fetch('donnees/p-' + String(n).padStart(3, '0') + '.json').then(r => { if (!r.ok) throw new Error('paquet ' + n); return r.json(); }).catch(e => { this.paquets.delete(n); throw e; }));
    return this.paquets.get(n);
  },
  trouver(id) { return this.par.get(id) || Memoire.fiche(id); },
  async calques(f) {                           // toutes les images d'une fiche, calque par calque
    if (f.doc) return Memoire.calques(f);
    return [{ nom: 'Sprite', vu: true, ...await pixelsDeBase64((await this.paquet(f.p[0]))[f.p[1]]) }];
  },
  async pixels(f) { const c = await this.calques(f); return c.length === 1 && c[0].vu ? c[0] : aplatir(c, f.l, f.h); }
};

// Trois tiroirs : versions (retouches et pièces), colles (sprites collés), avis (coups de cœur et notes, un par sprite).
// Une image tient dans sa fiche tant qu'elle est petite ; sinon elle est coupée en morceaux dans le tiroir « morceaux ».
const Memoire = {
  tiroirs: { versions: new Map(), colles: new Map(), avis: new Map() }, base: null, depots: null, local: false, prete: null, ecoute: () => {}, file: Promise.resolve(),
  ouvrir() {
    return this.prete = (async () => {
      const cl = window.claude;
      if (cl && cl.use) { this.base = await cl.use('db'); this.depots = await cl.use('assets').catch(() => null); }
      if (!this.base) {
        this.local = true;
        for (const t in this.tiroirs) { try { for (const [k, v] of Object.entries(JSON.parse(localStorage.getItem('labo.' + t) || '{}'))) this.tiroirs[t].set(k, v); } catch { } }
        $('memoire').textContent = 'Mémoire du labo absente : tes essais restent dans ce navigateur'; this.ecoute(); return;
      }
      await Promise.all(Object.keys(this.tiroirs).map(t => new Promise(ok => {
        const trop = setTimeout(() => { $('memoire').textContent = 'La mémoire du labo répond lentement…'; }, 10000);
        this.base.collection(t).limit(1000).onSnapshot(s => {
          this.tiroirs[t] = new Map(s.docs.map(d => [d.id, d.data()]));
          if (!s.metadata.fromCache) { clearTimeout(trop); $('memoire').textContent = 'Mémoire du labo connectée'; ok(); }
          this.ecoute(t);
        }, () => { clearTimeout(trop); $('memoire').textContent = 'Mémoire coupée : recharge la page avant de continuer'; ok(); });
      })));
    })();
  },
  ecrire(tiroir, id, valeur) {                 // une écriture à la fois, dans l'ordre
    const suite = this.file.then(async () => {
      await this.prete;
      if (this.local) { this.tiroirs[tiroir].set(id, valeur); if (valeur === null) this.tiroirs[tiroir].delete(id); try { localStorage.setItem('labo.' + tiroir, JSON.stringify(Object.fromEntries(this.tiroirs[tiroir]))); } catch { throw new Error('plus de place dans ce navigateur'); } this.ecoute(tiroir); return; }
      const ref = this.base.doc(tiroir + '/' + id), faire = () => valeur === null ? ref.delete() : ref.set(valeur);
      try { await faire(); } catch (e) { if (e.code !== 'unavailable') throw e; await new Promise(r => setTimeout(r, 900)); await faire(); }
    });
    this.file = suite.catch(() => {}); return suite;
  },
  async ranger(id, calques) {                  // images → texte, avec les gros calques mis en morceaux
    const PLACE = 190000, s = [];
    const textes = calques.map(c => base64De(c)), gros = textes.reduce((n, t) => n + t.length, 0) > PLACE, lot = Date.now().toString(36);
    for (let i = 0; i < calques.length; i++) {
      const f = { nom: calques[i].nom, vu: calques[i].vu };
      if (!gros || this.local) f.png = textes[i];
      else { f.morceaux = []; for (let k = 0; k * PLACE < textes[i].length; k++) { const m = id + '.' + lot + '.' + i + '.' + k; await this.ecrireMorceau(m, textes[i].slice(k * PLACE, (k + 1) * PLACE)); f.morceaux.push(m); } }
      s.push(f);
    }
    return s;
  },
  async ecrireMorceau(id, t) { await this.prete; await this.base.doc('morceaux/' + id).set({ t }); },
  async oublier(doc) { for (const c of doc?.calques || []) for (const m of c.morceaux || []) await this.base?.doc('morceaux/' + m).delete().catch(() => {}); },
  async calques(f) {
    return Promise.all(f.doc.calques.map(async c => {
      const t = c.png || (await Promise.all(c.morceaux.map(m => this.base.doc('morceaux/' + m).get()))).map(s => s.data()?.t || '').join('');
      return { nom: c.nom, vu: c.vu !== false, ...await pixelsDeBase64(t) };
    }));
  },
  fiche(id) {
    for (const t of ['versions', 'colles']) { const d = this.tiroirs[t].get(id); if (d) return this.versFiche(t, id, d); }
    return null;
  },
  versFiche(t, id, d) {
    const o = d.source ? Donnees.par.get(d.source) : null;
    return { id, doc: d, tiroir: t, nom: d.nom, coll: t, groupe: t === 'colles' ? 'Collés' : d.piece ? 'Tes pièces' : 'Tes retouches', famille: d.famille || (t === 'colles' ? 'collé' : 'retouche'), l: d.l, h: d.h, note: d.note, source: d.source, fichier: d.fichier || o?.fichier, licence: d.licence, statut: d.statut, case: d.case, images: d.images, duree: d.duree, mots: sansAccents([d.nom, d.famille || '', d.note || '', o?.groupe || ''].join(' ')) };
  },
  fiches(t) { return [...this.tiroirs[t]].map(([id, d]) => this.versFiche(t, id, d)).sort((a, b) => (b.doc.maj || 0) - (a.doc.maj || 0)); },
  avis(id) { return this.tiroirs.avis.get(id) || {}; },
  donnerAvis(id, plus) { const a = { ...this.avis(id), ...plus, maj: Date.now() }; this.tiroirs.avis.set(id, a); return this.ecrire('avis', id, a).catch(() => dire('Avis non enregistré, réessaie.')); }
};
const nouvelId = p => p + '-' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
