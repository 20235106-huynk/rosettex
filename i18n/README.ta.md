<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <b>தமிழ்</b> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**ஒரு அறிவியல் ஆய்வுக்கட்டுரையை வேறொரு மொழியில் மொழிபெயர்த்து, அசலைப் போலவே தோற்றமளிக்கும் PDF ஐத் திரும்பப் பெறுங்கள்.**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-ta.png" alt="ஆங்கிலத்தில் உள்ள ஆய்வுக்கட்டுரையின் பக்கம் 1 (இடது) மற்றும் rosettex மூலம் தமிழில் மொழிபெயர்க்கப்பட்ட அதே பக்கம் (வலது)" width="900">

<sub>இடது: அசல் ஆய்வுக்கட்டுரை. வலது: அதன் TeX மூலக் கோப்பிலிருந்து rosettex மூலம் உருவாக்கப்பட்ட தமிழ் பதிப்பு. அதே வடிவமைப்பு, அதே படம், சூத்திரங்கள் மற்றும் மேற்கோள்கள் காக்கப்பட்டுள்ளன. கட்டுரை: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0).</sub>

</div>

## இது என்ன

rosettex என்பது AI கோடிங் ஏஜென்ட்களுக்கான (Claude Code, Codex, Copilot, Gemini CLI, Antigravity மற்றும் பிற) ஒரு கருவியாகும். உங்கள் ஏஜென்டிடம் TeX மூலக் கோப்பு, arXiv ID, DOI, இணைப்பு அல்லது PDF ஆக ஒரு கட்டுரையைக் கொடுத்து, எந்த மொழி வேண்டும் என்று கூறுங்கள். ஏஜென்ட் மொழிபெயர்க்கும்; மற்ற அனைத்தையும் rosettex பார்த்துக்கொள்ளும்:

- இது கட்டுரையைச் சிறிய எண்ணிடப்பட்ட தாள்களாகப் பிரித்து, சூத்திரங்கள், மேற்கோள்கள் (citations), குறிப்புகள் மற்றும் இணைப்புகளை இடநிரப்பிகளால் (placeholders) மாற்றுகிறது, இதனால் ஏஜென்ட் உரையை மட்டுமே பார்க்கும்;
- இலக்கு மொழியில் எவ்வாறு எழுத வேண்டும் என்பதை ஏஜென்டிடம் கூறுகிறது: நடை, நிறுத்தற்குறிகள் மற்றும் இடைவெளி, அம்மொழிக்கான வெளியிடப்பட்ட நடை வழிகாட்டிகளைப் பின்பற்றி தொழில்நுட்பச் சொற்கள், பெயர்கள் மற்றும் எண்களை எவ்வாறு கையாள்வது;
- எதையும் உருவாக்குவதற்கு (build) முன்பு மொழிபெயர்க்கப்பட்ட ஒவ்வொரு வரியையும் சரிபார்க்கிறது: இடநிரப்பிகள் காக்கப்பட்டுள்ளனவா, எண்கள் மாறாமல் உள்ளனவா, சொற்களஞ்சியச் (glossary) சொற்கள் பின்பற்றப்பட்டுள்ளனவா, எதுவும் மொழிபெயர்க்கப்படாமல் விடப்பட்டுள்ளதா, அசலை விட மிக நீளமாக உள்ளதா என்பதைச் சோதிக்கிறது;
- இது கட்டுரையின் சொந்த வடிவமைப்பில் PDF ஐ உருவாக்குகிறது, மேலும் உரை பொருந்தவில்லை என்றால் எந்த வரிகளைச் சுருக்க வேண்டும் என்பதை ஏஜென்டிடம் துல்லியமாகக் கூறுகிறது.

முடிவில் உள்ள சூத்திரங்கள், மேற்கோள்கள் மற்றும் இணைப்புகள் படங்கள் அல்ல, உண்மையானவை: அவற்றை நீங்கள் தேர்ந்தெடுக்கலாம், நகலெடுக்கலாம் மற்றும் கிளிக் செய்யலாம்.

## இரண்டு வழிகள்

| | TeX மூலக் கோப்பு | PDF |
|---|---|---|
| **உள்ளீடு** | ஒரு கோப்புறை, காப்பகம் (archive), arXiv ID அல்லது இணைப்பு, DOI, அல்லது மூல URL | உரை அடுக்கு (text layer) கொண்ட PDF (உள்ளூர் `.pdf`, DOI, நேரடி PDF URL, அல்லது மூலக் கோப்பு இல்லாத arXiv கட்டுரை) |
| **வெளியீடு** | இலக்கு மொழியில் அதன் சொந்த class மற்றும் தொகுப்புகளுடன் (packages) மீண்டும் தொகுக்கப்பட்ட கட்டுரை | அசல் பக்கங்கள், அதே பெட்டிகளில் எழுதப்பட்ட மொழிபெயர்க்கப்பட்ட உரையுடன் |
| **எப்போது பயன்படுத்த வேண்டும்** | மூலக் கோப்பு கிடைக்கும்போது, மற்றும் எழுதும் திசை மாறும்போது எப்போதும் (உதாரணமாக, ஆங்கிலத்திலிருந்து அரபு) | மூலக் கோப்பு இல்லாதபோது |

rosettex தானாகவே வழியைத் தேர்ந்தெடுக்கிறது: `rosettex fetch` ஒரு arXiv கட்டுரை, DOI அல்லது URL ஐ ஏற்றுக்கொண்டு, TeX மூலக் கோப்பு கிடைக்கும்போது அதைப் பயன்படுத்துகிறது; இல்லையென்றால் PDF ஐப் பயன்படுத்துகிறது. ஒரு DOI PDF ஐக் காட்டும்போது, `prepare` பத்திகள், தலைப்புகள் மற்றும் வரிசைக்குள் உள்ள சூத்திரங்களை இன்னும் தெளிவாகப் பிரிக்க உதவும் வகையில், கட்டுரையின் முழு உரைக்காக `fetch` Europe PMC ஐயும் சரிபார்க்கிறது. PDF வழியில், `rosettex prepare --pages 1-3,7` அந்தப் பக்கங்களை மட்டுமே மொழிபெயர்த்து, மீதமுள்ளவற்றை அசல் மொழியிலேயே விட்டுவிடுகிறது.

## விரைவுத் தொடக்கம்

உங்கள் கோடிங் ஏஜென்டுக்கு இதை அனுப்புங்கள்:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

அனைத்தும் உங்கள் home கோப்புறையில் சேமிக்கப்படும், மேலும் எதையும் பதிவிறக்கும் முன் ஏஜென்ட் உங்களிடம் கேட்கும். பிறகு ஒரு கட்டுரையைக் கேளுங்கள், உதாரணமாக: *"Translate arXiv 1512.03385 into Simplified Chinese and save it as ~/papers/resnet.zh.pdf."*

ஏஜென்ட் கட்டுரையைப் பெற்று, அந்தத் துறைக்கான சொற்களஞ்சியத்தை அமைத்து, தாள் தாளாக மொழிபெயர்த்து, `check` சுட்டிக்காட்டும் பிழைகளைச் சரிசெய்து, PDF ஐ உருவாக்கி, `build` கோரும் வரிகளைச் சுருக்கி, கோப்பு எங்கே உள்ளது என்பதை உங்களுக்குத் தெரிவிக்கும்.

## இது எப்படி வேலை செய்கிறது

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

இதே படிகளைக் கையால் செய்ய:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

ஒவ்வொரு கட்டளையும் `--json` ஐ ஏற்கிறது மற்றும் அடுத்து என்ன இயக்க வேண்டும் என்பதை ஏஜென்டிடம் கூறுகிறது, எனவே மொழிபெயர்ப்பை எந்த நேரத்திலும் நிறுத்தி மீண்டும் தொடரலாம்.

## உங்கள் ஏஜென்டை இணைக்கவும்

ரெப்போசிட்டரி ரூட் ஒரு செருகுநிரல் (plugin): ஒரு skill மற்றும் ஒரு MCP சர்வர். MCP சர்வர் PyPI இல் உள்ள வெளியீட்டிலிருந்து `uvx` மூலம் தொடங்கப்படுகிறது, எனவே [uv](https://docs.astral.sh/uv/) உங்கள் PATH இல் இருக்க வேண்டும். முதல் முறையாக TeX தேவைப்படும்போது, rosettex அதை அமைக்கும் (கீழே [TeX](#tex) ஐப் பார்க்கவும்).

### செருகுநிரலாக நிறுவவும்

| ஹார்னஸ் | கட்டளை |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`, பிறகு `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`, பிறகு `/plugins` (அல்லது செயலியின் Plugins கோப்பகம்) இலிருந்து `rosettex` ஐ நிறுவவும் |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | ரெப்போசிட்டரி URL உடன் *Chat: Install Plugin from Source*, அல்லது `chat.plugins.marketplaces` இல் `20235106-huynk/rosettex` ஐச் சேர்க்கவும் |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`, பிறகு `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`, பிறகு `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`, பிறகு `/plugins` இல் `rosettex` ஐ இயக்கவும் |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`, பிறகு `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install 20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (skill மட்டும்; கீழே உள்ள *சொந்த MCP தொடரியல் கொண்ட ஹார்னஸ்கள்* என்பதிலிருந்து `config.yaml` இல் `goose` பதிவையும் சேர்க்கவும்) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### Skill + MCP சர்வர் (மற்ற எல்லா ஹார்னஸ்களும்)

1. Skill ஐ நிறுவவும்: `rosettex install-skill` (`~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`, மற்றும் Cline, Kiro, Qoder, Trae, CodeBuddy ஆகியவற்றின் skill கோப்புறைகள் இருந்தால் அவற்றிலும் எழுதும்), அல்லது `npx skills add 20235106-huynk/rosettex`.
2. MCP சர்வரைச் சேர்க்கவும். பெரும்பாலான ஹார்னஸ்கள் (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) தங்கள் MCP அமைப்புகளில் இந்த நிலையான தொகுப்பை (standard block) எடுத்துக்கொள்கின்றன:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>சொந்த MCP தொடரியல் கொண்ட ஹார்னஸ்கள்</b></summary>

| ஹார்னஸ் | எங்கே | பதிவு |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` உடன் `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | நிலையான தொகுப்புடன் `"zencoder.mcpServers"` |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | ரெப்போசிட்டரி Settings › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, மற்றும் `copilot-setup-steps.yml` இல் uv ஐ நிறுவவும் |

தொலைநிலை (remote) MCP சர்வர்களை மட்டுமே ஏற்கும் ஹார்னஸ்கள் (Android Studio, Replit, ChatGPT custom MCP) இந்த stdio சர்வரை இயக்க முடியாது; அங்கே skill மற்றும் CLI ஐப் பயன்படுத்தவும். எந்த ஒருங்கிணைப்பும் இல்லாமல், ஏஜென்டிடம் கூறவும்: *"Run `rosettex guide` and follow it."*
</details>

## கையால் நிறுவவும்

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

உங்களுக்கு Python 3.11 அல்லது அதற்குப் பிந்தைய பதிப்பு மற்றும் [uv](https://docs.astral.sh/uv/) தேவை. rosettex என்பது Linux, macOS மற்றும் Windows இல் இயங்கும்.

### TeX

rosettex க்கு LaTeX நிறுவல் தேவை, அதை `rosettex setup` கவனித்துக்கொள்ளும்:

- உங்களிடம் ஏற்கனவே TeX Live அல்லது TinyTeX இருந்தால் (உங்கள் PATH இல் இல்லாவிட்டாலும் கூட), rosettex அதைப் பயன்படுத்தி, விடுபட்ட தொகுப்புகளை மட்டுமே `~/.rosettex` இல் பதிவிறக்கும். உங்கள் சொந்த TeX நிறுவல் ஒருபோதும் மாற்றப்படாது;
- பயன்படுத்தக்கூடிய TeX எதுவும் இல்லையென்றால், `~/.rosettex` இல் ஒரு சிறிய தனிப்பட்ட TinyTeX ஐ நிறுவலாமா என்று கேட்கும் (பதிவிறக்க சுமார் 105 MB) மற்றும் உங்கள் பதிலுக்காகக் காத்திருக்கும்;
- ஒரு குறிப்பிட்ட கட்டுரை அல்லது மொழிக்குத் தேவையான தொகுப்புகள் முதல் முறையாக `build` க்குத் தேவைப்படும்போது தானாகவே நிறுவப்படும்.

sudo இல்லை, கணினித் தொகுப்புகள் (system packages) இல்லை.

### அமைப்புகள்

- `ROSETTEX_HOME`: rosettex தனது TeX மற்றும் நிலையை (state) எங்கே வைத்திருக்கும் (இயல்புநிலை `~/.rosettex`).
- `ROSETTEX_TEXBIN`: rosettex கண்டறியும் TeX `bin` கோப்புறைக்குப் பதிலாகப் பயன்படுத்த வேண்டிய கோப்புறை.

### புதுப்பித்தல் மற்றும் நீக்குதல்

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

நீங்கள் ஒரு செருகுநிரலை நிறுவியிருந்தால் அல்லது உங்கள் ஏஜென்டில் MCP பதிவைச் சேர்த்திருந்தால், அதையும் நீக்கவும்.

## மொழிகள்

சுமார் 50 இலக்கு மொழிகளுக்கான மொழித் தரவு உள்ளது (`src/rosettex/data/langs/`). இவை முழுமையாக (end-to-end) மொழிபெயர்க்கப்பட்டுள்ளன:

| எழுத்துமுறை | மொழிகள் |
|---|---|
| லத்தீன் | வியட்நாமியம், பிரெஞ்சு |
| சிரிலிக் | ரஷ்யன் |
| ஹான், கானா, ஹங்குல் | சீனம் (எளிய மற்றும் பாரம்பரிய), ஜப்பானியம், கொரியன் |
| அரபு (வலமிருந்து இடம்) | அரபு, பாரசீகம், உருது |
| இந்திய மொழிகள் (Indic) | இந்தி, வங்காளம், குஜராத்தி, கன்னடம், தமிழ், தெலுங்கு |
| தென்கிழக்கு ஆசியா | தாய், பர்மியம் |
| எத்தியோப்பிக் | அம்ஹாரிக் |

இந்த மொழிகள் ஒவ்வொன்றிற்கும் அறிவியல் எழுத்துக்கான தனிப்பட்ட நடை விதிகள் உள்ளன (`src/rosettex/data/langs/` இல் உள்ள அதன் கோப்பில்). இந்த எழுத்துமுறைகளுக்கான எழுத்துருக்கள் (Noto மற்றும் Vazirmatn) rosettex உடன் வருகின்றன, மேலும் வெளியீட்டு PDF ஐ இலக்கு மொழியில் தேடவும் நகலெடுக்கவும் முடியும்.

## வரம்புகள்

- PDF வழிக்கு உண்மையான உரை அடுக்கு (text layer) கொண்ட PDF தேவை. ஸ்கேன் செய்யப்பட்ட கட்டுரைகள் (OCR தேவைப்படுபவை) ஆதரிக்கப்படவில்லை.
- PDF வழி அசலின் எழுதும் திசையைத் தக்கவைக்கிறது, எனவே இடமிருந்து வலமாக உள்ள கட்டுரையை வலமிருந்து இடமாக மாற்ற முடியாது. அதற்கு TeX மூலக் கோப்பைப் பயன்படுத்தவும்.
- PDF வழியில், அட்டவணைகளுக்குள் (tables) உள்ள உரை அசல் மொழியிலேயே இருக்கும்.
- செங்குத்து எழுத்துமுறை (vertical writing) மற்றும் PDF படிவங்கள் ஆதரிக்கப்படவில்லை.
- மிகவும் இறுக்கமான வடிவமைப்புகளுக்குக் குறுகிய மொழிபெயர்ப்புகள் தேவைப்படலாம், அதை `build` கேட்கும்.
- `prepare --pages` என்பது PDF வழியில் மட்டுமே செயல்படும் (TeX வழி எப்போதும் முழு கட்டுரையையும் மொழிபெயர்க்கும்).
- கட்டணத் தடை (paywall), உள்நுழைவு அல்லது பாட் சரிபார்ப்புக்குப் பின்னால் உள்ள கட்டுரைகள் பதிவிறக்கப்படுவதில்லை; உங்கள் ஏஜென்ட் திறந்த அணுகல் நகலைக் கண்டறிய முயற்சிக்கும், அல்லது நீங்களே கட்டுரையைப் பதிவிறக்கி உள்ளூர் பாதையைக் கொடுக்கலாம்.

## தனியுரிமை

rosettex உங்கள் கணினியில் இயங்குகிறது. சர்வர் இல்லை, கணக்கு இல்லை, டெலிமெட்ரி இல்லை. நீங்கள் கேட்டதைப் பதிவிறக்க மட்டுமே இது இணையத்திற்குச் செல்கிறது: arxiv.org இலிருந்து கட்டுரை, api.openalex.org மற்றும் api.crossref.org இலிருந்து DOI மெட்டாடேட்டா, www.ebi.ac.uk இலிருந்து திறந்த அணுகல் முழு உரை (Europe PMC, PDF வழியில் மட்டும்), நீங்கள் கொடுத்த வெளியீட்டாளர் அல்லது URL ஹோஸ்டிலிருந்து கோப்பு, github.com மற்றும் mirror.ctan.org இலிருந்து TeX தொகுப்புகள் (நீங்கள் ஒப்புக்கொண்ட பிறகு மட்டுமே), மற்றும் `uvx` MCP சர்வரைத் தொடங்கும்போது PyPI இலிருந்து rosettex தொகுப்பு. உள்ளூர் கட்டுரைகள் ஒருபோதும் பதிவேற்றப்படுவதில்லை.

மொழிபெயர்ப்பை உங்கள் AI ஏஜென்ட் செய்கிறது, எனவே அது தனது மாடல் வழங்குநருக்கு அனுப்பும் உரை அந்த வழங்குநரின் விதிமுறைகளுக்கு உட்பட்டது. மேலும் விவரங்கள் [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md) இல் உள்ளன.

## உரிமம்

MIT, [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE) ஐப் பார்க்கவும். உடன் இணைக்கப்பட்ட எழுத்துருக்கள் SIL Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`) இன் கீழ் உள்ளன. பதிப்புகளுக்கு இடையிலான மாற்றங்கள் [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md) இல் உள்ளன.
