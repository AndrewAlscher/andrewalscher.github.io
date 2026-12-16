# Python to Kubernetes (PTK)

[**Open the manual**](https://andrewalscher.github.io/projects/ptk/) · [Step guides](https://andrewalscher.github.io/projects/ptk/steps.html) · [Test catalogue](https://andrewalscher.github.io/projects/ptk/tests.html) · [Release history](https://andrewalscher.github.io/projects/ptk/#releases)

PTK turns a graph of Python tasks into a Kubernetes deployment. You can run the same tasks locally, check their dependencies and compare placement plans before allocating a cluster.

## Run your first example

Use a fresh Python 3.12 or newer environment in an empty directory.

```bash
python -m pip install python-to-kubernetes-framework==1.29.1
ptk init hello
ptk check hello/tasks.py
ptk run hello/tasks.py
ptk plan hello/tasks.py --fixture
```

The first task returns 4. The second doubles it, so the local run prints **8**. The fixture uses sample machines and prices. It creates no cloud resources.

## Find a guide

| What you want to do | Where to start |
| --- | --- |
| Install PTK, check platform support or troubleshoot | [First steps](https://andrewalscher.github.io/projects/ptk/#first-steps) |
| Look up a command and review examples | [CLI reference](https://andrewalscher.github.io/projects/ptk/#ptk-command-list) |
| Follow 437 steps and substeps across three articles, refactoring and infrastructure | [Implementation guides](https://andrewalscher.github.io/projects/ptk/steps.html) |
| Search 5,833 test descriptions and 15 infrastructure check summaries | [Test catalogue](https://andrewalscher.github.io/projects/ptk/tests.html) |
| Check what changed from 1.0.0 through 1.29.1 | [Release history](https://andrewalscher.github.io/projects/ptk/#releases) |

**Versioned manuals** &nbsp; [1.29.1](https://andrewalscher.github.io/projects/ptk/1.29.1.html) · [1.29.0](https://andrewalscher.github.io/projects/ptk/1.29.0.html)

[Project overview](https://andrewalscher.github.io/projects/) · [PyPI](https://pypi.org/project/python-to-kubernetes-framework/) · [TestPyPI](https://test.pypi.org/project/python-to-kubernetes-framework/)

## Read offline and verify consistency

Download the repository as a ZIP and open `index.html` after extracting it. If your browser restricts local files, run the following command from the extracted directory, then open `http://127.0.0.1:8080/`. The server uses only the loopback address. Stop it with Ctrl+C.

```bash
python -m http.server 8080 --bind 127.0.0.1
```

The installed package also includes four chapters accessible with `ptk manual`.

Run the included [offline checks](verify_site.py) with Python 3.12 or newer.

```bash
python -I verify_site.py
```

The verifier checks the [SHA-256 manifest](https://andrewalscher.github.io/projects/ptk/SHA256SUMS), local links, chapters, version pages, release headings and catalogue records. Use a trusted copy of the manifest to check an independently downloaded copy.

The private project runs a second check. It rebuilds the public pages from the PyPI wheels, reviewed guide text and test catalogue, then compares every file against this repository and the portfolio copy. An omitted step, changed release, unexpected file or stale copy fails the comparison. The public repository needs no credentials for the private project.

These pages contain public instructions and reviewed descriptions. Study data, private implementation files and unpublished measurements stay outside this repository.
