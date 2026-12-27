const search = document.querySelector('#search');
const links = [...document.querySelectorAll('aside nav a')];
const chapters = [...document.querySelectorAll('main section')];
const editions = document.querySelector('#versions');
// The pre-release history has searchable sections but no package version selector.
if (search && chapters.length) {
  const currentVersion = editions?.value;
  const api = editions?.hasAttribute('data-api');
  const overview = !editions || editions.hasAttribute('data-release');
  const contents = document.querySelector('details');
  const narrow = matchMedia('(max-width:760px)');
  const resize = () => { if (contents) contents.open = !narrow.matches; };
  resize();
  narrow.addEventListener('change', resize);

  editions?.addEventListener('change', () => {
    const option = editions.selectedOptions[0];
    const target = option.dataset.href || (api ? 'api-' : '') + option.value + '.html';
    const preserve = location.hash === '#releases' ||
      (!overview && !target.startsWith('release-') && !location.hash.startsWith('#what-changed-'));
    // Let Back restore the version of this page, not the next one.
    editions.value = currentVersion;
    location.href = target + (preserve ? location.hash : '');
  });
  const entries = api ? [...document.querySelectorAll('main article')] : chapters;
  const corpus = entries.map(entry => (entry.id + ' ' + entry.textContent).toLowerCase().replace(/\s+/g,' '));
  function filter() {
    const query = search.value.toLowerCase().trim().replace(/\s+/g,' ');
    const hits = new Set();
    const terms = api ? query.split(' ') : [query];
    let matches = 0;
    entries.forEach((entry, index) => {
      entry.hidden = !terms.every(term => corpus[index].includes(term));
      if (entry.hidden) return;
      hits.add('#' + entry.closest('section').id);
      matches++;
      const details = entry.querySelector(api ? 'details' : '.release-detail');
      if (details) details.open = Boolean(query);
    });
    if (api) {
      if (!query) hits.add('#examples');
      chapters.forEach(section => { section.hidden = !hits.has('#' + section.id); });
    }
    links.forEach(link => { link.hidden = !hits.has(link.hash); });
    document.querySelectorAll('nav h2,.intro').forEach(el => { el.hidden = !!query; });
    const label = api ? ' API result' : ' matching section';
    document.querySelector('#count').textContent = query ? (matches ? matches + label + (matches === 1 ? '' : 's') : 'No matches. Try a shorter search.') : '';
    if (query && contents) contents.open = true; else resize();
  }
  search.addEventListener('input', () => { filter(); window.scrollTo(0,0); });
  function focusChapter() {
    const fragment = location.hash || (api ? '#examples' : overview ? '' : '#first-steps');
    const releases = overview || fragment === '#releases' || fragment.startsWith('#what-changed-');
    const tabs = document.querySelectorAll('.tabs a');
    tabs.forEach(tab => tab.removeAttribute('aria-current'));
    tabs[api ? 1 : releases ? tabs.length - 1 : 0].setAttribute('aria-current', 'page');
    const current = document.getElementById(fragment.slice(1))?.closest('section');
    links.forEach(link => link.classList.toggle('active', link.hash === (current ? '#' + current.id : fragment)));
  }
  window.addEventListener('hashchange', focusChapter);
  focusChapter();
  document.addEventListener('click', event => {
    const link = event.target.closest('a[href^="#"]');
    if (link && !link.classList.contains('skip')) {
      if (!api) {
        search.value = '';
        filter();
      }
      resize();
    }
  });
}
for (const example of document.querySelectorAll('.example')) {
  const select = example.querySelector('select');
  const source = example.querySelector('code');
  const result = example.querySelector('output');
  select.addEventListener('change', () => {
    source.textContent = source.dataset.template.replace('INPUT', select.value);
    result.textContent = 'Preview · ' + select.selectedOptions[0].dataset.result;
  });
}
for (const code of document.querySelectorAll('pre code')) {
  if (code.classList.contains('language-json') || code.classList.contains('language-yaml')) code.parentElement.tabIndex = 0;
  const button = document.createElement('button');
  button.textContent = 'Copy';
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(code.textContent.trimEnd());
      button.textContent = 'Copied';
    } catch {
      const selection = getSelection();
      selection.selectAllChildren(code);
      button.textContent = 'Selected';
    }
    setTimeout(() => { button.textContent = 'Copy'; }, 1800);
  });
  code.before(button);
}
