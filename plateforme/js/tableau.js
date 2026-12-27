// Scènes animées jouées dans le décor de l'aventure, sans fenêtre : le décor montre une image de la scène
// (la bûche entière, la bûche fendue…), puis la scène part de là et le dialogue reprend sur sa dernière image.
// Sert aussi aux décors sans scène (lavoir, auberge…) : les personnages y sont posés sur le sol, à la même échelle que le lieu.
const Tableau = (() => {
  const boite = document.getElementById('aventure'), decor = document.getElementById('avDecor'), dialogue = document.getElementById('avDialogue');
  const toile = document.createElement('canvas'), c = toile.getContext('2d');
  const IPS = 30, SOUS = 56;                 // images par seconde ; rangées de sol ajoutées sous l'image, derrière le dialogue
  const images = {};
  const calme = matchMedia('(prefers-reduced-motion: reduce)');
  let d = null, f = null, n = 0, sens = 1, joue = false, apres = null, ajouts = [], parle = '', depuis = 0, avant = 0, reste = 0, tour = 0;

  function image(src) {
    if (!images[src]) { const i = images[src] = new Image(); i.onload = dessiner; i.onerror = () => { delete images[src]; if (joue && f && f.planche === src) finir(); }; i.src = src; }
    return images[src];
  }
  const prete = i => i.complete && i.naturalWidth > 0;

  function dessiner() {
    if (!d) return;
    const L = f.largeur, H = f.hauteur, vide = image(d.image), planche = f.planche && image(f.planche), grand = f.sol ? H + SOUS : H;
    if (d.suite && !prete(planche)) return;   // suite d'une autre scène : on garde sa dernière image le temps du chargement
    c.imageSmoothingEnabled = false; c.clearRect(0, 0, L, H + SOUS);
    if (prete(vide)) {
      c.drawImage(vide, 0, 0, L, grand);
      if (!f.sol) { c.save(); c.translate(0, 2 * H); c.scale(1, -1); c.drawImage(vide, 0, 0, L, H); c.restore(); }   // pas de sol dessiné dessous : on le prolonge en miroir
    }
    if (planche && prete(planche)) c.drawImage(planche, n % f.colonnes * L, Math.floor(n / f.colonnes) * grand, L, grand, 0, 0, L, grand);
    if (joue) return;
    for (const a of ajouts) {                // personnages posés dans le décor : même taille que ceux des scènes (64 pixels)
      const i = image(a.img), [x, sol] = a.place;
      if (!prete(i)) continue;
      const saut = a.nom === parle && !calme.matches && performance.now() - depuis < 700 && Math.floor((performance.now() - depuis) / 140) % 2 ? 1 : 0;   // un petit mouvement quand on prend la parole
      c.fillStyle = 'rgba(30, 24, 50, .32)'; c.beginPath(); c.ellipse(x, sol - 1, 17, 3, 0, 0, 7); c.fill();
      c.save(); c.translate(x, sol - saut); if (a.nom !== 'Elodie') c.scale(-1, 1); c.drawImage(i, -32, -(a.pied || 63), 64, 64); c.restore();
    }
  }

  // Place l'image : plein écran ; pendant un dialogue, elle remonte pour que la bulle ne cache pas l'action.
  function caler() {
    if (!d || !boite.clientWidth) return;
    const w = boite.clientWidth, h = boite.clientHeight, L = f.largeur, H = f.hauteur;
    const bulle = dialogue.hidden ? 0 : h - dialogue.offsetTop;
    const haut = w / h < 1.1;                // téléphone tenu droit : toute la largeur de la scène, au-dessus du dialogue
    const large = d.film ? L : Math.min(L, 236);   // sans scène à montrer en entier, on se rapproche des personnages
    const k = haut ? w / large : Math.max(w / L, h / H);
    const bas = d.bas || H;                  // dernière rangée de l'image à garder visible
    const y = haut ? Math.max(56, (h - bulle - H * k) / (d.film ? 2 : 1)) : (h - H * k) / 2 - Math.min(SOUS * k, Math.max(0, bulle + 12 - (h - ((h - H * k) / 2 + bas * k))));
    toile.style.width = L * k + 'px'; toile.style.height = (H + SOUS) * k + 'px';
    toile.style.clipPath = haut && d.film ? `inset(0 0 ${SOUS * k}px 0)` : '';
    toile.style.transform = `translate(${Math.round((w - L * k) / 2)}px, ${Math.round(y)}px)`;
  }

  function pas(t) {
    if (!d) { tour = 0; return; }
    tour = requestAnimationFrame(pas);
    if (ajouts.length && t - depuis < 900) dessiner();
    if (!f.planche || !prete(image(f.planche))) { avant = t; return; }
    reste += Math.min(100, t - avant) * (joue ? IPS : d.film ? IPS / 2 : 7) / 1000; avant = t;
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
        // fondu seulement quand on arrive d'ailleurs : au sein d'une même scène, l'image s'enchaîne sans coupure
        toile.classList.toggle('arrive', !nouveau.suite && (!d || !d.film || d.film !== nouveau.film));
        const [largeur, hauteur] = nouveau.taille || [320, 180];
        d = nouveau; f = d.film ? FILMS[d.film] : { largeur, hauteur, planche: d.planche, colonnes: 4, images: 16, sol: !!d.planche }; if (toile.width !== f.largeur || toile.height !== f.hauteur + SOUS) { toile.width = f.largeur; toile.height = f.hauteur + SOUS; }
        for (const id of d.ensuite || []) image(FILMS[id].planche);     // scènes possibles juste après : chargées d'avance
        n = d.film ? Math.max(d.boucle[0], Math.min(d.boucle[1], n)) : 0; sens = 1; ajouts = [];
      }
      decor.append(toile); caler(); dessiner();
      if (!tour) { avant = performance.now(); tour = requestAnimationFrame(pas); }
    },
    parler(nom) { parle = nom || ''; depuis = performance.now(); },
    ajouter(liste) { ajouts = liste; dessiner(); caler(); },
    jouer(ensuite) { joue = true; apres = ensuite; n = d.boucle[0]; reste = 0; ajouts = []; caler(); dessiner(); },
    passer() { if (joue) { n = f.images - 1; dessiner(); finir(); } },
    arreter() { joue = false; apres = null; if (d && d.film) { n = d.boucle[0]; dessiner(); } },
    cacher() { joue = false; apres = null; d = null; n = 0; toile.remove(); },
    enCours() { return joue; }
  };
})();
