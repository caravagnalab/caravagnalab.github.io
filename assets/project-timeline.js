const timeline = document.querySelector('.grant-timeline');
const grants = [...timeline?.querySelectorAll('.grant-track') ?? []];
const details = grants.map(button => document.getElementById(button.getAttribute('aria-controls')));

function showGrant(active) {
  grants.forEach((button, index) => {
    const expanded = button === active;
    button.setAttribute('aria-expanded', String(expanded));
    details[index].hidden = !expanded;
  });
}

grants.forEach(button => button.addEventListener('click', () => {
  showGrant(button.getAttribute('aria-expanded') === 'true' ? null : button);
}));
if (timeline && grants.length) {
  showGrant(grants[0]);
  timeline.hidden = false;
}
