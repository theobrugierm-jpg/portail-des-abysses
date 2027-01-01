// Introduction du jeu : le film du continent, joué plein cadre au début de chaque nouvelle partie et revu depuis l'écran des parties (Théo, 01/01/2027).
// Entrée, Échap ou « Passer » : on saute. Espace : pause. M : son. F : plein écran. Film fabriqué par outils/intro/.
const Ouverture = (() => {
  const FILM = 'plateforme/films/introduction.mp4', AFFICHE = 'plateforme/films/introduction-affiche.webp';
  const boite = document.getElementById('ouverture'), video = document.getElementById('ouvFilm'), lire = document.getElementById('ouvLire');
  const son = document.getElementById('ouvSon'), etat = document.getElementById('ouvEtat');
  let apres = null, minuteur = 0;

  function accorder() { video.muted = !Sons.allume(); son.textContent = video.muted ? 'Son : non' : 'Son : oui'; son.setAttribute('aria-pressed', !video.muted); }
  // les boutons s'effacent quand la souris ne bouge plus
  function eveiller() { boite.classList.remove('repos'); clearTimeout(minuteur); minuteur = setTimeout(() => boite.classList.add('repos'), 2600); }
  // le navigateur peut refuser de lancer un film sonore sans clic (page ouverte par un lien direct) : un bouton apparaît alors
  function lancer() { lire.hidden = true; video.play().catch(() => { if (!boite.hidden && video.paused && !video.error) lire.hidden = false; }); }
  function basculer() { if (video.paused) lancer(); else { video.pause(); lire.textContent = '▶ Reprendre'; lire.hidden = false; } }
  function fermer() {
    if (boite.hidden) return;
    apres = null; clearTimeout(minuteur); boite.hidden = true; video.pause(); video.removeAttribute('src'); video.load();      // arrête aussi le téléchargement
  }
  function finir() { const suivant = apres; fermer(); if (suivant) suivant(); }

  video.addEventListener('ended', finir);
  video.addEventListener('error', () => { if (!boite.hidden && video.getAttribute('src')) finir(); });                         // film introuvable : la partie commence quand même
  video.addEventListener('waiting', () => { etat.textContent = 'Chargement…'; });
  for (const signal of ['playing', 'pause']) video.addEventListener(signal, () => { etat.textContent = ''; });
  for (const signal of ['pointermove', 'pointerdown', 'focusin']) boite.addEventListener(signal, eveiller);
  boite.addEventListener('click', e => {
    const b = e.target.closest('button'); e.stopPropagation();
    if (!b) return basculer();
    if (b === lire) lancer(); else if (b === son) { Sons.basculer(); accorder(); } else finir();
  });
  // en tête de file : pendant le film, aucune touche ne va à la partie ou au menu qui attend derrière
  document.addEventListener('keydown', e => {
    if (boite.hidden || e.ctrlKey || e.metaKey || e.altKey || /^[fF]$/.test(e.key)) return;
    e.stopImmediatePropagation(); eveiller();
    if (e.key === 'Tab' || e.repeat) return;
    if (e.key === 'Escape') finir();
    else if (e.key === 'Enter' && !e.target.closest('#ouverture button')) { e.preventDefault(); finir(); }
    else if (e.key === ' ' && !e.target.closest('#ouverture button')) { e.preventDefault(); basculer(); }
    else if (/^[mM]$/.test(e.key)) { Sons.basculer(); accorder(); }
  }, true);

  return {
    jouer(ensuite) {
      apres = ensuite; etat.textContent = ''; lire.textContent = '▶ Regarder l’introduction'; accorder(); boite.hidden = false; eveiller(); boite.focus({ preventScroll: true });
      video.poster = AFFICHE; video.src = FILM; video.load();
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) lire.hidden = false; else lancer();      // animations réduites : on choisit de le regarder ou non
    },
    fermer
  };
})();
