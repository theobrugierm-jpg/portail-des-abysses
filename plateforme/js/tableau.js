// Scènes animées jouées dans le décor de l'aventure, sans fenêtre : le décor montre une image de la scène
// (la bûche entière, la bûche fendue…), puis la scène part de là et le dialogue reprend sur sa dernière image.
// Sert aussi aux décors sans scène (lavoir, auberge…) : les personnages y sont posés sur le sol, à la même échelle que le lieu.
const Tableau = (() => {
  const boite = document.getElementById('aventure'), decor = document.getElementById('avDecor'), dialogue = document.getElementById('avDialogue');
  const toile = document.createElement('canvas'), c = toile.getContext('2d');
  const IPS = 30;                            // images par seconde
  const images = {};
  const calme = matchMedia('(prefers-reduced-motion: reduce)');
  let d = null, f = null, n = 0, sens = 1, joue = false, apres = null, ajouts = [], parle = '', depuis = 0, avant = 0, reste = 0, tour = 0, bouge = 0, hautBulle = 0;
  const FONDU = 450;                         // durée des fondus légers, en millièmes de seconde

  const filmDe = id => FILMS[id] || RECIT.films[id];        // scène du site, ou courte scène propre à l'aventure
  function image(src) {
    if (!images[src]) { const i = images[src] = new Image(); i.onload = dessiner; i.onerror = () => { delete images[src]; if (joue && f && f.planche === src) finir(); }; i.src = src; }
    return images[src];
  }
  const prete = i => i.complete && i.naturalWidth > 0;

  function dessiner() {
    if (!d) return;
    const L = f.largeur, H = f.hauteur, vide = image(d.image), planche = f.planche && image(f.planche), S = f.sous, grand = f.sol ? H + S : H;
    if (d.suite && !prete(planche)) return;   // suite d'une autre scène : on garde sa dernière image le temps du chargement
    c.imageSmoothingEnabled = false; c.clearRect(0, 0, L, H + S);
    if (prete(vide)) {
      c.drawImage(vide, 0, 0, L, grand);
      if (!f.sol) { c.save(); c.translate(0, 2 * H); c.scale(1, -1); c.drawImage(vide, 0, 0, L, H); c.restore(); }   // pas de sol dessiné dessous : on le prolonge en miroir
    }
    if (planche && prete(planche)) c.drawImage(planche, n % f.colonnes * L, Math.floor(n / f.colonnes) * grand, L, grand, 0, 0, L, grand);
    if (joue) return;
    const t = performance.now();
    for (const a of ajouts) {                // personnages posés dans le décor : même taille que ceux des scènes (64 pixels)
      const i = image(a.img), [x, sol] = a.place;
      if (!prete(i)) continue;
      const u = Math.min(1, (t - (a.entre || a.sort || -FONDU)) / FONDU);     // il arrive ou s'en va en fondu
      c.globalAlpha = a.sort ? 1 - u : u;
      const pose = a.images && !calme.matches ? Math.floor(t / 110) % a.images : 0, cote = i.naturalWidth / (a.images || 1);
      const saut = a.nom === parle && !calme.matches && performance.now() - depuis < 700 && Math.floor((performance.now() - depuis) / 140) % 2 ? 1 : 0;   // un petit mouvement quand on prend la parole
      c.fillStyle = 'rgba(30, 24, 50, .32)'; c.beginPath(); c.ellipse(x, sol - 1, 17, 3, 0, 0, 7); c.fill();
      c.save(); c.translate(x, sol - saut); if (a.nom !== 'Elodie') c.scale(-1, 1); c.drawImage(i, pose * cote, 0, cote, i.naturalHeight, -32, -(a.pied || 63), 64, 64); c.restore(); c.globalAlpha = 1;
    }
  }

  // Colonnes à ne jamais couper : toute la scène animée, ou les personnages posés et un peu d'air autour.
  function zone() {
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
    if (!dialogue.hidden) hautBulle = h - dialogue.offsetTop;
    const libre = d.film && !d.fixe, bulle = dialogue.hidden && !d.fixe ? 0 : hautBulle;   // scène fixe : le cadre ne bouge pas quand la bulle s'efface
    const [a, b] = zone(), bas = d.bas || H;  // bas : dernière rangée de l'image à garder visible
    const k = Math.min(Math.max(w / L, h / H), w / (b - a));
    const haut = (H + S) * k < h;            // téléphone tenu droit : l'image ne remplit plus la hauteur, on la pose au-dessus du dialogue
    const x = borner(w / 2 - (a + b) / 2 * k, w - L * k, 0);
    const manque = h - (H + S) * k, bande = haut && libre && manque > h * .2;   // vraiment étroit : la scène seule, entre deux bandes sombres
    const y = bande ? Math.max(56, (h - bulle - H * k) / 2) : haut ? (libre ? manque : Math.max(56, h - bulle - Math.max(H, bas) * k)) : borner(Math.min((h - H * k) / 2, h - bulle - 12 - bas * k), h - (H + S) * k, 0);
    toile.style.width = L * k + 'px'; toile.style.height = (H + S) * k + 'px';
    toile.style.clipPath = bande ? `inset(0 0 ${S * k}px 0)` : '';
    toile.style.transform = `translate(${Math.round(x)}px, ${Math.round(y)}px)`;
  }

  function pas(t) {
    if (!d) { tour = 0; return; }
    tour = requestAnimationFrame(pas);
    if (t < bouge) dessiner(); else if (ajouts.some(a => a.sort)) { ajouts = ajouts.filter(a => !a.sort); dessiner(); }
    if (ajouts.length && (t - depuis < 900 || ajouts.some(a => a.images))) dessiner();
    if (!f.planche || !prete(image(f.planche))) { avant = t; return; }
    reste += Math.min(100, t - avant) * (joue ? f.ips || IPS : d.film ? IPS / 2 : 7) / 1000; avant = t;
    let k = Math.floor(reste); if (!k) return;
    reste -= k;
    if (joue) { n = Math.min(f.images - 1, n + k); dessiner(); if (n === f.images - 1) finir(); return; }
    if (!d.film) { if (!calme.matches) { n = (n + k) % f.images; dessiner(); } return; }   // eau, feu, roue : la boucle repart du début
    const [a, b] = d.boucle;                 // en attente : quelques images calmes, en aller-retour
    if (a === b || calme.matches) return;
    while (k--) { if (n >= b) sens = -1; else if (n <= a) sens = 1; n += sens; }
    dessiner();
  }
  function finir() { const suivant = apres; joue = false; apres = null; if (suivant) suivant(); }
  new ResizeObserver(caler).observe(boite); new ResizeObserver(caler).observe(dialogue);

  return {
    // vrai si cette scène peut se jouer dans le décor affiché (sinon : lecteur habituel, avec ses boutons)
    peut(id) { return !!d && d.film === id && !calme.matches; },
    montrer(nouveau) {
      if (nouveau !== d) {
        toile.classList.toggle('arrive', !d || !nouveau.film || d.film !== nouveau.film);   // nouvelle image : elle se cale d'un coup, sans glisser
        const [largeur, hauteur] = nouveau.taille || [320, 180];
        d = nouveau; f = d.film ? filmDe(d.film) : { largeur, hauteur, planche: d.planche, colonnes: 4, images: 16, sol: !!d.planche };
        f = { ...f, sous: f.sol ? d.sous || 56 : Math.round(f.hauteur * .55) };   // rangées de sol sous l'image : dessinées, ou prolongées en miroir
        if (toile.width !== f.largeur || toile.height !== f.hauteur + f.sous) { toile.width = f.largeur; toile.height = f.hauteur + f.sous; }
        for (const id of d.ensuite || []) image(filmDe(id).planche);     // scènes possibles juste après : chargées d'avance
        n = d.film ? Math.max(d.boucle[0], Math.min(d.boucle[1], n)) : 0; sens = 1; ajouts = [];
      }
      decor.append(toile); caler(); dessiner();
      if (!tour) { avant = performance.now(); tour = requestAnimationFrame(pas); }
    },
    parler(nom) { parle = nom || ''; depuis = performance.now(); },
    // doux : même endroit, les nouveaux venus et ceux qui partent passent en fondu
    ajouter(liste, doux) {
      const t = performance.now(), la = n => ajouts.some(a => a.nom === n && !a.sort);
      if (doux && !calme.matches) {
        const partis = ajouts.filter(a => !a.sort && !liste.some(b => b.nom === a.nom)).map(a => ({ ...a, sort: t, entre: 0 }));
        ajouts = [...partis, ...liste.map(a => la(a.nom) ? a : { ...a, entre: t })]; bouge = t + FONDU + 60;
      } else ajouts = liste;
      dessiner(); caler();
    },
    charger(x) { image(x.image); if (x.planche) image(x.planche); if (x.film) image(filmDe(x.film).planche); for (const q of Object.values(x.poses || {})) image(q.img); },
    pret() { return !d || (prete(image(d.image)) && (!f.planche || prete(image(f.planche))) && ajouts.every(a => prete(image(a.img)))); },
    // copie de l'image affichée, à poser par-dessus la suivante puis à effacer doucement
    copie() {
      if (!d || d.film) return null;
      const k = document.createElement('canvas'); k.width = toile.width; k.height = toile.height; k.getContext('2d').drawImage(toile, 0, 0);
      k.className = 'trace'; k.style.cssText = toile.style.cssText; return k;
    },
    jouer(ensuite) { joue = true; apres = ensuite; n = d.boucle[0]; reste = 0; ajouts = []; caler(); dessiner(); },
    passer() { if (joue) { n = f.images - 1; dessiner(); finir(); } },
    arreter() { joue = false; apres = null; if (d && d.film) { n = d.boucle[0]; dessiner(); } },
    cacher() { joue = false; apres = null; d = null; n = 0; toile.remove(); },
    enCours() { return joue; }
  };
})();
