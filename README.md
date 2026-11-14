# Andrey Alscher — personal website

Source for [andrewalscher.github.io](https://andrewalscher.github.io/), built with Astro Monograph.
Research publications use the author name Andrey Nagiyev.

## Content

The site presents doctoral research in cloud and distributed systems, PTK, earlier backend engineering experience, teaching, education, and selected publications.

| File | Content |
| --- | --- |
| `src/data/site.yaml` | Name, metadata, email, social profiles and navigation |
| `src/data/hero.yaml` | Introduction and buttons |
| `src/data/about.yaml` | Biography and highlights |
| `src/data/experience.yaml` | Research, teaching and employment |
| `src/data/projects.yaml` | PTK and its research contributions |
| `src/data/publications.yaml` | Selected publications, status and verified links |
| `src/data/skills.yaml` | Technical skills, research and teaching skills, and spoken languages |
| `src/data/education.yaml` | Education entries, grades, scholarships and study-related technologies; `completed: false` marks ongoing study |
| `src/data/contact.yaml` | Contact invitation and footer |
| `src/pages/cv.astro` | CV preview page with open and download actions |
| `public/cv/Andrey-Alscher-CV.pdf` | CV PDF served unchanged from the supplied file |
| `public/favicon.svg` | Browser icon |
| `public/og.svg` and `public/og.png` | Editable social card and its PNG export |

Keep YAML indentation intact. The existing theme, animations and colour palettes are retained. The [upstream guide](docs/astro-monograph.md) describes the original theme.

Publication statuses were checked on 14 November 2026. The ICPADS 2026 full paper is accepted; update its entry when a proceedings record is available. Doctoral study is listed as ongoing. Confirm the University Assistant employment end date before merging the content review; the draft preserves the latest supplied LinkedIn date range.

The View CV buttons open `/cv/` in a new tab. That page embeds the PDF and provides direct open and download links for browsers without inline PDF viewing. Replace `public/cv/Andrey-Alscher-CV.pdf` to update the download, then update `cv.updated` in `src/data/site.yaml`. The current PDF is the supplied 14 November 2026 version; it still omits German B1 and lists June 2026 as the expected PhD end date. The website uses the newly supplied German B1 level and retains ongoing doctoral status pending confirmation of degree completion.

The previous Jekyll site remains in `legacy/jekyll/` as an archive. It is outside Astro's source and public directories and is not deployed. Its inherited sample biography and publications are not a source for current personal content.

## Local development

Use Node.js 22.23.4 or newer in a supported even-numbered release line.

```bash
npm ci
npm run dev
```

Build and preview:

```bash
npm run build
npm run preview
```

## Deployment

The configured site URL is `https://andrewalscher.github.io`; this user-site repository needs no `base` path.

Set **Settings → Pages → Source → GitHub Actions**. Pull requests build for validation. A push to `main`, or a manual workflow run on `main`, deploys the generated site. Keep `package.json` and `package-lock.json` in the repository.

## Sources and licences

- Astro Monograph: [theserverlessdev/astro-monograph](https://github.com/theserverlessdev/astro-monograph), imported from commit `054169425244c2c9f40ec6de3deba3683c78b3b2`.
- Original theme: MIT licence, copyright 2026 Ankur Singh. The original notice remains in [LICENSE](LICENSE).
- The Lordicon attribution is preserved.
- The previous Jekyll source retains its own README and CC0 licence in `legacy/jekyll/`.
