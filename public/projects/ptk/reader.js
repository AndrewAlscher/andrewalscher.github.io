const search = document.querySelector('#search');
const links = [...document.querySelectorAll('aside nav a')];
const chapters = [...document.querySelectorAll('main section')];
if (document.querySelector('#versions')) {
  const contents = document.querySelector('details');
  const narrow = matchMedia('(max-width:760px)');
  const resize = () => { contents.open = !narrow.matches; };
  resize();
  narrow.addEventListener('change', resize);

  document.querySelector('#versions').addEventListener('change', event => {
    location.href = event.target.value + '.html' + location.hash;
  });
  const corpus = chapters.map(section => section.textContent.toLowerCase().replace(/\s+/g,' '));
  function filter() {
    const query = search.value.toLowerCase().trim().replace(/\s+/g,' ');
    const hits = new Set();
    chapters.forEach((section, index) => {
      section.hidden = !corpus[index].includes(query);
      if (!section.hidden) hits.add('#' + section.id);
    });
    links.forEach(link => { link.hidden = !hits.has(link.hash); });
    document.querySelectorAll('nav h2,.intro').forEach(el => { el.hidden = !!query; });
    document.querySelector('#count').textContent = query ? (hits.size ? hits.size + ' matching sections' : 'No matches. Try a shorter search.') : '';
    if (query) contents.open = true; else resize();
  }
  search.addEventListener('input', () => { filter(); window.scrollTo(0,0); });
  function focusChapter() {
    const fragment = location.hash || '#first-steps';
    const releases = fragment === '#releases' || fragment.startsWith('#what-changed-');
    const tabs = document.querySelectorAll('.tabs a');
    tabs.forEach(tab => tab.removeAttribute('aria-current'));
    tabs[releases ? tabs.length - 1 : 0].setAttribute('aria-current', 'page');
    links.forEach(link => link.classList.toggle('active', link.hash === fragment));
  }
  window.addEventListener('hashchange', focusChapter);
  focusChapter();
  document.addEventListener('click', event => {
    const link = event.target.closest('a[href^="#"]');
    if (link && !link.classList.contains('skip')) {
      search.value = '';
      filter();
      resize();
    }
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
