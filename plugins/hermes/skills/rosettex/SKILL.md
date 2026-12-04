---
name: rosettex
description: Translate a scientific paper from its LaTeX source (a folder, an archive, an arXiv ID/link, a DOI or URL) or a born-digital PDF into another language and build the translated PDF with the paper's own layout. Use when the user asks to translate a paper/article. You translate; the rosettex CLI prepares, checks and typesets.
license: MIT
metadata:
  rosettex-version: "1.0.10"
---

# rosettex — translate a scientific paper

Hard rules:
- Never read rosettex's source code or installed package files (everything you need is here and in command results).
- Never write files outside the work directory (and the output PDF path).
- `rosettex check` is the only validator you need — never write your own scripts to check or generate translations.
- Always run the `next_argv` of the last result. If it contains a placeholder (`<code>`, `<source>` or `<candidate>`), replace <…> with the value `next_action` names; `build --out` may be changed to the path the user wants.
- Every result has `state`: `partial` = the time budget ran out at a safe point, run `next_argv` again (it continues); `ask_user` = ask the user `ask_user.question` (offer `ask_user.options`) before running `next_argv`; `error` = read `message`.
- Run one `rosettex … --json` command at a time (except `rosettex check <work> --file out/NN.txt`, which may run in parallel).

Parallel sheets (when your harness has subagents and `prepare` produced ≥ 2 sheets):
1. Main agent fills `field:` and `terms.md` first (read sheet headings/abstract).
2. Spawn one subagent per sheet with: `<work>`, its `read/NN.md` and `out/NN.txt`, `terms.md` (read-only), and the full `instructions` from `prepare`.
3. Each subagent writes only its own `out/NN.txt` (never `terms.md` or other files), checks it with `rosettex check <work> --file out/NN.txt`, and reports any new terms to the main agent.
4. Main agent then runs `rosettex check <work>` and `rosettex build <work> --out <file.pdf>` as usual.

Flow:
`rosettex fetch <source> -o <work>` (folder, archive, arXiv ID/link, DOI, URL, or local `.pdf`) → `rosettex prepare <work> --lang <code>` (PDF route: add `--pages <spec>` when the user wants only some pages) → read `read/*.md` → fill `terms.md` (`field:`, Terms, Expressions) → append `sNNNN <translation>` lines to `out/NN.txt` → `rosettex check <work>` (fix by appending lines) → `rosettex build <work> --out <file.pdf>` → if `state: "needs_repair"`, follow `diagnosis` (TeX route: append a line to `out/*.txt`, `rosettex fix <work> --file <path>` then edit `work/fix/<path>`, or edit `work/build.json`; PDF route: shorten the overflowing translations listed in `diagnosis` by appending corrected `sNNNN <translation>` lines to `out/*.txt`) and build again.

When the build is done, tell the user: where the PDF is; that <work> keeps the translation (`out/*.txt`, `terms.md`) so they can fix lines and rebuild later; and that they may delete <work> when they no longer need it (move the PDF out first if it is inside <work>). Never delete <work> yourself unless the user asks.

How to run rosettex:
`rosettex …` (installed on PATH with `uv tool install`; also accept a launcher given by the user). When rosettex MCP tools are connected, call the tool of the same name instead of the shell command.
Install and setup (reuse what the machine has, install the least):
- CLI: `uv tool install rosettex` (a plugin may start the MCP server with `uvx` instead). If uv is missing, ask the user, then install it with uv's official installer. No sudo, no pip into the system Python.
- TeX: never install TeX yourself (no apt/dnf/brew/tlmgr/MiKTeX or TeX Live installers). On first use, or when a result says TeX, a package or a font is missing, run `rosettex setup` and follow its `next_argv`: it reuses TeX already on the machine (also TinyTeX/TeX Live not on PATH), downloads only the packages it lacks, and installs a small private TeX only when none is usable. Ask the user before every download (`ask_user` gives the sizes).
- Packages for a new target language or a paper install automatically during `build` (needs network); when a build returns `partial`, run it again.
- `rosettex doctor` checks the toolchain; profiles listed as "installs on first use" need no action.
- Everything rosettex adds stays in `~/.rosettex` (or `$ROSETTEX_HOME`); nothing else on the machine is changed.

Translation loop in <work>:
1. Read sheets (read/*.md) in <work>/read/.
2. Fill <work>/terms.md: set `field:` first (from title + abstract), fill key Terms, and add any figurative/field-specific expressions you meet to Expressions.
3. Append answers (`sNNNN <translation>`) to <work>/out/NN.txt.
4. Run `rosettex check <work>` until ok, then `rosettex build <work> --out <file.pdf>`.
   (If using subagents for ≥ 2 sheets: fill `terms.md` first, give each subagent one `read/NN.md` → `out/NN.txt`, read-only `terms.md`, and these instructions; subagents may run `rosettex check <work> --file out/NN.txt`, then you run `check` and `build`.)

Translation rules:
- Placeholders (`⟦mN⟧`, `⟦rN⟧`, `⟦cN⟧`, `⟦sN⟧`, `⟦lN⟧`): keep each once; move freely. Keep `⟦bN⟧…⟦/bN⟧` ordered, nested, non-empty. Never copy `  ~ …` legends.
- Translate only what the segment says: never add notes, brackets, or remarks of your own (the answer is printed in the PDF). If a source sentence looks cut or a formula is missing, translate the text as it is.
- `sNNNN = sMMMM` lines are auto-filled; do NOT answer them.
- Corrections: append a new `sNNNN <translation>` line to `out/*.txt` (later line wins; never rewrite whole files).
- Numbers/dates: keep exact values; write them in the <lang> locale (decimal and thousands separators, date order).
- Field & meaning: decide `field:` first. Translate by meaning in that field, never word for word. Render idioms, metaphors and figurative jargon with an equivalent expression in <lang> (e.g. "the workhorse of NLP" means the dominant/main model family, not a literal draft animal); prefer the field's established terms in <lang> over calques.
- Terms & Expressions: in `terms.md`, `=` keeps a term unchanged, empty rows are ignored, and `check` enforces every filled row across both Terms and Expressions. Rows marked `seed` are defaults for ML/CS papers; after setting `field:`, change or clear (empty the translation cell) any `seed` row that does not fit this paper's field.
- Style warnings: `style` warnings flag likely breaches of the language rules; fix the real ones (append a corrected line), ignore false positives.
- PDF route (when `route: "pdf"`):
  - Formula without a placeholder: copy it verbatim (rosettex wraps it automatically).
  - Flagged placeholder `⟦mN?⟧`: drop `⟦mN?⟧` and translate it only when its preview in the `~` legend is clearly an ordinary word of the sentence; when unsure (e.g. `ETmiss`, `mmin`), keep `⟦mN⟧`.
  - Budget line (`~ p.N · ≤ M chars`): character budget for the box on page N; stay within it when possible (`check` warns if >25% over).
  - Repair diagnosis (`state: "needs_repair"`): lists overflowing segments with target character counts; shorten those translations (keep placeholders), append corrected `sNNNN <translation>` lines to `out/*.txt`, and re-run `build`.
  - `direction_change` error: the PDF route cannot change writing direction (LTR↔RTL); tell the user to translate from the paper's TeX source instead.
  - Partial pages: user wants only some pages → `prepare … --pages <spec>` (e.g. `1-3,7,10-`); other pages stay in the original language, except the rest of a paragraph that starts on a selected page.

`rosettex prepare` appends per-language style rules for the target language; follow them alongside the rules above.
