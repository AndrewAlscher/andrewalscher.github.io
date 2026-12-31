# Python to Kubernetes (PTK)

[**Open the manual**](https://andrewalscher.github.io/projects/ptk/) · [Task guides](https://andrewalscher.github.io/projects/ptk/steps.html) · [Test catalogue](https://andrewalscher.github.io/projects/ptk/tests.html) · [Release history](https://andrewalscher.github.io/projects/ptk/#releases) · [Interactive release charts](https://andrewalscher.github.io/projects/ptk/charts.html)

PTK turns a graph of Python tasks into a Kubernetes deployment. You can run the same tasks locally, check their dependencies and compare placement plans before allocating a cluster.

[PTK 1.49.0 release details](https://andrewalscher.github.io/projects/ptk/release-1.49.0.html) include the tasks, bug fixes, tests and available coverage measurements for this version.

## Run your first example

Use a fresh Python 3.12 or newer environment in an empty directory.

```bash
python -m pip install python-to-kubernetes-framework==1.49.0
ptk init hello
ptk check hello/tasks.py
ptk run hello/tasks.py
ptk plan hello/tasks.py --fixture
```

The first task returns 4. The second doubles it, so the local run prints **8**. The fixture uses sample machines and prices. It creates no cloud resources.

To explore a research check, run `python -m ptk.research I_438 --demo`. The demo arranges five policies in ten blocks and counts which pairs run consecutively. Its twenty distinct pairs cover all possible transitions within a block. It uses synthetic data. Run `python -m ptk.research --list` to see the installed checks.

## Verify an installation or prepare an offline machine

From a downloaded copy of this site, use [the installation tool](install_ptk.py) with Python 3.12. The first command checks the published package and the example above in a fresh environment. The second collects wheels for the current platform. Keep the printed manifest digest separately from the bundle.

```bash
python -I install_ptk.py check 1.49.0
python -I install_ptk.py bundle 1.49.0 wheelhouse --profile core
```

On a matching offline machine, copy the tool and the wheelhouse. Substitute the saved digest for `MANIFEST_SHA256` and choose a new environment directory.

```bash
python -I install_ptk.py install wheelhouse .venv --sha256 MANIFEST_SHA256
```

For a citation, use the [fixed manual edition and signed receipt](https://andrewalscher.github.io/projects/ptk-editions/1.49.0/). Verify the release key through a separate trusted channel. The downloads below are refreshed as the searchable reader evolves.

## Find a guide

| What you want to do | Where to start |
| --- | --- |
| Install PTK, check platform support or troubleshoot | [First steps](https://andrewalscher.github.io/projects/ptk/#first-steps) |
| Look up a command and review examples | [CLI reference](https://andrewalscher.github.io/projects/ptk/#ptk-command-list) |
| Find a Python signature or try a task and a retry | [Python API](https://andrewalscher.github.io/projects/ptk/api-1.49.0.html) |
| Explore published studies, citations and two interactive examples | [Research guide](https://andrewalscher.github.io/projects/ptk/research.html) |
| Review pilot readiness, trial conditions and reproducibility | [Infrastructure guides I_111–I_155](https://andrewalscher.github.io/projects/ptk/steps.html?v=1.49.0&group=I&page=10) |
| Check whether placement policies processed equivalent work and review sources of bias | [Comparison guides I_156–I_170](https://andrewalscher.github.io/projects/ptk/steps.html?v=1.49.0&group=I#I_156) |
| Try the installed research checks and inspect a sample policy order | [Trial order I_438](https://andrewalscher.github.io/projects/ptk/steps.html?v=1.49.0&group=I#I_438) |
| Browse 1357 tasks by track or search for a task ID such as `A2_145` | [Implementation guides](https://andrewalscher.github.io/projects/ptk/steps.html) |
| Search 14,533 test descriptions and the separate infrastructure task summaries | [Test catalogue](https://andrewalscher.github.io/projects/ptk/tests.html) |
| Compare statement and branch coverage from before 1.0.0 through 1.49.0 | [Python coverage](https://andrewalscher.github.io/projects/ptk/#coverage) |
| Check what changed from [before 1.0.0](https://andrewalscher.github.io/projects/ptk/before-1.0.0.html) through 1.49.0 | [Release history](https://andrewalscher.github.io/projects/ptk/#releases) |

Use the release selector in the manual to explore PTK from [1.0.0](https://andrewalscher.github.io/projects/ptk/release-1.0.0.html) onwards. Earlier editions combine the published release notes with the guides available by that release. Each release counts Python test methods, Go test functions, shell test scripts and named Terraform runs from its own source. Tests removed in later releases remain searchable in the editions that contained them. The test total excludes infrastructure task summaries.

In the [test catalogue](https://andrewalscher.github.io/projects/ptk/tests.html), select a release and a group to browse by function name. Paste a name such as `test_core_example_checks_real_workers_failure_gating_and_parent_alias` into the search box, with or without parentheses. Expand an infrastructure check to see the other tests its command runs.

**Manuals by release** &nbsp; [1.49.0](https://andrewalscher.github.io/projects/ptk/1.49.0.html) · [1.48.24](https://andrewalscher.github.io/projects/ptk/1.48.24.html) · [1.48.23](https://andrewalscher.github.io/projects/ptk/1.48.23.html) · [1.48.22](https://andrewalscher.github.io/projects/ptk/1.48.22.html) · [1.48.21](https://andrewalscher.github.io/projects/ptk/1.48.21.html) · [1.48.20](https://andrewalscher.github.io/projects/ptk/1.48.20.html) · [1.48.19](https://andrewalscher.github.io/projects/ptk/1.48.19.html) · [1.48.18](https://andrewalscher.github.io/projects/ptk/1.48.18.html) · [1.48.17](https://andrewalscher.github.io/projects/ptk/1.48.17.html) · [1.48.16](https://andrewalscher.github.io/projects/ptk/1.48.16.html) · [1.48.15](https://andrewalscher.github.io/projects/ptk/1.48.15.html) · [1.48.14](https://andrewalscher.github.io/projects/ptk/1.48.14.html) · [1.48.13](https://andrewalscher.github.io/projects/ptk/1.48.13.html) · [1.48.12](https://andrewalscher.github.io/projects/ptk/1.48.12.html) · [1.48.11](https://andrewalscher.github.io/projects/ptk/1.48.11.html) · [1.48.10](https://andrewalscher.github.io/projects/ptk/1.48.10.html) · [1.48.9](https://andrewalscher.github.io/projects/ptk/1.48.9.html) · [1.48.8](https://andrewalscher.github.io/projects/ptk/1.48.8.html) · [1.48.7](https://andrewalscher.github.io/projects/ptk/1.48.7.html) · [1.48.6](https://andrewalscher.github.io/projects/ptk/1.48.6.html) · [1.48.5](https://andrewalscher.github.io/projects/ptk/1.48.5.html) · [1.48.4](https://andrewalscher.github.io/projects/ptk/1.48.4.html) · [1.48.3](https://andrewalscher.github.io/projects/ptk/1.48.3.html) · [1.48.2](https://andrewalscher.github.io/projects/ptk/1.48.2.html) · [1.48.1](https://andrewalscher.github.io/projects/ptk/1.48.1.html) · [1.48.0](https://andrewalscher.github.io/projects/ptk/1.48.0.html) · [1.47.0](https://andrewalscher.github.io/projects/ptk/1.47.0.html) · [1.46.0](https://andrewalscher.github.io/projects/ptk/1.46.0.html) · [1.45.0](https://andrewalscher.github.io/projects/ptk/1.45.0.html) · [1.44.0](https://andrewalscher.github.io/projects/ptk/1.44.0.html) · [1.43.0](https://andrewalscher.github.io/projects/ptk/1.43.0.html) · [1.42.0](https://andrewalscher.github.io/projects/ptk/1.42.0.html) · [1.41.0](https://andrewalscher.github.io/projects/ptk/1.41.0.html) · [1.40.0](https://andrewalscher.github.io/projects/ptk/1.40.0.html) · [1.39.0](https://andrewalscher.github.io/projects/ptk/1.39.0.html) · [1.38.0](https://andrewalscher.github.io/projects/ptk/1.38.0.html) · [1.37.0](https://andrewalscher.github.io/projects/ptk/1.37.0.html) · [1.36.0](https://andrewalscher.github.io/projects/ptk/1.36.0.html) · [1.35.0](https://andrewalscher.github.io/projects/ptk/1.35.0.html) · [1.34.0](https://andrewalscher.github.io/projects/ptk/1.34.0.html) · [1.33.0](https://andrewalscher.github.io/projects/ptk/1.33.0.html) · [1.32.0](https://andrewalscher.github.io/projects/ptk/1.32.0.html) · [1.31.0](https://andrewalscher.github.io/projects/ptk/1.31.0.html) · [1.30.0](https://andrewalscher.github.io/projects/ptk/1.30.0.html) · [1.29.9](https://andrewalscher.github.io/projects/ptk/1.29.9.html) · [1.29.8](https://andrewalscher.github.io/projects/ptk/1.29.8.html) · [1.29.7](https://andrewalscher.github.io/projects/ptk/1.29.7.html) · [1.29.6](https://andrewalscher.github.io/projects/ptk/1.29.6.html) · [1.29.5](https://andrewalscher.github.io/projects/ptk/1.29.5.html) · [1.29.4](https://andrewalscher.github.io/projects/ptk/1.29.4.html) · [1.29.3](https://andrewalscher.github.io/projects/ptk/1.29.3.html) · [1.29.2](https://andrewalscher.github.io/projects/ptk/1.29.2.html) · [1.29.1](https://andrewalscher.github.io/projects/ptk/1.29.1.html) · [1.29.0](https://andrewalscher.github.io/projects/ptk/1.29.0.html)

[Project overview](https://andrewalscher.github.io/projects/) · [PyPI](https://pypi.org/project/python-to-kubernetes-framework/) · [TestPyPI](https://test.pypi.org/project/python-to-kubernetes-framework/)

## Read offline and verify consistency

Choose a printable manual or a searchable offline reader. Extract the whole ZIP, then open `START.html` for the chosen edition. Each archive includes all manuals, Python references, release details and both searchable catalogues. Search and the example previews work locally.

| PTK | Print | Read offline |
| --- | --- | --- |
| 1.49.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.49.0/ptk-1.49.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.49.0/ptk-1.49.0.zip) |
| 1.48.24 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.24/ptk-1.48.24.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.24/ptk-1.48.24.zip) |
| 1.48.23 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.23/ptk-1.48.23.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.23/ptk-1.48.23.zip) |
| 1.48.22 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.22/ptk-1.48.22.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.22/ptk-1.48.22.zip) |
| 1.48.21 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.21/ptk-1.48.21.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.21/ptk-1.48.21.zip) |
| 1.48.20 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.20/ptk-1.48.20.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.20/ptk-1.48.20.zip) |
| 1.48.19 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.19/ptk-1.48.19.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.19/ptk-1.48.19.zip) |
| 1.48.18 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.18/ptk-1.48.18.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.18/ptk-1.48.18.zip) |
| 1.48.17 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.17/ptk-1.48.17.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.17/ptk-1.48.17.zip) |
| 1.48.16 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.16/ptk-1.48.16.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.16/ptk-1.48.16.zip) |
| 1.48.15 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.15/ptk-1.48.15.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.15/ptk-1.48.15.zip) |
| 1.48.14 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.14/ptk-1.48.14.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.14/ptk-1.48.14.zip) |
| 1.48.13 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.13/ptk-1.48.13.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.13/ptk-1.48.13.zip) |
| 1.48.12 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.12/ptk-1.48.12.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.12/ptk-1.48.12.zip) |
| 1.48.11 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.11/ptk-1.48.11.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.11/ptk-1.48.11.zip) |
| 1.48.10 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.10/ptk-1.48.10.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.10/ptk-1.48.10.zip) |
| 1.48.9 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.9/ptk-1.48.9.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.9/ptk-1.48.9.zip) |
| 1.48.8 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.8/ptk-1.48.8.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.8/ptk-1.48.8.zip) |
| 1.48.7 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.7/ptk-1.48.7.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.7/ptk-1.48.7.zip) |
| 1.48.6 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.6/ptk-1.48.6.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.6/ptk-1.48.6.zip) |
| 1.48.5 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.5/ptk-1.48.5.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.5/ptk-1.48.5.zip) |
| 1.48.4 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.4/ptk-1.48.4.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.4/ptk-1.48.4.zip) |
| 1.48.3 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.3/ptk-1.48.3.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.3/ptk-1.48.3.zip) |
| 1.48.2 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.2/ptk-1.48.2.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.2/ptk-1.48.2.zip) |
| 1.48.1 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.1/ptk-1.48.1.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.1/ptk-1.48.1.zip) |
| 1.48.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.48.0/ptk-1.48.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.48.0/ptk-1.48.0.zip) |
| 1.47.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.47.0/ptk-1.47.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.47.0/ptk-1.47.0.zip) |
| 1.46.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.46.0/ptk-1.46.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.46.0/ptk-1.46.0.zip) |
| 1.45.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.45.0/ptk-1.45.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.45.0/ptk-1.45.0.zip) |
| 1.44.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.44.0/ptk-1.44.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.44.0/ptk-1.44.0.zip) |
| 1.43.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.43.0/ptk-1.43.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.43.0/ptk-1.43.0.zip) |
| 1.42.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.42.0/ptk-1.42.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.42.0/ptk-1.42.0.zip) |
| 1.41.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.41.0/ptk-1.41.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.41.0/ptk-1.41.0.zip) |
| 1.40.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.40.0/ptk-1.40.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.40.0/ptk-1.40.0.zip) |
| 1.39.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.39.0/ptk-1.39.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.39.0/ptk-1.39.0.zip) |
| 1.38.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.38.0/ptk-1.38.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.38.0/ptk-1.38.0.zip) |
| 1.37.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.37.0/ptk-1.37.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.37.0/ptk-1.37.0.zip) |
| 1.36.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.36.0/ptk-1.36.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.36.0/ptk-1.36.0.zip) |
| 1.35.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.35.0/ptk-1.35.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.35.0/ptk-1.35.0.zip) |
| 1.34.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.34.0/ptk-1.34.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.34.0/ptk-1.34.0.zip) |
| 1.33.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.33.0/ptk-1.33.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.33.0/ptk-1.33.0.zip) |
| 1.32.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.32.0/ptk-1.32.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.32.0/ptk-1.32.0.zip) |
| 1.31.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.31.0/ptk-1.31.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.31.0/ptk-1.31.0.zip) |
| 1.30.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.30.0/ptk-1.30.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.30.0/ptk-1.30.0.zip) |
| 1.29.9 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.29.9/ptk-1.29.9.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.29.9/ptk-1.29.9.zip) |
| 1.29.8 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.29.8/ptk-1.29.8.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.29.8/ptk-1.29.8.zip) |
| 1.29.7 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.29.7/ptk-1.29.7.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.29.7/ptk-1.29.7.zip) |
| 1.29.6 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.29.6/ptk-1.29.6.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.29.6/ptk-1.29.6.zip) |
| 1.29.5 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.29.5/ptk-1.29.5.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.29.5/ptk-1.29.5.zip) |
| 1.29.4 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.29.4/ptk-1.29.4.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.29.4/ptk-1.29.4.zip) |
| 1.29.3 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.29.3/ptk-1.29.3.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.29.3/ptk-1.29.3.zip) |
| 1.29.2 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.29.2/ptk-1.29.2.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.29.2/ptk-1.29.2.zip) |
| 1.29.1 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.29.1/ptk-1.29.1.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.29.1/ptk-1.29.1.zip) |
| 1.29.0 | [PDF](https://andrewalscher.github.io/projects/ptk-downloads/1.29.0/ptk-1.29.0.pdf) | [HTML ZIP](https://andrewalscher.github.io/projects/ptk-downloads/1.29.0/ptk-1.29.0.zip) |

For a download of this repository itself, open `index.html` to start with the newest manual. If your browser restricts local files, run the following command from the extracted directory, then open `http://127.0.0.1:8080/`. The server uses only the loopback address. Stop it with Ctrl+C.

```bash
python -m http.server 8080 --bind 127.0.0.1
```

The installed package also includes four chapters accessible with `ptk manual`.

Run the included [offline checks](verify_site.py) with Python 3.12 or newer.

```bash
python -I verify_site.py
```

The verifier checks the [SHA-256 manifest](https://andrewalscher.github.io/projects/ptk/SHA256SUMS), local links, chapters, version pages, release headings and catalogue records. Use a trusted copy of the manifest to check an independently downloaded copy.
