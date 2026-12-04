<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <b>አማርኛ</b></p>

**ሳይንሳዊ ጽሑፍን ወደ ሌላ ቋንቋ ይተርጉሙና አሁንም እንደ ዋናው የሚመስል PDF መልሰው ያግኙ።**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-am.png" alt="በእንግሊዝኛ የጻፈው የወረቀት ገጽ 1 (ግራ) እና በ rosettex ወደ አማርኛ የተተረጎመው ተመሳሳይ ገጽ (ቀኝ)" width="900">

<sub>ግራ፡ ዋናው ወረቀት። ቀኝ፡ ከ TeX ምንጩ በ rosettex የተዘጋጀው የአማርኛ ቅጂ። ተመሳሳይ አቀማመጥ፣ ተመሳሳይ ምስል፣ ቀመሮች እና ጥቅሶች ተጠብቀዋል። ወረቀት፡ Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0)።</sub>

</div>

## ምን እንደሆነ

rosettex ለ AI ኮዲንግ ኤጀንቶች (Claude Code, Codex, Copilot, Gemini CLI, Antigravity እና ሌሎችም) የተዘጋጀ መሣሪያ ነው። ለኤጀንትዎ አንድ ጽሑፍ በ TeX ምንጭ፣ በ arXiv ID፣ በ DOI፣ በአገናኝ ወይም በ PDF መልክ ይሰጡትና የሚፈልጉትን ቋንቋ ይናገራሉ። ኤጀንቱ ትርጉሙን ይሠራል፤ rosettex ደግሞ ቀሪውን ሁሉ ያከናውናል፡-

- ጽሑፉን በቁጥር ወደተለዩ ትናንሽ ሉሆች ይከፍላል እንዲሁም ቀመሮችን፣ ጥቅሶችን፣ ማጣቀሻዎችንና አገናኞችን በቦታ-ያዢዎች (placeholders) ይተካል፣ ስለዚህ ኤጀንቱ የሚያየው ስድ ንባቡን ብቻ ነው፤
- ለዚያ ቋንቋ የታተሙ የአጻጻፍ መመሪያዎችን በመከተል በዒላማው ቋንቋ እንዴት መጻፍ እንዳለበት ለኤጀንቱ ይነግረዋል፡ የቋንቋ ደረጃ፣ ሥርዓተ-ነጥብና ክፍተት፣ እንዲሁም ቴክኒካዊ ቃላትን፣ ስሞችንና ቁጥሮችን እንዴት መያዝ እንዳለበት፤
- ማንኛውም ነገር ከመገንባቱ በፊት የተተረጎመውን እያንዳንዱን መስመር ይፈትሻል፡- ቦታ-ያዢዎች መጠበቃቸውን፣ ቁጥሮች አለመለወጣቸውን፣ የቃላት መፍቻ ቃላት መከበራቸውን፣ ያልተተረጎመ ነገር አለመኖሩን እና ከዋናው በጣም አለመርዘሙን ያረጋግጣል፤
- PDFውን በራሱ በጽሑፉ አቀማመጥ ይገነባል እና ጽሑፉ የማይገባ ከሆነ የትኞቹን መስመሮች ማሳጠር እንዳለበት ለኤጀንቱ በትክክል ይነግረዋል።

በውጤቱ ውስጥ ያሉ ቀመሮች፣ ጥቅሶችና አገናኞች ምስሎች ሳይሆኑ እውነተኛ ነገሮች ናቸው፡- መምረጥ፣ መቅዳትና ጠቅ ማድረግ ይችላሉ።

## ሁለት መግቢያ መንገዶች

| | TeX ምንጭ | PDF |
|---|---|---|
| **ግብዓት** | አቃፊ (folder)፣ ማህደር (archive)፣ arXiv ID ወይም አገናኝ፣ DOI ወይም የምንጭ URL | የጽሑፍ ንብርብር ያለው PDF (በኮምፒውተር ላይ ያለ `.pdf`፣ DOI፣ ቀጥተኛ የ PDF URL ወይም ምንጭ የሌለው የ arXiv ጽሑፍ) |
| **ውጤት** | በራሱ class እና ጥቅሎች በዒላማው ቋንቋ እንደገና የተጠናቀረው ጽሑፍ | የተተረጎመው ጽሑፍ በተመሳሳይ ሳጥኖች ውስጥ የተጻፈባቸው ዋናዎቹ ገጾች |
| **መቼ እንደሚጠቀሙት** | ምንጩ በሚገኝበት ጊዜ እና የአጻጻፍ አቅጣጫ በሚቀየርበት ጊዜ ሁሉ (ለምሳሌ ከእንግሊዝኛ ወደ ዓረብኛ) | ምንጭ በማይኖርበት ጊዜ |

rosettex መንገዱን ራሱ ይመርጣል፡- `rosettex fetch` የ arXiv ጽሑፍ፣ DOI ወይም URL ይቀበላል፤ የ TeX ምንጭ ሲገኝ ምንጩን ይጠቀማል፣ ካልሆነ ደግሞ ወደ PDF ይሸጋገራል። አንድ DOI ወደ PDF ሲያመራ `prepare` አንቀጾችን፣ ርዕሶችን እና በመስመር ውስጥ ያሉ ቀመሮችን በተሻለ ሁኔታ እንዲከፍል `fetch` የጽሑፉን ሙሉ ይዘት ለማግኘት Europe PMCንም ይፈትሻል። በ PDF መንገድ ላይ `rosettex prepare --pages 1-3,7` እነዚያን ገጾች ብቻ ይተረጉማል፣ ቀሪውን ግን በዋናው ቋንቋ ይተዋል።

## ፈጣን ጅምር

ይህንን ለኮዲንግ ኤጀንትዎ ይላኩለት፡-

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

ሁሉም ነገር ወደ እርስዎ የመነሻ አቃፊ (home folder) ይገባል፣ እና ኤጀንቱ ማንኛውንም ነገር ከማውረዱ በፊት ይጠይቅዎታል። ከዚያም አንድ ጽሑፍ ይጠይቁ፣ ለምሳሌ፡- *"arXiv 1512.03385ን ወደ ቀላል ቻይንኛ ተርጉምና ~/papers/resnet.zh.pdf ላይ አስቀምጠው።"*

ኤጀንቱ ጽሑፉን ያመጣል፣ ለዘርፉ የቃላት መፍቻ ያዘጋጃል፣ ሉህ በሉህ ይተረጉማል፣ `check` ያነሳቸውን ችግሮች ያስተካክላል፣ PDFውን ይገነባል፣ `build` እንዲያሳጥር የጠየቃቸውን መስመሮች ያሳጥራል፣ እና ፋይሉ የት እንዳለ ይነግርዎታል።

## እንዴት እንደሚሠራ

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

ተመሳሳይ እርምጃዎች በእጅ ሲከናወኑ፡-

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

እያንዳንዱ ትዕዛዝ `--json` ይቀበላል እና ኤጀንቱ ቀጥሎ ምን ማሄድ እንዳለበት ይነግረዋል፣ ስለዚህ ትርጉም በማንኛውም ጊዜ ሊቆምና እንደገና ሊቀጥል ይችላል።

## ኤጀንትዎን ያገናኙ

የማከማቻው ስር (repository root) አንድ plugin ነው፡- አንድ skill እና አንድ የ MCP አገልጋይ። የ MCP አገልጋዩ በ PyPI ላይ ካለው ልቀት በ `uvx` ይጀምራል፣ ስለዚህ [uv](https://docs.astral.sh/uv/) በ PATHዎ ውስጥ መኖር አለበት። TeXን ለመጀመሪያ ጊዜ ሲፈልግ rosettex ያዘጋጀዋል (ከታች [TeX](#tex)ን ይመልከቱ)።

### እንደ plugin ይጫኑ

| ሃርነስ (Harness) | ትዕዛዝ |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`፣ ከዚያ `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`፣ ከዚያ `rosettex`ን ከ `/plugins` (ወይም ከመተግበሪያው Plugins ማውጫ) ይጫኑ |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | በማከማቻው URL *Chat: Install Plugin from Source* ይጠቀሙ፣ ወይም `20235106-huynk/rosettex`ን ወደ `chat.plugins.marketplaces` ያክሉ |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`፣ ከዚያ `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`፤ cloud፡ Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`፣ ከዚያ `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`፣ ከዚያ `rosettex`ን በ `/plugins` ውስጥ ያንቁ |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`፣ ከዚያ `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install https://github.com/20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (skill ብቻ፤ ከታች ካለው *የራሳቸው የ MCP አገባብ ያላቸው ሃርነሶች* ውስጥ የ `goose` ግቤትን ወደ `config.yaml` ያክሉ) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### Skill + MCP አገልጋይ (ሌሎች ሃርነሶች በሙሉ)

1. skillን ይጫኑ፡- `rosettex install-skill` (`~/.agents/skills`፣ `~/.claude/skills`፣ `~/.gemini/config/skills`፣ እና ካሉ የ Cline፣ Kiro፣ Qoder፣ Trae እና CodeBuddy የ skill አቃፊዎች ውስጥ ይጽፋል)፣ ወይም `npx skills add 20235106-huynk/rosettex`።
2. የ MCP አገልጋዩን ያክሉ። አብዛኞቹ ሃርነሶች (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) በ MCP ቅንብሮቻቸው ውስጥ መደበኛውን ብሎክ ይቀበላሉ፡-

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>የራሳቸው የ MCP አገባብ ያላቸው ሃርነሶች</b></summary>

| ሃርነስ | ቦታ | ግቤት |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` ከ `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` ጋር |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | `"zencoder.mcpServers"` ከመደበኛው ብሎክ ጋር |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | ማከማቻ Settings › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, እና በ `copilot-setup-steps.yml` ውስጥ uvን ይጫኑ |

የርቀት MCP አገልጋዮችን ብቻ የሚቀበሉ ሃርነሶች (Android Studio, Replit, ChatGPT custom MCP) ይህን stdio አገልጋይ ማሄድ አይችሉም፤ እዚያ skillን እና CLIን ይጠቀሙ። ያለ ምንም ውህደት፣ ለኤጀንቱ እንዲህ ይበሉት፡- *"`rosettex guide`ን አሂድና ተከተለው።"*
</details>

## በእጅ መጫን

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

Python 3.11 ወይም ከዚያ በላይ እና [uv](https://docs.astral.sh/uv/) ያስፈልግዎታል። rosettex በ Linux፣ macOS እና Windows ላይ ይሠራል።

### TeX

rosettex የ LaTeX ጭነት ያስፈልገዋል፣ እና `rosettex setup` ይህንን ያስተናግዳል፡-

- ቀድሞውኑ TeX Live ወይም TinyTeX ካለዎት (በ PATHዎ ውስጥ ባይሆንም እንኳ)፣ rosettex ይጠቀምበታል እና የጎደሉትን ጥቅሎች ብቻ ወደ `~/.rosettex` ያወርዳል። የራስዎ የ TeX ጭነት በፍጹም አይለወጥም፤
- የሚያገለግል TeX ከሌለ፣ በ `~/.rosettex` ውስጥ ትንሽ የግል TinyTeX (ለማውረድ ወደ 105 MB) ለመጫን ያቀርብልዎታል እና መልስዎን ይጠብቃል፤
- አንድ የተወሰነ ጽሑፍ ወይም ቋንቋ የሚፈልጋቸው ጥቅሎች `build` ለመጀመሪያ ጊዜ ሲፈልጋቸው በራስ-ሰር ይጫናሉ።

sudo የለም፣ የስርዓት ጥቅሎች የሉም።

### ቅንብሮች

- `ROSETTEX_HOME`፡ rosettex TeXን እና ሁኔታውን የሚያስቀምጥበት ቦታ (ነባሪ `~/.rosettex`)።
- `ROSETTEX_TEXBIN`፡ rosettex ከሚያገኘው ይልቅ ጥቅም ላይ የሚውል የ TeX `bin` አቃፊ።

### ማዘመን እና ማራገፍ

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

ለኤጀንትዎ plugin ከጫኑ ወይም የ MCP ግቤት ካከሉ፣ ያንንም ያስወግዱ።

## ቋንቋዎች

ለ 50 ያህል ዒላማ ቋንቋዎች የቋንቋ መረጃ አለ (`src/rosettex/data/langs/`)። እነዚህ ከመጀመሪያ እስከ መጨረሻ ተተርጉመዋል፡-

| ፊደል | ቋንቋዎች |
|---|---|
| ላቲን | ቬትናምኛ፣ ፈረንሳይኛ |
| ሲሪሊክ | ሩሲያኛ |
| ሃን፣ ካና፣ ሃንጉል | ቻይንኛ (ቀላል እና ባህላዊ)፣ ጃፓንኛ፣ ኮሪያኛ |
| ዓረብኛ (ከቀኝ ወደ ግራ) | ዓረብኛ፣ ፋርስኛ፣ ኡርዱ |
| ህንዳዊ | ሂንዲ፣ ቤንጋሊ፣ ጉጃራቲ፣ ካናዳ፣ ታሚል፣ ቴሉጉ |
| ደቡብ ምሥራቅ እስያ | ታይ፣ በርሚስ |
| ኢትዮፒክ | አማርኛ |

እነዚህ ቋንቋዎች እያንዳንዳቸው ለሳይንሳዊ ጽሑፍ የራሳቸው የአጻጻፍ ደንቦች አሏቸው (`src/rosettex/data/langs/` ውስጥ በሚገኘው ፋይላቸው)። ለነዚህ ፊደላት ቅርጸ-ቁምፊዎች (Noto እና Vazirmatn) ከ rosettex ጋር ይመጣሉ፣ እና የሚወጣው PDF በዒላማው ቋንቋ ሊፈለግና ሊቀዳ ይችላል።

## ገደቦች

- የ PDF መንገድ እውነተኛ የጽሑፍ ንብርብር ያለው PDF ይፈልጋል። የተቃኙ ጽሑፎች (OCR የሚያስፈልጋቸው) አይደገፉም።
- የ PDF መንገድ የዋናውን የአጻጻፍ አቅጣጫ ይጠብቃል፣ ስለዚህ ከግራ ወደ ቀኝ የሚጻፍ ጽሑፍን ወደ ቀኝ ወደ ግራ መቀየር አይችልም። ለዚያ የ TeX ምንጩን ይጠቀሙ።
- በ PDF መንገድ ላይ፣ በሠንጠረዦች ውስጥ ያለው ጽሑፍ በዋናው ቋንቋ ይቆያል።
- ቀጥ ያለ አጻጻፍ እና የ PDF ቅጾች አይደገፉም።
- በጣም ጥብቅ አቀማመጦች አጫጭር ትርጉሞችን ሊፈልጉ ይችላሉ፣ ይህንንም `build` ይጠይቃል።
- `prepare --pages` የሚሠራው በ PDF መንገድ ላይ ብቻ ነው (የ TeX መንገድ ሁልጊዜ ሙሉውን ጽሑፍ ይተረጉማል)።
- ከክፍያ ግድግዳ (paywall)፣ ከመግቢያ (login) ወይም ከቦት ፍተሻ ጀርባ ያሉ ጽሑፎች አይወርዱም፤ ኤጀንትዎ ክፍት ቅጂ ለማግኘት ይሞክራል፣ ወይም ጽሑፉን ራስዎ አውርደው የኮምፒውተርዎን መንገድ መስጠት ይችላሉ።

## ግላዊነት

rosettex የሚሠራው በራስዎ ኮምፒውተር ላይ ነው። አገልጋይ የለም፣ መለያ የለም እና ቴሌሜትሪ የለም። ወደ መስመር የሚወጣው እርስዎ የጠየቁትን ለማውረድ ብቻ ነው፡- ከ arxiv.org ጽሑፍ፣ ከ api.openalex.org እና api.crossref.org የ DOI ሜታዳታ፣ ከ www.ebi.ac.uk ክፍት-መዳረሻ ሙሉ ጽሑፍ (Europe PMC፣ በ PDF መንገድ ላይ ብቻ)፣ ከሰጡት አሳታሚ ወይም የ URL አስተናጋጅ ፋይሉን፣ ከ github.com እና mirror.ctan.org የ TeX ጥቅሎች (እርስዎ ከተስማሙ በኋላ ብቻ)፣ እና `uvx` የ MCP አገልጋዩን ሲጀምር ከ PyPI የ rosettex ጥቅል። በኮምፒውተርዎ ላይ ያሉ ጽሑፎች በፍጹም አይጫኑም።

ትርጉሙ ራሱ የሚሠራው በ AI ኤጀንትዎ ስለሆነ፣ ወደ ሞዴል አቅራቢው የሚልከው ጽሑፍ በዚያ አቅራቢ ውሎች ይሸፈናል። ተጨማሪ መረጃ በ [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md) ውስጥ ይገኛል።

## ፈቃድ

MIT፣ [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)ን ይመልከቱ። አብረው የመጡት ቅርጸ-ቁምፊዎች በ SIL Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`) ስር ናቸው። በስሪቶች መካከል ያሉ ለውጦች በ [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md) ውስጥ ይገኛሉ።
