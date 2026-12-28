// Plein écran : boutons [data-plein] (menu, barre du haut, aventure) et touche F.
// Ouvrir une partie passe en plein écran tout seul, sauf si on en est sorti la dernière fois : le choix est gardé sur l'appareil.
const PleinEcran = (() => {
  const CLE = 'varennes.plein', page = document.documentElement;
  const demander = page.requestFullscreen || page.webkitRequestFullscreen, sortir = document.exitFullscreen || document.webkitExitFullscreen;   // webkit : Safari plus ancien
  const possible = !!demander && (document.fullscreenEnabled || document.webkitFullscreenEnabled);
  const actif = () => !!(document.fullscreenElement || document.webkitFullscreenElement);
  let voulu = true;
  try { voulu = localStorage.getItem(CLE) !== 'non'; } catch (e) { /* réglage non gardé */ }

  function retenir(oui) { voulu = oui; try { localStorage.setItem(CLE, oui ? 'oui' : 'non'); } catch (e) { /* tant pis */ } }
  // le navigateur ne l'accepte que juste après un clic ou une touche ; s'il refuse, on continue dans la fenêtre
  function entrer() { const r = demander.call(page); if (r) r.catch(() => {}); }
  function basculer() { if (actif()) sortir.call(document); else entrer(); }
  function montrer() {
    for (const b of document.querySelectorAll('[data-plein]')) {
      b.hidden = !possible; b.textContent = actif() ? 'Quitter le plein écran' : 'Plein écran';
    }
  }
  function change() { montrer(); if (document.visibilityState === 'visible') retenir(actif()); }

  if (possible) {
    document.addEventListener('fullscreenchange', change);
    if (!page.requestFullscreen) document.addEventListener('webkitfullscreenchange', change);
    document.addEventListener('click', e => {
      const b = e.target.closest('[data-plein]');
      if (b) { b.blur(); basculer(); return; }      // sans blur, la barre d'espace rappuierait sur le bouton au lieu de lire la suite
      if (e.target.closest('a[href^="#/aventure/"]') && voulu && !actif() && !e.ctrlKey && !e.metaKey && !e.shiftKey) entrer();
    });
    document.addEventListener('keydown', e => {
      if ((e.key === 'f' || e.key === 'F') && !e.repeat && !e.ctrlKey && !e.metaKey && !e.altKey && !e.target.closest('input, textarea')) basculer();
    });
  }
  montrer();
})();
