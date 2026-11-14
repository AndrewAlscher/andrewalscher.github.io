# Andrey Nagiyev — personal website

Astro Monograph starter for [andrewalscher.github.io](https://andrewalscher.github.io/).

## Current status

This branch imports the complete Astro Monograph template and configures its deployment URL. The content in `src/data/` and the preview image are still upstream demonstration content; replace them with Andrey's information before publishing this version.

The previous unfinished Jekyll website is preserved byte-for-byte in `legacy/jekyll/`. It is outside Astro's source and public directories, so it is not included in the generated website. See [migration notes](docs/migration.md) for the personal fields already present in that version.

## Edit the content

| File | Content |
| --- | --- |
| `src/data/site.yaml` | Name, page title, description, email, social links and navigation |
| `src/data/hero.yaml` | Introduction and buttons |
| `src/data/about.yaml` | Biography and highlights |
| `src/data/experience.yaml` | Employment and research experience |
| `src/data/projects.yaml` | Projects |
| `src/data/skills.yaml` | Skills |
| `src/data/education.yaml` | Education |
| `src/data/contact.yaml` | Contact text and footer |
| `public/favicon.svg` | Browser icon |
| `public/og.png` | Social sharing image |

Preserve YAML indentation when editing. The [upstream template guide](docs/astro-monograph.md) describes styling, fonts, icons and the data structure.

## Local development

Use Node.js 22.12 or later.

```bash
npm ci
npm run dev
```

Create and preview the production build:

```bash
npm run build
npm run preview
```

## GitHub Pages

The site is configured in `astro.config.mjs`:

```js
site: 'https://andrewalscher.github.io',
```

This is a GitHub user site. No repository `base` path is needed.

Before the first production deployment:

1. Replace all demonstration CV content and images.
2. In this repository, open **Settings → Pages → Build and deployment**.
3. Select **GitHub Actions** as the source.
4. Merge the reviewed import into `main`, or run **Actions → Deploy to GitHub Pages → Run workflow** on `main` after it has been merged.

Pull requests run the production build for validation. Only a push to `main`, or a manual run on `main`, can publish the website. Later commits to `main` rebuild and deploy automatically.

## Source and licences

- Astro Monograph: [theserverlessdev/astro-monograph](https://github.com/theserverlessdev/astro-monograph), commit `054169425244c2c9f40ec6de3deba3683c78b3b2`.
- Imported template: MIT licence, copyright 2026 Ankur Singh. The original notice is preserved in [LICENSE](LICENSE).
- Previous Jekyll site: preserved at `legacy/jekyll/`, including its original README and CC0 licence. Its licence remains scoped to that archived source.
- The template's Lordicon attribution is preserved.
