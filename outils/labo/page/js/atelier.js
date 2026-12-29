// L'atelier : regarder de près et retoucher. Un état = calques + sélection + morceau soulevé (flot).
// Chaque geste remplace les tableaux de pixels au lieu de les modifier : l'historique garde simplement les anciens.
const Atelier = {
  f: null, l: 0, h: 0, calques: [], actif: 0, sel: null, flot: null, passe: [], futur: [], original: null, plat: null,
  outil: 'main', couleur: nombre(196, 50, 43), taille: 1, miroir: false, grille: true, fond: 'damier', mode: 'normal', avant: false,
  zoom: 8, ox: 0, oy: 0, version: null, modifie: false, minuteur: 0, ouvert: false, image: 0,
  OUTILS: [
    ['main', 'Main', 'H', 'Glisse pour te déplacer. Pince ou molette pour zoomer.'],
    ['crayon', 'Crayon', 'B', 'Clique ou glisse pour poser des pixels. Maj + clic trace une ligne depuis le dernier point.'],
    ['gomme', 'Gomme', 'E', 'Efface jusqu’au vide. Maj + clic efface en ligne droite.'],
    ['pipette', 'Pipette', 'I', 'Prend la couleur du pixel cliqué.'],
    ['pot', 'Pot', 'G', 'Remplit une zone d’une même couleur, d’un seul tenant.'], null,
    ['rect', 'Rectangle', 'R', 'Encadre des pixels, puis glisse-les à l’intérieur du cadre. Flèches : un pixel à la fois.'],
    ['lasso', 'Lasso', 'L', 'Entoure une forme à main levée, puis glisse-la. Maj ajoute, Alt retire.'],
    ['baguette', 'Baguette', 'W', 'Prend une tache d’une même couleur. Maj ajoute, Alt retire.'],
    ['bouger', 'Déplacer', 'V', 'Déplace la sélection, ou tout le calque s’il n’y a pas de sélection.']],
  DESSINS: { main: '0012100001212100012121201212121112111112111111121111111001111110', crayon: '0000001100000121000012100001210000121000012100001210000011000000', gomme: '0000110000011110001111110111112111111210012121000012100000010000', pipette: '0000011000001111000111110000111000012100001210000121000011000000', pot: '0011000001211000121211001111111001111110021111000210100002000000', rect: '1101101110000001000000001000000110000001000000001000000111011011', lasso: '0011110001000010100000011000000101000010001111000010000000011000', baguette: '0010000001110010001000000000200000200010000002000100001000000001', bouger: '0001000000111000010101001111111001010100001110000001000000000000' },

  async ouvrir(f) {
    const calques = await Donnees.calques(f), o = f.source && Donnees.trouver(f.source);
    Object.assign(this, { f, l: f.l, h: f.h, calques: calques.map(c => ({ nom: c.nom, vu: c.vu, d: c.d })), actif: calques.length - 1, sel: null, flot: null, passe: [], futur: [], version: f.tiroir === 'versions' ? f.id : null, modifie: false, ouvert: true, avant: false, image: 0, mode: 'normal' });
    this.original = o ? await Donnees.pixels(o).catch(() => null) : aplatir(this.calques, this.l, this.h);
    $('atelier').hidden = false; $('at-nom').value = f.nom; this.dernier = null;
    this.etat(this.version ? 'Ta version' : 'Original, protégé'); this.boutons(); this.composer(); this.ajuster(); Panneaux.tout(); this.choisirOutil(this.outil); $('toile').focus({ preventScroll: true });
  },
  async fermer() { if (this.modifie) await this.enregistrer(); this.ouvert = false; $('atelier').hidden = true; },
  etat(t) { $('at-etat').textContent = t; },
  boutons() {
    $('at-annuler').disabled = !this.passe.length; $('at-refaire').disabled = !this.futur.length;
    const c = !!Memoire.avis(this.cle()).coeur; $('at-coeur').setAttribute('aria-pressed', c);
    const s = this.version && Memoire.tiroirs.versions.get(this.version)?.statut; $('at-pret').textContent = s === 'pret' ? 'Envoyé à Claude' : 'Prêt pour Claude';
  },
  cle() { return this.f.source || this.f.id; },

  // ---------- historique ----------
  photo() { return { l: this.l, h: this.h, calques: this.calques.map(c => ({ ...c })), actif: this.actif, sel: this.sel, flot: this.flot && { ...this.flot } }; },
  noter() { this.passe.push(this.photo()); const m = this.l * this.h * this.calques.length, max = m > 400000 ? 12 : 100; if (this.passe.length > max) this.passe.shift(); this.futur = []; },
  reprendre(p) { Object.assign(this, p); this.change(); },
  annuler() { if (this.passe.length) { this.futur.push(this.photo()); this.reprendre(this.passe.pop()); } },
  refaire() { if (this.futur.length) { this.passe.push(this.photo()); this.reprendre(this.futur.pop()); } },
  change(pixels = true) { if (this.actif >= this.calques.length) this.actif = this.calques.length - 1; this.composer(); this.dessiner(); this.boutons(); Panneaux.bientot(); if (pixels) this.salir(); },

  // ---------- enregistrement automatique, toujours dans une copie ----------
  salir() { this.modifie = true; this.etat('Modifié…'); clearTimeout(this.minuteur); this.minuteur = setTimeout(() => this.enregistrer(), this.l * this.h > 60000 ? 5000 : 1800); },
  fusionne() { const c = this.calques.map(k => ({ ...k })); if (this.flot) c[this.actif].d = this.poser(c[this.actif].d); return c.map(k => ({ ...k, l: this.l, h: this.h })); },
  async enregistrer(plus = {}) {
    clearTimeout(this.minuteur);
    if (this.enCours) { await this.enCours; if (!this.modifie && !Object.keys(plus).length) return; }
    const faire = async () => {
      const id = this.version || (this.version = nouvelId('v')), f = this.f, ancien = Memoire.tiroirs.versions.get(id), t = Date.now(); this.modifie = false; this.etat('Enregistrement…');
      const nom = $('at-nom').value.trim() || f.nom;
      try {
        const calques = await Memoire.ranger(id, this.fusionne());
        const d = { nom: ancien || nom !== f.nom ? nom : f.nom + (f.tiroir === 'versions' ? '' : ' (retouche)'), l: this.l, h: this.h, calques, source: ancien?.source || f.source || f.id, cree: ancien?.cree || t, maj: t, statut: ancien?.statut === 'pret' && !plus.statut ? 'pret' : 'brouillon' };
        const o = Donnees.par.get(d.source); if (o?.fichier) d.fichier = o.fichier; if (o?.ech) d.ech = o.ech;
        for (const k of ['note', 'piece', 'famille', 'licence']) { const v = ancien?.[k] ?? (k === 'licence' ? f.licence || o?.licence : undefined); if (v !== undefined) d[k] = v; }
        const cs = f.case || o?.case; if (cs && this.l === (o || f).l && this.h === (o || f).h) { d.case = cs; d.images = f.images || o.images; d.duree = f.duree || o.duree; }
        Object.assign(d, plus); await Memoire.ecrire('versions', id, d); if (ancien) Memoire.oublier(ancien);
        if ($('at-nom').value.trim() === f.nom && !ancien) $('at-nom').value = d.nom;
        if (!this.modifie) this.etat(Memoire.local ? 'Gardé dans ce navigateur' : 'Enregistré'); this.boutons(); return true;
      } catch (e) { this.modifie = true; this.etat('Pas enregistré'); dire(e.code === 'quota_exceeded' ? 'Le labo est plein : supprime d’anciennes retouches.' : 'Pas enregistré : ' + (e.message || 'réessaie') + '.'); return false; }
    };
    this.enCours = faire(); const r = await this.enCours; this.enCours = null; return r;
  },

  // ---------- image montrée ----------
  composer(zone) {
    if (!this.plat || this.plat.l !== this.l || this.plat.h !== this.h) { this.plat = nouveau(this.l, this.h); this.tampon = document.createElement('canvas'); this.tampon.width = this.l; this.tampon.height = this.h; zone = null; }
    const z = zone || { x: 0, y: 0, l: this.l, h: this.h }, p = this.plat, F = this.flot;
    const x0 = Math.max(0, z.x), y0 = Math.max(0, z.y), x1 = Math.min(this.l, z.x + z.l), y1 = Math.min(this.h, z.y + z.h); if (x1 <= x0 || y1 <= y0) return;
    for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) {
      const i = y * this.l + x; let n = 0;
      for (let k = 0; k < this.calques.length; k++) { const c = this.calques[k]; if (!c.vu) continue; n = fondre(n, c.d[i]); if (F && k === this.actif) { const u = x - F.x, v = y - F.y; if (u >= 0 && v >= 0 && u < F.l && v < F.h && F.d[v * F.l + u]) n = fondre(n, F.d[v * F.l + u]); } }
      p.d[i] = n;
    }
    const src = this.mode === 'normal' ? p : vue(p, this.mode);
    this.tampon.getContext('2d').putImageData(new ImageData(new Uint8ClampedArray(src.d.buffer), this.l, this.h), 0, 0, x0, y0, x1 - x0, y1 - y0);
  },
  dessiner() { if (!this.trame) this.trame = requestAnimationFrame(() => { this.trame = 0; this.peindre(); }); },
  peindre() {
    if (!this.ouvert) return;
    const c = $('toile'), r = devicePixelRatio || 1, L = c.clientWidth, H = c.clientHeight; if (c.width !== Math.round(L * r) || c.height !== Math.round(H * r)) { c.width = Math.round(L * r); c.height = Math.round(H * r); }
    const x = c.getContext('2d'), z = this.zoom, X = Math.round(this.ox), Y = Math.round(this.oy), l = this.l * z, h = this.h * z, st = getComputedStyle(document.body);
    x.setTransform(r, 0, 0, r, 0, 0); x.clearRect(0, 0, L, H); x.imageSmoothingEnabled = false;
    if (this.fond === 'damier') {
      const k = 8 * Math.max(1, Math.round(z / 8)), t = document.createElement('canvas'), q = t.getContext('2d'), nuit = st.colorScheme === 'dark' || st.colorScheme !== 'light' && matchMedia('(prefers-color-scheme: dark)').matches; t.width = t.height = 2 * k;
      q.fillStyle = nuit ? '#4a4656' : '#aaa6b2'; q.fillRect(0, 0, 2 * k, 2 * k); q.fillStyle = nuit ? '#423e4d' : '#9c98a5'; q.fillRect(0, 0, k, k); q.fillRect(k, k, k, k);
      x.save(); x.translate(X, Y); x.fillStyle = x.createPattern(t, 'repeat'); x.fillRect(0, 0, l, h); x.restore();
    } else { x.fillStyle = Galerie.FONDS[this.fond]; x.fillRect(X, Y, l, h); }
    if (this.avant && this.original) x.drawImage(toileDe(this.original), X, Y, this.original.l * z, this.original.h * z);
    else x.drawImage(this.tampon, X, Y, l, h);
    x.strokeStyle = st.color; x.globalAlpha = .5; x.strokeRect(X - .5, Y - .5, l + 1, h + 1);
    if (this.grille && z >= 8) {
      x.globalAlpha = .16; x.beginPath(); const a = Math.max(0, Math.floor(-X / z)), b = Math.min(this.l, Math.ceil((L - X) / z)), d = Math.max(0, Math.floor(-Y / z)), e = Math.min(this.h, Math.ceil((H - Y) / z));
      for (let i = a; i <= b; i++) { x.moveTo(X + i * z + .5, Y + d * z); x.lineTo(X + i * z + .5, Y + e * z); } for (let i = d; i <= e; i++) { x.moveTo(X + a * z, Y + i * z + .5); x.lineTo(X + b * z, Y + i * z + .5); } x.stroke();
    }
    const cs = this.f.case; if (cs && this.f.images > 1 && this.l === this.f.l) { x.globalAlpha = .7; x.beginPath(); for (let i = cs[0]; i < this.l; i += cs[0]) { x.moveTo(X + i * z, Y); x.lineTo(X + i * z, Y + h); } for (let i = cs[1]; i < this.h; i += cs[1]) { x.moveTo(X, Y + i * z); x.lineTo(X + l, Y + i * z); } x.stroke(); }
    x.globalAlpha = 1; if (this.miroir) { x.strokeStyle = '#ff2e7e'; x.beginPath(); x.moveTo(X + l / 2, Y); x.lineTo(X + l / 2, Y + h); x.stroke(); }
    const bord = this.flot ? { l: this.flot.l, h: this.flot.h, x: this.flot.x, y: this.flot.y, dans: i => this.flot.d[i] } : this.sel ? { l: this.l, h: this.h, x: 0, y: 0, dans: i => this.sel[i] } : null;
    if (bord && !this.avant) {
      const p = new Path2D(); for (let v = 0, i = 0; v < bord.h; v++) for (let u = 0; u < bord.l; u++, i++) if (bord.dans(i)) { const a = X + (u + bord.x) * z, b = Y + (v + bord.y) * z; if (!v || !bord.dans(i - bord.l)) { p.moveTo(a, b); p.lineTo(a + z, b); } if (v === bord.h - 1 || !bord.dans(i + bord.l)) { p.moveTo(a, b + z); p.lineTo(a + z, b + z); } if (!u || !bord.dans(i - 1)) { p.moveTo(a, b); p.lineTo(a, b + z); } if (u === bord.l - 1 || !bord.dans(i + 1)) { p.moveTo(a + z, b); p.lineTo(a + z, b + z); } }
      x.lineWidth = 3; x.strokeStyle = '#000'; x.stroke(p); x.lineWidth = 1.5; x.strokeStyle = '#fff'; x.stroke(p); x.lineWidth = 1;
    }
    if (this.trace) { x.lineWidth = 2; x.strokeStyle = '#ff2e7e'; x.beginPath(); this.trace.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](X + (a + .5) * z, Y + (b + .5) * z)); if (this.outil === 'rect') { const [a, b] = this.trace, u = Math.min(a[0], b[0]), v = Math.min(a[1], b[1]); x.beginPath(); x.rect(X + u * z, Y + v * z, (Math.abs(a[0] - b[0]) + 1) * z, (Math.abs(a[1] - b[1]) + 1) * z); } x.stroke(); x.lineWidth = 1; }
    if (this.survol && ['crayon', 'gomme'].includes(this.outil)) { const [a, b] = this.coin(...this.survol); x.strokeStyle = '#000'; x.strokeRect(X + a * z - .5, Y + b * z - .5, this.taille * z + 1, this.taille * z + 1); x.strokeStyle = '#fff'; x.strokeRect(X + a * z + .5, Y + b * z + .5, this.taille * z - 1, this.taille * z - 1); }
    $('z-val').textContent = '×' + (z < 1 ? z.toFixed(2).replace('.', ',') : Math.round(z * 10) / 10).toString().replace('.', ',');
  },
  ajuster() {
    const c = $('toile'), [l, h] = this.f.case && this.l === this.f.l ? this.f.case : [this.l, this.h], z = Math.min((c.clientWidth - 40) / l, (c.clientHeight - 110) / h);
    this.zoom = z >= 1 ? Math.min(32, Math.floor(z)) : z; this.ox = (c.clientWidth - l * this.zoom) / 2; this.oy = (c.clientHeight - h * this.zoom) / 2; this.dessiner();
  },
  zoomer(k, x, y) {
    const c = $('toile'); x ??= c.clientWidth / 2; y ??= c.clientHeight / 2; const n = Math.min(64, Math.max(.1, k));
    this.ox = x - (x - this.ox) * n / this.zoom; this.oy = y - (y - this.oy) * n / this.zoom; this.zoom = n; this.dessiner();
  },
  cran(s) { const P = [.1, .15, .25, .5, 1, 2, 3, 4, 6, 8, 10, 12, 16, 20, 24, 32, 48, 64], z = this.zoom; this.zoomer(s > 0 ? P.find(p => p > z + .001) || 64 : [...P].reverse().find(p => p < z - .001) || .1); },
  pixel(e) { const r = $('toile').getBoundingClientRect(); return [Math.floor((e.clientX - r.left - this.ox) / this.zoom), Math.floor((e.clientY - r.top - this.oy) / this.zoom)]; },

  // ---------- dessiner ----------
  coin(x, y) { const d = Math.floor((this.taille - 1) / 2); return [x - d, y - d]; },
  toucher(x, y, n) {
    const [a, b] = this.coin(x, y), d = this.calques[this.actif].d;
    for (let v = b; v < b + this.taille; v++) for (let u = a; u < a + this.taille; u++) for (const w of this.miroir ? [u, this.l - 1 - u] : [u]) if (w >= 0 && v >= 0 && w < this.l && v < this.h) { const i = v * this.l + w; if (!this.sel || this.sel[i]) d[i] = n; }
    this.composer({ x: a, y: b, l: this.taille, h: this.taille }); if (this.miroir) this.composer({ x: this.l - a - this.taille, y: b, l: this.taille, h: this.taille });
  },
  ligne(a, b, n) { let [x, y] = a; const [u, v] = b, dx = Math.abs(u - x), dy = -Math.abs(v - y), sx = x < u ? 1 : -1, sy = y < v ? 1 : -1; let e = dx + dy; for (;;) { this.toucher(x, y, n); if (x === u && y === v) break; const t = 2 * e; if (t >= dy) { e += dy; x += sx; } if (t <= dx) { e += dx; y += sy; } } },
  tache(d, x, y) {                             // pixels d'une même couleur, d'un seul tenant
    const m = new Uint8Array(this.l * this.h), n = d[y * this.l + x], p = [y * this.l + x]; m[p[0]] = 1;
    while (p.length) { const i = p.pop(), u = i % this.l; for (const j of [u ? i - 1 : -1, u < this.l - 1 ? i + 1 : -1, i - this.l, i + this.l]) if (j >= 0 && j < m.length && !m[j] && d[j] === n) { m[j] = 1; p.push(j); } }
    return m;
  },
  neuf() { const c = this.calques[this.actif]; c.d = c.d.slice(); return c.d; },

  // ---------- sélection ----------
  poser(d) { const F = this.flot, o = d.slice(); for (let v = 0; v < F.h; v++) for (let u = 0; u < F.l; u++) { const n = F.d[v * F.l + u], x = u + F.x, y = v + F.y; if (n && x >= 0 && y >= 0 && x < this.l && y < this.h) o[y * this.l + x] = fondre(o[y * this.l + x], n); } return o; },
  lacher(garder = false) {                     // repose le morceau soulevé dans son calque
    if (!this.flot) return; const F = this.flot; this.calques[this.actif].d = this.poser(this.calques[this.actif].d);
    if (garder) { this.sel = new Uint8Array(this.l * this.h); for (let v = 0; v < F.h; v++) for (let u = 0; u < F.l; u++) { const x = u + F.x, y = v + F.y; if (F.d[v * F.l + u] && x >= 0 && y >= 0 && x < this.l && y < this.h) this.sel[y * this.l + x] = 1; } } else this.sel = null;
    this.flot = null; this.composer(); this.dessiner(); Panneaux.bientot();
  },
  soulever() {
    if (this.flot) return true; const s = nouveau(this.l, this.h), c = this.calques[this.actif].d, d = c.slice(); let n = 0;
    for (let i = 0; i < c.length; i++) if (c[i] && (!this.sel || this.sel[i])) { s.d[i] = c[i]; d[i] = 0; n++; }
    if (!n) { dire('Rien à prendre ici sur ce calque.'); return false; }
    const r = cadre(s); this.calques[this.actif].d = d; this.flot = { ...couper(s, r), x: r.x, y: r.y }; this.sel = null; return true;
  },
  dansSel(x, y) { if (this.flot) { const u = x - this.flot.x, v = y - this.flot.y; return u >= 0 && v >= 0 && u < this.flot.l && v < this.flot.h && !!this.flot.d[v * this.flot.l + u]; } return !!this.sel && x >= 0 && y >= 0 && x < this.l && y < this.h && !!this.sel[y * this.l + x]; },
  prendre(m, e) {
    if (this.flot) this.lacher(true);
    if (this.sel && e?.shiftKey) m = m.map((v, i) => v || this.sel[i] ? 1 : 0); else if (this.sel && e?.altKey) m = this.sel.map((v, i) => v && !m[i] ? 1 : 0);
    this.sel = m.some(v => v) ? m : null; this.dessiner(); Panneaux.bientot();
  },
  pousser(dx, dy) { this.noter(); if (!this.soulever()) { this.passe.pop(); return; } this.flot.x += dx; this.flot.y += dy; this.change(); },
  effacerSel() { if (!this.flot && !this.sel) return; this.noter(); if (this.flot) this.flot = null; else { const d = this.neuf(); this.sel.forEach((v, i) => { if (v) d[i] = 0; }); } this.sel = null; this.change(); },
  copier() { if (!this.flot && !this.sel) return dire('Sélectionne d’abord des pixels.'); const F = this.flot; if (F) this.presse = { ...F }; else { const s = nouveau(this.l, this.h); this.sel.forEach((v, i) => { if (v) s.d[i] = this.calques[this.actif].d[i]; }); const r = cadre(s); if (!r) return dire('Sélection vide.'); this.presse = { ...couper(s, r), x: r.x, y: r.y }; } dire('Copié. Cmd + V pour en poser un double.'); },
  doubler() { if (!this.presse) return false; this.noter(); this.lacher(); this.flot = { ...this.presse, x: this.presse.x + 2, y: this.presse.y + 2 }; this.sel = null; this.choisirOutil('bouger'); this.change(); return true; },
  tourner(genre) {                             // sur la sélection, sinon sur le calque
    this.noter(); if (!this.soulever()) { this.passe.pop(); return; } const F = this.flot, t = genre === 'quart', o = nouveau(t ? F.h : F.l, t ? F.l : F.h);
    for (let v = 0; v < F.h; v++) for (let u = 0; u < F.l; u++) { const n = F.d[v * F.l + u]; if (genre === 'h') o.d[v * o.l + F.l - 1 - u] = n; else if (genre === 'v') o.d[(F.h - 1 - v) * o.l + u] = n; else o.d[u * o.l + F.h - 1 - v] = n; }
    this.flot = { ...o, x: F.x + Math.round((F.l - o.l) / 2), y: F.y + Math.round((F.h - o.h) / 2) }; this.change();
  },
  retailler(l, h) {                            // la toile grandit ou rétrécit, pieds au même endroit
    l = Math.max(1, Math.min(2048, l | 0)); h = Math.max(1, Math.min(2048, h | 0)); if (l === this.l && h === this.h) return; this.noter(); this.lacher();
    const x = Math.floor((this.l - l) / 2), y = this.h - h; this.calques = this.calques.map(c => ({ ...c, d: couper({ l: this.l, h: this.h, d: c.d }, { x, y, l, h }).d })); this.l = l; this.h = h; this.sel = null; this.change(); this.ajuster();
  },
  ajouterCalque(nom, s, x, y) {                // pose une image sur un calque neuf, prête à être déplacée
    this.noter(); this.lacher(); const n = nouveau(this.l, this.h); this.calques.splice(this.actif + 1, 0, { nom, vu: true, d: n.d }); this.actif++;
    if (s) { this.flot = { l: s.l, h: s.h, d: s.d.slice(), x: x ?? Math.round((this.l - s.l) / 2), y: y ?? Math.round((this.h - s.h) / 2) }; this.choisirOutil('bouger'); } this.sel = null; this.change();
  },
  recolorer(table, depuis) {                   // table : ancienne couleur → nouvelle ; toute l'image, ou la sélection seule
    const base = depuis || this.calques.map(c => c.d), F = this.flot;
    if (F) { const b = this.flotBase || F.d; F.d = b.map(n => table.get(n) ?? n); return; }
    this.calques.forEach((c, k) => { c.d = base[k].map((n, i) => (!this.sel || this.sel[i]) && table.has(n) ? table.get(n) : n); });
  },
  compte() { if (this.flot) return compter(this.flot); if (this.sel) { const m = new Map(); this.plat.d.forEach((n, i) => { if (n && this.sel[i]) m.set(n, (m.get(n) || 0) + 1); }); return m; } return compter(this.plat); },

  // ---------- souris, stylet, clavier ----------
  choisirOutil(o) { this.outil = o; for (const b of $('outils').querySelectorAll('[data-o]')) b.setAttribute('aria-pressed', b.dataset.o === o); const d = this.OUTILS.find(x => x && x[0] === o); $('aide-outil').textContent = d[1] + ' : ' + d[3]; $('toile').style.cursor = o === 'main' ? 'grab' : o === 'bouger' ? 'move' : 'crosshair'; this.dessiner(); },
  brancher() {
    const c = $('toile'), doigts = new Map(); let g = null, ecart = 0;
    c.addEventListener('pointerdown', e => {
      c.setPointerCapture(e.pointerId); doigts.set(e.pointerId, e); c.focus({ preventScroll: true }); if (doigts.size === 2) { if (g?.annule) this.annuler(); g = { genre: 'pince' }; ecart = 0; this.trace = null; return; }
      const p = this.pixel(e), [x, y] = p, dedans = x >= 0 && y >= 0 && x < this.l && y < this.h, o = this.outil;
      if (e.button === 1 || this.espace || o === 'main') { g = { genre: 'main', x: e.clientX, y: e.clientY, ox: this.ox, oy: this.oy }; return; }
      if (e.button === 2 || o === 'pipette') { if (dedans && this.plat.d[y * this.l + x]) Panneaux.prendreCouleur(this.plat.d[y * this.l + x]); return; }
      const calque = this.calques[this.actif]; if (!calque.vu) return dire('Ce calque est caché : réaffiche-le avant d’y toucher.');
      if (['crayon', 'gomme'].includes(o)) {
        if (this.flot) this.lacher(true); this.noter(); this.neuf(); const n = o === 'gomme' ? 0 : this.couleur; g = { genre: 'trait', n, p, annule: true };
        if (e.shiftKey && this.dernier) this.ligne(this.dernier, p, n); else this.toucher(x, y, n); this.dernier = p; this.dessiner(); return;
      }
      if (o === 'pot') { if (!dedans) return; if (this.flot) this.lacher(true); const m = this.tache(calque.d, x, y); this.noter(); const d = this.neuf(); m.forEach((v, i) => { if (v && (!this.sel || this.sel[i])) d[i] = this.couleur; }); this.change(); return; }
      if (o === 'bouger' || this.dansSel(x, y) && !e.shiftKey && !e.altKey) { this.noter(); if (!this.soulever()) { this.passe.pop(); return; } g = { genre: 'bouger', p, x: this.flot.x, y: this.flot.y, bouge: false }; this.composer(); this.dessiner(); return; }
      if (o === 'baguette') { if (dedans) { if (this.flot) this.lacher(true); this.prendre(this.tache(calque.d, x, y), e); } return; }
      g = { genre: 'zone' }; this.trace = [p, p]; this.dessiner();
    });
    c.addEventListener('pointermove', e => {
      const p = this.pixel(e), n = this.plat && p[0] >= 0 && p[1] >= 0 && p[0] < this.l && p[1] < this.h; this.survol = n ? p : null; $('position').textContent = n ? p[0] + ', ' + p[1] : '';
      if (doigts.has(e.pointerId)) doigts.set(e.pointerId, e);
      if (g?.genre === 'pince' && doigts.size === 2) { const [a, b] = [...doigts.values()], d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY), r = c.getBoundingClientRect(), mx = (a.clientX + b.clientX) / 2 - r.left, my = (a.clientY + b.clientY) / 2 - r.top; if (ecart) { this.ox += mx - g.mx; this.oy += my - g.my; this.zoomer(this.zoom * d / ecart, mx, my); } ecart = d; g.mx = mx; g.my = my; }
      else if (g?.genre === 'main') { this.ox = g.ox + e.clientX - g.x; this.oy = g.oy + e.clientY - g.y; }
      else if (g?.genre === 'trait') { if (p[0] !== g.p[0] || p[1] !== g.p[1]) { this.ligne(g.p, p, g.n); g.p = this.dernier = p; } }
      else if (g?.genre === 'bouger') { const x = g.x + p[0] - g.p[0], y = g.y + p[1] - g.p[1]; if (x !== this.flot.x || y !== this.flot.y) { const F = this.flot, z = { x: Math.min(F.x, x), y: Math.min(F.y, y), l: F.l + Math.abs(x - F.x), h: F.h + Math.abs(y - F.y) }; F.x = x; F.y = y; g.bouge = true; this.composer(z); } }
      else if (g?.genre === 'zone') { if (this.outil === 'rect') this.trace[1] = p; else this.trace.push(p); }
      this.dessiner();
    });
    const fin = e => {
      doigts.delete(e.pointerId); if (!g) return; const h = g; g = null;
      if (h.genre === 'trait') this.change(); else if (h.genre === 'bouger') { if (h.bouge) this.change(); else { this.passe.pop(); this.boutons(); Panneaux.bientot(); } }
      else if (h.genre === 'zone' && this.trace) {
        const t = this.trace, m = new Uint8Array(this.l * this.h); this.trace = null;
        if (this.outil === 'rect') { const [a, b] = t; if (a[0] === b[0] && a[1] === b[1]) { if (this.flot) this.lacher(); this.sel = null; } else { for (let y = Math.max(0, Math.min(a[1], b[1])); y <= Math.min(this.h - 1, Math.max(a[1], b[1])); y++) for (let x = Math.max(0, Math.min(a[0], b[0])); x <= Math.min(this.l - 1, Math.max(a[0], b[0])); x++) m[y * this.l + x] = 1; this.prendre(m, e); } }
        else if (t.length > 3) {
          for (let y = 0; y < this.h; y++) { const xs = []; for (let i = 0, j = t.length - 1; i < t.length; j = i++) { const [ax, ay] = t[i], [bx, by] = t[j]; if (ay > y !== by > y) xs.push((bx - ax) * (y - ay) / (by - ay) + ax); } xs.sort((a, b) => a - b); for (let k = 0; k + 1 < xs.length; k += 2) for (let x = Math.max(0, Math.ceil(xs[k])); x <= Math.min(this.l - 1, xs[k + 1]); x++) m[y * this.l + x] = 1; }
          for (const [x, y] of t) if (x >= 0 && y >= 0 && x < this.l && y < this.h) m[y * this.l + x] = 1; this.prendre(m, e);
        } else { if (this.flot) this.lacher(); this.sel = null; } this.dessiner(); Panneaux.bientot();
      }
    };
    c.addEventListener('pointerup', fin); c.addEventListener('pointercancel', fin); c.addEventListener('pointerleave', () => { this.survol = null; this.dessiner(); }); c.addEventListener('contextmenu', e => e.preventDefault());
    c.addEventListener('wheel', e => {
      e.preventDefault(); const r = c.getBoundingClientRect(), souris = e.deltaMode || !e.deltaX && Math.abs(e.deltaY) >= 100 && Number.isInteger(e.deltaY);
      if (e.ctrlKey || e.metaKey || souris) this.zoomer(this.zoom * Math.exp(-(souris ? Math.sign(e.deltaY) * 22 : e.deltaY) * .01), e.clientX - r.left, e.clientY - r.top); else { this.ox -= e.deltaX; this.oy -= e.deltaY; this.dessiner(); }
    }, { passive: false });
    let large = 0; new ResizeObserver(() => { if (this.ouvert && Math.abs(c.clientWidth - large) > 60) this.ajuster(); large = c.clientWidth; this.dessiner(); }).observe(c);
    for (const o of this.OUTILS) { if (!o) { $('outils').append(el('hr')); continue; } const k = el('canvas', { width: 8, height: 8 }); $('outils').append(el('button', { 'data-o': o[0], title: o[1] + ' (' + o[2] + ')', 'aria-label': o[1], onclick: () => this.choisirOutil(o[0]) }, k, o[1])); k.dessin = this.DESSINS[o[0]]; }
    this.icones();
    addEventListener('keydown', e => {
      if (!this.ouvert || !$('fenetre').hidden) return; const champ = /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) && !['range', 'checkbox', 'color'].includes(e.target.type); if (champ) return; const cmd = e.ctrlKey || e.metaKey, t = e.key.toLowerCase();
      if (cmd && t === 'z') { e.preventDefault(); e.shiftKey ? this.refaire() : this.annuler(); } else if (cmd && t === 'y') { e.preventDefault(); this.refaire(); }
      else if (cmd && t === 'c') { this.copier(); } else if (cmd && t === 'x') { this.copier(); this.effacerSel(); } else if (cmd && t === 'a') { e.preventDefault(); this.prendre(new Uint8Array(this.l * this.h).fill(1)); } else if (cmd && t === 's') { e.preventDefault(); this.enregistrer(); }
      else if (cmd) return;
      else if (e.key.startsWith('Arrow') && e.target.type !== 'range') { e.preventDefault(); const p = e.shiftKey ? 8 : 1; this.pousser(e.key === 'ArrowRight' ? p : e.key === 'ArrowLeft' ? -p : 0, e.key === 'ArrowDown' ? p : e.key === 'ArrowUp' ? -p : 0); }
      else if (t === 'delete' || t === 'backspace') { e.preventDefault(); this.effacerSel(); } else if (t === 'escape') { if (this.flot) this.lacher(); this.sel = null; this.dessiner(); Panneaux.bientot(); } else if (t === ' ' && e.target === c) { e.preventDefault(); this.espace = true; }
      else if (t === '+' || t === '=') this.cran(1); else if (t === '-') this.cran(-1); else if (t === '0') this.ajuster(); else if (t === 'a') { this.avant = true; this.dessiner(); } else { const o = this.OUTILS.find(x => x && x[2].toLowerCase() === t); if (o) this.choisirOutil(o[0]); }
    });
    addEventListener('keyup', e => { if (e.key === ' ') this.espace = false; if (e.key.toLowerCase() === 'a' && this.avant) { this.avant = false; this.dessiner(); } });
  },
  icones() { requestAnimationFrame(() => { for (const k of $('outils').querySelectorAll('canvas')) { const x = k.getContext('2d'), c = getComputedStyle(k.parentElement).color; x.clearRect(0, 0, 8, 8); [...k.dessin].forEach((v, i) => { if (v === '0') return; x.globalAlpha = v === '2' ? .45 : 1; x.fillStyle = '#e0483a'; x.fillStyle = v === '2' ? '#e0483a' : '#8d7f9f'; x.globalAlpha = 1; x.fillRect(i % 8, i >> 3, 1, 1); }); } }); }
};
