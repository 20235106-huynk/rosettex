# Changelog

## 1.0.10 — 2026-12-04
- Docs, skill, plugin and MCP descriptions mention DOI/URL input and --pages.
- README translations (19 languages) cover DOI/URL input, Europe PMC full text, `--pages` and the new limits.
- CI and release workflows use the Node 24 versions of their GitHub Actions.

## 1.0.9 — 2026-12-04
- `rosettex fetch` now accepts DOIs (resolved via OpenAlex with Crossref fallback, preferring arXiv TeX source when available) and `http(s)://` URLs (PDFs, source archives, or article pages with `citation_pdf_url`).
- `rosettex fetch` `next_action` for `no_open_access`, `blocked`, and `not_a_file` now instructs the agent to look for an open copy or direct link first before asking the user.
- PDF route: best-effort JATS XML download (Europe PMC by DOI, or `citation_xml_url` when already fetched) and optional mismatch-guarded layout refinement in `rosettex prepare`.
- Clarify `--pages <spec>` in the skill `Flow:` line and add a rule in the skill and `prepare` instructions forbidding added notes, brackets, or remarks in translations.
- PDF route: add `--pages <spec>` (e.g. `1-3,7,10-`) to `rosettex prepare` (and the `prepare` MCP tool) to translate only selected pages while leaving unselected pages unchanged in the output PDF.

## 1.0.8 — 2026-12-04
- Disable hyphenation for embedded Latin runs across all non-Latin-script TeX targets (LuaLaTeX `babel` `onchar=ids`/`kana` and XeLaTeX `xeCJK`/`polyglossia`/plain paths), and emit `\babelhyphenation` exceptions for single-word kept terms from `terms.md` on Latin/Cyrillic/Greek TeX targets.
- PDF route: wrap Indic two-part split vowel signs in `/ActualText` (and flatten nested `/ActualText` spans in `rxfit.lua`) so copy/search preserves Bengali, Kannada, and Tamil split vowels across both PDFium and Poppler.
- PDF route: prevent line-end hyphenation of kept Latin terms (`terms.md` `=`/identity rows for Latin/Cyrillic targets, all Latin runs for non-Latin targets, and link texts).
- PDF route: deduplicate inline-math `/Form` XObject `/Resources` and `/Group` dictionaries in `merge.py` to avoid PDF size bloat on math-heavy papers.
- PDF route: tighten leading slightly (down to 0.85×, floor 1.05× font size) within available box height in `rxfit.lua` before shrinking font size.
- PDF route: classify standalone `"Keywords"` headings (including footnote markers such as `"Keywords 1"`) as translatable `heading` blocks instead of `front_matter`.
- Skip writing `translations.json` on `rosettex check --file`, and document parallel subagent sheet translation in the skill and `prepare` instructions.
- Move per-language `Preferred terms` rules from `style` into structured `terms` lists across 19 languages, generate the prompt rule from `terms`, and pre-seed matching rows in `terms.md`.
- Add data-driven per-language style lint warnings (`style`) to `rosettex check` via optional `lint` rules in `data/langs/*.json` (71 rules across 19 languages).

## 1.0.7 — 2026-12-03
- Rewrite the per-language style rules for all 19 languages (18–24 rules each, from national terminology bodies, language academies and journal style guides): register and tense, avoiding English calques, terminology policy with preferred terms, false friends, punctuation, numbers and units, cross-references and citations, acronyms, headings, and script-specific issues.
- The skill now tells the agent to report, after a successful build, where the PDF is and that the work folder keeps the translation for later fixes and can be deleted when no longer needed.

## 1.0.6 — 2026-12-03
- Disable hyphenation on the embedded `english` babel locale (`hyphenrules=nohyphenation`) for LuaLaTeX RTL targets so Latin words inside Arabic-script paragraphs never break across lines with a hyphen.
- Append per-language academic style rules from optional `style` entries in `data/langs/*.json` (19 languages populated) to `prepare` instructions, and make the generic Numbers/dates prompt bullet language-neutral.
- Emit `\setlocalecaption` (and polyglossia caption overrides) from optional `captions` in `data/langs/*.json`, filling in missing babel locale captions for Gujarati (`gu`), Tamil (`ta`), Nepali (`ne`), Maithili (`mai`), Sanskrit (`sa`), and Sindhi (`sd`) so captions like `\figurename` do not render as `?figurename?`.
- Drop `layout=sectioning` from LuaLaTeX RTL `babel` options so 1-argument `\section` wrappers (such as `iccv.sty`/`cvpr.sty`) do not consume `[` and duplicate headings.
- Switch author `tabular` blocks inside `\maketitle` to LTR (`english`) and isolate `\@textsuperscript` contents in `\babelsublr` for LuaLaTeX RTL builds so trailing author marks do not jump across the line or reverse order.
- Isolate `\texttt` (outside math mode) in `\babelsublr` for LuaLaTeX RTL builds so leading braces and punctuation in emails and code do not mirror or move to the wrong end.
- Fix stretched word-break gaps in Thai and Myanmar builds (LuaLaTeX `intraspace=0 0 0` for Thai, zero-stretch ZWSP `\hskip0pt`, XeLaTeX `\XeTeXlinebreakskip=0pt`, soft ragged-right `\rightskip=0pt plus 2em` for dictionary/ZWSP scripts, and Burmese babel captions).

## 1.0.5 — 2026-12-03
- Catch `UnpackError` in `scripts/roundtrip_gate.py` so inputs without TeX source are reported as skipped instead of crashing the gate.
- Stop the engine ladder from falling back to lower-priority engines when a build fails only on missing input/figure files that are absent from the source tree and already fail the same-engine baseline.
- Fix RTL builds on custom classes such as `sig-alternate`: unwrap `hyperref`'s `\maketitle` before loading `polyglossia`/`bidi` (avoiding `\HyOrg@maketitle` infinite recursion) and pass `numerals=western` for Arabic-script `polyglossia` so `\@arabic` stays `\edef`-safe; replace `\let\thepage\relax` with an expandable empty `\thepage` for LuaLaTeX RTL `babel` (avoiding `\babelsublr{\thepage}` recursion at shipout); wrap `rosettex-fallback.sty`'s `\directlua` body in `\unexpanded{...}`; and rewrite Type 1 `\newfont` declarations to NFSS switches alongside raw `\font`.
- Fix `rosettex fetch` on inputs without TeX source (empty folder/archive or no `\documentclass`): return `no_tex_source` (suggesting the PDF route when a PDF is present) instead of `ambiguous_main` with an empty `ask_user.options` list.
- Track `nullfont` missing-character warnings separately from real missing glyphs in `postcheck` (failing only on regressions above the baseline, or warning when no baseline is available) and stop `diagnose` from blaming unrelated translated segments or suggesting fonts for `nullfont` warnings.
- Rewrite TeX primitive `\uppercase{...}` to `\MakeUppercase{...}` in the `compat` build shim (skipping `\uccode` active-character tricks) so legacy classes like `sig-alternate` do not corrupt multi-byte UTF-8 headings under pdfTeX.

## 1.0.4 — 2026-12-03
- Distribution is the GitHub repository and PyPI only: dropped the MCP Registry entry (`server.json` and its release job), the slim `plugins/antigravity` package (install the Antigravity plugin from the repository root), and marketplace-only manifest fields.
- Capture TeX engine stdout/stderr in `build.driver` so on-demand package installs detect missing TFM fonts even when LuaTeX aborts (`SIGABRT` in `do_vf`) before flushing `.log` or `xdvipdfmx` reports `Unable to find TFM file` on stderr, and surface signal exits as build errors.
- Fix on-demand package installs mid-build: clean stale TeX auxiliary files (`*.aux`, `.toc`/`.lof`/`.lot`/`.out`/`.nav`/`.snm`/`.bcf`/`.run.xml`, preserving sources and `.bbl`) before rerunning after an install, exclude install duration from the engine pass-loop timeout (and track install progress across `BudgetStop` resumes), and register Type 1 `.map` files from overlay installs via `updmap-user` inside `$ROSETTEX_HOME/texmf-config`/`texmf-var`.
- Minimal private TeX (`rosettex setup --tex private` / auto fallback): switches new installs from full TinyTeX + 13 collections (~925 MB download, ~2 GB disk) to TinyTeX-1 (`v2026.11`, supporting Linux x86_64, Linux arm64, Linux musl x86_64, macOS, and Windows zip) plus a 16-package base closure (~105 MB total download, ~347 MB on disk). Existing completed private installs stay complete without re-downloading.
- On-demand package installs (`rosettex build`) now batch all missing files found in a pass into a single `tlmgr install` / `texpkg` call and raise the per-build cap from 5 to 30 packages. `rosettex doctor` reports `installs_on_first_use` for private installs using the local cached tlpdb. Overlay installer (`texpkg`) now refuses entries missing a SHA-512 checksum and surfaces `mktexlsr` errors.
- Reset global `\defaultfontfeatures` (and `\defaultjfontfeatures`) before rosettex's font declarations so paper packages that leave defaults set (e.g. `XCharter` setting `Extension=.otf`) cannot break Noto/script font loading, and accept LuaTeX's `("HEX)` missing-character format without crashing on unparsed characters in `diagnose` and glyph fallback detection.
- `rosettex setup` discovers existing TeX installations (including off-PATH TinyTeX and TeX Live trees) and tops up only the missing TeX Live packages into `$ROSETTEX_HOME/texmf` via `TEXMFAUXTREES` (with `TEXMFVAR` redirected into `$ROSETTEX_HOME/texmf-var`), without modifying the reused TeX tree. Missing packages and fonts (including luaotfload/fontspec font errors) also install on demand into the overlay during `rosettex build`.
- `rosettex doctor` reports `ok` when the base (`latin` profile + core packages/fonts including `Tempora-Regular.otf` and `Arimo-Regular.ttf`) is ready, and annotates other failing profiles with `missing` files and `installs_on_first_use` (`{packages, mb}`).
- `rosettex setup` now defaults to `--tex auto`: reuses a working system TeX Live (checked with `doctor`) without asking, and asks before downloading the private TinyTeX when no TeX or an incomplete system TeX is found (`--tex private` forces the private install; failing `--tex system` no longer loops).
- `rosettex doctor` checks the TeX Live font files loaded by rosettex's preambles (`NotoSerif-Regular.ttf`, `NotoSans-Regular.ttf`, `NotoSansMono-Regular.ttf`, `cmunrm.otf`) and includes the `(fontspec)` missing-font detail in profile errors.
- Preflight in `prepare` (reports `toolchain.ready: false` and mentions `rosettex setup`) and `build` (fails with `missing_tex` / `toolchain_not_ready` and `next_argv: ["rosettex", "setup"]` instead of `needs_repair`); system-TeX `missing_package` build failures route to `rosettex setup --tex private` instead of suggesting `tlmgr`.
- `rosettex --version` prints the installed version and exits 0.
- `rosettex install-skill`: report skipped version-mismatched paths in `next_action` with `--force`, and remove empty parent `skills` directories on `--remove`.
- README: clarify Quick Install slash-command fallback, Antigravity slim package URL, Auggie `/plugins` enablement, goose MCP config, and uninstall cleanup.

## 1.0.3 — 2026-11-28
- `rosettex mcp` runs the MCP server (same as `rosettex-mcp`); plugin manifests and the MCP Registry entry now start it
  from PyPI (`uvx rosettex==<version> mcp`) instead of a git checkout.
- Slim `plugins/antigravity` package that passes `agy plugin validate --strict`; plugin logo.
- Releases also publish to the official MCP Registry.

## 1.0.2 — 2026-11-28
- Fix: the MCP tools without positional arguments (`guide`, `doctor`, `setup`) failed with
  "unrecognized arguments: --". CI now calls them through the MCP server.

## 1.0.1 — 2026-11-28
- Fix: the 1.0.0 package missed the `rosettex.build` subpackage (the MCP server and CLI failed to start). Releases now
  check that the built wheel imports every module.
- Plugin manifests for every harness at the repo root (Claude Code, Codex, Copilot/Cursor/VS Code, Antigravity, Gemini
  CLI, Hermes), MCP tool annotations, MCP protocol 2025-11-25.

## 1.0.0 — 2026-11-27
Complete redesign (replaces the 0.x MinerU-based tool): input is the paper's TeX source or a born-digital PDF.
- TeX route: fetch from a folder, archive or arXiv, segment the source into question sheets, check translations
  (placeholders, numbers, terms, untranslated text), rebuild with LuaLaTeX, agent repair loop.
- PDF route for born-digital PDFs: keeps the original pages, strips and replaces the translated text in its boxes,
  inline formulas as vector snippets, links relocated, per-segment character budgets, agent repair rounds for
  overflowing text, formulas missed by detection corrected from the agent's verbatim copies.
- Bundled fonts for non-Latin scripts (Noto, Vazirmatn for Arabic/Persian/Urdu); copy/search-friendly output for
  Indic and Thai scripts.
- CLI with `--json` envelopes, MCP server (`rosettex-mcp`), skill and plugin bundles for Claude Code, Gemini CLI and
  Antigravity.
