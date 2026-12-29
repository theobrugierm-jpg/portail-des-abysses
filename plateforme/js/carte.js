// Carte de Varennes : zoom animé (continent > royaume > région), zones surlignées au survol, icônes des lieux.
const Carte = (() => {
  const W = 1440, H = 1020;                       // taille de l'image de la carte
  const GW = ATLAS.largeur, GH = ATLAS.hauteur;   // grille des zones (240 x 170)
  const CH = '.abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ';
  const grille = ATLAS.grille.map(r => [...r].map(c => CH.indexOf(c)));
  const info = {};                                // numéro de zone -> { R, rg }
  ATLAS.royaumes.forEach(R => R.regions.forEach(rg => { info[rg.zone] = { R, rg }; }));

  const vue = document.getElementById('vue'), monde = document.getElementById('monde');
  const cv = document.getElementById('zones'), ctx = cv.getContext('2d');
  const etq = document.getElementById('etiquettes'), bulle = document.getElementById('infobulle');
  let etat = { R: null, rg: null, lieu: null };
  let survol = null;   // { R, rg } sous la souris

  // ---------- zoom ----------
  function cadrer(bbox, marge, anime = true) {
    const vw = vue.clientWidth, vh = vue.clientHeight;
    const x0 = bbox[0] / 100 * W, y0 = bbox[1] / 100 * H, x1 = bbox[2] / 100 * W, y1 = bbox[3] / 100 * H;
    const ajuste = Math.min(vw / W, vh / H);
    const s = Math.min(Math.min(vw / (x1 - x0), vh / (y1 - y0)) * marge, ajuste * 4.5);
    const tx = vw / 2 - s * (x0 + x1) / 2, ty = vh / 2 - s * (y0 + y1) / 2;
    monde.classList.toggle('sans-anim', !anime);
    monde.style.transform = `translate(${tx}px, ${ty}px) scale(${s})`;
    monde.style.setProperty('--inv', 1 / s);
    degager(s, tx, ty);
  }
  function recadrer(anime) {
    if (etat.rg) cadrer(etat.rg.bbox, 0.82, anime);
    else if (etat.R) cadrer(etat.R.bbox, 0.9, anime);
    else cadrer([0, 0, 100, 100], 1, anime);
  }

  // ---------- zones surlignées ----------
  function dessiner() {
    const img = ctx.createImageData(GW, GH), d = img.data;
    const R = etat.R, rg = etat.rg, sR = survol && survol.R, sg = survol && survol.rg;
    const pose = (i, r, g, b, a) => { d[i] = r; d[i + 1] = g; d[i + 2] = b; d[i + 3] = a; };
    for (let y = 0; y < GH; y++) for (let x = 0; x < GW; x++) {
      const z = grille[y][x], o = info[z], i = (y * GW + x) * 4;
      const voisin = (dx, dy) => { const yy = y + dy, xx = x + dx; return (yy < 0 || yy >= GH || xx < 0 || xx >= GW) ? 0 : grille[yy][xx]; };
      const bordDe = test => [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([dx, dy]) => !test(info[voisin(dx, dy)]));
      if (!R) {                                   // continent : on surligne le royaume survolé
        if (o && o.R === sR) pose(i, 255, 248, 220, bordDe(v => v && v.R === sR) ? 230 : 70);
      } else if (!rg) {                           // royaume : le reste est assombri, les régions se dessinent
        if (!o || o.R !== R) pose(i, 12, 16, 30, 120);
        else if (o.rg === sg) pose(i, 255, 248, 220, bordDe(v => v && v.rg === sg) ? 230 : 80);
        else if (bordDe(v => v && v.rg === o.rg)) pose(i, 255, 248, 220, 110);
      } else {                                    // région : seule la région reste claire
        if (!o || o.R !== R) pose(i, 12, 16, 30, 140);
        else if (o.rg !== rg) pose(i, 12, 16, 30, o.rg === sg ? 40 : 85);
        else if (bordDe(v => v && v.rg === rg)) pose(i, 255, 248, 220, 210);
      }
    }
    ctx.putImageData(img, 0, 0);
  }

  // ---------- étiquettes et icônes ----------
  const TYPES = {
    capitale: 'Capitale', village: 'Village', ville: 'Ville', forteresse: 'Forteresse', citadelle: 'Citadelle', mine: 'Mine',
    col: 'Col', lac: 'Lac', pont: 'Pont', remarquable: 'Lieu remarquable', 'dans-ville': 'Dans la ville', ranch: 'Refuge',
    faille: 'Faille', arbre: 'Arbre sacré', memorial: 'Mémorial', fort: 'Fort', atelier: 'Atelier', salines: 'Marais salants',
    menhirs: 'Menhirs', phare: 'Phare', zone: 'Contrée', repaire: 'Repaire', academie: 'Académie', volcan: 'Volcan',
    tour: 'Tour', portail: 'Portail', inconnu: 'Inconnu', camp: 'Camp', port: 'Port', ruine: 'Ruines', abbaye: 'Abbaye', clairiere: 'Clairière'
  };
  function etiquettes() {
    let h = '';
    const pos = (x, y) => `style="left:${x}%;top:${y}%"`;
    if (!etat.R) {
      ATLAS.royaumes.forEach(R => {
        h += `<button class="etq etq-royaume ${R.id}" data-aller="${R.id}" ${pos(R.centre[0], R.centre[1])}>${echapper(R.nom)}</button>`;
      });
    } else if (!etat.rg) {
      etat.R.regions.forEach(rg => {
        h += `<button class="etq etq-region" data-aller="${etat.R.id}/${rg.id}" ${pos(rg.centre[0], rg.centre[1])}>${echapper(rg.nom)}</button>`;
      });
    } else {
      etat.rg.lieux.filter(l => l.type !== 'dans-ville').forEach(l => {
        const scene = SCENES[l.id] ? ' a-scene' : '', choisi = etat.lieu === l ? ' choisi' : '';
        const nbLivres = livresDuLieu(l).length;
        h += `<button class="etq etq-lieu${scene}${choisi}" data-aller="${etat.R.id}/${etat.rg.id}/${l.id}" ${pos(l.x, l.y)}` +
          ` title="${echapper(TYPES[l.type] || '')}"><i class="pastille"></i><span>${echapper(l.etiquette)}` +
          (SCENES[l.id] ? ' <em>Entrer</em>' : '') + (nbLivres ? ' <small>📖</small>' : '') + (filmsDe(l.id).length ? ' <small>🎬</small>' : '') + '</span></button>';
      });
    }
    etq.innerHTML = h;
  }

  // Deux noms qui se gênent : on essaie dessous, dessus, à droite puis à gauche du point.
  function degager(s, tx, ty) {
    const points = [...etq.querySelectorAll('.etq-lieu')].map(e => ({ e, x: parseFloat(e.style.left) / 100 * W * s + tx, y: parseFloat(e.style.top) / 100 * H * s + ty }));
    const pris = points.map(p => [p.x - 11, p.y - 11, p.x + 11, p.y + 11]);
    points.forEach(({ e, x, y }, i) => {
      const n = e.querySelector('span'), l = n.offsetWidth, h = n.offsetHeight;
      const essais = [['', x - l / 2, y + 11], ['haut', x - l / 2, y - 11 - h], ['droite', x + 14, y - h / 2], ['gauche', x - 14 - l, y - h / 2]]
        .map(([c, a, b]) => ({ c, r: [a, b, a + l, b + h] }));
      essais.forEach(o => {
        const r = o.r;
        o.gene = pris.reduce((t, p, j) => t + (j === i ? 0 : Math.max(0, Math.min(r[2], p[2]) - Math.max(r[0], p[0])) * Math.max(0, Math.min(r[3], p[3]) - Math.max(r[1], p[1]))), 0) +
          (r[0] < 0 || r[2] > vue.clientWidth || r[1] < 0 || r[3] > vue.clientHeight ? 500 : 0);
      });
      const choix = essais.reduce((a, b) => b.gene < a.gene ? b : a);
      e.classList.remove('haut', 'droite', 'gauche'); if (choix.c) e.classList.add(choix.c);
      pris.push(choix.r);
    });
  }

  // ---------- souris ----------
  function zoneSous(e) {
    const r = monde.getBoundingClientRect();
    const gx = Math.floor((e.clientX - r.left) / r.width * GW), gy = Math.floor((e.clientY - r.top) / r.height * GH);
    if (gx < 0 || gy < 0 || gx >= GW || gy >= GH) return null;
    return info[grille[gy][gx]] || null;
  }
  vue.addEventListener('mousemove', e => {
    if (e.target.closest('.etq')) { bulle.hidden = true; return; }
    const o = zoneSous(e);
    const avant = survol; survol = o;
    let txt = '';
    if (o) {
      if (!etat.R) txt = o.R.nom;
      else if (o.R !== etat.R) txt = o.R.nom;
      else if (o.rg !== etat.rg) txt = o.rg.nom;
    }
    vue.classList.toggle('cliquable', !!txt);
    if (txt) {
      const r = vue.getBoundingClientRect();
      bulle.textContent = txt; bulle.hidden = false;
      bulle.style.left = (e.clientX - r.left + 14) + 'px'; bulle.style.top = (e.clientY - r.top + 10) + 'px';
    } else bulle.hidden = true;
    if (!avant || !o || avant.rg !== o.rg) dessiner();
  });
  vue.addEventListener('mouseleave', () => { survol = null; bulle.hidden = true; dessiner(); });
  vue.addEventListener('click', e => {
    const b = e.target.closest('[data-aller]');
    if (b) { App.aller(b.dataset.aller); return; }
    if (e.target.closest('.retour')) return;
    const o = zoneSous(e);
    if (!etat.R) { if (o) App.aller(o.R.id); return; }
    if (!o) { App.aller(etat.rg ? etat.R.id : ''); return; }        // clic dans la mer : on remonte
    if (o.R !== etat.R) { App.aller(o.R.id); return; }
    if (o.rg !== etat.rg || etat.lieu) App.aller(etat.R.id + '/' + o.rg.id);
  });
  window.addEventListener('resize', () => recadrer(false));

  return {
    TYPES,
    montrer(R, rg, lieu) {
      const change = etat.R !== R || etat.rg !== rg;
      etat = { R, rg, lieu };
      survol = null; bulle.hidden = true;
      etiquettes(); dessiner();
      recadrer(change);
    },
    recadrer
  };
})();
