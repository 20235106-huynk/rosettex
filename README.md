<div align="center">

# rosettex

<p><b>English</b> · <a href="i18n/README.vi.md">Tiếng Việt</a> · <a href="i18n/README.fr.md">Français</a> · <a href="i18n/README.ru.md">Русский</a> · <a href="i18n/README.zh-Hans.md">简体中文</a> · <a href="i18n/README.zh-Hant.md">繁體中文</a> · <a href="i18n/README.ja.md">日本語</a> · <a href="i18n/README.ko.md">한국어</a> · <a href="i18n/README.ar.md">العربية</a> · <a href="i18n/README.fa.md">فارسی</a> · <a href="i18n/README.ur.md">اردو</a> · <a href="i18n/README.hi.md">हिन्दी</a> · <a href="i18n/README.bn.md">বাংলা</a> · <a href="i18n/README.gu.md">ગુજરાતી</a> · <a href="i18n/README.kn.md">ಕನ್ನಡ</a> · <a href="i18n/README.ta.md">தமிழ்</a> · <a href="i18n/README.te.md">తెలుగు</a> · <a href="i18n/README.th.md">ไทย</a> · <a href="i18n/README.my.md">မြန်မာ</a> · <a href="i18n/README.am.md">አማርኛ</a></p>

**Translate a scientific paper into another language and get back a PDF that still looks like the original.**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-vi.png" alt="Page 1 of a paper in English (left) and the same page translated into Vietnamese by rosettex (right)" width="900">

<sub>Left: the original paper. Right: the Vietnamese version made with rosettex from its TeX source. Same layout, same figure, formulas and citations kept. Paper: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0).</sub>

</div>

## What it is

rosettex is a tool for AI coding agents (Claude Code, Codex, Copilot, Gemini CLI, Antigravity and others). You give
your agent a paper, as TeX source, an arXiv ID, a DOI, a link or a PDF, and say which language you want. The agent
does the translating; rosettex does everything around it:

- it splits the paper into small numbered sheets and replaces formulas, citations, references and links with
  placeholders, so the agent only sees prose;
- it tells the agent how to write in the target language: register, punctuation and spacing, how to handle
  technical terms, names and numbers, following published style guides for that language;
- it checks every translated line before anything is built: placeholders kept, numbers unchanged, glossary terms
  respected, nothing left untranslated, nothing much longer than the original;
- it builds the PDF in the paper's own layout and tells the agent exactly which lines to shorten if the text does not
  fit.

Formulas, citations and links in the result are the real thing, not pictures: you can select, copy and click them.

## Two ways in

| | TeX source | PDF |
|---|---|---|
| **Input** | a folder, an archive, an arXiv ID or link, a DOI, or a source URL | a PDF with a text layer (local `.pdf`, DOI, direct PDF URL, or arXiv paper without source) |
| **Output** | the paper compiled again in the target language, with its own class and packages | the original pages, with the translated text written into the same boxes |
| **Use it when** | the source is available, and always for a change of writing direction (English to Arabic, for example) | there is no source |

rosettex picks the route itself: `rosettex fetch` accepts an arXiv paper, a DOI or a URL and uses the TeX source when
available, falling back to the PDF otherwise. When a DOI resolves to a PDF, `fetch` also checks Europe PMC for the
paper's full text so `prepare` can split paragraphs, headings and inline formulas more cleanly. On the PDF route,
`rosettex prepare --pages 1-3,7` translates only those pages and leaves the rest in the original language.

## Quick start

Send this to your coding agent:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

Everything goes into your home folder, and the agent asks you before downloading anything. Then ask for a paper, for
example: *"Translate arXiv 1512.03385 into Simplified Chinese and save it as ~/papers/resnet.zh.pdf."*

The agent fetches the paper, sets up a glossary for the field, translates sheet by sheet, fixes whatever `check`
complains about, builds the PDF, shortens the lines `build` asks it to, and tells you where the file is.

## How it works

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

The same steps by hand:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

Every command accepts `--json` and tells the agent what to run next, so a translation can be stopped and picked up
again at any point.

## Connect your agent

The repository root is a plugin: one skill and one MCP server. The MCP server is started with `uvx` from the release
on PyPI, so [uv](https://docs.astral.sh/uv/) has to be on your PATH. The first time it needs TeX, rosettex sets it up
(see [TeX](#tex) below).

### Install as a plugin

| Harness | Command |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`, then `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`, then install `rosettex` from `/plugins` (or the app's Plugins directory) |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | *Chat: Install Plugin from Source* with the repository URL, or add `20235106-huynk/rosettex` to `chat.plugins.marketplaces` |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`, then `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`, then `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`, then enable `rosettex` in `/plugins` |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`, then `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install 20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (skill only; also add the `goose` entry to `config.yaml` from *Harnesses with their own MCP syntax* below) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### Skill + MCP server (every other harness)

1. Install the skill: `rosettex install-skill` (writes `~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`,
   and the Cline, Kiro, Qoder, Trae and CodeBuddy skill folders when they exist), or `npx skills add 20235106-huynk/rosettex`.
2. Add the MCP server. Most harnesses (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine,
   Trae, JetBrains AI Assistant) take the standard block in their MCP settings:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>Harnesses with their own MCP syntax</b></summary>

| Harness | Where | Entry |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` with `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | `"zencoder.mcpServers"` with the standard block |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | repository Settings › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, and install uv in `copilot-setup-steps.yml` |

Harnesses that accept only remote MCP servers (Android Studio, Replit, ChatGPT custom MCP) cannot run this stdio server;
use the skill and the CLI there. Without any integration, tell the agent: *"Run `rosettex guide` and follow it."*
</details>

## Install by hand

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

You need Python 3.11 or newer and [uv](https://docs.astral.sh/uv/). rosettex runs on Linux, macOS and Windows.

### TeX

rosettex needs a LaTeX installation, and `rosettex setup` takes care of it:

- if you already have TeX Live or TinyTeX (even one that is not on your PATH), rosettex uses it and downloads only the
  packages it is missing, into `~/.rosettex`. Your own TeX installation is never changed;
- if there is no usable TeX, it offers to install a small private TinyTeX in `~/.rosettex` (about 105 MB to download)
  and waits for your answer;
- packages that a particular paper or language needs are installed automatically the first time `build` needs them.

No sudo, no system packages.

### Settings

- `ROSETTEX_HOME`: where rosettex keeps its TeX and state (default `~/.rosettex`).
- `ROSETTEX_TEXBIN`: a TeX `bin` folder to use instead of the one rosettex would find.

### Update and uninstall

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

If you installed a plugin or added an MCP entry to your agent, remove that too.

## Languages

There is language data for about 50 target languages (`src/rosettex/data/langs/`). These have been translated end to
end:

| Script | Languages |
|---|---|
| Latin | Vietnamese, French |
| Cyrillic | Russian |
| Han, Kana, Hangul | Chinese (Simplified and Traditional), Japanese, Korean |
| Arabic (right to left) | Arabic, Persian, Urdu |
| Indic | Hindi, Bengali, Gujarati, Kannada, Tamil, Telugu |
| Southeast Asian | Thai, Burmese |
| Ethiopic | Amharic |

Each of these languages has its own style rules for scientific writing (in its file in `src/rosettex/data/langs/`).
Fonts for these scripts (Noto and Vazirmatn) come with rosettex, and the output PDF can be searched and copied in the
target language.

## Limits

- The PDF route needs a PDF with a real text layer. Scanned papers (which would need OCR) are not supported.
- The PDF route keeps the writing direction of the original, so it cannot turn a left-to-right paper into a
  right-to-left one. Use the TeX source for that.
- On the PDF route, text inside tables stays in the original language.
- Vertical writing and PDF forms are not supported.
- Very tight layouts may need shorter translations, which `build` will ask for.
- `prepare --pages` works on the PDF route only (the TeX route always translates the whole paper).
- Papers behind a paywall, login or bot check are not downloaded; your agent will try to find an open copy, or you can
  download the paper yourself and pass the local path.

## Privacy

rosettex runs on your computer. There is no server, no account and no telemetry. It goes online only to download what
you asked for: a paper from arxiv.org, DOI metadata from api.openalex.org and api.crossref.org, open-access full text
from www.ebi.ac.uk (Europe PMC, PDF route only), the file from the publisher or URL host you gave, TeX packages from
github.com and mirror.ctan.org (only after you agree), and the rosettex package from PyPI when `uvx` starts the MCP
server. Local papers are never uploaded.

The translation itself is done by your AI agent, so the text it sends to its model provider is covered by that
provider's terms. More in [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md).

## License

MIT, see [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE). The bundled fonts are under the SIL
Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`). Changes between versions are in
[CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md).
