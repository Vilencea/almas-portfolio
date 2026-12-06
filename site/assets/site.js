// Ordinary links work without JavaScript. Preserve the anchor when changing language.
const languageLinks = document.querySelectorAll('nav.langs a');
function preserveSection() {
  for (const link of languageLinks) {
    link.hash = window.location.hash;
  }
}
preserveSection();
window.addEventListener('hashchange', preserveSection);
