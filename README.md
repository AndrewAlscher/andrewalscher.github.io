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
| `src/pages/projects.astro` | Standalone PTK page with a local example, public manual, installation and publication links |
| `src/pages/cv.astro` | Equal scientific and industry CV cards, with preview, open and download actions |
| `public/cv/Andrey-Alscher-CV.pdf` | Main scientific and research engineering CV |
| `public/cv/Andrey-Alscher-Industry-CV.pdf` | Alternative industry and backend engineering CV |
| `public/favicon.svg` | Browser icon |
| `public/og.svg` and `public/og.png` | Editable social card and its PNG export |

Keep YAML indentation intact. The existing theme, animations and colour palettes are retained. The [upstream guide](docs/astro-monograph.md) describes the original theme.

Publication statuses were reviewed on 28 November 2026. The ICPADS 2026 full paper is accepted and was presented in Tokyo on 24 November 2026; add its proceedings record only when the publication details are verified. Doctoral study is ongoing. University Assistant employment ran from January 2022 to February 2026 and is listed separately from ongoing doctoral research.

The Projects menu opens `/projects/`. The original `/#projects` section remains available for existing links. The standalone page uses the same contribution and paper records as the homepage. The manual button opens [the PTK reader](https://andrewalscher.github.io/projects/ptk/) directly. PyPI and TestPyPI have separate links. The files under `public/projects/ptk/` mirror [ptk_docs](https://github.com/AndrewAlscher/ptk_docs). Refresh the directory from the same verified build and run `python -I public/projects/ptk/verify_site.py` before deployment. Update public destinations under `ptk` in `src/data/projects.yaml`.

The View CV buttons open `/cv/` in a new tab. That page gives the scientific and industry CVs equal cards with matching Preview, Open PDF and Download PDF controls. Preview switches the labelled PDF viewer below the cards; the scientific version is selected initially. Both open and download links work independently of the preview and remain available without JavaScript. Their LaTeX sources are maintained in the separate `my_cv` repository: build `resume-scientific.tex` for the main PDF and `resume.tex` for the industry PDF. Replace the corresponding files in `public/cv/`, then update `cv.updated` or `cv.industry.updated` in `src/data/site.yaml`. Keep the factual dates, language levels, and publication status consistent across both CVs and the website.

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
