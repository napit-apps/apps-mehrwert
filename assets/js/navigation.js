// Native details remain functional without JavaScript.
document.addEventListener('keydown', (event) => {
  if (event.key !== 'Escape') return;
  const open = [...document.querySelectorAll('header details[open]')];
  const active = open.reverse().find((item) => item.contains(document.activeElement));
  if (active) {
    active.open = false;
    active.querySelector('summary').focus();
  }
});
document.addEventListener('click', (event) => {
  document.querySelectorAll('header details[open]').forEach((item) => {
    if (!item.contains(event.target)) item.open = false;
  });
});
