# AGENTS.md

Small collection of `pdfknife-*` CLI tools that manipulate PDFs. Python dependency is only `pypdf`; most tools shell out to system binaries.

## Commands

```sh
uv sync                          # setup (project + dev deps)
uv run pdfknife-A5 --help        # verify an installed entry point
```

No test suite, no lint/format/typecheck config, no CI. Manual verification with the sample `in.pdf` at the repo root.

## System engine dependencies (not Python deps)

Tools `subprocess.run` external binaries; install them on the system to test:

- `gs` (ghostscript): clean, shrink, merge
- `pdfjam`: A5, margin, trim, merge, reverse, recto
- `mutool` (mupdf-tools): cut, extract
- `pdftk` / `pdfunite` (poppler): merge, reverse (alternative engines)
- `convert` (ImageMagick): recto (creates blank pages)

`find_available_engine` (`PDFknife/engine.py`) picks the first available engine and raises `RuntimeError` if none is found.

## Architecture: adding or fixing a tool

Two layers per tool — change both:

- `PDFknife/<tool>.py` — the implementation function, e.g. `def tool(filename, output=None, *, engine=...)`. Default output path via `default_output(PREFIX, filename)` from `PDFknife/_utils.py`. Pure `pypdf` tools (even, rotate, split, tearpages) have no engine parameter.
- `PDFknife/commands/<tool>.py` — argparse `main()` that calls the function. Conventions: `--version`, `-d/--debug`, positional `pdf`, optional `-o` output.

Wiring for a new tool: `[project.scripts]` entry in `pyproject.toml` (`pdfknife-<tool> = "PDFknife.commands.<tool>:main"`), export in `PDFknife/__init__.py`, entry in the README tool list, CHANGELOG entry.

## Versioning & release

- bumpver, pattern `YYYY.0M.0D.PATCH`; version lives only in `pyproject.toml`.
- Gotcha: `__version__` in `PDFknife/__init__.py` is hardcoded and NOT updated by bumpver (not in its `file_patterns`) — it drifts behind pyproject and is what every `--version` flag prints. Keep in sync manually when bumping.
- Release procedure in `RELEASE.md`: update CHANGELOG, then `uv run bumpver update --patch` (pre-bump hook runs `uv lock` + `git add uv.lock`; bumpver commits, tags and pushes), then `rm -rf dist/ && uv build && uv tool run twine upload dist/*`.

## Git

Two remotes: `origin` = `sciunto/PDFknife` (fork, push here), `upstream` = `sciunto-org/PDFknife` (canonical).
