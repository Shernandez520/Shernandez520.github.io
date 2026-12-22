'use strict';
const filters = document.querySelector('.filters');
const cards = [...document.querySelectorAll('.project-card')];
const filterButtons = [...document.querySelectorAll('[data-filter]')];
function applyFilter(filter) {
  let count = 0;
  for (const card of cards) {
    card.hidden = filter !== 'all' && !card.dataset.category.split(' ').includes(filter);
    if (!card.hidden) count++;
  }
  for (const item of filterButtons) item.setAttribute('aria-pressed', String(item.dataset.filter === filter));
  document.getElementById('filter-status').textContent = count + (count === 1 ? ' project shown' : ' projects shown');
}
if (filters) {
  filters.hidden = false;
  filters.addEventListener('click', (event) => {
    const button = event.target.closest('button[data-filter]');
    if (button) applyFilter(button.dataset.filter);
  });
}
function revealProject() {
  const card = cards.find(item => '#' + item.id === window.location.hash);
  if (!card) return;
  // Recruiter links must work even when a previous filter would hide the project.
  if (card.hidden) applyFilter('all');
  const details = card.querySelector('details');
  if (details) details.open = true;
  window.requestAnimationFrame(() => card.scrollIntoView({block: 'start'}));
}
const links = [...document.querySelectorAll('.nav-link')];
const sections = links.map(link => document.querySelector(link.getAttribute('href'))).filter(Boolean);
function setCurrent(id) {
  for (const link of links) {
    if (link.hash === '#' + id) {
      link.setAttribute('aria-current', 'location');
      document.getElementById('current-section').textContent = link.lastChild.textContent.trim();
    } else link.removeAttribute('aria-current');
  }
}
for (const link of links) link.addEventListener('click', () => setCurrent(link.hash.slice(1)));
let scheduled = false;
function updateSection() {
  scheduled = false;
  const sidebar = document.querySelector('.sidebar');
  const offset = window.innerWidth <= 850 && sidebar ? sidebar.getBoundingClientRect().height + 34 : 80;
  let current = sections[0];
  for (const section of sections) if (section.getBoundingClientRect().top <= offset) current = section;
  if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 3) current = sections[sections.length - 1];
  if (current) setCurrent(current.id);
}
window.addEventListener('scroll', () => {
  if (!scheduled) { scheduled = true; window.requestAnimationFrame(updateSection); }
}, {passive: true});
window.addEventListener('resize', updateSection);
window.addEventListener('hashchange', () => { revealProject(); updateSection(); });
revealProject();
updateSection();
