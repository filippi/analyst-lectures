// Les liens restent des fragments temporels MP4 quand le script est désactivé.
const lecteur = document.getElementById("film-emagramme");
const reperes = Array.from(document.querySelectorAll('a[id][href*="lecture.mp4#t="]'));

function allerAuPassage(lien, lecture) {
  const secondes = Number(new URL(lien.href).hash.slice(3));
  const positionner = () => {
    lecteur.currentTime = secondes;
    if (lecture) lecteur.play().catch(() => lecteur.focus());
  };
  if (lecteur.readyState >= 1) positionner();
  else lecteur.addEventListener("loadedmetadata", positionner, { once: true });
  lecteur.scrollIntoView({ block: "center" });
  if (lecture) lecteur.focus({ preventScroll: true });
}
for (const lien of reperes) {
  lien.addEventListener("click", event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button !== 0) return;
    event.preventDefault();
    history.replaceState(null, "", "#" + lien.id);
    allerAuPassage(lien, true);
  });
}
function passageDepuisAdresse() {
  const lien = reperes.find(item => "#" + item.id === location.hash);
  if (lien) allerAuPassage(lien, false);
}
window.addEventListener("hashchange", passageDepuisAdresse);
window.addEventListener("load", passageDepuisAdresse);
