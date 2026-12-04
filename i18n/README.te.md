<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <b>తెలుగు</b> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**ఒక శాస్త్రీయ పత్రాన్ని మరొక భాషలోకి అనువదించి, అసలు దానిలాగే కనిపించే PDF ని తిరిగి పొందండి.**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-te.png" alt="ఆంగ్లంలో ఉన్న పత్రం యొక్క పేజీ 1 (ఎడమ) మరియు rosettex ద్వారా తెలుగులోకి అనువదించబడిన అదే పేజీ (కుడి)" width="900">

<sub>ఎడమ: అసలు పత్రం. కుడి: దాని TeX సోర్స్ నుండి rosettex తో రూపొందించిన తెలుగు వెర్షన్. అదే లేఅవుట్, అదే చిత్రం, సూత్రాలు మరియు సైటేషన్లు అలాగే ఉంచబడ్డాయి. పత్రం: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0).</sub>

</div>

## ఇది ఏమిటి

rosettex అనేది AI కోడింగ్ ఏజెంట్ల (Claude Code, Codex, Copilot, Gemini CLI, Antigravity మరియు ఇతరులు) కోసం ఒక సాధనం. మీరు మీ ఏజెంట్‌కు TeX సోర్స్, arXiv ID, DOI, లింక్ లేదా PDF రూపంలో ఒక పత్రాన్ని ఇచ్చి, ఏ భాష కావాలో చెబుతారు. ఏజెంట్ అనువాదం చేస్తుంది; మిగతావన్నీ rosettex చూసుకుంటుంది:

- ఇది పత్రాన్ని చిన్న సంఖ్యలు గల షీట్‌లుగా విభజిస్తుంది మరియు సూత్రాలు, సైటేషన్లు, రిఫరెన్స్‌లు మరియు లింక్‌లను ప్లేస్‌హోల్డర్లతో భర్తీ చేస్తుంది, తద్వారా ఏజెంట్‌కు కేవలం గద్యం మాత్రమే కనిపిస్తుంది;
- లక్ష్య భాషలో ఎలా రాయాలో ఏజెంట్‌కు చెబుతుంది: శైలి, విరామ చిహ్నాలు మరియు ఖాళీలు, ఆ భాష కోసం ప్రచురించబడిన శైలి మార్గదర్శకాలను అనుసరించి సాంకేతిక పదాలు, పేర్లు మరియు సంఖ్యలను ఎలా నిర్వహించాలో వివరిస్తుంది;
- ఏదైనా బిల్డ్ చేయడానికి ముందు ప్రతి అనువదించిన లైన్‌ను ఇది తనిఖీ చేస్తుంది: ప్లేస్‌హోల్డర్లు అలాగే ఉన్నాయా, సంఖ్యలు మారలేదా, గ్లాసరీ పదాలను పాటించారా, ఏదీ అనువదించకుండా వదిలేయలేదా, అసలు దానికంటే మరీ పొడవుగా లేదా అని చూస్తుంది;
- ఇది పత్రం యొక్క స్వంత లేఅవుట్‌లో PDF ని బిల్డ్ చేస్తుంది మరియు టెక్స్ట్ పట్టకపోతే ఏ లైన్లను కుదించాలో ఏజెంట్‌కు ఖచ్చితంగా చెబుతుంది.

ఫలితంలో ఉండే సూత్రాలు, సైటేషన్లు మరియు లింక్‌లు చిత్రాలు కావు, అవి అసలైనవి: మీరు వాటిని ఎంచుకోవచ్చు, కాపీ చేయవచ్చు మరియు క్లిక్ చేయవచ్చు.

## రెండు మార్గాలు

| | TeX సోర్స్ | PDF |
|---|---|---|
| **ఇన్‌పుట్** | ఒక ఫోల్డర్, ఆర్కైవ్, arXiv ID లేదా లింక్, DOI, లేదా సోర్స్ URL | టెక్స్ట్ లేయర్ ఉన్న PDF (స్థానిక `.pdf`, DOI, నేరుగా PDF URL, లేదా సోర్స్ లేని arXiv పత్రం) |
| **అవుట్‌పుట్** | తన స్వంత క్లాస్ మరియు ప్యాకేజీలతో లక్ష్య భాషలో మళ్లీ కంపైల్ చేయబడిన పత్రం | అసలు పేజీలు, అవే బాక్స్‌లలో వ్రాసిన అనువదించిన టెక్స్ట్‌తో |
| **ఎప్పుడు ఉపయోగించాలి** | సోర్స్ అందుబాటులో ఉన్నప్పుడు, మరియు వ్రాసే దిశ మారినప్పుడు ఎల్లప్పుడూ (ఉదాహరణకు, ఇంగ్లీష్ నుండి అరబిక్) | సోర్స్ లేనప్పుడు |

rosettex స్వయంగా మార్గాన్ని ఎంచుకుంటుంది: `rosettex fetch` ఒక arXiv పత్రం, DOI లేదా URL ని అంగీకరిస్తుంది మరియు TeX సోర్స్ అందుబాటులో ఉన్నప్పుడు దానిని ఉపయోగిస్తుంది, లేకపోతే PDF ని ఉపయోగిస్తుంది. ఒక DOI PDF కి దారితీసినప్పుడు, `prepare` పేరాలు, శీర్షికలు మరియు ఇన్‌లైన్ సూత్రాలను మరింత శుభ్రంగా విభజించడానికి `fetch` పత్రం యొక్క పూర్తి టెక్స్ట్ కోసం Europe PMC ని కూడా తనిఖీ చేస్తుంది. PDF మార్గంలో, `rosettex prepare --pages 1-3,7` ఆ పేజీలను మాత్రమే అనువదిస్తుంది మరియు మిగిలిన వాటిని అసలు భాషలోనే వదిలేస్తుంది.

## త్వరిత ప్రారంభం

మీ కోడింగ్ ఏజెంట్‌కు దీనిని పంపండి:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

అన్నీ మీ హోమ్ ఫోల్డర్‌లో సేవ్ అవుతాయి, మరియు ఏదైనా డౌన్‌లోడ్ చేసే ముందు ఏజెంట్ మిమ్మల్ని అడుగుతుంది. తర్వాత ఒక పత్రాన్ని అడగండి, ఉదాహరణకు: *"Translate arXiv 1512.03385 into Simplified Chinese and save it as ~/papers/resnet.zh.pdf."*

ఏజెంట్ పత్రాన్ని తెస్తుంది, ఆ రంగానికి గ్లాసరీని సిద్ధం చేస్తుంది, షీట్ తర్వాత షీట్ అనువదిస్తుంది, `check` చూపే లోపాలను సరిచేస్తుంది, PDF ని బిల్డ్ చేస్తుంది, `build` అడిగే లైన్లను కుదిస్తుంది, మరియు ఫైల్ ఎక్కడ ఉందో మీకు చెబుతుంది.

## ఇది ఎలా పనిచేస్తుంది

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

ఇవే దశలను చేతితో చేయడానికి:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

ప్రతి కమాండ్ `--json` ని అంగీకరిస్తుంది మరియు తర్వాత ఏమి రన్ చేయాలో ఏజెంట్‌కు చెబుతుంది, కాబట్టి అనువాదాన్ని ఏ సమయంలోనైనా ఆపి మళ్లీ ప్రారంభించవచ్చు.

## మీ ఏజెంట్‌ను కనెక్ట్ చేయండి

రిపోజిటరీ రూట్ ఒక ప్లగిన్: ఒక స్కిల్ మరియు ఒక MCP సర్వర్. MCP సర్వర్ PyPI లోని విడుదల నుండి `uvx` తో ప్రారంభమవుతుంది, కాబట్టి [uv](https://docs.astral.sh/uv/) మీ PATH లో ఉండాలి. మొదటిసారి TeX అవసరమైనప్పుడు, rosettex దానిని సెటప్ చేస్తుంది (క్రింద [TeX](#tex) చూడండి).

### ప్లగిన్‌గా ఇన్‌స్టాల్ చేయండి

| హార్నెస్ | కమాండ్ |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`, తర్వాత `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`, తర్వాత `/plugins` (లేదా యాప్‌లోని Plugins డైరెక్టరీ) నుండి `rosettex` ని ఇన్‌స్టాల్ చేయండి |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | రిపోజిటరీ URL తో *Chat: Install Plugin from Source*, లేదా `chat.plugins.marketplaces` కు `20235106-huynk/rosettex` ని జోడించండి |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`, తర్వాత `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`, తర్వాత `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`, తర్వాత `/plugins` లో `rosettex` ని ఎనేబుల్ చేయండి |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`, తర్వాత `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install 20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (స్కిల్ మాత్రమే; క్రింద ఉన్న *స్వంత MCP సింటాక్స్ ఉన్న హార్నెస్‌లు* నుండి `config.yaml` కి `goose` ఎంట్రీని కూడా జోడించండి) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### స్కిల్ + MCP సర్వర్ (మిగతా అన్ని హార్నెస్‌లు)

1. స్కిల్‌ని ఇన్‌స్టాల్ చేయండి: `rosettex install-skill` (`~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`, మరియు Cline, Kiro, Qoder, Trae, CodeBuddy స్కిల్ ఫోల్డర్లు ఉంటే వాటిలో వ్రాస్తుంది), లేదా `npx skills add 20235106-huynk/rosettex`.
2. MCP సర్వర్‌ను జోడించండి. చాలా హార్నెస్‌లు (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) తమ MCP సెట్టింగ్‌లలో ఈ ప్రామాణిక బ్లాక్‌ను తీసుకుంటాయి:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>స్వంత MCP సింటాక్స్ ఉన్న హార్నెస్‌లు</b></summary>

| హార్నెస్ | ఎక్కడ | ఎంట్రీ |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` తో `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | ప్రామాణిక బ్లాక్‌తో `"zencoder.mcpServers"` |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | రిపోజిటరీ Settings › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, మరియు `copilot-setup-steps.yml` లో uv ని ఇన్‌స్టాల్ చేయండి |

కేవలం రిమోట్ MCP సర్వర్లను మాత్రమే అంగీకరించే హార్నెస్‌లు (Android Studio, Replit, ChatGPT custom MCP) ఈ stdio సర్వర్‌ను రన్ చేయలేవు; అక్కడ స్కిల్ మరియు CLI ని ఉపయోగించండి. ఎలాంటి ఇంటిగ్రేషన్ లేకుండా, ఏజెంట్‌కు ఇలా చెప్పండి: *"Run `rosettex guide` and follow it."*
</details>

## చేతితో ఇన్‌స్టాల్ చేయండి

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

మీకు Python 3.11 లేదా కొత్త వెర్షన్ మరియు [uv](https://docs.astral.sh/uv/) అవసరం. rosettex అనేది Linux, macOS మరియు Windows లో పనిచేస్తుంది.

### TeX

rosettex కు LaTeX ఇన్‌స్టాలేషన్ అవసరం, మరియు `rosettex setup` దానిని చూసుకుంటుంది:

- మీ వద్ద ఇప్పటికే TeX Live లేదా TinyTeX ఉంటే (మీ PATH లో లేకపోయినా సరే), rosettex దానిని ఉపయోగిస్తుంది మరియు లేని ప్యాకేజీలను మాత్రమే `~/.rosettex` లోకి డౌన్‌లోడ్ చేస్తుంది. మీ స్వంత TeX ఇన్‌స్టాలేషన్ ఎప్పటికీ మార్చబడదు;
- ఉపయోగించగల TeX లేకపోతే, `~/.rosettex` లో ఒక చిన్న ప్రైవేట్ TinyTeX ని ఇన్‌స్టాల్ చేయమని అడుగుతుంది (డౌన్‌లోడ్ చేయడానికి సుమారు 105 MB) మరియు మీ సమాధానం కోసం వేచి ఉంటుంది;
- ఒక నిర్దిష్ట పత్రం లేదా భాషకు అవసరమైన ప్యాకేజీలు మొదటిసారి `build` కు అవసరమైనప్పుడు స్వయంచాలకంగా ఇన్‌స్టాల్ చేయబడతాయి.

sudo లేదు, సిస్టమ్ ప్యాకేజీలు లేవు.

### సెట్టింగ్‌లు

- `ROSETTEX_HOME`: rosettex తన TeX మరియు స్థితిని (state) ఎక్కడ ఉంచుతుంది (డిఫాల్ట్ `~/.rosettex`).
- `ROSETTEX_TEXBIN`: rosettex కనుగొనే TeX `bin` ఫోల్డర్‌కు బదులుగా ఉపయోగించాల్సిన ఫోల్డర్.

### అప్‌డేట్ మరియు అన్‌ఇన్‌స్టాల్

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

మీరు ప్లగిన్‌ను ఇన్‌స్టాల్ చేసి ఉంటే లేదా మీ ఏజెంట్‌కు MCP ఎంట్రీని జోడించి ఉంటే, దానిని కూడా తొలగించండి.

## భాషలు

సుమారు 50 లక్ష్య భాషల కోసం భాషా డేటా ఉంది (`src/rosettex/data/langs/`). వీటిని పూర్తిగా (end-to-end) అనువదించడం జరిగింది:

| లిపి | భాషలు |
|---|---|
| లాటిన్ | వియత్నామీస్, ఫ్రెంచ్ |
| సిరిలిక్ | రష్యన్ |
| హాన్, కానా, హంగుల్ | చైనీస్ (సరళీకృత మరియు సాంప్రదాయ), జపనీస్, కొరియన్ |
| అరబిక్ (కుడి నుండి ఎడమకు) | అరబిక్, పర్షియన్, ఉర్దూ |
| భారతీయ (Indic) | హిందీ, బెంగాలీ, గుజరాతీ, కన్నడ, తమిళం, తెలుగు |
| ఆగ్నేయాసియా | థాయ్, బర్మీస్ |
| ఇథియోపిక్ | అమ్హారిక్ |

ఈ భాషలలో ప్రతిదానికీ శాస్త్రీయ రచన కోసం దాని స్వంత శైలి నియమాలు ఉన్నాయి (`src/rosettex/data/langs/` లోని దాని ఫైల్‌లో). ఈ లిపుల కోసం ఫాంట్లు (Noto మరియు Vazirmatn) rosettex తో పాటు వస్తాయి, మరియు అవుట్‌పుట్ PDF ని లక్ష్య భాషలో శోధించవచ్చు మరియు కాపీ చేయవచ్చు.

## పరిమితులు

- PDF మార్గానికి నిజమైన టెక్స్ట్ లేయర్ ఉన్న PDF అవసరం. స్కాన్ చేసిన పత్రాలు (OCR అవసరమైనవి) సపోర్ట్ చేయబడవు.
- PDF మార్గం అసలు దాని వ్రాసే దిశను అలాగే ఉంచుతుంది, కాబట్టి ఎడమ నుండి కుడికి ఉన్న పత్రాన్ని కుడి నుండి ఎడమకు మార్చలేదు. దాని కోసం TeX సోర్స్ ఉపయోగించండి.
- PDF మార్గంలో, పట్టికల (tables) లోపల ఉన్న టెక్స్ట్ అసలు భాషలోనే ఉంటుంది.
- నిలువు వ్రాత (vertical writing) మరియు PDF ఫారమ్‌లు సపోర్ట్ చేయబడవు.
- చాలా బిగుతుగా ఉండే లేఅవుట్‌లకు చిన్న అనువాదాలు అవసరం కావచ్చు, దానిని `build` అడుగుతుంది.
- `prepare --pages` కేవలం PDF మార్గంలో మాత్రమే పనిచేస్తుంది (TeX మార్గం ఎల్లప్పుడూ మొత్తం పత్రాన్ని అనువదిస్తుంది).
- పేవాల్, లాగిన్ లేదా బాట్ తనిఖీ వెనుక ఉన్న పత్రాలు డౌన్‌లోడ్ చేయబడవు; మీ ఏజెంట్ ఓపెన్ కాపీని కనుగొనడానికి ప్రయత్నిస్తుంది, లేదా మీరే పత్రాన్ని డౌన్‌లోడ్ చేసి స్థానిక పాత్ ఇవ్వవచ్చు.

## గోప్యత

rosettex మీ కంప్యూటర్‌లో నడుస్తుంది. సర్వర్ లేదు, ఖాతా లేదు మరియు టెలిమెట్రీ లేదు. మీరు అడిగిన వాటిని డౌన్‌లోడ్ చేయడానికి మాత్రమే ఇది ఆన్‌లైన్‌లోకి వెళుతుంది: arxiv.org నుండి పత్రం, api.openalex.org మరియు api.crossref.org నుండి DOI మెటాడేటా, www.ebi.ac.uk నుండి ఓపెన్-యాక్సెస్ పూర్తి టెక్స్ట్ (Europe PMC, PDF మార్గంలో మాత్రమే), మీరు ఇచ్చిన ప్రచురణకర్త లేదా URL హోస్ట్ నుండి ఫైల్, github.com మరియు mirror.ctan.org నుండి TeX ప్యాకేజీలు (మీరు అంగీకరించిన తర్వాత మాత్రమే), మరియు `uvx` MCP సర్వర్‌ను ప్రారంభించినప్పుడు PyPI నుండి rosettex ప్యాకేజీ. స్థానిక పత్రాలు ఎప్పుడూ అప్‌లోడ్ చేయబడవు.

అనువాదాన్ని స్వయంగా మీ AI ఏజెంట్ చేస్తుంది, కాబట్టి అది తన మోడల్ ప్రొవైడర్‌కు పంపే టెక్స్ట్ ఆ ప్రొవైడర్ నిబంధనలకు లోబడి ఉంటుంది. మరిన్ని వివరాలు [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md) లో ఉన్నాయి.

## లైసెన్స్

MIT, [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE) చూడండి. జతచేయబడిన ఫాంట్లు SIL Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`) కింద ఉన్నాయి. వెర్షన్‌ల మధ్య మార్పులు [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md) లో ఉన్నాయి.
