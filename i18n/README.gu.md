<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <b>ગુજરાતી</b> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**વૈજ્ઞાનિક પેપરનો બીજી ભાષામાં અનુવાદ કરો અને મૂળ જેવી જ દેખાતી PDF પાછી મેળવો.**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-gu.png" alt="અંગ્રેજીમાં પેપરનું પાનું 1 (ડાબે) અને rosettex દ્વારા ગુજરાતીમાં અનુવાદિત એ જ પાનું (જમણે)" width="900">

<sub>ડાબે: મૂળ પેપર. જમણે: તેના TeX સોર્સમાંથી rosettex વડે બનાવેલી ગુજરાતી આવૃત્તિ. એ જ લેઆઉટ, એ જ આકૃતિ, સૂત્રો અને સાઇટેશન જળવાયા છે. પેપર: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0).</sub>

</div>

## તે શું છે

rosettex એ AI કોડિંગ એજન્ટ્સ (Claude Code, Codex, Copilot, Gemini CLI, Antigravity અને અન્ય) માટેનું એક ટૂલ છે. તમે તમારા એજન્ટને TeX સોર્સ, arXiv ID, DOI, લિંક અથવા PDF તરીકે પેપર આપો છો અને કઈ ભાષા જોઈએ છે તે કહો છો. એજન્ટ અનુવાદ કરે છે; બાકીનું બધું કામ rosettex સંભાળે છે:

- તે પેપરને નાની ક્રમાંકિત શીટ્સમાં વહેંચે છે અને સૂત્રો, સાઇટેશન, સંદર્ભો અને લિંક્સને પ્લેસહોલ્ડર્સથી બદલે છે, જેથી એજન્ટને ફક્ત સાદું લખાણ જ દેખાય;
- તે એજન્ટને જણાવે છે કે લક્ષ્ય ભાષામાં કેવી રીતે લખવું: ભાષાશૈલી, વિરામચિહ્નો અને સ્પેસિંગ, તથા તે ભાષા માટે પ્રકાશિત સ્ટાઇલ ગાઇડ્સને અનુસરીને તકનીકી શબ્દો, નામો અને સંખ્યાઓને કેવી રીતે સંભાળવા;
- કંઈપણ બિલ્ડ થાય તે પહેલાં તે દરેક અનુવાદિત લાઇન તપાસે છે: પ્લેસહોલ્ડર્સ જળવાયા છે કે નહીં, સંખ્યાઓ બદલાઈ નથી ને, શબ્દાવલિ (glossary) ના શબ્દોનું પાલન થયું છે કે નહીં, કંઈ અનુવાદ વિના રહી ગયું નથી ને, અને કંઈ મૂળ કરતાં ઘણું લાંબું તો નથી ને;
- તે પેપરના પોતાના લેઆઉટમાં PDF બિલ્ડ કરે છે અને જો લખાણ સમાતું ન હોય તો એજન્ટને બરાબર જણાવે છે કે કઈ લાઇનો ટૂંકી કરવી.

પરિણામમાં સૂત્રો, સાઇટેશન અને લિંક્સ ચિત્રો નહીં પણ વાસ્તવિક હોય છે: તમે તેમને સિલેક્ટ, કોપી અને ક્લિક કરી શકો છો.

## બે રસ્તા

| | TeX સોર્સ | PDF |
|---|---|---|
| **ઇનપુટ** | ફોલ્ડર, આર્કાઇવ, arXiv ID અથવા લિંક, DOI, અથવા સોર્સ URL | ટેક્સ્ટ લેયર ધરાવતી PDF (સ્થાનિક `.pdf`, DOI, સીધું PDF URL, અથવા સોર્સ વિનાનું arXiv પેપર) |
| **આઉટપુટ** | પોતાના ક્લાસ અને પેકેજો સાથે લક્ષ્ય ભાષામાં ફરીથી કમ્પાઇલ કરેલું પેપર | મૂળ પાનાં, જેમાં અનુવાદિત લખાણ એ જ બોક્સમાં લખાયેલું હોય છે |
| **ક્યારે વાપરવું** | જ્યારે સોર્સ ઉપલબ્ધ હોય, અને લેખનની દિશા બદલાતી હોય ત્યારે હંમેશા (ઉદાહરણ તરીકે, અંગ્રેજીમાંથી અરબી) | જ્યારે સોર્સ ઉપલબ્ધ ન હોય |

rosettex જાતે જ રસ્તો પસંદ કરે છે: `rosettex fetch` એ arXiv પેપર, DOI અથવા URL સ્વીકારે છે અને જ્યારે TeX સોર્સ ઉપલબ્ધ હોય ત્યારે તે વાપરે છે, અને ન હોય તો PDF વાપરે છે. જ્યારે DOI કોઈ PDF તરફ દોરી જાય છે, ત્યારે `fetch` પેપરના સંપૂર્ણ લખાણ માટે Europe PMC પણ તપાસે છે જેથી `prepare` ફકરા, શીર્ષકો અને ઇનલાઇન સૂત્રોને વધુ સ્વચ્છ રીતે અલગ કરી શકે. PDF રસ્તા પર, `rosettex prepare --pages 1-3,7` ફક્ત તે જ પાનાંનો અનુવાદ કરે છે અને બાકીનાં પાનાં મૂળ ભાષામાં જ રહેવા દે છે.

## ઝડપી શરૂઆત

તમારા કોડિંગ એજન્ટને આ મોકલો:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

બધું તમારા હોમ ફોલ્ડરમાં જાય છે, અને એજન્ટ કંઈપણ ડાઉનલોડ કરતાં પહેલાં તમને પૂછે છે. પછી પેપર માટે કહો, ઉદાહરણ તરીકે: *"Translate arXiv 1512.03385 into Simplified Chinese and save it as ~/papers/resnet.zh.pdf."*

એજન્ટ પેપર લાવે છે, તે વિષય માટે શબ્દાવલિ તૈયાર કરે છે, શીટ દર શીટ અનુવાદ કરે છે, `check` જે ભૂલો બતાવે તે સુધારે છે, PDF બિલ્ડ કરે છે, `build` જે લાઇનો ટૂંકી કરવાનું કહે તે ટૂંકી કરે છે, અને ફાઇલ ક્યાં છે તે તમને જણાવે છે.

## તે કેવી રીતે કામ કરે છે

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

આ જ પગલાં જાતે કરવા માટે:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

દરેક કમાન્ડ `--json` સ્વીકારે છે અને એજન્ટને આગળ શું ચલાવવું તે જણાવે છે, જેથી અનુવાદને કોઈપણ સમયે રોકીને ફરીથી શરૂ કરી શકાય છે.

## તમારા એજન્ટને કનેક્ટ કરો

રિપોઝિટરી રૂટ એક પ્લગઇન છે: એક સ્કિલ અને એક MCP સર્વર. MCP સર્વર PyPI પરની રિલીઝમાંથી `uvx` વડે શરૂ થાય છે, તેથી [uv](https://docs.astral.sh/uv/) તમારા PATH માં હોવું જરૂરી છે. પહેલી વાર જ્યારે TeX ની જરૂર પડે છે, ત્યારે rosettex તે સેટઅપ કરી દે છે (નીચે [TeX](#tex) જુઓ).

### પ્લગઇન તરીકે ઇન્સ્ટોલ કરો

| હાર્નેસ | કમાન્ડ |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`, પછી `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`, પછી `/plugins` (અથવા એપની Plugins ડિરેક્ટરી) માંથી `rosettex` ઇન્સ્ટોલ કરો |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | રિપોઝિટરી URL સાથે *Chat: Install Plugin from Source*, અથવા `chat.plugins.marketplaces` માં `20235106-huynk/rosettex` ઉમેરો |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`, પછી `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`, પછી `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`, પછી `/plugins` માં `rosettex` સક્રિય કરો |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`, પછી `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install 20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (ફક્ત સ્કિલ; નીચે *પોતાની MCP સિન્ટેક્સ ધરાવતા હાર્નેસ* માંથી `config.yaml` માં `goose` એન્ટ્રી પણ ઉમેરો) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### સ્કિલ + MCP સર્વર (બાકીના બધા હાર્નેસ)

1. સ્કિલ ઇન્સ્ટોલ કરો: `rosettex install-skill` (તે `~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`, અને જો અસ્તિત્વમાં હોય તો Cline, Kiro, Qoder, Trae અને CodeBuddy ના સ્કિલ ફોલ્ડર્સમાં લખે છે), અથવા `npx skills add 20235106-huynk/rosettex`.
2. MCP સર્વર ઉમેરો. મોટાભાગના હાર્નેસ (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) તેમના MCP સેટિંગ્સમાં આ સ્ટાન્ડર્ડ બ્લોક લે છે:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>પોતાની MCP સિન્ટેક્સ ધરાવતા હાર્નેસ</b></summary>

| હાર્નેસ | ક્યાં | એન્ટ્રી |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` સાથે `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | સ્ટાન્ડર્ડ બ્લોક સાથે `"zencoder.mcpServers"` |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | રિપોઝિટરી Settings › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, અને `copilot-setup-steps.yml` માં uv ઇન્સ્ટોલ કરો |

જે હાર્નેસ ફક્ત રિમોટ MCP સર્વર સ્વીકારે છે (Android Studio, Replit, ChatGPT custom MCP) તે આ stdio સર્વર ચલાવી શકતા નથી; ત્યાં સ્કિલ અને CLI વાપરો. કોઈપણ ઇન્ટિગ્રેશન વિના, એજન્ટને કહો: *"Run `rosettex guide` and follow it."*
</details>

## જાતે ઇન્સ્ટોલ કરો

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

તમને Python 3.11 અથવા તેનાથી નવું વર્ઝન અને [uv](https://docs.astral.sh/uv/) ની જરૂર પડશે. rosettex એ Linux, macOS અને Windows પર ચાલે છે.

### TeX

rosettex ને LaTeX ઇન્સ્ટોલેશનની જરૂર છે, અને `rosettex setup` તેનું ધ્યાન રાખે છે:

- જો તમારી પાસે પહેલેથી જ TeX Live અથવા TinyTeX હોય (તમારા PATH માં ન હોય તો પણ), તો rosettex તેનો ઉપયોગ કરે છે અને ફક્ત ખૂટતાં પેકેજો જ `~/.rosettex` માં ડાઉનલોડ કરે છે. તમારા પોતાના TeX ઇન્સ્ટોલેશનમાં ક્યારેય ફેરફાર થતો નથી;
- જો કોઈ ઉપયોગી TeX ન હોય, તો તે `~/.rosettex` માં એક નાનું પ્રાઇવેટ TinyTeX ઇન્સ્ટોલ કરવાનું પૂછે છે (ડાઉનલોડ કરવા માટે આશરે 105 MB) અને તમારા જવાબની રાહ જુએ છે;
- કોઈ ચોક્કસ પેપર અથવા ભાષાને જરૂરી પેકેજો પહેલી વાર `build` ને તેની જરૂર પડે ત્યારે આપોઆપ ઇન્સ્ટોલ થઈ જાય છે.

કોઈ sudo નહીં, કોઈ સિસ્ટમ પેકેજ નહીં.

### સેટિંગ્સ

- `ROSETTEX_HOME`: જ્યાં rosettex પોતાનું TeX અને સ્ટેટ રાખે છે (ડિફોલ્ટ `~/.rosettex`).
- `ROSETTEX_TEXBIN`: rosettex જે TeX `bin` ફોલ્ડર શોધે તેને બદલે વાપરવાનું ફોલ્ડર.

### અપડેટ અને અનઇન્સ્ટોલ

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

જો તમે પ્લગઇન ઇન્સ્ટોલ કર્યું હોય અથવા તમારા એજન્ટમાં MCP એન્ટ્રી ઉમેરી હોય, તો તેને પણ દૂર કરો.

## ભાષાઓ

આશરે 50 લક્ષ્ય ભાષાઓ માટે ભાષાનો ડેટા ઉપલબ્ધ છે (`src/rosettex/data/langs/`). આ ભાષાઓનો સંપૂર્ણ (end-to-end) અનુવાદ કરવામાં આવ્યો છે:

| લિપિ | ભાષાઓ |
|---|---|
| લેટિન | વિયેતનામીસ, ફ્રેન્ચ |
| સિરિલિક | રશિયન |
| હાન, કાના, હાંગુલ | ચાઇનીઝ (સરળ અને પરંપરાગત), જાપાનીઝ, કોરિયન |
| અરબી (જમણેથી ડાબે) | અરબી, ફારસી, ઉર્દૂ |
| ભારતીય (Indic) | હિન્દી, બંગાળી, ગુજરાતી, કન્નડ, તમિલ, તેલુગુ |
| દક્ષિણપૂર્વ એશિયાઈ | થાઈ, બર્મીઝ |
| ઇથિયોપિક | અમ્હારિક |

આમાંની દરેક ભાષા પાસે વૈજ્ઞાનિક લેખન માટે પોતાના આગવા સ્ટાઇલ નિયમો છે (`src/rosettex/data/langs/` માં તેની ફાઇલમાં). આ લિપિઓ માટેના ફોન્ટ્સ (Noto અને Vazirmatn) rosettex સાથે જ આવે છે, અને આઉટપુટ PDF ને લક્ષ્ય ભાષામાં સર્ચ અને કોપી કરી શકાય છે.

## મર્યાદાઓ

- PDF રસ્તા માટે વાસ્તવિક ટેક્સ્ટ લેયર ધરાવતી PDF જરૂરી છે. સ્કેન કરેલા પેપર્સ (જેમાં OCR ની જરૂર પડે) સપોર્ટેડ નથી.
- PDF રસ્તો મૂળ પેપરની લેખન દિશા જાળવી રાખે છે, તેથી તે ડાબેથી જમણે લખાયેલા પેપરને જમણેથી ડાબે ફેરવી શકતો નથી. તેના માટે TeX સોર્સ વાપરો.
- PDF રસ્તા પર, કોષ્ટકો (tables) ની અંદરનું લખાણ મૂળ ભાષામાં જ રહે છે.
- ઊભું લેખન (vertical writing) અને PDF ફોર્મ્સ સપોર્ટેડ નથી.
- ખૂબ જ ચુસ્ત લેઆઉટમાં ટૂંકા અનુવાદની જરૂર પડી શકે છે, જે `build` માંગશે.
- `prepare --pages` ફક્ત PDF રસ્તા પર જ કામ કરે છે (TeX રસ્તો હંમેશા આખા પેપરનો અનુવાદ કરે છે).
- પેવોલ, લોગિન અથવા બોટ ચેક પાછળ રહેલાં પેપર્સ ડાઉનલોડ થતાં નથી; તમારો એજન્ટ ઓપન કોપી શોધવાનો પ્રયાસ કરશે, અથવા તમે જાતે પેપર ડાઉનલોડ કરીને સ્થાનિક પાથ આપી શકો છો.

## ગોપનીયતા

rosettex તમારા કમ્પ્યુટર પર ચાલે છે. કોઈ સર્વર નથી, કોઈ એકાઉન્ટ નથી અને કોઈ ટેલિમેટ્રી નથી. તે ફક્ત તમે જે માંગ્યું હોય તે ડાઉનલોડ કરવા માટે જ ઓનલાઇન જાય છે: arxiv.org પરથી પેપર, api.openalex.org અને api.crossref.org પરથી DOI મેટાડેટા, www.ebi.ac.uk પરથી ઓપન-એક્સેસ સંપૂર્ણ લખાણ (Europe PMC, ફક્ત PDF રસ્તા પર), તમે આપેલા પ્રકાશક અથવા URL હોસ્ટ પરથી ફાઇલ, github.com અને mirror.ctan.org પરથી TeX પેકેજો (ફક્ત તમારી સંમતિ પછી), અને જ્યારે `uvx` MCP સર્વર શરૂ કરે ત્યારે PyPI પરથી rosettex પેકેજ. સ્થાનિક પેપર્સ ક્યારેય અપલોડ થતા નથી.

અનુવાદ પોતે તમારા AI એજન્ટ દ્વારા થાય છે, તેથી તે તેના મોડેલ પ્રદાતાને જે લખાણ મોકલે છે તે તે પ્રદાતાની શરતો હેઠળ આવે છે. વધુ માહિતી [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md) માં છે.

## લાયસન્સ

MIT, જુઓ [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE). સાથે આવતા ફોન્ટ્સ SIL Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`) હેઠળ છે. વર્ઝન વચ્ચેના ફેરફારો [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md) માં છે.
