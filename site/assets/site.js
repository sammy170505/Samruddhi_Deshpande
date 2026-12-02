document.documentElement.classList.add('js');

const menu = document.querySelector('.menu-toggle');
const nav = document.querySelector('.site-nav');
function closeMenu(returnFocus = false) {
  if (!menu || !nav) return;
  nav.classList.remove('is-open');
  menu.setAttribute('aria-expanded', 'false');
  if (returnFocus) menu.focus();
}
menu?.addEventListener('click', () => {
  const expanded = menu.getAttribute('aria-expanded') !== 'true';
  menu.setAttribute('aria-expanded', String(expanded));
  nav.classList.toggle('is-open', expanded);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu?.getAttribute('aria-expanded') === 'true') closeMenu(true);
});
document.addEventListener('click', event => {
  if (!event.target.closest('.site-header')) closeMenu();
});
nav?.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
window.matchMedia('(min-width: 801px)').addEventListener('change', () => closeMenu());

const filterButtons = [...document.querySelectorAll('[data-filter]')];
const projects = [...document.querySelectorAll('[data-category]')];
const resultCount = document.getElementById('result-count');
filterButtons.forEach(button => button.addEventListener('click', () => {
  const selection = button.dataset.filter;
  filterButtons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
  let visible = 0;
  projects.forEach(project => {
    project.hidden = selection !== 'All' && project.dataset.category !== selection;
    if (!project.hidden) visible++;
  });
  resultCount.textContent = selection === 'All'
    ? `Showing all ${visible} projects.`
    : `Showing ${visible} ${selection === 'Apps' ? 'app' : selection.toLowerCase()} ${visible === 1 ? 'project' : 'projects'}.`;
}));


document.querySelector('[data-copy-email]')?.addEventListener('click', async event => {
  const button = event.currentTarget;
  const status = document.querySelector('.copy-status');
  try {
    await navigator.clipboard.writeText(button.dataset.copyEmail);
    status.textContent = 'Email address copied.';
  } catch {
    status.textContent = 'Select and copy the email address above, or use LinkedIn.';
  }
});
