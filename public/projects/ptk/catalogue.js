'use strict';

// The selector is newest first. Membership bits run from the first release forward.
const selector = document.querySelector('#editions');
const releases = [...selector.options].reverse();
const requested = new URLSearchParams(location.search).get('v');
const latest = releases.at(-1);
const selected = releases.find(option => option.value === requested) || latest;
const edition = selected.value;
const ordinal = releases.indexOf(selected);
const versionQuery = requested === edition ? '?v=' + edition : '';
const available = new Map(releases.slice(0, ordinal + 1).map(option => [option.value, option]));
const stepsMode = Boolean(window.PTK_ROWS[0].id);
// Keep existing fragments and numeric track keys while accepting either task spelling.
const stepKey = value => value.toUpperCase().replace(/^A(?=[123]_)/, '');
const stepLabel = key => /^[123]_\d+[A-Z]?$/i.test(key) ? 'A' + key.toUpperCase() : key;
const rows = window.PTK_ROWS.filter(row => row.editions[ordinal] === '1').map(row => stepsMode ? {
  id: stepKey(row.id), title: row.title, description: row.description, guide: row.guide,
  manualCheck: !row.groups.length,
  versions: row.versions.filter(v => v.startsWith('Before') || available.has(v)),
  groups: row.groups.filter(name => row.groupEditions[name][ordinal] === '1'),
} : row);
const manual = option => (option.dataset.digest ? '' : 'release-') + option.value + '.html';

selector.value = edition;
selector.addEventListener('change', () => {
  const url = new URL(location.href);
  url.hash = '';
  url.search = '?v=' + selector.value;
  selector.value = edition;
  location.href = url.href;
});

// Each catalogue is one shared HTML file, including in the offline ZIP.
// Keep every route, package link and wheel digest aligned with this edition.
function showEdition() {
  const landing = manual(selected);
  const [overview, api, steps, tests, history] = document.querySelectorAll('.tabs a');
  document.title = document.title.replace(latest.value, edition);
  document.querySelector('.brand').href = overview.href = landing;
  steps.href = 'steps.html' + versionQuery;
  tests.href = 'tests.html' + versionQuery;
  history.href = (selected.dataset.digest ? landing : 'index.html') + '#releases';
  const footer = document.querySelector('footer');
  if (selected.dataset.digest) {
    api.href = 'api-' + edition + '.html';
    for (const link of document.querySelectorAll('.indices a, footer a')) {
      link.href = link.href.replace('/' + latest.value + '/', '/' + edition + '/');
      link.textContent = link.textContent.replace(latest.value, edition);
    }
    footer.querySelector('code').textContent = selected.dataset.digest;
  } else {
    overview.textContent = 'Overview';
    api.remove();
    document.querySelector('.indices').remove();
    const [portfolio, docs] = footer.querySelectorAll('a');
    footer.replaceChildren(portfolio, ' · ', docs);
  }
  const total = Number(stepsMode ? selected.dataset.steps : selected.dataset.tests);
  const label = stepsMode ? 'tasks' : 'documented tests';
  document.querySelector('.intro small').textContent =
    'PTK ' + edition + ' \u00a0 / \u00a0 ' + total.toLocaleString('en') + ' ' + label;
}
showEdition();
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
function compareNames(left, right) {
  const a = left.toLowerCase(), b = right.toLowerCase();
  return a < b ? -1 : a > b ? 1 : 0;
}
function byFunction(a, b) {
  return compareNames(a.function, b.function) || compareNames(a.group, b.group);
}
if (!stepsMode) rows.sort(byFunction);
const groups = new Map();
for (const row of rows) groups.set(keyOf(row), (groups.get(keyOf(row)) || 0) + 1);
const keys = stepsMode ? Object.keys(tracks).filter(key => groups.has(key)) : [...groups.keys()].sort(compareNames);
group.add(new Option(stepsMode ? 'All tracks' : 'All groups', ''));
for (const key of keys) group.add(new Option((stepsMode ? tracks[key] : key) + ' (' + groups.get(key) + ')', key));
if (!stepsMode) {
  const summaries = groups.get('Infrastructure checks') || 0;
  const info = summaries ? ' The infrastructure group lists ' + summaries + ' task summaries separately.' : '';
  document.querySelector('.intro p').textContent =
    'Explore the tests documented for PTK ' + edition + '.' + info +
    ' For the outcome of a particular run, consult its test report.';
}
const functionLabel = name => name.endsWith('.sh') || !/^(?:test_|Test)/.test(name) ? name : name + '()';
const corpus = rows.map(row => (stepsMode
  ? [row.id, stepLabel(row.id), row.title, row.description, ...row.guide, ...row.groups, ...row.versions]
  : [row.group, row.title, row.description, functionLabel(row.function),
     ...(row.additionalFunctions || []).map(functionLabel)]).join(' ').toLowerCase());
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
    card.append(link(stepLabel(row.id) + '  ·  ' + tracks[row.id[0]], '#' + row.id, 'tag'));
  } else {
    card.append(element('span', row.group, 'tag'));
  }
  card.append(element('h2', row.title));
  if (!stepsMode) {
    card.append(element('code', functionLabel(row.function), 'test-function'));
    if (row.additionalFunctions?.length) {
      const details = document.createElement('details');
      const count = row.additionalFunctions.length;
      details.append(element('summary', count + ' more test function' + (count === 1 ? '' : 's')));
      for (const name of row.additionalFunctions) {
        const label = functionLabel(name);
        details.append(element('code', label, 'test-function'));
      }
      card.append(details);
    }
  }
  card.append(element('p', row.description));
  if (stepsMode) {
    for (const paragraph of row.guide) card.append(element('p', paragraph));
    const links = element('div', '', 'actions');
    for (const name of row.groups) {
      const term = row.id.startsWith('I_') ? '&q=' + encodeURIComponent(JSON.stringify(row.title)) : '';
      const path = 'tests.html' + (versionQuery ? versionQuery + '&' : '?');
      links.append(link('Tests · ' + name, path + 'group=' + encodeURIComponent(name) + term));
    }
    if (!row.groups.length) links.append(element('span', row.manualCheck
      ? 'Manual compatibility check' : 'No linked tests documented for this version.'));
    for (const v of row.versions) {
      if (v === 'Before 1.0.0') links.append(link(v, 'before-1.0.0.html'));
      else links.append(link('PTK ' + v, 'release-' + v + '.html'));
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
  const identifier = stepsMode && /^(?:A?[123]|[RI])_\d+[A-Z]?$/i.test(text);
  let hits = rows.filter((row, i) => (!group.value || group.value === keyOf(row)) &&
    (exactTitle ? row.title.toLowerCase() === text.slice(1, -1).toLowerCase() :
      version ? row.versions.includes(text.replace(/^before/i, 'Before')) :
      identifier ? row.id === stepKey(text) : terms.every(term => corpus[i].includes(term))));
  if (!stepsMode && text && !exactTitle) {
    // Surface the matching method of a multi-test command before sorting and paging.
    hits = hits.map(row => {
      if (!row.additionalFunctions) return row;
      const names = [row.function, ...row.additionalFunctions];
      const first = names.find(name => terms.every(term => functionLabel(name).toLowerCase().includes(term)));
      if (!first || first === row.function) return row;
      return {...row, function: first, additionalFunctions: names.filter(name => name !== first)};
    }).sort(byFunction);
  }
  const last = Math.max(1, Math.ceil(hits.length / pageSize));
  const target = stepsMode ? hits.findIndex(row => row.id === stepKey(location.hash.slice(1))) : -1;
  if (target >= 0) page = Math.floor(target / pageSize) + 1;
  page = Math.max(1, Math.min(last, page));
  const start = (page - 1) * pageSize;
  const view = hits.slice(start, start + pageSize);
  main.replaceChildren(...view.map(article));
  if (!view.length) main.append(element('p', 'No matches. Choose another group or clear the search.'));
  const checks = !stepsMode && !text && !group.value && groups.get('Infrastructure checks');
  document.querySelector('#count').textContent = checks
    ? (hits.length - checks).toLocaleString('en') + ' tests · ' + checks + ' task summaries'
    : hits.length.toLocaleString('en') + (hits.length === 1 ? ' match' : ' matches');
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
  url.search = versionQuery;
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
  const term = params.get('q') || '';
  query.value = stepsMode ? stepLabel(term) : term;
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
