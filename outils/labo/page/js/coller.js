// Apporter une image : retrouver ses vrais pixels, enlever le fond, dire d'où elle vient.
const Coller = {
  demander() { $('fichier').click(); },
  async recevoir(blobs) { for (const b of blobs) { try { await this.preparer(b, await pixelsDeBlob(b, 5000)); } catch (e) { dire(e.message && /grande/.test(e.message) ? e.message + '.' : 'Cette image ne s’ouvre pas. Essaie en PNG.'); } } },
  // Taille d'un « gros pixel » : on cherche l'écart régulier entre les frontières de couleur.
  mesurer(s) {
    const c = cadre(s) || { x: 0, y: 0, l: s.l, h: s.h }, axe = (n, m, lire) => { const e = new Float64Array(n); for (let i = 1; i < n; i++) for (let j = 0; j < m; j += 1 + (m >> 9)) { const a = rvba(lire(i, j)), b = rvba(lire(i - 1, j)), d = Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]) + Math.abs(a[3] - b[3]); if (d > 36) e[i] += Math.min(d, 200); } return e; };
    const ex = axe(c.l, c.h, (i, j) => s.d[(c.y + j) * s.l + c.x + i]), ey = axe(c.h, c.l, (i, j) => s.d[(c.y + i) * s.l + c.x + j]);
    // Part des frontières qui tombent sur une grille d'écart p, corrigée du hasard : 1 = toutes, 0 = pas mieux qu'au hasard.
    const noter = (e, p) => {
      const tot = e.reduce((a, b) => a + b, 0), large = p >= 5 ? 1 : 0, hasard = (2 * large + 1) / p; let m = [0, 0]; if (!tot) return m;
      for (let o = 0; o < p; o += .5) { let t = 0; for (let x = o; x < e.length; x += p) { const i = Math.round(x); t += e[i] || 0; if (large) t += (e[i - 1] || 0) + (e[i + 1] || 0); } const v = (t / tot - hasard) / (1 - hasard); if (v > m[0]) m = [v, o]; } return m;
    };
    const essai = (a, b, p) => { const [u, x] = noter(a, p), [v, y] = noter(b, p); return { p, n: Math.min(u, v), ox: x, oy: y }; };
    const chercher = (a, b, p, fin, pas) => { const r = []; for (; p <= fin; p *= 1 + pas) r.push(essai(a, b, p)); return r; };
    const milieu = e => { const L = 420; if (e.length <= L) return e; let t = 0, mieux = -1, o = 0; for (let i = 0; i < e.length; i++) { t += e[i] - (i >= L ? e[i - L] : 0); if (i >= L - 1 && t > mieux) { mieux = t; o = i - L + 1; } } return e.slice(o, o + L); };
    const bx = milieu(ex), by = milieu(ey), fin = Math.min(48, c.l / 6, c.h / 6), gros = chercher(bx, by, 1.8, fin, .5 / 420), haut = Math.max(0, ...gros.map(r => r.n));
    if (haut < .4) return { p: 1, ox: 0, oy: 0 };
    const g = gros.filter(r => r.n >= haut * .9).at(-1), fins = chercher(ex, ey, g.p * .995, g.p * 1.005, .25 / Math.max(ex.length, ey.length));
    for (const k of [1, 4]) { const r = Math.round(g.p * k) / k; if (Math.abs(r - g.p) < .02 * g.p) fins.push(essai(ex, ey, r)); }
    const top = Math.max(...fins.map(r => r.n)), rond = r => Math.abs(r.p * 4 - Math.round(r.p * 4)) < 1e-6;
    const b = fins.filter(rond).filter(r => r.n >= top - .03).at(-1) || fins.find(r => r.n === top);
    return { p: b.p, ox: (b.ox + c.x) % b.p, oy: (b.oy + c.y) % b.p };
  },
  reduire(s, { p, ox, oy }) {                  // un point par gros pixel, lu en son centre
    if (p <= 1) return s; const l = Math.max(1, Math.floor((s.l - ox + p * .5) / p)), h = Math.max(1, Math.floor((s.h - oy + p * .5) / p)), dx = ox > p * .4 ? 1 : 0, dy = oy > p * .4 ? 1 : 0, o = nouveau(l + dx, h + dy);
    for (let y = 0; y < o.h; y++) for (let x = 0; x < o.l; x++) { const u = Math.floor(ox + (x - dx + .5) * p), v = Math.floor(oy + (y - dy + .5) * p); if (u >= 0 && v >= 0 && u < s.l && v < s.h) o.d[y * o.l + x] = s.d[v * s.l + u]; }
    return o;
  },
  sansFond(s, tol, trous) {
    const bord = new Map(), mets = i => bord.set(s.d[i], (bord.get(s.d[i]) || 0) + 1); for (let x = 0; x < s.l; x++) { mets(x); mets((s.h - 1) * s.l + x); } for (let y = 0; y < s.h; y++) { mets(y * s.l); mets(y * s.l + s.l - 1); }
    const [k] = [...bord].sort((a, b) => b[1] - a[1])[0]; if (!k) return s; const [r, v, b] = rvba(k), o = { l: s.l, h: s.h, d: s.d.slice() }, pareil = n => { const c = rvba(n); return !n || Math.max(Math.abs(c[0] - r), Math.abs(c[1] - v), Math.abs(c[2] - b)) <= tol; };
    if (trous) { for (let i = 0; i < o.d.length; i++) if (pareil(o.d[i])) o.d[i] = 0; return o; }
    const vu = new Uint8Array(s.l * s.h), pile = []; const voir = i => { if (!vu[i] && pareil(s.d[i])) { vu[i] = 1; pile.push(i); } }; for (let x = 0; x < s.l; x++) { voir(x); voir((s.h - 1) * s.l + x); } for (let y = 0; y < s.h; y++) { voir(y * s.l); voir(y * s.l + s.l - 1); }
    while (pile.length) { const i = pile.pop(), x = i % s.l; o.d[i] = 0; if (x) voir(i - 1); if (x < s.l - 1) voir(i + 1); if (i >= s.l) voir(i - s.l); if (i + s.l < vu.length) voir(i + s.l); } return o;
  },
  regrouper(s, ecart = 34) {                   // une photo ou un JPEG invente des centaines de nuances : on garde les plus présentes
    const gardes = [], t = new Map(); for (const [n] of [...compter(s)].sort((a, b) => b[1] - a[1])) { const c = rvba(n); let m = null, d = ecart; for (const g of gardes) { const e = Math.abs(g.c[0] - c[0]) + Math.abs(g.c[1] - c[1]) + Math.abs(g.c[2] - c[2]); if (e < d) { d = e; m = g; } } if (m) t.set(n, m.n); else { gardes.push({ n, c }); t.set(n, n); } }
    return { l: s.l, h: s.h, d: s.d.map(n => n && t.get(n)) };
  },
  morceaux(s) {                                // sprites séparés d'une planche : taches éloignées d'au moins 3 pixels
    const E = 2, vu = new Uint8Array(s.l * s.h), rs = []; for (let i = 0; i < vu.length; i++) { if (!s.d[i] || vu[i]) continue; let x0 = s.l, y0 = s.h, x1 = 0, y1 = 0, n = 0; const pile = [i]; vu[i] = 1; while (pile.length) { const j = pile.pop(), x = j % s.l, y = j / s.l | 0; n++; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); for (let v = Math.max(0, y - E); v <= Math.min(s.h - 1, y + E); v++) for (let u = Math.max(0, x - E); u <= Math.min(s.l - 1, x + E); u++) { const k = v * s.l + u; if (s.d[k] && !vu[k]) { vu[k] = 1; pile.push(k); } } } if (n >= 30) rs.push({ x: x0, y: y0, l: x1 - x0 + 1, h: y1 - y0 + 1 }); }
    return rs.sort((a, b) => Math.abs(a.y - b.y) > 12 ? a.y - b.y : a.x - b.x);
  },
  preparer(blob, brute) {
    return new Promise(fini => {
      let g = this.mesurer(brute), tol = 12, fond = true, trous = false, groupe = null, res = null, parts = [];
      const vueR = el('div', { classe: 'avant-coupe' }), info = el('p', { classe: 'doux', style: 'margin-top:8px' }), sep = el('label', { classe: 'champ', hidden: true }), sepC = el('input', { type: 'checkbox' }); const sepT = el('span'); sep.append(sepC, ' ', sepT);
      const coche = el('input', { type: 'checkbox', onchange: e => { groupe = e.target.checked; faire(); } });
      const pas = el('input', { type: 'number', min: 1, max: 64, step: 'any', value: Math.round(g.p * 1000) / 1000, oninput: e => { const p = Math.max(1, +e.target.value || 1); g = { p, ox: g.p === p ? g.ox : 0, oy: g.p === p ? g.oy : 0 }; faire(); } });
      const faire = () => {
        res = this.reduire(brute, g); if (res.l * res.h > 3e6) { vueR.replaceChildren('Image très grande : augmente la taille d’un pixel.'); res = null; return; }
        if (fond) res = this.sansFond(res, tol, trous); res = rogner(res); if (groupe === null) { groupe = res.l * res.h < 90000 && compter(res).size > 150; coche.checked = groupe; } if (groupe) res = this.regrouper(res); parts = fond && res.l * res.h < 1.5e6 ? this.morceaux(res) : [];
        vueR.replaceChildren(agrandir(res, Math.max(1, Math.min(8, Math.floor(420 / Math.max(res.l, res.h)))))); info.textContent = `${brute.l} × ${brute.h} px à l’arrivée, ${res.l} × ${res.h} px après nettoyage, ${compter(res).size} couleurs.`;
        sep.hidden = parts.length < 2 || parts.length > 80; sepT.textContent = `Planche : enregistrer les ${parts.length} sprites séparément`; if (sep.hidden) sepC.checked = false;
      };
      const nom = el('input', { type: 'text', placeholder: 'Ex. archère au manteau vert' }), note = el('textarea', { placeholder: 'Ce qui te plaît : la pose, les plis de la cape, les couleurs…' }), lien = el('input', { type: 'text', placeholder: 'Lien ou auteur, si tu le connais' });
      const org = el('fieldset', {}, el('legend', {}, 'D’où vient-il ?'), ...[['inconnu', 'Trouvé en ligne : je m’en inspire seulement'], ['libre', 'Sprite libre de droits, avec son lien'], ['moi', 'C’est à moi']].map(([v, t], i) => el('label', {}, el('input', { type: 'radio', name: 'origine', value: v, checked: !i }), ' ' + t)));
      const garder = el('button', { classe: 'fort', onclick: async () => {
        if (!res || !cadre(res)) return dire('Il ne reste rien après nettoyage : baisse la tolérance du fond.'); const o = org.querySelector(':checked').value; if (o === 'libre' && !lien.value.trim()) { lien.focus(); return dire('Indique le lien ou l’auteur : sans lui, je ne peux pas le réutiliser.'); }
        garder.disabled = true; garder.textContent = 'Enregistrement…'; const t = Date.now(), n = nom.value.trim() || 'Sprite collé', coupes = sepC.checked ? parts.map(r => couper(res, r)) : [res]; let capture = null; await Memoire.prete; try { if (Memoire.depots) capture = (await Memoire.depots.upload(blob)).id; } catch { }
        try { for (let i = 0; i < coupes.length; i++) { const s = coupes[i], id = nouvelId('c'), d = { nom: coupes.length > 1 ? `${n} ${i + 1}` : n, l: s.l, h: s.h, calques: await Memoire.ranger(id, [{ nom: 'Sprite', vu: true, ...s }]), note: note.value.trim(), origine: o, licence: o === 'inconnu' ? 'Auteur inconnu : inspiration seulement' : o === 'libre' ? 'Libre : ' + lien.value.trim() : 'À Théo', statut: 'nouveau', cree: t, maj: t + coupes.length - i }; if (lien.value.trim()) d.lien = lien.value.trim(); if (capture) d.capture = capture; await Memoire.ecrire('colles', id, d); }
          App.fermer(); dire(coupes.length > 1 ? coupes.length + ' sprites gardés.' : 'Sprite gardé. Dis-moi quand je dois le regarder.'); App.page === 'colles' && !Atelier.ouvert ? App.afficher() : App.aller('colles'); } catch (e) { garder.disabled = false; garder.textContent = 'Garder'; dire('Pas enregistré : ' + (e.message || 'réessaie') + '.'); }
      } }, 'Garder');
      faire(); App.fenetre(el('h2', { id: 'fen-titre', style: 'margin-bottom:14px' }, 'Nouveau sprite'), el('div', { id: 'fc-grille' }, el('div', {}, vueR, info,
        el('label', { classe: 'champ' }, 'Taille d’un pixel dans l’image (trouvée toute seule, corrige si c’est flou)', pas), el('label', { classe: 'champ' }, el('input', { type: 'checkbox', checked: fond, onchange: e => { fond = e.target.checked; faire(); } }), ' Enlever le fond uni'), el('label', { classe: 'champ' }, 'Tolérance du fond', el('input', { type: 'range', min: 0, max: 90, value: tol, oninput: e => { tol = +e.target.value; faire(); } })), el('label', { classe: 'champ' }, el('input', { type: 'checkbox', onchange: e => { trous = e.target.checked; faire(); } }), ' Vider aussi les trous à l’intérieur'), el('label', { classe: 'champ' }, coche, ' Regrouper les couleurs presque identiques'), sep),
        el('div', {}, el('label', { classe: 'champ' }, 'Nom', nom), el('label', { classe: 'champ' }, 'Pourquoi il te plaît', note), org, el('label', { classe: 'champ' }, 'Source', lien), el('div', { classe: 'ligne' }, garder, el('button', { onclick: () => App.fermer() }, 'Annuler')))));
      App.surFermer = fini;
    });
  },
  brancher() {
    $('coller').onclick = () => this.demander(); $('fichier').onchange = e => { const f = [...e.target.files]; e.target.value = ''; this.recevoir(f); };
    addEventListener('paste', e => { const im = [...e.clipboardData?.items || []].filter(i => i.type.startsWith('image/')).map(i => i.getAsFile()).filter(Boolean); if (im.length) { e.preventDefault(); if ($('fenetre').hidden) this.recevoir(im); } else if (Atelier.ouvert && !/INPUT|TEXTAREA/.test(e.target.tagName) && Atelier.doubler()) e.preventDefault(); });
    addEventListener('dragover', e => e.preventDefault()); addEventListener('drop', e => { e.preventDefault(); const im = [...e.dataTransfer.files].filter(f => f.type.startsWith('image/')); if (im.length && $('fenetre').hidden) this.recevoir(im); });
  }
};
