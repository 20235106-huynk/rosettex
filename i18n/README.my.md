<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <b>မြန်မာ</b> · <a href="README.am.md">አማርኛ</a></p>

**သိပ္ပံဆိုင်ရာစာတမ်းတစ်စောင်ကို အခြားဘာသာစကားသို့ ဘာသာပြန်ဆိုပြီး မူရင်းပုံစံအတိုင်း PDF ဖိုင်ပြန်လည်ရယူပါ။**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-my.png" alt="အင်္ဂလိပ်ဘာသာဖြင့် စာတမ်းတစ်စောင်၏ စာမျက်နှာ ၁ (ဘယ်ဘက်) နှင့် rosettex ဖြင့် မြန်မာဘာသာသို့ ပြန်ဆိုထားသော ထိုစာမျက်နှာ (ညာဘက်)" width="900">

<sub>ဘယ်ဘက်- မူရင်းစာတမ်း။ ညာဘက်- ၎င်း၏ TeX ရင်းမြစ်မှ rosettex ဖြင့် ပြုလုပ်ထားသော မြန်မာဘာသာဗားရှင်း။ တူညီသော အပြင်အဆင်၊ တူညီသော ပုံ၊ ဖော်မြူလာများနှင့် ကိုးကားချက်များကို ထိန်းသိမ်းထားသည်။ စာတမ်း- Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0)။</sub>

</div>

## ဤကိရိယာအကြောင်း

rosettex သည် AI coding agent များ (Claude Code, Codex, Copilot, Gemini CLI, Antigravity နှင့် အခြားအရာများ) အတွက် ကိရိယာတစ်ခုဖြစ်သည်။ သင့် agent ထံသို့ စာတမ်းတစ်စောင်ကို TeX source၊ arXiv ID၊ DOI၊ လင့်ခ် သို့မဟုတ် PDF အဖြစ်ပေးပြီး မည်သည့်ဘာသာစကားသို့ ပြန်ဆိုလိုကြောင်း ပြောပြပါ။ ဘာသာပြန်ခြင်းကို agent က လုပ်ဆောင်ပြီး ကျန်အရာအားလုံးကို rosettex က ဆောင်ရွက်ပေးသည်-

- စာတမ်းကို နံပါတ်စဉ်တပ်ထားသော စာရွက်ငယ်များအဖြစ် ခွဲထုတ်ပြီး ဖော်မြူလာများ၊ ကိုးကားချက်များ၊ အညွှန်းများနှင့် လင့်ခ်များကို placeholder များဖြင့် အစားထိုးပေးသောကြောင့် agent သည် စာသားသက်သက်ကိုသာ မြင်ရမည်ဖြစ်သည်၊
- ပစ်မှတ်ဘာသာစကားဖြင့် မည်သို့ရေးသားရမည်ကို agent အား ညွှန်ကြားပေးသည်- ထိုဘာသာစကားအတွက် ထုတ်ဝေထားသော စတိုင်လမ်းညွှန်များအတိုင်း အသုံးအနှုန်းအဆင့်အတန်း၊ ပုဒ်ဖြတ်ပုဒ်ရပ်နှင့် စာလုံးခြားပုံ၊ နည်းပညာဆိုင်ရာ ဝေါဟာရများ၊ အမည်များနှင့် ကိန်းဂဏန်းများကို မည်သို့ကိုင်တွယ်ရမည်ကို ညွှန်ပြသည်၊
- မည်သည့်အရာမှ မတည်ဆောက်မီ ဘာသာပြန်ထားသော စာကြောင်းတိုင်းကို စစ်ဆေးပေးသည်- placeholder များ မပျောက်မပျက် ကျန်ရှိခြင်း၊ ကိန်းဂဏန်းများ မပြောင်းလဲခြင်း၊ ဝေါဟာရစာရင်းပါ စကားလုံးများကို လိုက်နာခြင်း၊ ဘာသာမပြန်ဘဲ ကျန်နေသောအပိုင်း မရှိခြင်း၊ မူရင်းထက် များစွာပိုမရှည်ခြင်းတို့ကို စစ်ဆေးသည်၊
- စာတမ်း၏ မူရင်းပုံစံအတိုင်း PDF ကို တည်ဆောက်ပေးပြီး စာသားမဆံ့ပါက မည်သည့်စာကြောင်းများကို အတိုချုံးရမည်ကို agent ထံ အတိအကျ ပြောပြပေးသည်။

ရလဒ်ထွက် PDF ထဲရှိ ဖော်မြူလာများ၊ ကိုးကားချက်များနှင့် လင့်ခ်များသည် ရုပ်ပုံများမဟုတ်ဘဲ အစစ်အမှန်များဖြစ်သောကြောင့် ရွေးချယ်ခြင်း၊ ကူးယူခြင်းနှင့် နှိပ်ခြင်းများ ပြုလုပ်နိုင်သည်။

## ထည့်သွင်းနည်း နှစ်မျိုး

| | TeX source | PDF |
|---|---|---|
| **ထည့်သွင်းဖိုင်** | ဖိုလ်ဒါ၊ archive၊ arXiv ID သို့မဟုတ် လင့်ခ်၊ DOI သို့မဟုတ် source URL | စာသားအလွှာပါသော PDF (စက်တွင်း `.pdf`၊ DOI၊ PDF တိုက်ရိုက် URL သို့မဟုတ် source မပါသော arXiv စာတမ်း) |
| **ထွက်ရှိဖိုင်** | မူရင်း class နှင့် package များဖြင့် ပစ်မှတ်ဘာသာစကားဖြင့် ပြန်လည် compile လုပ်ထားသော စာတမ်း | မူရင်းစာမျက်နှာများပေါ်ရှိ တူညီသောအကွက်များထဲတွင် ဘာသာပြန်စာသားကို ရေးသွင်းထားသော ဖိုင် |
| **အသုံးပြုရန်သင့်တော်ချိန်** | source ရရှိနိုင်သည့်အခါနှင့် စာရေးသားပုံ ဦးတည်ချက် ပြောင်းလဲသည့်အခါတိုင်း (ဥပမာ- အင်္ဂလိပ်မှ အာရဗီသို့) | source မရှိသည့်အခါ |

rosettex သည် နည်းလမ်းကို အလိုအလျောက် ရွေးချယ်ပေးသည်- `rosettex fetch` သည် arXiv စာတမ်း၊ DOI သို့မဟုတ် URL ကို လက်ခံပြီး TeX source ရရှိနိုင်ပါက ၎င်းကို အသုံးပြုကာ မရှိပါက PDF သို့ ပြောင်းလဲအသုံးပြုသည်။ DOI သည် PDF ဖိုင်တစ်ခုသို့ ညွှန်ပြသည့်အခါ `prepare` က စာပိုဒ်များ၊ ခေါင်းစဉ်များနှင့် စာကြောင်းတွင်း ဖော်မြူလာများကို ပိုမိုသပ်ရပ်စွာ ခွဲထုတ်နိုင်ရန် `fetch` သည် စာတမ်း၏ စာသားအပြည့်အစုံအတွက် Europe PMC ကိုလည်း စစ်ဆေးပေးသည်။ PDF နည်းလမ်းတွင် `rosettex prepare --pages 1-3,7` သည် ထိုစာမျက်နှာများကိုသာ ဘာသာပြန်ပေးပြီး ကျန်စာမျက်နှာများကို မူရင်းဘာသာစကားအတိုင်း ထားရှိသည်။

## အမြန်စတင်ရန်

သင့် coding agent ထံ ဤစာသားကို ပေးပို့ပါ-

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

အရာအားလုံးကို သင့် home ဖိုလ်ဒါထဲတွင် ထည့်သွင်းပေးမည်ဖြစ်ပြီး agent သည် မည်သည့်အရာကိုမဆို ဒေါင်းလုဒ်မလုပ်မီ သင့်အား မေးမြန်းမည်ဖြစ်သည်။ ထို့နောက် စာတမ်းတစ်စောင်ကို တောင်းဆိုပါ၊ ဥပမာ- *"arXiv 1512.03385 ကို ရိုးရှင်းတရုတ်ဘာသာသို့ ပြန်ဆိုပြီး ~/papers/resnet.zh.pdf အဖြစ် သိမ်းဆည်းပါ။"*

agent သည် စာတမ်းကို ရယူပြီး ဘာသာရပ်နယ်ပယ်အတွက် ဝေါဟာရစာရင်းကို ပြင်ဆင်ကာ စာရွက်တစ်ရွက်ချင်းစီ ဘာသာပြန်ပေးမည်၊ `check` က ထောက်ပြသမျှကို ပြင်ဆင်ပြီး PDF တည်ဆောက်မည်၊ `build` က တောင်းဆိုသော စာကြောင်းများကို အတိုချုံးပေးကာ ဖိုင်တည်နေရာကို သင့်အား ပြောပြမည်ဖြစ်သည်။

## အလုပ်လုပ်ပုံ

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

ထိုအဆင့်များကို ကိုယ်တိုင်လုပ်ဆောင်ပုံ-

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

command တိုင်းသည် `--json` ကို လက်ခံပြီး agent အား နောက်တစ်ဆင့် မည်သည်ကို run ရမည်ကို ပြောပြပေးသောကြောင့် ဘာသာပြန်ခြင်းကို မည်သည့်အချိန်တွင်မဆို ရပ်နားပြီး ပြန်လည်ဆက်လက်လုပ်ဆောင်နိုင်သည်။

## သင့် agent နှင့် ချိတ်ဆက်ရန်

repository ၏ root သည် skill တစ်ခုနှင့် MCP server တစ်ခုပါဝင်သော plugin တစ်ခုဖြစ်သည်။ MCP server ကို PyPI ရှိ release မှ `uvx` ဖြင့် စတင်ပေးသောကြောင့် သင့် PATH တွင် [uv](https://docs.astral.sh/uv/) ရှိနေရန် လိုအပ်သည်။ TeX ကို ပထမဆုံးအကြိမ် လိုအပ်သည့်အခါ rosettex က ၎င်းကို တပ်ဆင်ပေးမည် (အောက်ပါ [TeX](#tex) ကို ကြည့်ပါ)။

### plugin အဖြစ် ထည့်သွင်းရန်

| Harness | Command |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`၊ ထို့နောက် `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`၊ ထို့နောက် `/plugins` (သို့မဟုတ် အက်ပ်၏ Plugins directory) မှ `rosettex` ကို ထည့်သွင်းပါ |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | repository URL ဖြင့် *Chat: Install Plugin from Source* ကို သုံးပါ သို့မဟုတ် `chat.plugins.marketplaces` ထဲသို့ `20235106-huynk/rosettex` ကို ထည့်ပါ |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`၊ ထို့နောက် `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; cloud- Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`၊ ထို့နောက် `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`၊ ထို့နောက် `/plugins` တွင် `rosettex` ကို ဖွင့်ပါ |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`၊ ထို့နောက် `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install https://github.com/20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (skill သီးသန့်သာ; အောက်ပါ *ကိုယ်ပိုင် MCP syntax ရှိသော harness များ* မှ `goose` စာကြောင်းကို `config.yaml` ထဲသို့လည်း ထည့်ပါ) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### Skill + MCP server (အခြား harness အားလုံး)

1. skill ကို ထည့်သွင်းပါ- `rosettex install-skill` (`~/.agents/skills`၊ `~/.claude/skills`၊ `~/.gemini/config/skills` နှင့် Cline၊ Kiro၊ Qoder၊ Trae၊ CodeBuddy skill ဖိုလ်ဒါများ ရှိနေပါက ၎င်းတို့ထဲသို့ ရေးသွင်းပေးသည်) သို့မဟုတ် `npx skills add 20235106-huynk/rosettex`။
2. MCP server ကို ထည့်သွင်းပါ။ harness အများစု (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) သည် ၎င်းတို့၏ MCP settings ထဲတွင် စံသတ်မှတ်ထားသော block ကို လက်ခံသည်-

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>ကိုယ်ပိုင် MCP syntax ရှိသော harness များ</b></summary>

| Harness | နေရာ | ထည့်သွင်းရန် |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` တွင် `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | စံသတ်မှတ်ထားသော block နှင့်အတူ `"zencoder.mcpServers"` |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | repository Settings › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]` နှင့် `copilot-setup-steps.yml` တွင် uv ထည့်သွင်းပါ |

remote MCP server များကိုသာ လက်ခံသော harness များ (Android Studio, Replit, ChatGPT custom MCP) သည် ဤ stdio server ကို run နိုင်မည်မဟုတ်ပါ။ ထိုနေရာများတွင် skill နှင့် CLI ကို အသုံးပြုပါ။ မည်သည့်ချိတ်ဆက်မှုမျှ မရှိပါက agent ကို *"`rosettex guide` ကို run ပြီး ၎င်းအတိုင်း လိုက်နာပါ"* ဟု ပြောပါ။
</details>

## ကိုယ်တိုင် ထည့်သွင်းရန်

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

Python 3.11 သို့မဟုတ် ၎င်းထက်မြင့်သောဗားရှင်းနှင့် [uv](https://docs.astral.sh/uv/) လိုအပ်သည်။ rosettex သည် Linux၊ macOS နှင့် Windows တို့တွင် အလုပ်လုပ်သည်။

### TeX

rosettex သည် LaTeX တပ်ဆင်မှုတစ်ခု လိုအပ်ပြီး `rosettex setup` က ၎င်းကို ဆောင်ရွက်ပေးသည်-

- သင့်တွင် TeX Live သို့မဟုတ် TinyTeX ရှိပြီးသားဖြစ်ပါက (PATH ထဲတွင် မရှိသည့်တိုင်) rosettex သည် ၎င်းကို အသုံးပြုပြီး လိုအပ်နေသော package များကိုသာ `~/.rosettex` ထဲသို့ ဒေါင်းလုဒ်လုပ်ပေးသည်။ သင့်မူလ TeX တပ်ဆင်မှုကို မည်သည့်အခါမျှ မပြောင်းလဲပါ။
- အသုံးပြုနိုင်သော TeX မရှိပါက `~/.rosettex` ထဲတွင် သီးသန့် TinyTeX အသေးစား (ဒေါင်းလုဒ်အရွယ်အစား 105 MB ခန့်) ထည့်သွင်းရန် ကမ်းလှမ်းပြီး သင့်အဖြေကို စောင့်ဆိုင်းမည်ဖြစ်သည်။
- သက်ဆိုင်ရာ စာတမ်း သို့မဟုတ် ဘာသာစကားတစ်ခုအတွက် လိုအပ်သော package များကို `build` က ပထမဆုံးအကြိမ် လိုအပ်သည့်အခါ အလိုအလျောက် ထည့်သွင်းပေးသည်။

sudo မလိုအပ်ပါ၊ system package များ မလိုအပ်ပါ။

### ဆက်တင်များ

- `ROSETTEX_HOME`: rosettex ၏ TeX နှင့် state များကို သိမ်းဆည်းသည့်နေရာ (ပုံသေ `~/.rosettex`)။
- `ROSETTEX_TEXBIN`: rosettex ရှာဖွေတွေ့ရှိမည့် TeX `bin` ဖိုလ်ဒါအစား အသုံးပြုမည့် ဖိုလ်ဒါ။

### အပ်ဒိတ်လုပ်ခြင်းနှင့် ဖယ်ရှားခြင်း

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

သင့် agent ထဲတွင် plugin ထည့်သွင်းထားပါက သို့မဟုတ် MCP entry ထည့်ထားပါက ၎င်းတို့ကိုလည်း ဖယ်ရှားပါ။

## ဘာသာစကားများ

ပစ်မှတ်ဘာသာစကား ၅၀ ခန့်အတွက် ဘာသာစကားဒေတာ (`src/rosettex/data/langs/`) ရှိသည်။ ဤဘာသာစကားများကို အစမှအဆုံး ဘာသာပြန်ဆို စမ်းသပ်ပြီးဖြစ်သည်-

| အက္ခရာစနစ် | ဘာသာစကားများ |
|---|---|
| လက်တင် | ဗီယက်နမ်၊ ပြင်သစ် |
| ဆီရီလစ် | ရုရှား |
| ဟန်၊ ခါန၊ ဟန်ဂုလ် | တရုတ် (ရိုးရှင်းနှင့် ရိုးရာ)၊ ဂျပန်၊ ကိုရီးယား |
| အာရဗီ (ညာမှဘယ်သို့) | အာရဗီ၊ ပါရှန်း၊ အူရဒူ |
| အိန္ဒိယနွယ် | ဟိန္ဒီ၊ ဘင်္ဂါလီ၊ ဂူဂျာရတီ၊ ကန်နာဒါ၊ တမီးလ်၊ တေလဂူ |
| အရှေ့တောင်အာရှ | ထိုင်း၊ မြန်မာ |
| အီသီယိုးပီးယား | အမ်ဟာရစ် |

ဤဘာသာစကားတစ်ခုစီတိုင်းတွင် သိပ္ပံဆိုင်ရာ အရေးအသားအတွက် ကိုယ်ပိုင်စတိုင်စည်းမျဉ်းများ (`src/rosettex/data/langs/` ရှိ ၎င်း၏ဖိုင်တွင်) ရှိပါသည်။ ဤအက္ခရာစနစ်များအတွက် ဖောင့်များ (Noto နှင့် Vazirmatn) သည် rosettex တွင် တစ်ပါတည်းပါရှိပြီး ထွက်ရှိလာသော PDF ကို ပစ်မှတ်ဘာသာစကားဖြင့် ရှာဖွေခြင်းနှင့် ကူးယူခြင်းများ ပြုလုပ်နိုင်သည်။

## ကန့်သတ်ချက်များ

- PDF နည်းလမ်းသည် စာသားအလွှာအစစ်ပါသော PDF လိုအပ်သည်။ စကင်န်ဖတ်ထားသော စာတမ်းများ (OCR လိုအပ်မည့်ဖိုင်များ) ကို ပံ့ပိုးမထားပါ။
- PDF နည်းလမ်းသည် မူရင်းစာတမ်း၏ စာရေးသားပုံ ဦးတည်ချက်ကို ထိန်းသိမ်းထားသောကြောင့် ဘယ်မှညာသို့ ရေးထားသော စာတမ်းကို ညာမှဘယ်သို့ ပြောင်းလဲနိုင်မည်မဟုတ်ပါ။ ထိုအတွက် TeX source ကို အသုံးပြုပါ။
- PDF နည်းလမ်းတွင် ဇယားများအတွင်းရှိ စာသားသည် မူရင်းဘာသာစကားအတိုင်းသာ ကျန်ရှိမည်ဖြစ်သည်။
- ဒေါင်လိုက်ရေးသားမှုနှင့် PDF ဖောင်များကို ပံ့ပိုးမထားပါ။
- အလွန်ကျပ်တည်းသော စာမျက်နှာပုံစံများတွင် ပိုတိုသော ဘာသာပြန်စာသား လိုအပ်နိုင်ပြီး `build` က ၎င်းကို တောင်းဆိုမည်ဖြစ်သည်။
- `prepare --pages` သည် PDF နည်းလမ်းတွင်သာ အလုပ်လုပ်သည် (TeX နည်းလမ်းသည် စာတမ်းတစ်ခုလုံးကို အမြဲဘာသာပြန်သည်)။
- ငွေပေးချေရသော နံရံ (paywall)၊ အကောင့်ဝင်ရန်လိုအပ်ချက် သို့မဟုတ် bot စစ်ဆေးမှုနောက်ကွယ်ရှိ စာတမ်းများကို ဒေါင်းလုဒ်မလုပ်ပါ။ သင့် agent က အခမဲ့ဖတ်ရှုနိုင်သော မိတ္တူတစ်စောင်ကို ရှာဖွေကြည့်မည်ဖြစ်သည်၊ သို့မဟုတ် သင်ကိုယ်တိုင် စာတမ်းကို ဒေါင်းလုဒ်လုပ်ပြီး စက်တွင်းလမ်းကြောင်းကို ပေးနိုင်သည်။

## ကိုယ်ရေးအချက်အလက် လုံခြုံရေး

rosettex သည် သင့်ကွန်ပျူတာပေါ်တွင်သာ အလုပ်လုပ်သည်။ ဆာဗာ မရှိပါ၊ အကောင့် မရှိပါ၊ telemetry မရှိပါ။ သင်တောင်းဆိုသည့်အရာကို ဒေါင်းလုဒ်လုပ်ရန်အတွက်သာ အွန်လိုင်းချိတ်ဆက်သည်- arxiv.org မှ စာတမ်း၊ api.openalex.org နှင့် api.crossref.org မှ DOI metadata၊ www.ebi.ac.uk မှ အခမဲ့ဖတ်ရှုနိုင်သော စာသားအပြည့်အစုံ (Europe PMC၊ PDF နည်းလမ်းအတွက်သာ)၊ သင်ပေးထားသော ထုတ်ဝေသူ သို့မဟုတ် URL host မှ ဖိုင်၊ github.com နှင့် mirror.ctan.org မှ TeX package များ (သင်သဘောတူပြီးမှသာ) နှင့် `uvx` က MCP server ကို စတင်သည့်အခါ PyPI မှ rosettex package တို့ဖြစ်သည်။ စက်တွင်းရှိ စာတမ်းများကို မည်သည့်အခါမျှ upload မလုပ်ပါ။

ဘာသာပြန်ခြင်းကို သင့် AI agent က လုပ်ဆောင်သောကြောင့် ၎င်း၏ model provider ထံ ပေးပို့သော စာသားများသည် ထို provider ၏ စည်းကမ်းချက်များအောက်တွင် အကျုံးဝင်သည်။ အသေးစိတ်ကို [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md) တွင် ကြည့်ပါ။

## လိုင်စင်

MIT ဖြစ်သည်၊ [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE) ကို ကြည့်ပါ။ တစ်ပါတည်းပါရှိသော ဖောင့်များသည် SIL Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`) အောက်တွင် ရှိသည်။ ဗားရှင်းများအကြား ပြောင်းလဲမှုများကို [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md) တွင် ဖော်ပြထားသည်။
