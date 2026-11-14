# Migration from the unfinished Jekyll website

## Preserved source

The complete old repository tree from commit `90a314c273c81e18c1327955a07c5aa9ca21d9bf` is preserved unchanged in `legacy/jekyll/`, including images, the compiled HTML copy, the old workflow, README and licence. Git history is retained.

The active website uses Astro Monograph. The archived Jekyll workflow is under `legacy/jekyll/.github/` and is not an active GitHub Actions workflow.

## Personal information already in the old configuration

The following values came from `legacy/jekyll/_config.yml`. They are reference material for the next content-editing pass, not an independent check of current appointments or profile ownership.

| Field | Existing value |
| --- | --- |
| Name | Andrey Nagiyev |
| Role 1 | PhD Student |
| Role 2 | University Assistant |
| Affiliation | University of Vienna |
| Affiliation link | https://www.univie.ac.at/en/ |
| Email | andrewalscher (at) gmail.com |
| GitHub | https://github.com/AndrewAlscher |
| LinkedIn | https://www.linkedin.com/in/andrey-nagiyev/ |
| Google Scholar | https://scholar.google.com/citations?user=0Xd2LjsAAAAJ |

The role labels have no dates in the old configuration and should be checked before publishing them.

## Content still requiring replacement

The new Astro YAML files retain the source template's Jane Smith demonstration content. They have not been presented as Andrey's CV.

Most other content in the old Jekyll site also remains inherited from its original author, Yaoyao Liu. This includes the prose biography, publications, news, talks, services, teaching, portrait, Illinois branding and contact address. Do not migrate that material as Andrey's achievements or personal details.

The old Google Scholar crawler uses a different Scholar ID (`Qi2PSmEAAAAJ`) and force-pushes its data branch. Its workflow and script remain together in the archive; the Astro site does not run them.

## Configuration changes from Astro Monograph

- `site` points to `https://andrewalscher.github.io`; no `base` is set.
- The Pages workflow builds pull requests as well as `main`.
- Artifact upload and production deployment require a non-pull-request event on `main`.
- Pull-request builds have read-only repository permissions.
- The root README describes this repository; the complete upstream README is in `docs/astro-monograph.md`.
