// Navigation de la plateforme : l'adresse (#/royaume/région/lieu/bâtiment?livre=… ou ?film=…) décide de ce qui s'affiche,
// #/ = menu, #/credits = les auteurs à citer, #/monde = la carte, #/aventure = les parties, #/aventure/1 = la partie 1 ;
// ce qui fait marcher le bouton « précédent » du navigateur et permet de partager un lien.
const App = (() => {
  const panneau = document.getElementById('panneau'), scenePanneau = document.getElementById('scenePanneau');
  const fil = document.getElementById('fil'), atlas = document.getElementById('atlas'), retour = document.getElementById('retour');
  let chemin = '';     // chemin courant sans le livre

  function lire() {
    let h = location.hash.replace(/^#\/?/, '');
    try { h = decodeURIComponent(h); } catch (e) { /* lien abîmé (un « % » seul) : on le lit tel quel au lieu d'afficher une page blanche */ }
    const [p, q] = h.split('?');
    const livre = (q || '').match(/livre=([\w-]+)/);
    const film = (q || '').match(/film=([\w-]+)/);
    return { parts: p.split('/').filter(Boolean), livre: livre ? livre[1] : null, film: film ? film[1] : null };
  }
  function aller(p, livre) {
    location.hash = '#/' + (p || 'monde') + (livre ? '?livre=' + livre : '');
  }

  // ---------- morceaux de panneau ----------
  const titreRoyaume = R => R.titre.replace(/\s*\(.*\)/, '');
  function persos(liste) {
    if (!liste || !liste.length) return '';
    return '<h3>Personnages</h3><div class="persos">' + liste.map(n => {
      n = n[0].toUpperCase() + n.slice(1).replace(/'/g, '’');   // « l'étranger » -> « L’étranger »
      const p = PERSOS[n.replace(/\s*\(.*\)/, '')];
      return `<span class="perso">${p ? `<img src="${echapper(p.img)}" alt="">` : `<i class="sans-portrait">${echapper(n[0].toUpperCase())}</i>`}${echapper(n)}</span>`;
    }).join('') + '</div>';
  }
  function livres(liste, base) {
    if (!liste.length) return '';
    return '<h3>Histoires</h3><div class="livres">' + liste.map(l =>
      `<button class="carte-livre" data-livre="${l.id}" data-base="${echapper(base)}"><span class="ico-livre">📖</span>` +
      `<span><b>${echapper(l.titre)}</b><small>${echapper(l.statut || '')}${l.auteur ? ' · ' + echapper(l.auteur) : ''}</small></span></button>`).join('') + '</div>';
  }
  function films(cle, base) {
    const liste = filmsDe(cle); if (!liste.length) return '';
    return '<h3>Scène animée</h3><div class="livres">' + liste.map(([id, f]) =>
      `<button class="carte-livre carte-film" data-film="${id}" data-base="${echapper(base)}"><img src="${echapper(f.affiche)}" alt="">` +
      `<span><b>▶ ${echapper(f.titre)}</b><small>${echapper(f.sousTitre)}</small></span></button>`).join('') + '</div>';
  }
  const bouton = (cible, contenu, cls = '') => `<button class="lien-liste ${cls}" data-aller="${echapper(cible)}">${contenu}</button>`;

  function pContinent() {
    return `<h1>${CONTINENT.nom}</h1><div class="sous">le continent</div>` +
      CONTINENT.intro.map(t => `<p>${enLigne(t)}</p>`).join('') +
      '<h3>Jouer</h3>' + bouton('aventure', '<span><b>▶ L’aventure d’Elodie</b><small>Prologue, chapitres 1 et 2 · tes choix changent l’histoire</small></span>', 'entrer') +
      '<h3>Les royaumes et les cités</h3>' + ATLAS.royaumes.map(R => {
        const plus = ROYAUME_PLUS[R.id];
        return bouton(R.id, `<i class="puce" style="background:${plus.couleur}"></i><span><b>${echapper(titreRoyaume(R))}</b>` +
          `<small>${echapper(plus.element)} · ${R.regions.length} régions</small></span>`);
      }).join('') + '<p class="astuce">Clique sur un royaume de la carte pour t’en approcher.</p>';
  }
  function pRoyaume(R) {
    const plus = ROYAUME_PLUS[R.id];
    return `<div class="sur-titre">${plus.genre || 'Royaume'} · ${echapper(plus.element)}</div><h1>${echapper(titreRoyaume(R))}</h1>` +
      R.intro.map(t => `<p>${enLigne(t)}</p>`).join('') +
      (R.reliefs ? `<p class="discret">${enLigne(R.reliefs)}</p>` : '') +
      '<h3>Les régions</h3>' + R.regions.map(rg =>
        bouton(R.id + '/' + rg.id, `<span><b>${echapper(rg.nom)}</b><small>${rg.lieux.length} lieux</small></span>`)).join('');
  }
  function pRegion(R, rg) {
    return `<div class="sur-titre">Région · ${echapper(titreRoyaume(R))}</div><h1>${echapper(rg.nom)}</h1>` +
      `<p>${enLigne(rg.desc)}</p><h3>Les lieux</h3>` +
      rg.lieux.map(l => {
        const n = livresDuLieu(l).length;
        return bouton(`${R.id}/${rg.id}/${l.id}`, `<span><b>${echapper(l.nom)}${SCENES[l.id] ? ' <em class="badge">à visiter</em>' : ''}</b>` +
          `<small>${echapper(Carte.TYPES[l.type] || '')}${l.dans ? ' · ' + echapper(rg.lieux.find(p => p.id === l.dans).nom) : ''}` +
          `${n ? ' · 📖 ' + n : ''}${filmsDe(l.id).length ? ' · 🎬 scène animée' : ''}</small></span>`, l.type === 'dans-ville' ? 'retrait' : '');
      }).join('');
  }
  function pLieu(R, rg, l) {
    const base = `${R.id}/${rg.id}`;
    const parent = l.dans && rg.lieux.find(p => p.id === l.dans);
    const enfants = rg.lieux.filter(p => p.dans === l.id);
    let h = `<div class="sur-titre">${echapper(Carte.TYPES[l.type] || 'Lieu')} · ${echapper(rg.nom)}</div><h1>${echapper(l.nom)}</h1>`;
    if (parent) h += `<p class="discret">Dans ${bouton(base + '/' + parent.id, echapper(parent.nom), 'en-ligne')}</p>`;
    h += `<p>${enLigne(l.texte)}</p>`;
    if (SCENES[l.id]) h += bouton(base + '/' + l.id, `<span><b>Entrer dans ${echapper(l.nom)}</b><small>${echapper(SCENES[l.id].ambiance)}</small></span>`, 'entrer');
    h += persos(l.persos);
    if (enfants.length) h += '<h3>Dans la ville</h3>' + enfants.map(p => bouton(base + '/' + p.id, `<span><b>${echapper(p.nom)}</b><small>${livresDe(p.id).length ? '📖 ' + livresDe(p.id).length : ''}</small></span>`)).join('');
    h += films(l.id, `${base}/${l.id}`) + livres(livresDe(l.id), `${base}/${l.id}`);
    if (!SCENES[l.id] && !livresDe(l.id).length && !filmsDe(l.id).length && !enfants.length) h += '<p class="astuce">Aucune histoire ici pour l’instant.</p>';
    return h;
  }
  function pScene(R, rg, l) {
    const sc = SCENES[l.id], base = `${R.id}/${rg.id}/${l.id}`;
    return `<div class="sur-titre">${echapper(Carte.TYPES[l.type] || 'Lieu')} · ${echapper(rg.nom)}</div><h1>${echapper(l.nom)}</h1>` +
      `<div class="sous">${echapper(sc.ambiance)}</div><p>${enLigne(l.texte)}</p>` + persos(l.persos) +
      livres(livresDuLieu(l), base) +
      `<h3>Les lieux ${l.type === 'ville' ? 'de la ville' : 'du village'}</h3>` + listeZones(sc, l.id, base) + '<p class="astuce">Clique sur un bâtiment de l’image.</p>';
  }
  function listeZones(sc, cle, base) {
    const parent = base.split('/').slice(0, -1).join('/');
    return sc.batiments.map(b => {
      const n = livresSous(cle + '/' + b.id).length;
      const note = n ? '📖 ' + n + ' histoire' + (n > 1 ? 's' : '') : b.interieur && !cle.includes('/') ? (INTERIEURS[b.interieur].dehors ? '🔍 voir de plus près' : '🚪 entrer') : '&nbsp;';
      const film = filmsDe(cle + '/' + b.id).length ? ' · 🎬 scène animée' : '';
      return bouton(b.remonte ? parent : b.vers || base + '/' + b.id, `<span><b>${echapper(b.nom)}</b><small>${note}${film}</small></span>`);
    }).join('');
  }
  // Intérieur d'un bâtiment (ou pièce) : p = la vue courante, avant = la vue d'où l'on vient
  function pInterieur(p, avant) {
    return `<div class="sur-titre">${p.sc.dehors ? 'De plus près' : 'Intérieur'} · ${echapper(avant.nom)}</div><h1>${echapper(p.nom)}</h1>` +
      `<div class="sous">${echapper(p.sc.ambiance)}</div><p>${enLigne(p.sc.texte)}</p>` + persos(p.sc.persos) +
      films(p.cle, p.base) + livres(livresSous(p.cle), p.base) + '<h3>À regarder</h3>' + listeZones(p.sc, p.cle, p.base) +
      '<p class="astuce">Passe la souris sur l’image et clique sur ce qui t’intéresse.</p>';
  }
  function pBatiment(p, b) {
    return `<div class="sur-titre">${echapper(p.nom)}</div><h1>${echapper(b.nom)}</h1><p>${enLigne(b.texte)}</p>` +
      persos(b.persos) + films(p.cle + '/' + b.id, p.base + '/' + b.id) + livres(livresDe(p.cle + '/' + b.id), p.base + '/' + b.id) +
      bouton(p.base, `← Tout voir : ${echapper(p.nom)}`, 'en-ligne');
  }

  function filAriane(items) {
    fil.innerHTML = items.map((it, i) => i === items.length - 1
      ? `<span aria-current="page">${echapper(it[0])}</span>`
      : `<a href="#/${echapper(it[1])}">${echapper(it[0])}</a>`).join('<span class="sep">›</span>');
  }

  // ---------- affichage ----------
  function afficher() {
    Ouverture.fermer();                           // on change d'écran pendant l'introduction : elle s'arrête
    const { parts, livre, film } = lire();
    const menu = parts[0] === 'aventure' ? !['1', '2', '3'].includes(parts[1]) && 'parties' : parts[0] === 'credits' ? 'credits' : !parts.length && !livre && !film && 'accueil';
    if (menu) {
      Livre.fermer(); Film.fermer(); Lieu.cacher(); Aventure.cacher(); atlas.hidden = true; chemin = '';
      document.title = menu === 'parties' ? 'L’Aventure d’Elodie · Varennes' : 'Varennes';
      Menu.montrer(menu);
      return;
    }
    Menu.cacher();
    if (parts[0] === 'aventure') {                // l'aventure à choix occupe tout l'écran
      Livre.fermer(); Film.fermer(); Lieu.cacher(); atlas.hidden = true; chemin = '';
      filAriane([['L’Aventure d’Elodie', 'aventure'], ['Partie ' + parts[1], '']]);
      document.title = 'L’aventure d’Elodie · Varennes';
      Aventure.montrer(+parts[1]);
      return;
    }
    Aventure.cacher();
    const R = ATLAS.royaumes.find(r => r.id === parts[0]) || null;
    const rg = R && R.regions.find(r => r.id === parts[1]) || null;
    const l = rg && rg.lieux.find(x => x.id === parts[2]) || null;
    if (rg && parts[2] && !l) {                   // lieu passé dans une autre région : l'ancien lien marche encore
      const g = R.regions.find(r => r.lieux.some(x => x.id === parts[2]));
      if (g) { location.replace(location.href.replace('/' + rg.id + '/', '/' + g.id + '/')); return; }
    }
    const sc = l && SCENES[l.id];
    // images emboîtées : le village, puis l'intérieur d'un bâtiment, puis une pièce… b = la zone choisie dans la dernière
    const vues = sc ? [{ sc, nom: l.nom, cle: l.id, base: `${R.id}/${rg.id}/${l.id}` }] : [];
    let b = null;
    for (const id of sc ? parts.slice(3) : []) {
      const v = vues[vues.length - 1], z = v.sc.batiments.find(x => x.id === id && !x.vers && !x.remonte);
      if (!z) break;
      if (!z.interieur) { b = z; break; }
      vues.push({ sc: INTERIEURS[z.interieur], nom: INTERIEURS[z.interieur].nom, cle: v.cle + '/' + id, base: v.base + '/' + id });
    }
    const vue = vues[vues.length - 1];
    chemin = vue ? vue.base + (b ? '/' + b.id : '') : [R && R.id, rg && rg.id, l && l.id].filter(Boolean).join('/');

    const items = [['Varennes', 'monde']];
    if (R) items.push([titreRoyaume(R), R.id]);
    if (rg) items.push([rg.nom, R.id + '/' + rg.id]);
    if (l) items.push([l.nom, `${R.id}/${rg.id}/${l.id}`]);
    vues.slice(1).forEach(v => items.push([v.nom, v.base]));
    if (b) items.push([b.nom, chemin]);
    filAriane(items);

    if (sc) {                                     // lieu avec image : on entre dedans
      atlas.hidden = true;
      Lieu.montrer(vue.sc, vue.nom, vue.cle, vue.base, b && b.id);
      scenePanneau.innerHTML = b ? pBatiment(vue, b) : vues.length > 1 ? pInterieur(vue, vues[vues.length - 2]) : pScene(R, rg, l);
      scenePanneau.scrollTop = 0;
    } else {
      const etaitCache = atlas.hidden;
      Lieu.cacher(); atlas.hidden = false;
      Carte.montrer(R, rg, l);
      if (etaitCache) Carte.recadrer(false);
      panneau.innerHTML = l ? pLieu(R, rg, l) : rg ? pRegion(R, rg) : R ? pRoyaume(R) : pContinent();
      panneau.scrollTop = 0;
      retour.hidden = !R;
      retour.textContent = '← ' + (rg ? titreRoyaume(R) : 'Varennes');
    }
    document.title = (b ? b.nom + ' · ' : '') + (items.length > 1 ? items[items.length - 1 - (b ? 1 : 0)][0] + ' · ' : '') + 'Varennes';

    if (livre && Object.hasOwn(LIVRES, livre)) Livre.ouvrir(livre); else Livre.fermer();
    if (film && Object.hasOwn(FILMS, film)) Film.ouvrir(film); else Film.fermer();
  }

  function remonter() {
    const p = chemin.split('/').filter(Boolean);
    const { parts } = lire();
    // un lieu sans image se ferme vers sa région ; un bâtiment vers son lieu
    p.pop();
    aller(p.join('/'));
    return parts.length > 0;
  }

  document.addEventListener('click', e => {
    const lv = e.target.closest('[data-livre]');
    if (lv) { aller(lv.dataset.base, lv.dataset.livre); return; }
    const fi = e.target.closest('[data-film]');
    if (fi) { location.hash = '#/' + (fi.dataset.base || 'monde') + '?film=' + fi.dataset.film; return; }
    const a = e.target.closest('.panneau [data-aller]');
    if (a) aller(a.dataset.aller);
  });
  retour.addEventListener('click', () => remonter());
  document.addEventListener('keydown', e => {
    if (Film.ouvert()) {
      if (e.key === 'Escape') Film.quitter();
      else if (e.key === ' ' && !e.target.closest('button')) { e.preventDefault(); Film.basculer(); }
      return;
    }
    if (Livre.ouvert()) {
      if (e.key === 'Escape') App.fermerLivre();
      else if (e.key === 'ArrowRight') Livre.aller(Livre.page + 1);
      else if (e.key === 'ArrowLeft') Livre.aller(Livre.page - 1);
      return;
    }
    if (e.key === 'Escape' && chemin) remonter();
  });
  window.addEventListener('hashchange', afficher);

  return {
    aller,
    fermerLivre() { aller(chemin); },
    demarrer() { afficher(); Carte.recadrer(false); }
  };
})();

App.demarrer();
