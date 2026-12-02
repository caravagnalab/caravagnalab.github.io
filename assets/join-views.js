const joinViews = document.querySelector('.join-views');
const joinButtons = [...joinViews.querySelectorAll('button')];

function showJoinView(id) {
  for (const button of joinButtons) {
    const active = button.getAttribute('aria-controls') === id;
    button.setAttribute('aria-pressed', String(active));
    document.getElementById(button.getAttribute('aria-controls')).hidden = !active;
  }
}

for (const button of joinButtons) {
  button.addEventListener('click', () => showJoinView(button.getAttribute('aria-controls')));
}

function showLinkedJoinView() {
  const panel = document.getElementById(location.hash.slice(1))?.closest('.join-panel');
  showJoinView(panel?.id ?? 'host-application');
}

showLinkedJoinView();
window.addEventListener('hashchange', showLinkedJoinView);
joinViews.hidden = false;
