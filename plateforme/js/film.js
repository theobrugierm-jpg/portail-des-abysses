// Scènes animées (FILMS dans donnees/lieux.js) : lecteur par-dessus le lieu, avec pause, ralenti et relecture.
// Deux sortes de scènes : « planche » (toutes les images dans un seul WebP) ou « video » (MP4, pour les scènes longues).
function filmsDe(cle) { return Object.entries(FILMS).filter(([, f]) => f.lieu === cle); }

const Film = (() => {
  const boite = document.getElementById('film'), toile = document.getElementById('filmToile'), video = document.getElementById('filmVideo');
  const etat = document.getElementById('filmEtat');
  const jouer = document.getElementById('filmJouer'), ralenti = document.getElementById('filmRalenti'), barre = document.getElementById('filmBarre');
  const IPS = 30;                            // images par seconde, pour toutes les scènes
  const planches = {};                       // images déjà chargées
  let apres = null;                          // dans l'aventure : ce qu'on fait une fois la scène fermée
  let f = null, planche = null, pret = false, n = 0, joue = false, avant = 0, reste = 0;

  const suite = document.getElementById('filmSuite');
  const son = document.getElementById('filmSon');      // montré seulement pour une vidéo qui a une bande sonore (« son: true » dans FILMS)
  const auRalenti = () => ralenti.getAttribute('aria-pressed') === 'true';
  function dessiner() {
    if (planche) toile.getContext('2d').drawImage(planche, n % f.colonnes * f.largeur, Math.floor(n / f.colonnes) * (f.hauteur + (f.sol ? f.sous || 56 : 0)), f.largeur, f.hauteur, 0, 0, f.largeur, f.hauteur);
    barre.value = n;
    jouer.textContent = joue ? 'Pause' : n >= f.images - 1 ? 'Revoir' : 'Lire';
    suite.textContent = n >= f.images - 1 ? 'Continuer' : 'Passer';
  }
  function pas(t) {
    if (!joue) return;
    if (f.video) {                           // la vidéo avance toute seule : on suit sa position
      n = video.ended ? f.images - 1 : Math.min(f.images - 1, Math.floor(video.currentTime * IPS));
      if (video.ended) joue = false;
      dessiner();
    } else {
      reste += Math.min(100, t - avant) * IPS / 1000 * (auRalenti() ? .5 : 1); avant = t;
      const k = Math.floor(reste);
      if (k) { reste -= k; n = Math.min(f.images - 1, n + k); if (n === f.images - 1) joue = false; dessiner(); }
    }
    requestAnimationFrame(pas);
  }
  function placer(image) { n = image; if (f.video) video.currentTime = (n + .5) / IPS; }
  function lancer() {
    if (!pret || joue) return;
    if (n >= f.images - 1) placer(0);
    joue = true; reste = 0; avant = performance.now();
    if (f.video) { video.playbackRate = auRalenti() ? .5 : 1; video.play().catch(() => { if (video.paused) pause(); }); }
    dessiner(); requestAnimationFrame(pas);
  }
  function pause() { joue = false; if (f.video) video.pause(); if (pret) dessiner(); }

  jouer.addEventListener('click', () => joue ? pause() : lancer());
  ralenti.addEventListener('click', () => { ralenti.setAttribute('aria-pressed', !auRalenti()); video.playbackRate = auRalenti() ? .5 : 1; });
  son.addEventListener('click', () => { video.muted = !video.muted; son.textContent = video.muted ? 'Son : non' : 'Son : oui'; son.setAttribute('aria-pressed', !video.muted); });
  barre.addEventListener('input', () => { if (!pret) return; placer(+barre.value); pause(); });
  document.getElementById('filmFermer').addEventListener('click', () => quitter());
  suite.addEventListener('click', () => quitter());
  boite.addEventListener('click', e => { if (e.target === boite && !apres) quitter(); });
  video.addEventListener('waiting', () => { if (joue) etat.textContent = 'Chargement…'; });
  for (const signal of ['playing', 'seeked', 'pause']) video.addEventListener(signal, () => { if (pret) etat.textContent = ''; });

  function fermer() {
    joue = false; boite.hidden = true; apres = null;
    if (f && f.video) { video.onloadedmetadata = video.onerror = null; video.pause(); video.removeAttribute('src'); video.load(); }   // arrête aussi le téléchargement
  }
  function quitter() { const suivant = apres; if (suivant) { fermer(); suivant(); } else App.fermerLivre(); }

  return {
    ouvrir(id, ensuite) {
      apres = ensuite || null; suite.hidden = !apres; suite.textContent = 'Passer';
      f = FILMS[id]; planche = null; pret = false; n = 0; joue = false; video.pause();
      document.getElementById('filmTitre').textContent = f.titre;
      toile.hidden = !!f.video; video.hidden = !f.video;
      son.hidden = !f.son; video.muted = !f.son || son.getAttribute('aria-pressed') !== 'true';
      toile.width = f.largeur; toile.height = f.hauteur; (f.video ? video : toile).setAttribute('aria-label', f.description);
      barre.max = f.images - 1; barre.value = 0; jouer.textContent = 'Lire'; jouer.disabled = barre.disabled = true;
      etat.textContent = 'Chargement de la scène…'; boite.hidden = false;
      document.getElementById('filmFermer').focus();
      const film = f, ici = () => f === film && !boite.hidden;  // faux si on a fermé ou changé de scène entre-temps
      const commencer = () => {
        if (!ici()) return;
        pret = true; etat.textContent = ''; jouer.disabled = barre.disabled = false; dessiner();
        if (!matchMedia('(prefers-reduced-motion: reduce)').matches) lancer();
      };
      const rate = () => { if (ici()) etat.textContent = 'La scène n’a pas pu se charger. Ferme et réessaie.'; };
      if (f.video) {
        video.onloadedmetadata = () => { video.onloadedmetadata = null; commencer(); };   // « canplay » n'arrive pas toujours sur iPhone
        video.onerror = rate;
        video.poster = f.affiche; video.src = f.video; video.load();
        return;
      }
      const im = planches[id] = planches[id] || new Image();
      const chargee = () => { if (ici()) { planche = im; commencer(); } };
      if (im.complete && im.naturalWidth) { chargee(); return; }
      im.onload = chargee;
      im.onerror = () => { delete planches[id]; rate(); };
      im.src = f.planche;
    },
    fermer, quitter,
    ouvert() { return !boite.hidden; },
    basculer() { if (joue) pause(); else lancer(); }
  };
})();
