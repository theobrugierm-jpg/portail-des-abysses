/* ========== 8. DÉMARRAGE ========== */
$('icCoin').src=icon('coin');$('icMana').src=icon('mana');$('icKey').src=icon('key');
document.querySelectorAll('#nav button img').forEach((im,i)=>im.src=icon(['home','units','summon','dungeon'][i]));
renderTop();render();
