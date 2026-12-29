// Scènes animées jouées dans le décor de l'aventure, sans fenêtre : le décor montre une image de la scène
// (la bûche entière, la bûche fendue…), puis la scène part de là et le dialogue reprend sur sa dernière image.
// Sert aussi aux décors sans scène (lavoir, auberge…) : les personnages y sont posés sur le sol, à la même échelle que le lieu.
// Gestes : pendant qu'on lit une réplique, un personnage ou un objet marche, tend la main, s'assoit… (liste « gestes » de prologue.js).
const Tableau = (() => {
  const boite = document.getElementById('aventure'), decor = document.getElementById('avDecor'), dialogue = document.getElementById('avDialogue'), promenade = document.getElementById('avCarte');
  const toile = document.createElement('canvas'), c = toile.getContext('2d');
  const IPS = 30;                            // images par seconde
  const images = {};
  const calme = matchMedia('(prefers-reduced-motion: reduce)');
  let d = null, f = null, ox = 0, oy = 0, n = 0, sens = 1, neuf = true, joue = false, apres = null, ajouts = [], parle = '', depuis = 0, avant = 0, reste = 0, tour = 0, bouge = 0, hautBulle = 0, hautVu = 0, coteVu = [0, 320];
  let pose = 0, venu = 0, bulleDe = null;     // pose : instant où le cadrage est arrivé, la scène attend jusque-là ; venu : arrivée dans ce décor ; bulleDe : endroit où la bulle a été mesurée
  let entree = null;                         // « entree » d'un décor : quelques images jouées une fois, pendant qu'on lit, avant sa boucle habituelle
  const GLISSE = 480;                        // le cadrage glisse en 450 millièmes (style.css)
  const FONDU = 450;                         // durée des fondus légers, en millièmes de seconde

  const filmDe = id => FILMS[id] || RECIT.films[id];        // scène du site, ou courte scène propre à l'aventure
  function image(src) {
    if (!images[src]) { const i = images[src] = new Image(); i.onload = dessiner; i.onerror = () => { delete images[src]; if (joue && f && feuille(f, n) === src) finir(); }; i.src = src; }
    return images[src];
  }
  // Une scène longue est coupée en plusieurs planches (« tranche » images chacune, « # » dans l'adresse = numéro de la planche) : une seule en mémoire suffit pour jouer.
  const feuille = (q, i = 0) => q.tranche ? q.planche.replace('#', Math.floor(i / q.tranche) + 1) : q.planche;
  function toutes(q) { for (let i = 0; i < q.images; i += q.tranche || q.images) image(feuille(q, i)); }
  // Une planche est très grande : l'ouvrir au moment de la dessiner fige l'image un instant. On l'ouvre donc d'avance, à côté du jeu, rangée par rangée.
  // Sont gardées ouvertes : la planche qu'on voit, la suivante (ou le début de la boucle) et celles des scènes qui viennent. En double-cliquant le site, on passe par l'image déjà chargée.
  const ouvertes = {}; let prochaines = [];
  const ATTENTE = 1500;                                     // au-delà, on se contente de l'image habituelle
  // « q.sous » doit être celui du décor (rangées de sol dessinées) : découpée à une autre hauteur, la planche glisserait vers le bas d'une rangée à l'autre.
  function ouvrir(q, src) {
    if (ouvertes[src] || !window.createImageBitmap) return;
    const e = ouvertes[src] = { des: performance.now() }, H = q.hauteur + (q.sol ? q.sous : 0), pause = () => new Promise(oui => setTimeout(oui, 4));
    const chargee = () => { const i = image(src); return i.decode().then(() => createImageBitmap(i)); };
    (location.protocol.startsWith('http') ? fetch(src).then(x => { if (!x.ok) throw new Error(src); return x.blob(); }).then(b => createImageBitmap(b)).catch(chargee) : chargee()).then(async g => {
      const rangees = [];
      for (let y = 0; y + H <= g.height && ouvertes[src] === e; y += H) { rangees.push(await createImageBitmap(g, 0, y, g.width, H)); await pause(); }
      g.close(); if (ouvertes[src] === e) { e.rangees = rangees; if (d && f.planche && feuille(f, n) === src) dessiner(); } else rangees.forEach(x => x.close());
    }).catch(() => { e.rate = true; });
  }
  function devancer() {
    if (!d || !d.film) return;
    const garder = new Set([feuille(f, n)]);
    if (f.tranche && d.tourne) { const [a, b] = d.boucle; garder.add(feuille(f, Math.min(b, n + f.tranche / 2))); if (n + f.tranche / 2 > a) for (let i = a; i <= b; i += f.tranche) garder.add(feuille(f, i)).add(feuille(f, b)); }
    else if (f.tranche) garder.add(feuille(f, Math.min(bout(), n + f.tranche / 2)));
    if (!f.tranche || d.tourne || joue || n === d.boucle[0]) for (const src of garder) ouvrir(f, src);
    for (const [, src] of prochaines) garder.add(src);
    for (const src of Object.keys(ouvertes)) if (!garder.has(src)) { (ouvertes[src].rangees || []).forEach(x => x.close()); delete ouvertes[src]; }
  }
  // la planche affichée est-elle prête à être dessinée sans attendre ?
  function planchePrete() {
    const src = feuille(f, n), e = ouvertes[src];
    return !!(e && e.rangees) || prete(image(src)) && (!d.film || !e || e.rate || performance.now() - e.des > ATTENTE);
  }
  const prete = i => i.complete && i.naturalWidth > 0;
  // « teinte » d'un décor (nuit, aube) : la même image, multipliée par cette couleur. Une copie par image et par teinte.
  const teints = {};
  function teinter(i, sans) {
    if (!d.teinte || sans) return i;
    const cle = d.teinte + i.src;
    if (!teints[cle]) {
      const k = teints[cle] = document.createElement('canvas'), q = k.getContext('2d'); k.width = i.naturalWidth; k.height = i.naturalHeight;
      q.drawImage(i, 0, 0); q.globalCompositeOperation = 'multiply'; q.fillStyle = d.teinte; q.fillRect(0, 0, k.width, k.height);
      q.globalCompositeOperation = 'destination-in'; q.drawImage(i, 0, 0);
    }
    return teints[cle];
  }

  function dessiner() {
    if (!d) return;
    const L = f.largeur, H = f.hauteur, vide = image(d.image), planche = f.planche && image(feuille(f, n)), S = f.sous, grand = f.sol ? H + S : H;
    if ((d.suite || d.film) && !planchePrete()) return;   // scène pas encore ouverte : on garde l'image d'avant, jamais un décor vide
    c.imageSmoothingEnabled = false; c.clearRect(0, 0, L, H + S);
    if (prete(vide)) {
      c.drawImage(vide, 0, 0, L, grand);
      if (!f.sol) { c.save(); c.translate(0, 2 * H); c.scale(1, -1); c.drawImage(vide, 0, 0, L, H); c.restore(); }   // pas de sol dessiné dessous : on le prolonge en miroir
    }
    const m = f.tranche ? n % f.tranche : n;
    const rang = Math.floor(m / f.colonnes), e = d.film && planche && ouvertes[feuille(f, n)];
    if (e && e.rangees && e.rangees[rang] && e.rangees[rang].height === grand) c.drawImage(e.rangees[rang], m % f.colonnes * L, 0, L, grand, 0, 0, L, grand);
    else if (planche && prete(planche)) c.drawImage(planche, m % f.colonnes * L, rang * grand, L, grand, 0, 0, L, grand);
    if (joue) return;
    const t = performance.now();
    c.save(); c.translate(ox, oy);              // « origine » d'un décor plus grand que la scène : places et gestes gardent leurs repères
    const profondeur = a => (a.g ? situer(a.g, t - a.debut).y + (a.g.z || 0) : a.place[1]);     // le plus proche de nous se dessine en dernier
    for (const a of ajouts.map(a => alors(a, t)).sort((a, b) => profondeur(a) - profondeur(b))) {
      const u = Math.min(1, (t - (a.entre || a.sort || -FONDU)) / FONDU);     // il arrive ou s'en va en fondu
      c.globalAlpha = a.sort ? 1 - u : u;
      if (a.g) { tracerGeste(a, t - a.debut); c.globalAlpha = 1; continue; }
      if (!a.img) continue;
      const i = image(a.img), [x, sol] = a.place;   // personnage posé, sans geste : même taille que dans les scènes (64 pixels)
      if (!prete(i)) { c.globalAlpha = 1; continue; }
      const pose = a.images && !calme.matches ? Math.floor(t / 110) % a.images : 0, cote = i.naturalWidth / (a.images || 1);
      const saut = a.nom === parle && !calme.matches && performance.now() - depuis < 700 && Math.floor((performance.now() - depuis) / 140) % 2 ? 1 : 0;   // un petit mouvement quand on prend la parole
      c.fillStyle = 'rgba(30, 24, 50, .32)'; c.beginPath(); c.ellipse(x, sol - 1, 17, 3, 0, 0, 7); c.fill();
      c.save(); c.translate(x, sol - saut); if (a.nom !== 'Elodie') c.scale(-1, 1); c.drawImage(teinter(i), pose * cote, 0, cote, i.naturalHeight, -32, -(a.pied || 63), 64, 64); c.restore(); c.globalAlpha = 1;
    }
    c.restore();
  }

  // Plusieurs gestes à la suite : tant que le dernier n'a pas commencé, on montre celui d'avant.
  function alors(a, t) { let b = a; while (b.avant && t < b.debut) b = b.avant; return b === a ? a : { ...b, entre: a.entre, sort: a.sort }; }
  // Point atteint sur un trajet à étapes (de, par…, a) quand on en a parcouru la part k, et le côté vers lequel on marche.
  function surChemin(points, k) {
    const longs = points.slice(1).map((p, i) => Math.hypot(p[0] - points[i][0], p[1] - points[i][1])), total = longs.reduce((s, l) => s + l, 0);
    let reste = total * k, dir = 0;
    for (let i = 0; i < longs.length; i++) {
      const [x0, y0] = points[i], [x1, y1] = points[i + 1]; dir = Math.sign(x1 - x0) || dir;
      if (reste <= longs[i] || i === longs.length - 1) { const u = longs[i] ? Math.min(1, reste / longs[i]) : 1; return [x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, dir]; }
      reste -= longs[i];
    }
  }
  const longueur = points => points.slice(1).reduce((s, p, i) => s + Math.hypot(p[0] - points[i][0], p[1] - points[i][1]), 0);
  // Marche régulière, avec un départ et un arrêt en douceur (260 ms au plus) ; celui qui sort de l'image ne ralentit pas avant le bord.
  function allure(u, trajet, sort) {
    const a = Math.min(.25, 260 / trajet), b = sort ? 0 : a, v = 1 / (1 - (a + b) / 2);
    return u < a ? v * u * u / (2 * a) : u > 1 - b ? 1 - v * (1 - u) * (1 - u) / (2 * b) : v * (u - a / 2);
  }
  // Où en est un geste après t millièmes de seconde : place, image, sens. Trois temps : le trajet (de -> a), la suite d'images jouée une fois, puis la boucle.
  function situer(g, t) {
    const ips = g.ips || 8, trajet = g.t || 0, un = v => v === undefined ? [] : v, suite = un(g.suite), boucle = g.boucle || [suite.length ? suite[suite.length - 1] : 0];
    const u = trajet ? Math.max(0, Math.min(1, t / trajet)) : 1, pas = g.pas || boucle, foulee = g.foulee;
    const k = g.doux ? u * u * (3 - 2 * u) : foulee && trajet ? allure(u, trajet, g.sort) : u, chemin = [g.de, ...(g.par || []), g.a];
    const [x, sol, dir] = surChemin(chemin, k), y = sol - (g.saut || 0) * 4 * u * (1 - u);
    const marche = u < 1, fait = Math.max(0, t - trajet) / 1000 * ips;
    // foulée connue : l'image dépend du chemin parcouru, comptée depuis l'arrivée pour finir sur la pose qui suit (sinon jambes croisées)
    let tours = t / 1000 * (g.cadence || 9) / pas.length;
    if (foulee) { const fin = pas.indexOf(suite.length ? suite[0] : boucle[0]); tours = (fin < 0 ? .25 : fin / pas.length) + (g.recule ? 1 : -1) * (1 - k) * longueur(chemin) / foulee; }
    const n = marche ? pas[(Math.floor(tours * pas.length + 1e-6) % pas.length + pas.length) % pas.length] : fait < suite.length ? suite[Math.floor(fait)] : boucle[Math.floor((fait - suite.length) * (g.lent || .5)) % boucle.length];
    const sens = marche && dir ? dir * (g.recule ? -1 : 1) : g.vers || (g.qui === 'Elodie' ? 1 : -1);
    return { x, y, n, sens, tours, foulee, fini: !marche && fait >= suite.length };
  }
  function tracerGeste(a, t) {
    const g = a.g, i = image(g.img), [l, h] = g.cote || [96, 80], [ax, ay] = g.ancre || [48, 76];
    const fige = calme.matches ? 1e9 : t, e = situer(g, fige);
    if (!calme.matches && a.id) { Sons.geste(a.id, g, t); if (g.t && t < g.t) Sons.marche(a.nom, g, t, e.foulee ? e.tours : undefined); }
    if (g.encadre) { e.y = Math.ceil(hautVu) + 2; e.x = Math.max(coteVu[0] + ax + 3, Math.min(coteVu[1] - ax - 3, e.x)); }          // un souvenir encadré reste toujours sous les boutons
    if (!prete(i) || g.sort && e.fini) return;
    if (g.fond) c.globalAlpha *= Math.min(1, Math.max(0, fige) / g.fond);
    if (g.efface) c.globalAlpha *= Math.max(0, 1 - fige / g.efface);
    if (g.ombre !== 0) { c.fillStyle = 'rgba(30, 24, 50, .32)'; c.beginPath(); c.ellipse(Math.round(e.x), e.y - 1, g.ombre || 17, 3, 0, 0, 7); c.fill(); }
    const m = Math.round(i.naturalWidth / l), saut = a.nom === parle && !calme.matches && e.fini && performance.now() - depuis < 700 && Math.floor((performance.now() - depuis) / 140) % 2 ? 1 : 0;
    c.save(); c.translate(Math.round(e.x), Math.round(e.y) - saut); if (e.sens < 0) c.scale(-1, 1);
    c.drawImage(teinter(i, g.encadre || g.clair), e.n % m * l, Math.floor(e.n / m) * h, l, h, -ax, -ay, l, h); c.restore();
  }

  // Hauteur prise par les boutons en haut, et place gardée en bas pour une réplique et ses choix.
  // Sur un grand écran, textes et boutons grossissent (--u dans style.css) : ces deux mesures suivent la barre.
  const barre = boite.querySelector('.av-barre');
  let BOUTONS = 68, REPLIQUE = 200;

  // Colonnes à ne jamais couper : toute la scène animée, ou les personnages posés et un peu d'air autour.
  function zone() {
    if (d.etroit && boite.clientWidth < boite.clientHeight * 1.4) return d.etroit;
    if (d.zone) return d.zone;
    if (d.film || !d.places) return [0, f.largeur];
    const x = Object.values(d.places).map(p => p[0]);
    return [Math.max(0, Math.min(...x) - 40), Math.min(f.largeur, Math.max(...x) + 40)];
  }

  // Place l'image : plein écran tant que personne ne sort du cadre ; dans une fenêtre étroite, on recule pour garder
  // tout le monde et le sol dessiné sous l'image remplit le bas. Pendant un dialogue, elle remonte au-dessus de la bulle.
  function caler() {
    if (!d || !boite.clientWidth) return;
    const w = boite.clientWidth, h = boite.clientHeight, L = f.largeur, H = f.hauteur, S = f.sous, borner = (v, a, b) => Math.max(a, Math.min(b, v));
    if (barre.offsetHeight) { BOUTONS = barre.offsetHeight; REPLIQUE = 200 * Math.max(1, BOUTONS / 68); }
    if (!dialogue.hidden) {                  // une réplique plus courte ne fait pas redescendre l'image : au même endroit, on garde la place de la plus haute
      const ici = (d.lieu || d.film || d.image) + w + 'x' + h; hautBulle = Math.max(bulleDe === ici ? hautBulle : 0, h - dialogue.offsetTop); bulleDe = ici;
    }
    const libre = d.film && !d.fixe, bulle = dialogue.hidden && !d.fixe ? 0 : hautBulle;   // scène fixe : le cadre ne bouge pas quand la bulle s'efface
    const [a, b] = zone().map(x => x + ox), bas = d.bas ? d.bas + oy : H;  // bas : dernière rangée de l'image à garder visible
    let k = Math.min(Math.max(w / L, h / H), w / (b - a));
    if (d.haut !== undefined) k = Math.max(w / L, Math.min(h / (H + S), w / (b - a)), Math.min(k, (h - BOUTONS - REPLIQUE) / (d.bas - d.haut)));   // haut : première rangée à garder sous les boutons, on recule s'il le faut
    const haut = (H + S) * k < h;            // téléphone tenu droit : l'image ne remplit plus la hauteur, on la pose au-dessus du dialogue
    const x = borner(w / 2 - (a + b) / 2 * k, w - L * k, 0);
    const manque = h - (H + S) * k, bande = haut && libre && manque > h * .2;   // vraiment étroit : la scène seule, entre deux bandes sombres
    const y = bande ? Math.max(56, (h - bulle - H * k) / 2) : haut ? (libre ? manque : Math.max(56, h - bulle - Math.max(H, bas) * k)) : borner(Math.min((h - H * k) / 2, h - bulle - 12 - bas * k), h - (H + S) * k, 0);
    toile.style.width = L * k + 'px'; toile.style.height = (H + S) * k + 'px';
    toile.style.clipPath = bande ? `inset(0 0 ${S * k}px 0)` : '';
    hautVu = Math.max(0, (BOUTONS - y) / k) - oy;       // première rangée de l'image visible sous les boutons
    coteVu = [-x / k - ox, (w - x) / k - ox];          // et ses colonnes visibles
    toile.style.transform = `translate(${Math.round(x)}px, ${Math.round(y)}px)`;
    // promenade dans un décor en scène : les zones à cliquer suivent la scène (320 x 180) partout où elle est posée
    if (promenade.classList.contains('en-scene')) promenade.style.cssText = `left:${x + ox * k}px;top:${y + oy * k}px;width:${320 * k}px;height:${180 * k}px`;
  }

  function pas(t) {
    if (!d) { tour = 0; return; }
    tour = requestAnimationFrame(pas);
    if (t < bouge) dessiner(); else if (ajouts.some(a => a.sort)) { ajouts = ajouts.filter(a => !a.sort); dessiner(); }
    if (ajouts.length && (t - depuis < 900 || ajouts.some(a => a.images || a.g))) dessiner();
    if (!f.planche || !planchePrete() || joue && t < pose) { avant = t; return; }
    // régulier : après un à-coup de l'ordinateur, la scène reprend où elle en était au lieu de sauter des images ; un écart infime avec l'écran est oublié
    const ips = joue || entree ? f.ips || IPS : d.tourne ? n >= d.boucle[0] && d.ralenti || f.ips || IPS : d.film ? IPS / 2 : f.ips || 7;
    reste += Math.min(1.25, (t - avant) * ips / 1000); avant = t;
    let k = Math.floor(reste + .12); if (!k) return;
    reste -= k; if (Math.abs(reste) < .12) reste = 0;
    if (entree) { n = Math.min(f.images - 1, n + k); if (n === f.images - 1) finirEntree(); dessiner(); return; }
    if (joue) { const de = n; n = Math.min(bout(), n + k); Sons.film(d.film, de, n, f.ips || IPS); devancer(); dessiner(); if (n === bout()) finir(); return; }
    if (!d.film) { if (!calme.matches) { n = (n + k) % f.images; dessiner(); } return; }   // eau, feu, roue : la boucle repart du début
    if (d.tourne) {                          // un moment : son début se joue une fois pendant qu'on lit, puis sa boucle reprend du début (a, …, b, a, …)
      const [a, b] = d.boucle; if (calme.matches || a === b && n >= b) return;
      if (neuf) Sons.film(d.film, n || -1, Math.min(b, n + k), f.ips || IPS);
      n += k; if (n > b) { neuf = false; n = a + (n - b - 1) % (b - a + 1); }
      devancer(); dessiner(); return;
    }
    const [a, b] = d.boucle;                 // en attente : quelques images calmes, en aller-retour
    if (a === b || calme.matches) return;
    while (k--) { if (n >= b) sens = -1; else if (n <= a) sens = 1; n += sens; }
    dessiner();
  }
  function finirEntree() { f = { ...entree, sous: f.sous }; entree = null; n = 0; }
  const bout = () => d.jusque ?? f.images - 1;             // « jusque » d'un décor : la scène s'arrête là, la boucle qui suit prend le relais
  function finir() { const suivant = apres; joue = false; apres = null; if (suivant) suivant(); }
  // La bulle s'efface et l'image reprend toute la hauteur : elle glisse d'abord jusqu'à sa place, et l'action ne part qu'une fois le cadre immobile.
  function installer() {
    const avant = toile.style.cssText, glisse = !calme.matches && performance.now() - venu > 200;
    pose = 0; if (glisse) { toile.getBoundingClientRect(); toile.classList.remove('arrive'); }
    caler(); if (glisse && toile.style.cssText !== avant) pose = performance.now() + GLISSE;
  }
  // la fenêtre change de taille (plein écran) : l'image se recale d'un coup, sans glisser
  function suivre() { if (d && performance.now() - venu > 800) toile.classList.remove('arrive'); caler(); }      // la bulle grandit ou s'efface : l'image glisse, elle ne saute pas
  function recaler() { const la = toile.classList.contains('arrive'); toile.classList.add('arrive'); caler(); toile.getBoundingClientRect(); if (!la) toile.classList.remove('arrive'); }
  new ResizeObserver(recaler).observe(boite); new ResizeObserver(suivre).observe(dialogue);

  return {
    // vrai si cette scène peut se jouer dans le décor affiché (sinon : lecteur habituel, avec ses boutons)
    peut(id) { return !!d && d.film === id && !calme.matches; },
    montrer(nouveau) {
      if (nouveau !== d) {
        // même endroit : le cadrage glisse de l'un à l'autre ; ailleurs, la nouvelle image se cale d'un coup
        const taille = x => x.film ? filmDe(x.film).largeur : (x.taille || [320])[0];
        toile.classList.toggle('arrive', !d || !(nouveau.film && d.film === nouveau.film || (nouveau.suite || d.lieu && d.lieu === nouveau.lieu) && taille(d) === taille(nouveau)));
        if (toile.classList.contains('arrive')) venu = performance.now();
        const [largeur, hauteur] = nouveau.taille || [320, 180];
        d = nouveau; [ox, oy] = d.origine || [0, 0]; f = d.film ? filmDe(d.film) : { largeur, hauteur, planche: d.planche, colonnes: 4, images: d.images || 16, ips: d.ips, sol: d.sol === undefined ? !!d.planche : d.sol };
        f = { ...f, sous: f.sol ? f.sous || d.sous || 56 : Math.round(f.hauteur * .55) };   // rangées de sol sous l'image : dessinées, ou prolongées en miroir
        if (toile.width !== f.largeur || toile.height !== f.hauteur + f.sous) { toile.width = f.largeur; toile.height = f.hauteur + f.sous; }
        for (const id of d.ensuite || []) toutes(filmDe(id));     // scènes possibles juste après : chargées d'avance
        entree = null;
        if (d.entree && !calme.matches) { image(f.planche); entree = f; f = { ...f, ...d.entree }; }
        neuf = true; n = d.tourne ? calme.matches ? d.boucle[0] : d.debut || 0 : d.film ? Math.max(d.boucle[0], Math.min(d.boucle[1], n)) : 0; sens = 1; ajouts = []; reste = 0; devancer();
      }
      if (toile.parentNode !== decor) decor.append(toile); caler(); dessiner();
      if (!tour) { avant = performance.now(); tour = requestAnimationFrame(pas); }
    },
    // un geste affiché en ce moment, ou qui attend son tour derrière un autre
    geste(id) { for (const a of ajouts) if (!a.sort) for (let b = a; b; b = b.avant) if (b.id === id) return b; return null; },
    vider() { ajouts = []; },
    // « gauche » ou « droite » dans un trajet : juste hors du cadre, quelle que soit la forme de la fenêtre
    bord(x, large) { return x === 'gauche' ? Math.min(0, Math.floor(coteVu[0])) - large : x === 'droite' ? Math.max(320, Math.ceil(coteVu[1])) + large : x; },
    // sa place à l'écran en ce moment, qu'il marche ou non
    place(nom) { const a = ajouts.find(a => a.nom === nom && !a.sort); if (!a) return null; const b = alors(a, performance.now()); if (!b.g) return b.place; const e = situer(b.g, calme.matches ? 1e9 : performance.now() - b.debut); return [Math.round(e.x), Math.round(e.y)]; },
    parler(nom) { parle = nom || ''; depuis = performance.now(); },
    // doux : même endroit, les nouveaux venus et ceux qui partent passent en fondu
    ajouter(liste, doux) {
      const t = performance.now(), la = n => ajouts.some(a => a.nom === n && !a.sort);
      // celui qui quittait la scène finit de partir pendant la réplique suivante
      if (doux && !calme.matches) liste = [...liste, ...ajouts.filter(a => !a.sort && a.g && a.g.sort && a.g.t && t < a.debut + a.g.t && !liste.some(b => b.nom === a.nom))];
      if (doux && !calme.matches) {
        const partis = ajouts.filter(a => !a.sort && !liste.some(b => b.nom === a.nom)).map(a => ({ ...a, sort: t, entre: 0 }));
        ajouts = [...partis, ...liste.map(a => la(a.nom) || a.neuf ? a : { ...a, entre: t })]; bouge = t + FONDU + 60;
      } else ajouts = liste;
      dessiner(); caler();
    },
    charger(x) { image(x.image); if (x.planche) image(x.planche); if (x.entree) image(x.entree.planche); if (x.film) toutes(filmDe(x.film)); for (const q of Object.values(x.poses || {})) image(q.img); },
    chargerGeste(g) { image(g.img); },
    caler,
    // les scènes qui peuvent venir juste après : leur première planche est ouverte d'avance
    preparer(decors) {
      prochaines = decors.filter(x => x && x.film).slice(0, 3).map(x => { const q = { ...filmDe(x.film) }; q.sous = q.sous || x.sous || 56; return [q, feuille(q, x.tourne ? x.debut || 0 : x.boucle[0])]; });
      for (const [q, src] of prochaines) ouvrir(q, src);
      devancer();
    },
    pret() { return !d || (prete(image(d.image)) && (!f.planche || planchePrete()) && ajouts.every(a => !(a.g || a).img || prete(image((a.g || a).img)))); },
    // copie de l'image affichée, à poser par-dessus la suivante puis à effacer doucement
    copie() {
      if (!d) return null;
      const k = document.createElement('canvas'); k.width = toile.width; k.height = toile.height; k.getContext('2d').drawImage(toile, 0, 0);
      k.className = 'trace'; k.style.cssText = toile.style.cssText; return k;
    },
    // la copie suit le cadrage de la nouvelle image pendant qu'elle s'efface
    accompagner(k) { if (toile.classList.contains('arrive')) return; k.getBoundingClientRect(); for (const x of ['width', 'height', 'transform']) k.style[x] = toile.style[x]; },
    jouer(ensuite) { joue = true; apres = ensuite; n = d.boucle[0]; reste = 0; ajouts = []; installer(); dessiner(); },
    passer() { if (joue) { n = bout(); dessiner(); finir(); } },
    arreter() { joue = false; apres = null; if (d && d.film) { n = d.boucle[0]; dessiner(); } },
    cacher() { joue = false; apres = null; d = null; n = 0; toile.remove(); },
    enCours() { return joue; }
  };
})();
