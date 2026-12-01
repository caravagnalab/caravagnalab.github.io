const paperFilters = document.querySelector('.publication-filters');
const paperSearch = document.querySelector('#paper-search');
const paperYear = document.querySelector('#paper-year');
const paperCount = document.querySelector('.paper-count');
const archivePapers = [...document.querySelectorAll('#paper-all .archive-paper')];

function filterPapers() {
  const tokens = paperSearch.value.toLowerCase().trim().split(/\s+/);
  let count = 0;
  for (const paper of archivePapers) {
    const content = `${paper.textContent} ${paper.dataset.authors}`.toLowerCase();
    paper.hidden = Boolean(paperYear.value && paper.dataset.year !== paperYear.value)
      || !tokens.every(token => content.includes(token));
    if (!paper.hidden) count++;
  }
  paperCount.textContent = `${count} ${count === 1 ? 'work' : 'works'}`;
}

paperSearch.addEventListener('input', filterPapers);
paperYear.addEventListener('change', filterPapers);
paperFilters.hidden = false;

const publicationViews = document.querySelector('.publication-views');
const viewButtons = [...publicationViews.querySelectorAll('button')];

function showPublicationView(id) {
  for (const button of viewButtons) {
    const active = button.dataset.paperView === id;
    button.setAttribute('aria-pressed', String(active));
    document.getElementById(button.dataset.paperView).hidden = !active;
  }
}

for (const button of viewButtons) {
  button.addEventListener('click', () => showPublicationView(button.dataset.paperView));
}

const linkedView = document.getElementById(location.hash.slice(1))
  ?.closest('#paper-preprints, #paper-highlights, #paper-all');
showPublicationView(linkedView?.id ?? 'paper-preprints');
publicationViews.hidden = false;

const siteHeader = document.querySelector('#quarto-header.fixed-top');
if (siteHeader) {
  const toolbar = document.querySelector('.publication-controls');
  const updateOffset = () => toolbar.style.setProperty('--publication-nav-height', `${siteHeader.offsetHeight}px`);
  updateOffset();
  new ResizeObserver(updateOffset).observe(siteHeader);
}
