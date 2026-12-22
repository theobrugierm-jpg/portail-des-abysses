// Scènes animées (FILMS dans donnees/lieux.js) : lecteur par-dessus le lieu, avec pause, ralenti et relecture.
function filmsDe(cle) { return Object.entries(FILMS).filter(([, f]) => f.lieu === cle); }

const Film = (() => {
  const boite = document.getElementById('film'), toile = document.getElementById('filmToile'), etat = document.getElementById('filmEtat');
  const jouer = document.getElementById('filmJouer'), ralenti = document.getElementById('filmRalenti'), barre = document.getElementById('filmBarre');
  const planches = {};                       // images déjà chargées
  let f = null, planche = null, n = 0, joue = false, avant = 0, reste = 0;

  function dessiner() {
    toile.getContext('2d').drawImage(planche, n % f.colonnes * f.largeur, Math.floor(n / f.colonnes) * f.hauteur, f.largeur, f.hauteur, 0, 0, f.largeur, f.hauteur);
    barre.value = n;
    jouer.textContent = joue ? 'Pause' : n >= f.images - 1 ? 'Revoir' : 'Lire';
  }
  function pas(t) {
    if (!joue) return;
    reste += Math.min(100, t - avant) * .03 * (ralenti.getAttribute('aria-pressed') === 'true' ? .5 : 1); avant = t;
    const k = Math.floor(reste);
    if (k) { reste -= k; n = Math.min(f.images - 1, n + k); if (n === f.images - 1) joue = false; dessiner(); }
    requestAnimationFrame(pas);
  }
  function lancer() {
    if (!planche || joue) return;
    if (n >= f.images - 1) n = 0;
    joue = true; reste = 0; avant = performance.now(); dessiner(); requestAnimationFrame(pas);
  }
  function pause() { joue = false; if (planche) dessiner(); }

  jouer.addEventListener('click', () => joue ? pause() : lancer());
  ralenti.addEventListener('click', () => ralenti.setAttribute('aria-pressed', ralenti.getAttribute('aria-pressed') !== 'true'));
  barre.addEventListener('input', () => { joue = false; n = +barre.value; if (planche) dessiner(); });
  document.getElementById('filmFermer').addEventListener('click', () => App.fermerLivre());
  boite.addEventListener('click', e => { if (e.target === boite) App.fermerLivre(); });

  return {
    ouvrir(id) {
      f = FILMS[id]; planche = null; n = 0; joue = false;
      document.getElementById('filmTitre').textContent = f.titre;
      toile.width = f.largeur; toile.height = f.hauteur; toile.setAttribute('aria-label', f.description);
      barre.max = f.images - 1; barre.value = 0; jouer.textContent = 'Lire'; jouer.disabled = barre.disabled = true;
      etat.textContent = 'Chargement de la scène…'; boite.hidden = false;
      document.getElementById('filmFermer').focus();
      const im = planches[id] = planches[id] || new Image(), film = f;
      const pret = () => {
        if (f !== film || boite.hidden) return;                 // fermé ou changé entre-temps
        planche = im; etat.textContent = ''; jouer.disabled = barre.disabled = false; dessiner();
        if (!matchMedia('(prefers-reduced-motion: reduce)').matches) lancer();
      };
      if (im.complete && im.naturalWidth) { pret(); return; }
      im.onload = pret;
      im.onerror = () => { delete planches[id]; if (f === film) etat.textContent = 'La scène n’a pas pu se charger. Ferme et réessaie.'; };
      im.src = f.planche;
    },
    fermer() { joue = false; boite.hidden = true; },
    ouvert() { return !boite.hidden; },
    basculer() { if (joue) pause(); else lancer(); }
  };
})();
