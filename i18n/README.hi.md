<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <b>हिन्दी</b> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**किसी वैज्ञानिक शोध-पत्र का दूसरी भाषा में अनुवाद करें और ऐसा PDF पाएँ जो बिल्कुल मूल जैसा दिखे।**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-hi.png" alt="अंग्रेज़ी में एक शोध-पत्र का पृष्ठ 1 (बाएँ) और rosettex द्वारा हिन्दी में अनूदित वही पृष्ठ (दाएँ)" width="900">

<sub>बाएँ: मूल शोध-पत्र। दाएँ: इसके TeX स्रोत से rosettex द्वारा बनाया गया हिन्दी संस्करण। वही लेआउट, वही आकृति, सूत्र और उद्धरण सुरक्षित। शोध-पत्र: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0)।</sub>

</div>

## यह क्या है

rosettex AI कोडिंग एजेंट्स (Claude Code, Codex, Copilot, Gemini CLI, Antigravity और अन्य) के लिए एक टूल है। आप अपने एजेंट को TeX स्रोत, arXiv ID, DOI, लिंक या PDF के रूप में कोई शोध-पत्र देते हैं और बताते हैं कि आपको किस भाषा में अनुवाद चाहिए। अनुवाद का काम एजेंट करता है; उसके आसपास का बाकी सारा काम rosettex सँभालता है:

- यह शोध-पत्र को छोटे-छोटे क्रमांकित शीट्स में बाँट देता है और सूत्रों, उद्धरणों, संदर्भों तथा लिंक को प्लेसहोल्डर से बदल देता है, ताकि एजेंट को केवल गद्य दिखाई दे;
- यह एजेंट को बताता है कि लक्ष्य भाषा में कैसे लिखना है: भाषा-शैली, विराम-चिह्न और स्पेसिंग, तथा उस भाषा के प्रकाशित स्टाइल गाइड के अनुसार तकनीकी शब्दों, नामों और संख्याओं को कैसे सँभालना है;
- कुछ भी बिल्ड करने से पहले हर अनूदित पंक्ति की जाँच करता है: प्लेसहोल्डर सुरक्षित रहें, संख्याएँ न बदलें, शब्दावली (glossary) के शब्दों का पालन हो, कुछ भी अनूदित न छूटे, और कोई पंक्ति मूल से बहुत अधिक लंबी न हो;
- शोध-पत्र के अपने लेआउट में PDF तैयार करता है और यदि टेक्स्ट जगह में फिट न हो तो एजेंट को ठीक-ठीक बताता है कि किन पंक्तियों को छोटा करना है।

परिणाम में सूत्र, उद्धरण और लिंक वास्तविक होते हैं, चित्र नहीं: आप उन्हें चुन सकते हैं, कॉपी कर सकते हैं और उन पर क्लिक कर सकते हैं।

## दो इनपुट मार्ग

| | TeX स्रोत | PDF |
|---|---|---|
| **इनपुट** | फ़ोल्डर, आर्काइव, arXiv ID या लिंक, DOI, या स्रोत URL | टेक्स्ट लेयर वाला PDF (स्थानीय `.pdf`, DOI, सीधा PDF URL, या बिना स्रोत वाला arXiv शोध-पत्र) |
| **आउटपुट** | लक्ष्य भाषा में अपनी ही क्लास और पैकेज के साथ फिर से कम्पाइल किया गया शोध-पत्र | मूल पृष्ठ, जिनमें उन्हीं बॉक्स में अनूदित टेक्स्ट लिखा होता है |
| **कब उपयोग करें** | जब स्रोत उपलब्ध हो, और लेखन दिशा बदलने (जैसे अंग्रेज़ी से अरबी) के लिए हमेशा | जब कोई स्रोत उपलब्ध न हो |

rosettex मार्ग खुद चुनता है: `rosettex fetch` कोई arXiv शोध-पत्र, DOI या URL स्वीकार करता है और उपलब्ध होने पर TeX स्रोत का उपयोग करता है, अन्यथा PDF का उपयोग करता है। जब कोई DOI किसी PDF पर जाता है, तो `fetch` शोध-पत्र के पूरे टेक्स्ट के लिए Europe PMC की भी जाँच करता है ताकि `prepare` अनुच्छेदों, शीर्षकों और इनलाइन सूत्रों को अधिक सफ़ाई से अलग कर सके। PDF मार्ग में, `rosettex prepare --pages 1-3,7` केवल उन्हीं पृष्ठों का अनुवाद करता है और बाकी को मूल भाषा में छोड़ देता है।

## त्वरित शुरुआत

अपने कोडिंग एजेंट को यह भेजें:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

सब कुछ आपके होम फ़ोल्डर में इंस्टॉल होता है, और एजेंट कुछ भी डाउनलोड करने से पहले आपसे पूछता है। फिर किसी शोध-पत्र के लिए कहें, उदाहरण के लिए: *"arXiv 1512.03385 का सरलीकृत चीनी में अनुवाद करो और इसे ~/papers/resnet.zh.pdf के रूप में सहेजो।"*

एजेंट शोध-पत्र लाता है, उस क्षेत्र के लिए शब्दावली तैयार करता है, शीट दर शीट अनुवाद करता है, `check` जिन त्रुटियों को बताए उन्हें ठीक करता है, PDF बिल्ड करता है, `build` जिन पंक्तियों को छोटा करने के लिए कहे उन्हें संक्षिप्त करता है, और आपको बताता है कि फ़ाइल कहाँ है।

## यह कैसे काम करता है

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

यही चरण मैन्युअल रूप से:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

हर कमांड `--json` स्वीकार करता है और एजेंट को बताता है कि आगे क्या चलाना है, इसलिए अनुवाद को किसी भी समय रोका और वहीं से फिर से शुरू किया जा सकता है।

## अपने एजेंट को जोड़ें

रिपॉज़िटरी का रूट एक प्लगइन है: एक स्किल और एक MCP सर्वर। MCP सर्वर PyPI पर रिलीज़ से `uvx` के ज़रिए शुरू होता है, इसलिए [uv](https://docs.astral.sh/uv/) आपके PATH में होना चाहिए। पहली बार जब इसे TeX की ज़रूरत होती है, तो rosettex इसे सेटअप कर देता है (नीचे [TeX](#tex) देखें)।

### प्लगइन के रूप में इंस्टॉल करें

| हार्नेस | कमांड |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`, फिर `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`, फिर `/plugins` (या ऐप की Plugins डायरेक्टरी) से `rosettex` इंस्टॉल करें |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | रिपॉज़िटरी URL के साथ *Chat: Install Plugin from Source*, या `chat.plugins.marketplaces` में `20235106-huynk/rosettex` जोड़ें |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`, फिर `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`, फिर `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`, फिर `/plugins` में `rosettex` को सक्षम करें |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`, फिर `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install 20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (केवल स्किल; नीचे *अपने स्वयं के MCP सिंटैक्स वाले हार्नेस* से `goose` प्रविष्टि को भी `config.yaml` में जोड़ें) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### स्किल + MCP सर्वर (अन्य सभी हार्नेस)

1. स्किल इंस्टॉल करें: `rosettex install-skill` (`~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`, तथा Cline, Kiro, Qoder, Trae और CodeBuddy के स्किल फ़ोल्डर मौजूद होने पर उनमें लिखता है), या `npx skills add 20235106-huynk/rosettex`।
2. MCP सर्वर जोड़ें। अधिकांश हार्नेस (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) अपनी MCP सेटिंग्स में मानक ब्लॉक स्वीकार करते हैं:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>अपने स्वयं के MCP सिंटैक्स वाले हार्नेस</b></summary>

| हार्नेस | स्थान | प्रविष्टि |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` के साथ `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | मानक ब्लॉक के साथ `"zencoder.mcpServers"` |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | रिपॉज़िटरी Settings › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, और `copilot-setup-steps.yml` में uv इंस्टॉल करें |

जो हार्नेस केवल रिमोट MCP सर्वर स्वीकार करते हैं (Android Studio, Replit, ChatGPT custom MCP) वे इस stdio सर्वर को नहीं चला सकते; वहाँ स्किल और CLI का उपयोग करें। बिना किसी एकीकरण के, एजेंट से कहें: *"`rosettex guide` चलाओ और उसका पालन करो।"*
</details>

## मैन्युअल इंस्टॉलेशन

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

आपको Python 3.11 या नया संस्करण और [uv](https://docs.astral.sh/uv/) चाहिए। rosettex Linux, macOS और Windows पर चलता है।

### TeX

rosettex को LaTeX इंस्टॉलेशन की आवश्यकता होती है, और `rosettex setup` इसका ध्यान रखता है:

- यदि आपके पास पहले से TeX Live या TinyTeX है (भले ही वह आपके PATH में न हो), तो rosettex उसी का उपयोग करता है और केवल छूटे हुए पैकेज `~/.rosettex` में डाउनलोड करता है। आपके अपने TeX इंस्टॉलेशन में कभी कोई बदलाव नहीं किया जाता;
- यदि कोई उपयोगी TeX नहीं मिलता है, तो यह `~/.rosettex` में एक छोटा निजी TinyTeX इंस्टॉल करने की पेशकश करता है (डाउनलोड करने के लिए लगभग 105 MB) और आपके उत्तर की प्रतीक्षा करता है;
- किसी विशेष शोध-पत्र या भाषा को जिन पैकेज की आवश्यकता होती है, वे पहली बार `build` को ज़रूरत पड़ने पर स्वचालित रूप से इंस्टॉल हो जाते हैं।

न sudo की ज़रूरत है, न सिस्टम पैकेज की।

### सेटिंग्स

- `ROSETTEX_HOME`: जहाँ rosettex अपना TeX और स्टेट रखता है (डिफ़ॉल्ट `~/.rosettex`)।
- `ROSETTEX_TEXBIN`: एक TeX `bin` फ़ोल्डर जिसका उपयोग rosettex द्वारा खोजे जाने वाले फ़ोल्डर के बजाय किया जाए।

### अपडेट और अनइंस्टॉल

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

यदि आपने कोई प्लगइन इंस्टॉल किया था या अपने एजेंट में MCP प्रविष्टि जोड़ी थी, तो उसे भी हटा दें।

## भाषाएँ

लगभग 50 लक्ष्य भाषाओं के लिए भाषा डेटा उपलब्ध है (`src/rosettex/data/langs/`)। इनका शुरू से अंत तक पूरा अनुवाद किया जा चुका है:

| लिपि | भाषाएँ |
|---|---|
| लैटिन | वियतनामी, फ़्रेंच |
| सिरिलिक | रूसी |
| हान, काना, हंगुल | चीनी (सरलीकृत और पारंपरिक), जापानी, कोरियाई |
| अरबी (दाएँ से बाएँ) | अरबी, फ़ारसी, उर्दू |
| भारतीय (Indic) | हिन्दी, बंगाली, गुजराती, कन्नड़, तमिल, तेलुगु |
| दक्षिण-पूर्व एशियाई | थाई, बर्मी |
| इथियोपियाई | अम्हारिक |

इनमें से प्रत्येक भाषा के लिए वैज्ञानिक लेखन के अपने शैली नियम हैं (`src/rosettex/data/langs/` में उसकी फ़ाइल में)। इन लिपियों के फ़ॉन्ट (Noto और Vazirmatn) rosettex के साथ आते हैं, और आउटपुट PDF को लक्ष्य भाषा में खोजा और कॉपी किया जा सकता है।

## सीमाएँ

- PDF मार्ग के लिए वास्तविक टेक्स्ट लेयर वाला PDF आवश्यक है। स्कैन किए गए शोध-पत्र (जिनके लिए OCR की आवश्यकता होती है) समर्थित नहीं हैं।
- PDF मार्ग मूल लेखन दिशा को बनाए रखता है, इसलिए यह बाएँ-से-दाएँ वाले शोध-पत्र को दाएँ-से-बाएँ में नहीं बदल सकता। इसके लिए TeX स्रोत का उपयोग करें।
- PDF मार्ग में, तालिकाओं (tables) के अंदर का टेक्स्ट मूल भाषा में ही रहता है।
- ऊर्ध्वाधर (vertical) लेखन और PDF फ़ॉर्म समर्थित नहीं हैं।
- बहुत सघन लेआउट के लिए छोटे अनुवादों की आवश्यकता हो सकती है, जिसकी माँग `build` करेगा।
- `prepare --pages` केवल PDF मार्ग पर काम करता है (TeX मार्ग हमेशा पूरे शोध-पत्र का अनुवाद करता है)।
- पेवॉल, लॉगिन या बॉट जाँच के पीछे मौजूद शोध-पत्र डाउनलोड नहीं किए जाते; आपका एजेंट खुली प्रति खोजने का प्रयास करेगा, या आप स्वयं शोध-पत्र डाउनलोड करके स्थानीय पथ दे सकते हैं।

## गोपनीयता

rosettex आपके कंप्यूटर पर चलता है। कोई सर्वर नहीं, कोई खाता नहीं और कोई टेलीमेट्री नहीं है। यह केवल वही डाउनलोड करने के लिए ऑनलाइन जाता है जो आपने माँगा है: arxiv.org से कोई शोध-पत्र, api.openalex.org और api.crossref.org से DOI मेटाडेटा, www.ebi.ac.uk से ओपन-एक्सेस पूर्ण टेक्स्ट (Europe PMC, केवल PDF मार्ग पर), आपके द्वारा दिए गए प्रकाशक या URL होस्ट से फ़ाइल, github.com और mirror.ctan.org से TeX पैकेज (केवल आपकी सहमति के बाद), और जब `uvx` MCP सर्वर शुरू करता है तो PyPI से rosettex पैकेज। स्थानीय शोध-पत्र कभी अपलोड नहीं किए जाते।

अनुवाद का काम स्वयं आपका AI एजेंट करता है, इसलिए वह अपने मॉडल प्रदाता को जो टेक्स्ट भेजता है वह उस प्रदाता की शर्तों के अधीन होता है। अधिक जानकारी [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md) में है।

## लाइसेंस

MIT, देखें [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)। साथ आने वाले फ़ॉन्ट SIL Open Font License 1.1 के अंतर्गत हैं (`src/rosettex/data/fonts/LICENSES/`)। संस्करणों के बीच के बदलाव [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md) में हैं।
