'use strict';

const rows = window.PTK_ROWS;
const stepsMode = Boolean(rows[0].id);
const tracks = {
  '1': 'Article 1 · Workflow execution',
  '2': 'Article 2 · Task placement',
  '3': 'Article 3 · Autoscaling',
  R: 'Refactoring',
  I: 'Infrastructure',
};
const group = document.querySelector('#group');
const query = document.querySelector('#search');
const pageSize = stepsMode ? 12 : 25;
const keyOf = row => stepsMode ? row.id[0] : row.group;
const groups = new Map();
for (const row of rows) groups.set(keyOf(row), (groups.get(keyOf(row)) || 0) + 1);
const keys = stepsMode ? Object.keys(tracks) : [...groups.keys()].sort();
group.add(new Option(stepsMode ? 'All tracks' : 'All groups', ''));
for (const key of keys) group.add(new Option((stepsMode ? tracks[key] : key) + ' (' + groups.get(key) + ')', key));
const corpus = rows.map(row => Object.values(row).flat().join(' ').toLowerCase());
const main = document.querySelector('#results');
let page = 1;

function element(tag, text, cls) {
  const node = document.createElement(tag);
  node.textContent = text;
  if (cls) node.className = cls;
  return node;
}
function link(text, href, cls) {
  const node = element('a', text, cls);
  node.href = href;
  return node;
}
function article(row) {
  const card = document.createElement('article');
  if (stepsMode) {
    card.id = row.id;
    card.append(link(row.id + '  ·  ' + tracks[row.id[0]], '#' + row.id, 'tag'));
  } else {
    card.append(element('span', row.group, 'tag'));
  }
  card.append(element('h2', row.title), element('p', row.description));
  if (stepsMode) {
    for (const paragraph of row.guide) card.append(element('p', paragraph));
    const links = element('div', '', 'actions');
    for (const name of row.groups) {
      const term = row.id.startsWith('I_') ? '&q=' + encodeURIComponent(JSON.stringify(row.title)) : '';
      links.append(link('Tests · ' + name, 'tests.html?group=' + encodeURIComponent(name) + term));
    }
    if (!row.groups.length) links.append(element('span', 'Manual compatibility check'));
    for (const v of row.versions) {
      if (v.startsWith('Before')) links.append(element('span', v));
      else links.append(link('PTK ' + v, 'index.html#what-changed-in-' + v.replaceAll('.', '')));
    }
    card.append(links);
  }
  return card;
}
function render(jump = false) {
  const text = query.value.trim();
  const terms = text.toLowerCase().split(/\s+/);
  const exactTitle = !stepsMode && /^"[^"]+"$/.test(text);
  const version = stepsMode && /^(Before )?\d+\.\d+\.\d+$/i.test(text);
  const identifier = stepsMode && /^[123RI]_\d+[A-Z]?$/i.test(text);
  const hits = rows.filter((row, i) => (!group.value || group.value === keyOf(row)) &&
    (exactTitle ? row.title.toLowerCase() === text.slice(1, -1).toLowerCase() :
      version ? row.versions.includes(text.replace(/^before/i, 'Before')) :
      identifier ? row.id === text.toUpperCase() : terms.every(term => corpus[i].includes(term))));
  const last = Math.max(1, Math.ceil(hits.length / pageSize));
  const target = stepsMode ? hits.findIndex(row => row.id === location.hash.slice(1)) : -1;
  if (target >= 0) page = Math.floor(target / pageSize) + 1;
  page = Math.max(1, Math.min(last, page));
  const start = (page - 1) * pageSize;
  const view = hits.slice(start, start + pageSize);
  main.replaceChildren(...view.map(article));
  if (!view.length) main.append(element('p', 'No matches. Choose another group or clear the search.'));
  document.querySelector('#count').textContent = hits.length.toLocaleString('en') + ' matches';
  document.querySelector('#position').textContent = 'Page ' + page + ' of ' + last;
  document.querySelector('#prev').disabled = page === 1;
  document.querySelector('#next').disabled = page === last;
  if (target >= 0) {
    const current = document.getElementById(hits[target].id);
    current.classList.add('selected');
    if (jump) current.scrollIntoView();
  } else if (jump) {
    document.querySelector('#content').scrollIntoView();
  }
}
function update(next, jump) {
  page = next;
  const url = new URL(location.href);
  url.hash = '';
  url.search = '';
  if (group.value) url.searchParams.set('group', group.value);
  if (query.value) url.searchParams.set('q', query.value);
  if (page > 1) url.searchParams.set('page', page);
  // Local files can reject query-string edits. Keep search and paging usable offline.
  if (location.protocol === 'file:') {
    if (location.hash) history.replaceState(null, '', location.href.split('#')[0]);
  } else {
    history.replaceState(null, '', url.href);
  }
  render(jump);
  if (!jump && window.scrollY > 0) window.scrollTo(0, 0);
}
function restore() {
  const params = new URLSearchParams(location.search);
  group.value = groups.has(params.get('group')) ? params.get('group') : '';
  query.value = params.get('q') || '';
  page = parseInt(params.get('page'), 10) || 1;
  render(Boolean(location.hash));
}
group.addEventListener('change', () => update(1, false));
query.addEventListener('input', () => update(1, false));
document.querySelector('#clear').addEventListener('click', () => {
  group.value = '';
  query.value = '';
  update(1, false);
  query.focus();
});
document.querySelector('#prev').addEventListener('click', () => update(page - 1, true));
document.querySelector('#next').addEventListener('click', () => update(page + 1, true));
window.addEventListener('hashchange', restore);
restore();
