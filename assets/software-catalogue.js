const controls = document.querySelector('.tool-controls');
const query = document.querySelector('#tool-query');
const topic = document.querySelector('#tool-topic');
const list = document.querySelector('#tool-list');
const count = document.querySelector('#tool-count');
const entries = [...list.querySelectorAll('.tool-entry')];

function updateCatalogue() {
  const tokens = query.value.toLowerCase().trim().split(/\s+/);
  let visible = 0;
  for (const entry of entries) {
    const text = `${entry.textContent} ${entry.dataset.topics.replaceAll('-', ' ')}`.toLowerCase();
    entry.hidden = !tokens.every(token => text.includes(token))
      || Boolean(topic.value && !entry.dataset.topics.split(' ').includes(topic.value));
    if (!entry.hidden) visible++;
  }
  count.textContent = visible === 0 ? 'No matching tools' : `${visible} ${visible === 1 ? 'tool' : 'tools'}`;
}

query.addEventListener('input', () => updateCatalogue());
topic.addEventListener('change', () => updateCatalogue());
controls.hidden = false;

fetch('https://api.github.com/orgs/caravagnalab/repos?per_page=100&type=public')
  .then(response => response.ok ? response.json() : [])
  .then(repositories => {
    const byName = new Map(repositories.map(repo => [repo.name.toLowerCase(), repo]));
    let updated = 0;
    for (const entry of entries) {
      const repo = byName.get(entry.dataset.name);
      if (!repo) continue;
      for (const span of entry.querySelectorAll('[data-metric]')) {
        span.textContent = repo[span.dataset.metric];
      }
      updated++;
    }
    if (!updated) return;
    document.querySelector('#tool-data').textContent = updated === entries.length
      ? 'Repository activity updated from GitHub'
      : 'Repository activity from GitHub and the saved catalogue';

  })
  .catch(() => {});
