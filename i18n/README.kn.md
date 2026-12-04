<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <b>ಕನ್ನಡ</b> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**ವೈಜ್ಞಾನಿಕ ಪ್ರಬಂಧವನ್ನು ಇನ್ನೊಂದು ಭಾಷೆಗೆ ಅನುವಾದಿಸಿ ಮತ್ತು ಮೂಲದಂತೆಯೇ ಕಾಣುವ PDF ಅನ್ನು ಮರಳಿ ಪಡೆಯಿರಿ.**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-kn.png" alt="ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿರುವ ಪ್ರಬಂಧದ ಪುಟ 1 (ಎಡಭಾಗ) ಮತ್ತು rosettex ನಿಂದ ಕನ್ನಡಕ್ಕೆ ಅನುವಾದಿಸಲಾದ ಅದೇ ಪುಟ (ಬಲಭಾಗ)" width="900">

<sub>ಎಡಭಾಗ: ಮೂಲ ಪ್ರಬಂಧ. ಬಲಭಾಗ: ಅದರ TeX ಸೋರ್ಸ್‌ನಿಂದ rosettex ನಿಂದ ತಯಾರಿಸಲಾದ ಕನ್ನಡ ಆವೃತ್ತಿ. ಅದೇ ಲೇಔಟ್, ಅದೇ ಚಿತ್ರ, ಸೂತ್ರಗಳು ಮತ್ತು ಉಲ್ಲೇಖಗಳನ್ನು ಉಳಿಸಿಕೊಳ್ಳಲಾಗಿದೆ. ಪ್ರಬಂಧ: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0).</sub>

</div>

## ಇದು ಏನು

rosettex ಎನ್ನುವುದು AI ಕೋಡಿಂಗ್ ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ (Claude Code, Codex, Copilot, Gemini CLI, Antigravity ಮತ್ತು ಇತರರು) ಇರುವ ಒಂದು ಸಾಧನವಾಗಿದೆ. ನೀವು ನಿಮ್ಮ ಏಜೆಂಟ್‌ಗೆ TeX ಸೋರ್ಸ್, arXiv ID, DOI, ಲಿಂಕ್ ಅಥವಾ PDF ರೂಪದಲ್ಲಿ ಒಂದು ಪ್ರಬಂಧವನ್ನು ನೀಡಿ, ಯಾವ ಭಾಷೆ ಬೇಕು ಎಂದು ಹೇಳುತ್ತೀರಿ. ಏಜೆಂಟ್ ಅನುವಾದ ಮಾಡುತ್ತದೆ; ಉಳಿದ ಎಲ್ಲವನ್ನೂ rosettex ನೋಡಿಕೊಳ್ಳುತ್ತದೆ:

- ಇದು ಪ್ರಬಂಧವನ್ನು ಸಣ್ಣ ಸಂಖ್ಯೆಯುಳ್ಳ ಶೀಟ್‌ಗಳಾಗಿ ವಿಭಜಿಸುತ್ತದೆ ಮತ್ತು ಸೂತ್ರಗಳು, ಉಲ್ಲೇಖಗಳು (citations), ರೆಫರೆನ್ಸ್‌ಗಳು ಮತ್ತು ಲಿಂಕ್‌ಗಳನ್ನು ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳಿಂದ ಬದಲಾಯಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಏಜೆಂಟ್‌ಗೆ ಕೇವಲ ಗದ್ಯ ಮಾತ್ರ ಕಾಣಿಸುತ್ತದೆ;
- ಗುರಿ ಭಾಷೆಯಲ್ಲಿ ಹೇಗೆ ಬರೆಯಬೇಕೆಂದು ಏಜೆಂಟ್‌ಗೆ ತಿಳಿಸುತ್ತದೆ: ಭಾಷಾ ಶೈಲಿ, ವಿರಾಮಚಿಹ್ನೆಗಳು ಮತ್ತು ಅಂತರ, ಹಾಗೂ ಆ ಭಾಷೆಗೆ ಪ್ರಕಟವಾದ ಶೈಲಿ ಮಾರ್ಗದರ್ಶಿಗಳನ್ನು ಅನುಸರಿಸಿ ತಾಂತ್ರಿಕ ಪದಗಳು, ಹೆಸರುಗಳು ಮತ್ತು ಸಂಖ್ಯೆಗಳನ್ನು ಹೇಗೆ ನಿರ್ವಹಿಸಬೇಕು ಎಂಬುದನ್ನು ಸೂಚಿಸುತ್ತದೆ;
- ಏನನ್ನಾದರೂ ಬಿಲ್ಡ್ ಮಾಡುವ ಮೊದಲು ಇದು ಪ್ರತಿ ಅನುವಾದಿತ ಸಾಲನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ: ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳು ಉಳಿದಿವೆಯೇ, ಸಂಖ್ಯೆಗಳು ಬದಲಾಗದೆಯೇ, ಗ್ಲಾಸರಿ ಪದಗಳನ್ನು ಅನುಸರಿಸಲಾಗಿದೆಯೇ, ಏನೂ ಅನುವಾದವಾಗದೆ ಉಳಿದಿಲ್ಲವೇ, ಮತ್ತು ಮೂಲಕ್ಕಿಂತ ಹೆಚ್ಚು ಉದ್ದವಾಗಿಲ್ಲವೇ ಎಂದು ನೋಡುತ್ತದೆ;
- ಇದು ಪ್ರಬಂಧದ ಸ್ವಂತ ಲೇಔಟ್‌ನಲ್ಲಿ PDF ಅನ್ನು ಬಿಲ್ಡ್ ಮಾಡುತ್ತದೆ ಮತ್ತು ಪಠ್ಯವು ಹಿಡಿಸದಿದ್ದರೆ ಯಾವ ಸಾಲುಗಳನ್ನು ಚಿಕ್ಕದಾಗಿಸಬೇಕು ಎಂಬುದನ್ನು ಏಜೆಂಟ್‌ಗೆ ನಿಖರವಾಗಿ ತಿಳಿಸುತ್ತದೆ.

ಫಲಿತಾಂಶದಲ್ಲಿರುವ ಸೂತ್ರಗಳು, ಉಲ್ಲೇಖಗಳು ಮತ್ತು ಲಿಂಕ್‌ಗಳು ಚಿತ್ರಗಳಲ್ಲ, ಅವು ನಿಜವಾದವು: ನೀವು ಅವುಗಳನ್ನು ಆಯ್ಕೆ ಮಾಡಬಹುದು, ನಕಲಿಸಬಹುದು ಮತ್ತು ಕ್ಲಿಕ್ ಮಾಡಬಹುದು.

## ಎರಡು ಮಾರ್ಗಗಳು

| | TeX ಸೋರ್ಸ್ | PDF |
|---|---|---|
| **ಇನ್‌ಪುಟ್** | ಒಂದು ಫೋಲ್ಡರ್, ಆರ್ಕೈವ್, arXiv ID ಅಥವಾ ಲಿಂಕ್, DOI, ಅಥವಾ ಸೋರ್ಸ್ URL | ಟೆಕ್ಸ್ಟ್ ಲೇಯರ್ ಹೊಂದಿರುವ PDF (ಸ್ಥಳೀಯ `.pdf`, DOI, ನೇರ PDF URL, ಅಥವಾ ಸೋರ್ಸ್ ಇಲ್ಲದ arXiv ಪ್ರಬಂಧ) |
| **ಔಟ್‌ಪುಟ್** | ತನ್ನದೇ ಆದ ಕ್ಲಾಸ್ ಮತ್ತು ಪ್ಯಾಕೇಜ್‌ಗಳೊಂದಿಗೆ ಗುರಿ ಭಾಷೆಯಲ್ಲಿ ಮರು-ಕಂಪೈಲ್ ಮಾಡಿದ ಪ್ರಬಂಧ | ಮೂಲ ಪುಟಗಳು, ಅದೇ ಬಾಕ್ಸ್‌ಗಳಲ್ಲಿ ಬರೆಯಲಾದ ಅನುವಾದಿತ ಪಠ್ಯದೊಂದಿಗೆ |
| **ಯಾವಾಗ ಬಳಸಬೇಕು** | ಸೋರ್ಸ್ ಲಭ್ಯವಿದ್ದಾಗ, ಮತ್ತು ಬರವಣಿಗೆಯ ದಿಕ್ಕು ಬದಲಾಗುವಾಗ ಯಾವಾಗಲೂ (ಉದಾಹರಣೆಗೆ, ಇಂಗ್ಲಿಷ್‌ನಿಂದ ಅರೇಬಿಕ್) | ಸೋರ್ಸ್ ಲಭ್ಯವಿಲ್ಲದಿದ್ದಾಗ |

rosettex ಸ್ವತಃ ಮಾರ್ಗವನ್ನು ಆರಿಸಿಕೊಳ್ಳುತ್ತದೆ: `rosettex fetch` ಒಂದು arXiv ಪ್ರಬಂಧ, DOI ಅಥವಾ URL ಅನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ ಮತ್ತು TeX ಸೋರ್ಸ್ ಲಭ್ಯವಿದ್ದಾಗ ಅದನ್ನು ಬಳಸುತ್ತದೆ, ಇಲ್ಲದಿದ್ದರೆ PDF ಅನ್ನು ಬಳಸುತ್ತದೆ. ಒಂದು DOI PDF ಗೆ ಕೊಂಡೊಯ್ದಾಗ, `prepare` ಪ್ಯಾರಾಗ್ರಾಫ್‌ಗಳು, ಶೀರ್ಷಿಕೆಗಳು ಮತ್ತು ಇನ್‌ಲೈನ್ ಸೂತ್ರಗಳನ್ನು ಹೆಚ್ಚು ಸ್ವಚ್ಛವಾಗಿ ವಿಭಜಿಸಲು `fetch` ಪ್ರಬಂಧದ ಪೂರ್ಣ ಪಠ್ಯಕ್ಕಾಗಿ Europe PMC ಅನ್ನು ಸಹ ಪರಿಶೀಲಿಸುತ್ತದೆ. PDF ಮಾರ್ಗದಲ್ಲಿ, `rosettex prepare --pages 1-3,7` ಆ ಪುಟಗಳನ್ನು ಮಾತ್ರ ಅನುವಾದಿಸುತ್ತದೆ ಮತ್ತು ಉಳಿದವುಗಳನ್ನು ಮೂಲ ಭಾಷೆಯಲ್ಲಿಯೇ ಬಿಡುತ್ತದೆ.

## ತ್ವರಿತ ಪ್ರಾರಂಭ

ನಿಮ್ಮ ಕೋಡಿಂಗ್ ಏಜೆಂಟ್‌ಗೆ ಇದನ್ನು ಕಳುಹಿಸಿ:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

ಎಲ್ಲವೂ ನಿಮ್ಮ ಹೋಮ್ ಫೋಲ್ಡರ್‌ಗೆ ಹೋಗುತ್ತದೆ, ಮತ್ತು ಏನನ್ನಾದರೂ ಡೌನ್‌ಲೋಡ್ ಮಾಡುವ ಮೊದಲು ಏಜೆಂಟ್ ನಿಮ್ಮನ್ನು ಕೇಳುತ್ತದೆ. ನಂತರ ಪ್ರಬಂಧಕ್ಕಾಗಿ ಕೇಳಿ, ಉದಾಹರಣೆಗೆ: *"Translate arXiv 1512.03385 into Simplified Chinese and save it as ~/papers/resnet.zh.pdf."*

ಏಜೆಂಟ್ ಪ್ರಬಂಧವನ್ನು ತರುತ್ತದೆ, ಆ ಕ್ಷೇತ್ರಕ್ಕೆ ಗ್ಲಾಸರಿಯನ್ನು ಸಿದ್ಧಪಡಿಸುತ್ತದೆ, ಶೀಟ್‌ನಿಂದ ಶೀಟ್‌ಗೆ ಅನುವಾದಿಸುತ್ತದೆ, `check` ತೋರಿಸುವ ದೋಷಗಳನ್ನು ಸರಿಪಡಿಸುತ್ತದೆ, PDF ಅನ್ನು ಬಿಲ್ಡ್ ಮಾಡುತ್ತದೆ, `build` ಕೇಳುವ ಸಾಲುಗಳನ್ನು ಚಿಕ್ಕದಾಗಿಸುತ್ತದೆ, ಮತ್ತು ಫೈಲ್ ಎಲ್ಲಿದೆ ಎಂದು ನಿಮಗೆ ತಿಳಿಸುತ್ತದೆ.

## ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

ಇವೇ ಹಂತಗಳನ್ನು ಕೈಯಾರೆ ಮಾಡಲು:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

ಪ್ರತಿಯೊಂದು ಕಮಾಂಡ್ `--json` ಅನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ ಮತ್ತು ಮುಂದೆ ಏನನ್ನು ರನ್ ಮಾಡಬೇಕು ಎಂದು ಏಜೆಂಟ್‌ಗೆ ತಿಳಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಅನುವಾದವನ್ನು ಯಾವಾಗ ಬೇಕಾದರೂ ನಿಲ್ಲಿಸಿ ಮತ್ತೆ ಪ್ರಾರಂಭಿಸಬಹುದು.

## ನಿಮ್ಮ ಏಜೆಂಟ್ ಅನ್ನು ಸಂಪರ್ಕಿಸಿ

ರೆಪೊಸಿಟರಿ ರೂಟ್ ಒಂದು ಪ್ಲಗಿನ್ ಆಗಿದೆ: ಒಂದು ಸ್ಕಿಲ್ ಮತ್ತು ಒಂದು MCP ಸರ್ವರ್. MCP ಸರ್ವರ್ PyPI ನಲ್ಲಿರುವ ಬಿಡುಗಡೆಯಿಂದ `uvx` ಮೂಲಕ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ [uv](https://docs.astral.sh/uv/) ನಿಮ್ಮ PATH ನಲ್ಲಿ ಇರಬೇಕು. ಮೊದಲ ಬಾರಿಗೆ TeX ಅಗತ್ಯವಿದ್ದಾಗ, rosettex ಅದನ್ನು ಸೆಟಪ್ ಮಾಡುತ್ತದೆ (ಕೆಳಗೆ [TeX](#tex) ನೋಡಿ).

### ಪ್ಲಗಿನ್ ಆಗಿ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ

| ಹಾರ್ನೆಸ್ | ಕಮಾಂಡ್ |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`, ನಂತರ `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`, ನಂತರ `/plugins` (ಅಥವಾ ಆ್ಯಪ್‌ನ Plugins ಡೈರೆಕ್ಟರಿ) ನಿಂದ `rosettex` ಅನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | ರೆಪೊಸಿಟರಿ URL ನೊಂದಿಗೆ *Chat: Install Plugin from Source*, ಅಥವಾ `chat.plugins.marketplaces` ಗೆ `20235106-huynk/rosettex` ಅನ್ನು ಸೇರಿಸಿ |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`, ನಂತರ `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`, ನಂತರ `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`, ನಂತರ `/plugins` ನಲ್ಲಿ `rosettex` ಅನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`, ನಂತರ `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install 20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (ಸ್ಕಿಲ್ ಮಾತ್ರ; ಕೆಳಗಿನ *ತಮ್ಮದೇ ಆದ MCP ಸಿಂಟ್ಯಾಕ್ಸ್ ಹೊಂದಿರುವ ಹಾರ್ನೆಸ್‌ಗಳು* ವಿಭಾಗದಿಂದ `config.yaml` ಗೆ `goose` ಎಂಟ್ರಿಯನ್ನು ಸಹ ಸೇರಿಸಿ) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### ಸ್ಕಿಲ್ + MCP ಸರ್ವರ್ (ಇತರ ಎಲ್ಲಾ ಹಾರ್ನೆಸ್‌ಗಳು)

1. ಸ್ಕಿಲ್ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ: `rosettex install-skill` (`~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`, ಮತ್ತು ಅಸ್ತಿತ್ವದಲ್ಲಿದ್ದರೆ Cline, Kiro, Qoder, Trae ಮತ್ತು CodeBuddy ಸ್ಕಿಲ್ ಫೋಲ್ಡರ್‌ಗಳಿಗೆ ಬರೆಯುತ್ತದೆ), ಅಥವಾ `npx skills add 20235106-huynk/rosettex`.
2. MCP ಸರ್ವರ್ ಸೇರಿಸಿ. ಹೆಚ್ಚಿನ ಹಾರ್ನೆಸ್‌ಗಳು (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) ತಮ್ಮ MCP ಸೆಟ್ಟಿಂಗ್‌ಗಳಲ್ಲಿ ಈ ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಬ್ಲಾಕ್ ಅನ್ನು ತೆಗೆದುಕೊಳ್ಳುತ್ತವೆ:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>ತಮ್ಮದೇ ಆದ MCP ಸಿಂಟ್ಯಾಕ್ಸ್ ಹೊಂದಿರುವ ಹಾರ್ನೆಸ್‌ಗಳು</b></summary>

| ಹಾರ್ನೆಸ್ | ಎಲ್ಲಿ | ಎಂಟ್ರಿ |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` ಜೊತೆಗೆ `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಬ್ಲಾಕ್‌ನೊಂದಿಗೆ `"zencoder.mcpServers"` |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | ರೆಪೊಸಿಟರಿ Settings › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, ಮತ್ತು `copilot-setup-steps.yml` ನಲ್ಲಿ uv ಅನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ |

ಕೇವಲ ರಿಮೋಟ್ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಮಾತ್ರ ಸ್ವೀಕರಿಸುವ ಹಾರ್ನೆಸ್‌ಗಳು (Android Studio, Replit, ChatGPT custom MCP) ಈ stdio ಸರ್ವರ್ ಅನ್ನು ರನ್ ಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ; ಅಲ್ಲಿ ಸ್ಕಿಲ್ ಮತ್ತು CLI ಅನ್ನು ಬಳಸಿ. ಯಾವುದೇ ಇಂಟಿಗ್ರೇಷನ್ ಇಲ್ಲದೆ, ಏಜೆಂಟ್‌ಗೆ ಹೀಗೆ ಹೇಳಿ: *"Run `rosettex guide` and follow it."*
</details>

## ಕೈಯಾರೆ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

ನಿಮಗೆ Python 3.11 ಅಥವಾ ಹೊಸ ಆವೃತ್ತಿ ಮತ್ತು [uv](https://docs.astral.sh/uv/) ಅಗತ್ಯವಿದೆ. rosettex Linux, macOS ಮತ್ತು Windows ನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ.

### TeX

rosettex ಗೆ LaTeX ಇನ್‌ಸ್ಟಾಲೇಶನ್ ಅಗತ್ಯವಿದೆ, ಮತ್ತು `rosettex setup` ಅದನ್ನು ನೋಡಿಕೊಳ್ಳುತ್ತದೆ:

- ನಿಮ್ಮ ಬಳಿ ಈಗಾಗಲೇ TeX Live ಅಥವಾ TinyTeX ಇದ್ದರೆ (ನಿಮ್ಮ PATH ನಲ್ಲಿ ಇಲ್ಲದಿದ್ದರೂ ಸಹ), rosettex ಅದನ್ನು ಬಳಸುತ್ತದೆ ಮತ್ತು ಕಾಣೆಯಾದ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಮಾತ್ರ `~/.rosettex` ಗೆ ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ. ನಿಮ್ಮ ಸ್ವಂತ TeX ಇನ್‌ಸ್ಟಾಲೇಶನ್ ಅನ್ನು ಎಂದಿಗೂ ಬದಲಾಯಿಸಲಾಗುವುದಿಲ್ಲ;
- ಬಳಸಬಹುದಾದ TeX ಇಲ್ಲದಿದ್ದರೆ, ಅದು `~/.rosettex` ನಲ್ಲಿ ಒಂದು ಸಣ್ಣ ಖಾಸಗಿ TinyTeX ಅನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಲು ಕೇಳುತ್ತದೆ (ಡೌನ್‌ಲೋಡ್ ಮಾಡಲು ಸುಮಾರು 105 MB) ಮತ್ತು ನಿಮ್ಮ ಉತ್ತರಕ್ಕಾಗಿ ಕಾಯುತ್ತದೆ;
- ನಿರ್ದಿಷ್ಟ ಪ್ರಬಂಧ ಅಥವಾ ಭಾಷೆಗೆ ಅಗತ್ಯವಿರುವ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಮೊದಲ ಬಾರಿಗೆ `build` ಗೆ ಅವು ಬೇಕಾದಾಗ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಲಾಗುತ್ತದೆ.

sudo ಬೇಡ, ಸಿಸ್ಟಮ್ ಪ್ಯಾಕೇಜ್‌ಗಳು ಬೇಡ.

### ಸೆಟ್ಟಿಂಗ್‌ಗಳು

- `ROSETTEX_HOME`: rosettex ತನ್ನ TeX ಮತ್ತು ಸ್ಟೇಟ್ ಅನ್ನು ಎಲ್ಲಿ ಇರಿಸುತ್ತದೆ (ಡೀಫಾಲ್ಟ್ `~/.rosettex`).
- `ROSETTEX_TEXBIN`: rosettex ಹುಡುಕುವ TeX `bin` ಫೋಲ್ಡರ್ ಬದಲಿಗೆ ಬಳಸಬೇಕಾದ ಫೋಲ್ಡರ್.

### ಅಪ್‌ಡೇಟ್ ಮತ್ತು ಅನ್‌ಇನ್‌ಸ್ಟಾಲ್

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

ನೀವು ಪ್ಲಗಿನ್ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿದ್ದರೆ ಅಥವಾ ನಿಮ್ಮ ಏಜೆಂಟ್‌ಗೆ MCP ಎಂಟ್ರಿಯನ್ನು ಸೇರಿಸಿದ್ದರೆ, ಅದನ್ನೂ ತೆಗೆದುಹಾಕಿ.

## ಭಾಷೆಗಳು

ಸುಮಾರು 50 ಗುರಿ ಭಾಷೆಗಳಿಗೆ ಭಾಷಾ ಡೇಟಾ ಇದೆ (`src/rosettex/data/langs/`). ಇವುಗಳನ್ನು ಸಂಪೂರ್ಣವಾಗಿ (end-to-end) ಅನುವಾದಿಸಲಾಗಿದೆ:

| ಲಿಪಿ | ಭಾಷೆಗಳು |
|---|---|
| ಲ್ಯಾಟಿನ್ | ವಿಯೆಟ್ನಾಮೀಸ್, ಫ್ರೆಂಚ್ |
| ಸಿರಿಲಿಕ್ | ರಷ್ಯನ್ |
| ಹಾನ್, ಕಾನಾ, ಹಂಗುಲ್ | ಚೈನೀಸ್ (ಸರಳೀಕೃತ ಮತ್ತು ಸಾಂಪ್ರದಾಯಿಕ), ಜಪಾನೀಸ್, ಕೊರಿಯನ್ |
| ಅರೇಬಿಕ್ (ಬಲದಿಂದ ಎಡಕ್ಕೆ) | ಅರೇಬಿಕ್, ಪರ್ಷಿಯನ್, ಉರ್ದು |
| ಭಾರತೀಯ (Indic) | ಹಿಂದಿ, ಬಂಗಾಳಿ, ಗುಜರಾತಿ, ಕನ್ನಡ, ತಮಿಳು, ತೆಲುಗು |
| ಆಗ್ನೇಯ ಏಷ್ಯನ್ | ಥಾಯ್, ಬರ್ಮೀಸ್ |
| ಇಥಿಯೋಪಿಕ್ | ಅಂಹರಿಕ್ |

ಈ ಪ್ರತಿಯೊಂದು ಭಾಷೆಯೂ ವೈಜ್ಞಾನಿಕ ಬರವಣಿಗೆಗಾಗಿ ತನ್ನದೇ ಆದ ಶೈಲಿ ನಿಯಮಗಳನ್ನು ಹೊಂದಿದೆ (`src/rosettex/data/langs/` ನಲ್ಲಿರುವ ಅದರ ಫೈಲ್‌ನಲ್ಲಿ). ಈ ಲಿಪಿಗಳಿಗಾಗಿ ಫಾಂಟ್‌ಗಳು (Noto ಮತ್ತು Vazirmatn) rosettex ಜೊತೆಗೆ ಬರುತ್ತವೆ, ಮತ್ತು ಔಟ್‌ಪುಟ್ PDF ಅನ್ನು ಗುರಿ ಭಾಷೆಯಲ್ಲಿ ಹುಡುಕಬಹುದು ಮತ್ತು ನಕಲಿಸಬಹುದು.

## ಮಿತಿಗಳು

- PDF ಮಾರ್ಗಕ್ಕೆ ನಿಜವಾದ ಟೆಕ್ಸ್ಟ್ ಲೇಯರ್ ಹೊಂದಿರುವ PDF ಅಗತ್ಯವಿದೆ. ಸ್ಕ್ಯಾನ್ ಮಾಡಿದ ಪ್ರಬಂಧಗಳು (OCR ಅಗತ್ಯವಿರುವವು) ಬೆಂಬಲಿತವಾಗಿಲ್ಲ.
- PDF ಮಾರ್ಗವು ಮೂಲದ ಬರವಣಿಗೆಯ ದಿಕ್ಕನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ, ಆದ್ದರಿಂದ ಅದು ಎಡದಿಂದ ಬಲಕ್ಕೆ ಇರುವ ಪ್ರಬಂಧವನ್ನು ಬಲದಿಂದ ಎಡಕ್ಕೆ ಬದಲಾಯಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ. ಅದಕ್ಕಾಗಿ TeX ಸೋರ್ಸ್ ಬಳಸಿ.
- PDF ಮಾರ್ಗದಲ್ಲಿ, ಟೇಬಲ್‌ಗಳ ಒಳಗಿನ ಪಠ್ಯವು ಮೂಲ ಭಾಷೆಯಲ್ಲಿಯೇ ಉಳಿಯುತ್ತದೆ.
- ಲಂಬ ಬರವಣಿಗೆ (vertical writing) ಮತ್ತು PDF ಫಾರ್ಮ್‌ಗಳು ಬೆಂಬಲಿತವಾಗಿಲ್ಲ.
- ತುಂಬಾ ಬಿಗಿಯಾದ ಲೇಔಟ್‌ಗಳಿಗೆ ಚಿಕ್ಕ ಅನುವಾದಗಳು ಬೇಕಾಗಬಹುದು, ಅದನ್ನು `build` ಕೇಳುತ್ತದೆ.
- `prepare --pages` ಕೇವಲ PDF ಮಾರ್ಗದಲ್ಲಿ ಮಾತ್ರ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ (TeX ಮಾರ್ಗವು ಯಾವಾಗಲೂ ಇಡೀ ಪ್ರಬಂಧವನ್ನು ಅನುವಾದಿಸುತ್ತದೆ).
- ಪೇವಾಲ್, ಲಾಗಿನ್ ಅಥವಾ ಬಾಟ್ ಪರಿಶೀಲನೆಯ ಹಿಂದೆ ಇರುವ ಪ್ರಬಂಧಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಲಾಗುವುದಿಲ್ಲ; ನಿಮ್ಮ ಏಜೆಂಟ್ ಮುಕ್ತ ಪ್ರತಿಯನ್ನು ಹುಡುಕಲು ಪ್ರಯತ್ನಿಸುತ್ತದೆ, ಅಥವಾ ನೀವೇ ಪ್ರಬಂಧವನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಸ್ಥಳೀಯ ಪಾತ್ ನೀಡಬಹುದು.

## ಗೌಪ್ಯತೆ

rosettex ನಿಮ್ಮ ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲಿ ರನ್ ಆಗುತ್ತದೆ. ಯಾವುದೇ ಸರ್ವರ್ ಇಲ್ಲ, ಯಾವುದೇ ಖಾತೆ ಇಲ್ಲ ಮತ್ತು ಯಾವುದೇ ಟೆಲಿಮೆಟ್ರಿ ಇಲ್ಲ. ನೀವು ಕೇಳಿದ್ದನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಲು ಮಾತ್ರ ಇದು ಆನ್‌ಲೈನ್‌ಗೆ ಹೋಗುತ್ತದೆ: arxiv.org ನಿಂದ ಪ್ರಬಂಧ, api.openalex.org ಮತ್ತು api.crossref.org ನಿಂದ DOI ಮೆಟಾಡೇಟಾ, www.ebi.ac.uk ನಿಂದ ಓಪನ್-ಆಕ್ಸೆಸ್ ಪೂರ್ಣ ಪಠ್ಯ (Europe PMC, PDF ಮಾರ್ಗದಲ್ಲಿ ಮಾತ್ರ), ನೀವು ನೀಡಿದ ಪ್ರಕಾಶಕ ಅಥವಾ URL ಹೋಸ್ಟ್‌ನಿಂದ ಫೈಲ್, github.com ಮತ್ತು mirror.ctan.org ನಿಂದ TeX ಪ್ಯಾಕೇಜ್‌ಗಳು (ನೀವು ಒಪ್ಪಿದ ನಂತರ ಮಾತ್ರ), ಮತ್ತು `uvx` MCP ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿದಾಗ PyPI ನಿಂದ rosettex ಪ್ಯಾಕೇಜ್. ಸ್ಥಳೀಯ ಪ್ರಬಂಧಗಳನ್ನು ಎಂದಿಗೂ ಅಪ್‌ಲೋಡ್ ಮಾಡಲಾಗುವುದಿಲ್ಲ.

ಅನುವಾದವನ್ನು ಸ್ವತಃ ನಿಮ್ಮ AI ಏಜೆಂಟ್ ಮಾಡುತ್ತದೆ, ಆದ್ದರಿಂದ ಅದು ತನ್ನ ಮಾಡೆಲ್ ಪೂರೈಕೆದಾರರಿಗೆ ಕಳುಹಿಸುವ ಪಠ್ಯವು ಆ ಪೂರೈಕೆದಾರರ ನಿಯಮಗಳಿಗೆ ಒಳಪಟ್ಟಿರುತ್ತದೆ. ಹೆಚ್ಚಿನ ಮಾಹಿತಿ [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md) ನಲ್ಲಿದೆ.

## ಪರವಾನಗಿ

MIT, [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE) ನೋಡಿ. ಜೊತೆಗೆ ಬರುವ ಫಾಂಟ್‌ಗಳು SIL Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`) ಅಡಿಯಲ್ಲಿವೆ. ಆವೃತ್ತಿಗಳ ನಡುವಿನ ಬದಲಾವಣೆಗಳು [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md) ನಲ್ಲಿವೆ.
