// Vue d'une image à visiter (village ou intérieur d'un bâtiment) : zones cliquables.
const Lieu = (() => {
  const boite = document.getElementById('scene'), image = document.getElementById('sceneImage');
  let courant = null;   // adresse de l'image affichée

  // cle = clé des livres (ex. combe/maison-elodie), base = adresse complète, parent = adresse où l'on ressort
  function construire(sc, nom, cle, base) {
    const parent = base.split('/').slice(0, -1).join('/');
    image.classList.toggle('interieur', cle.includes('/')); image.classList.toggle('dehors', !!sc.dehors);
    image.style.setProperty('--ratio', sc.largeur / sc.hauteur);
    image.innerHTML = '<picture>' + (sc.animee ? `<source srcset="${echapper(sc.animee)}" type="image/webp" media="(prefers-reduced-motion: no-preference)">` : '') +
      `<img src="${echapper(sc.image)}" alt="${echapper(nom)} vu de dessus" draggable="false"></picture>` +
      sc.batiments.map(b => {
        const [x, y, w, h] = b.zone, n = livresSous(cle + '/' + b.id).length;
        return `<button class="bat${b.nomEnHaut ? ' nom-en-haut' : ''}${b.interieur || b.remonte || b.vers ? ' passage' : ''}" data-aller="${echapper(b.remonte ? parent : b.vers || base + '/' + b.id)}" style="left:${x}%;top:${y}%;width:${w}%;height:${h}%">` +
          `<span class="bat-nom">${echapper(b.nom)}${b.interieur && !cle.includes('/') ? (INTERIEURS[b.interieur].dehors ? ' 🔍' : ' 🚪') : ''}${n ? ' 📖' : ''}${filmsDe(cle + '/' + b.id).length ? ' 🎬' : ''}</span></button>`;
      }).join('');
    courant = base;
  }

  image.addEventListener('click', e => {
    const b = e.target.closest('[data-aller]');
    if (b) App.aller(b.dataset.aller);
  });

  return {
    montrer(sc, nom, cle, base, batId) {
      if (courant !== base) construire(sc, nom, cle, base);
      image.querySelectorAll('.bat').forEach(b => b.classList.toggle('choisi', b.dataset.aller === base + '/' + batId));
      boite.hidden = false;
    },
    cacher() { boite.hidden = true; }
  };
})();
