const peopleDirectory = document.querySelector('.people-directory');
const profileDialog = document.querySelector('.people-dialog');
const profileContent = profileDialog.querySelector('.people-dialog-content');
let profileTrigger;

peopleDirectory.addEventListener('click', event => {
  const button = event.target.closest('.people-trigger');
  if (!button) return;
  const profile = button.closest('.people-profile').querySelector('template');
  profileContent.replaceChildren(profile.content.cloneNode(true));
  profileTrigger = button;
  profileDialog.showModal();
  profileDialog.scrollTop = 0;
});

profileDialog.addEventListener('close', () => profileTrigger?.focus());
