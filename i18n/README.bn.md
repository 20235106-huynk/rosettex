<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <b>বাংলা</b> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**একটি বৈজ্ঞানিক গবেষণাপত্রকে অন্য ভাষায় অনুবাদ করুন এবং এমন একটি PDF পান যা দেখতে হুবহু মূলটির মতোই।**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-bn.png" alt="ইংরেজিতে একটি গবেষণাপত্রের ১ম পৃষ্ঠা (বামে) এবং rosettex দ্বারা বাংলায় অনূদিত একই পৃষ্ঠা (ডানে)" width="900">

<sub>বামে: মূল গবেষণাপত্র। ডানে: এর TeX সোর্স থেকে rosettex দিয়ে তৈরি বাংলা সংস্করণ। একই লেআউট, একই চিত্র, সূত্র ও উদ্ধৃতি অক্ষুণ্ণ। গবেষণাপত্র: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0)।</sub>

</div>

## এটি কী

rosettex হলো AI কোডিং এজেন্টদের (Claude Code, Codex, Copilot, Gemini CLI, Antigravity এবং অন্যান্য) জন্য একটি টুল। আপনি আপনার এজেন্টকে TeX সোর্স, arXiv ID, DOI, লিংক বা PDF হিসেবে একটি গবেষণাপত্র দেন এবং কোন ভাষায় অনুবাদ চান তা বলে দেন। এজেন্ট অনুবাদের কাজটি করে; আর তার চারপাশের বাকি সব কাজ rosettex সামলায়:

- এটি গবেষণাপত্রটিকে ছোট ছোট নম্বরযুক্ত শিটে ভাগ করে এবং সূত্র, উদ্ধৃতি, রেফারেন্স ও লিংকগুলোকে প্লেসহোল্ডার দিয়ে প্রতিস্থাপন করে, যাতে এজেন্ট কেবল গদ্য অংশটি দেখতে পায়;
- এটি এজেন্টকে বলে দেয় লক্ষ্য ভাষায় কীভাবে লিখতে হবে: ভাষাভঙ্গি, বিরামচিহ্ন ও ফাঁকা স্থান, এবং সেই ভাষার প্রকাশিত স্টাইল গাইড অনুসরণ করে পারিভাষিক শব্দ, নাম ও সংখ্যা কীভাবে ব্যবহার করতে হবে;
- কোনো কিছু বিল্ড করার আগে প্রতিটি অনূদিত লাইন যাচাই করে: প্লেসহোল্ডার ঠিক আছে কি না, সংখ্যা অপরিবর্তিত আছে কি না, শব্দকোষের (glossary) পরিভাষা মানা হয়েছে কি না, কোনো অংশ অনুবাদহীন রয়ে গেছে কি না, এবং কোনো লাইন মূলটির চেয়ে অতিরিক্ত বড় হয়ে গেছে কি না;
- গবেষণাপত্রের নিজস্ব লেআউটে PDF তৈরি করে এবং লেখা জায়গায় না আটলে ঠিক কোন লাইনগুলো ছোট করতে হবে তা এজেন্টকে বলে দেয়।

ফলাফলের সূত্র, উদ্ধৃতি এবং লিংকগুলো আসল, ছবি নয়: আপনি সেগুলো নির্বাচন করতে, কপি করতে এবং ক্লিক করতে পারবেন।

## দুটি ইনপুট পদ্ধতি

| | TeX সোর্স | PDF |
|---|---|---|
| **ইনপুট** | একটি ফোল্ডার, আর্কাইভ, arXiv ID বা লিংক, DOI, অথবা সোর্স URL | টেক্সট লেয়ারযুক্ত একটি PDF (স্থানীয় `.pdf`, DOI, সরাসরি PDF URL, অথবা সোর্সবিহীন arXiv গবেষণাপত্র) |
| **আউটপুট** | লক্ষ্য ভাষায় নিজস্ব ক্লাস ও প্যাকেজসহ পুনরায় কম্পাইল করা গবেষণাপত্র | মূল পৃষ্ঠাগুলো, যেখানে একই বক্সগুলোর ভেতরে অনূদিত লেখা বসানো থাকে |
| **কখন ব্যবহার করবেন** | যখন সোর্স পাওয়া যায়, এবং লেখার দিক পরিবর্তনের ক্ষেত্রে (যেমন ইংরেজি থেকে আরবি) সবসময় | যখন কোনো সোর্স নেই |

rosettex নিজেই পথ বেছে নেয়: `rosettex fetch` কোনো arXiv গবেষণাপত্র, DOI বা URL গ্রহণ করে এবং TeX সোর্স পাওয়া গেলে সেটি ব্যবহার করে, না হলে PDF ব্যবহার করে। কোনো DOI যখন একটি PDF-এ নিয়ে যায়, `fetch` গবেষণাপত্রটির সম্পূর্ণ টেক্সটের জন্য Europe PMC-ও যাচাই করে, যাতে `prepare` অনুচ্ছেদ, শিরোনাম এবং ইনলাইন সূত্রগুলো আরও পরিষ্কারভাবে ভাগ করতে পারে। PDF পদ্ধতিতে `rosettex prepare --pages 1-3,7` কেবল ওই পৃষ্ঠাগুলোই অনুবাদ করে এবং বাকি অংশ মূল ভাষাতেই রেখে দেয়।

## দ্রুত শুরু

আপনার কোডিং এজেন্টকে এটি পাঠান:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

সবকিছু আপনার হোম ফোল্ডারে ইনস্টল হয়, এবং কোনো কিছু ডাউনলোড করার আগে এজেন্ট আপনার অনুমতি চায়। এরপর একটি গবেষণাপত্র অনুবাদ করতে বলুন, যেমন: *"arXiv 1512.03385 সরলীকৃত চীনা ভাষায় অনুবাদ করো এবং ~/papers/resnet.zh.pdf নামে সংরক্ষণ করো।"*

এজেন্ট গবেষণাপত্রটি নিয়ে আসে, ওই বিষয়ের জন্য একটি শব্দকোষ তৈরি করে, শিট ধরে অনুবাদ করে, `check` যে সমস্যাগুলো দেখায় তা ঠিক করে, PDF বিল্ড করে, `build` যে লাইনগুলো ছোট করতে বলে সেগুলো সংক্ষিপ্ত করে, এবং ফাইলটি কোথায় আছে তা আপনাকে জানিয়ে দেয়।

## যেভাবে কাজ করে

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

একই ধাপগুলো হাতে-কলমে:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

প্রতিটি কমান্ড `--json` গ্রহণ করে এবং পরবর্তীতে কী চালাতে হবে তা এজেন্টকে বলে দেয়, ফলে অনুবাদ যেকোনো সময় থামিয়ে আবার সেখান থেকে শুরু করা যায়।

## আপনার এজেন্ট যুক্ত করুন

রিপোজিটরির রুট নিজেই একটি প্লাগইন: একটি স্কিল এবং একটি MCP সার্ভার। MCP সার্ভারটি PyPI-এর রিলিজ থেকে `uvx` দিয়ে চালু হয়, তাই আপনার PATH-এ [uv](https://docs.astral.sh/uv/) থাকতে হবে। প্রথমবার TeX-এর প্রয়োজন হলে rosettex সেটি সেটআপ করে নেয় (নিচে [TeX](#tex) দেখুন)।

### প্লাগইন হিসেবে ইনস্টল করুন

| হার্নেস | কমান্ড |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`, তারপর `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`, তারপর `/plugins` (অথবা অ্যাপের Plugins ডিরেক্টরি) থেকে `rosettex` ইনস্টল করুন |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | রিপোজিটরি URL দিয়ে *Chat: Install Plugin from Source*, অথবা `chat.plugins.marketplaces`-এ `20235106-huynk/rosettex` যোগ করুন |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`, তারপর `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`, তারপর `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`, তারপর `/plugins`-এ `rosettex` সক্রিয় করুন |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`, তারপর `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install 20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (শুধু স্কিল; নিচের *নিজস্ব MCP সিনট্যাক্সযুক্ত হার্নেস* থেকে `config.yaml`-এ `goose` এন্ট্রিটিও যোগ করুন) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### স্কিল + MCP সার্ভার (অন্যান্য সব হার্নেস)

1. স্কিল ইনস্টল করুন: `rosettex install-skill` (`~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`, এবং Cline, Kiro, Qoder, Trae ও CodeBuddy-এর স্কিল ফোল্ডার থাকলে সেগুলোতে লেখে), অথবা `npx skills add 20235106-huynk/rosettex`।
2. MCP সার্ভার যোগ করুন। বেশিরভাগ হার্নেস (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) তাদের MCP সেটিংসে মানক ব্লকটি গ্রহণ করে:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>নিজস্ব MCP সিনট্যাক্সযুক্ত হার্নেস</b></summary>

| হার্নেস | অবস্থান | এন্ট্রি |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` সাথে `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | মানক ব্লকসহ `"zencoder.mcpServers"` |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | রিপোজিটরি Settings › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, এবং `copilot-setup-steps.yml`-এ uv ইনস্টল করুন |

যেসব হার্নেস কেবল রিমোট MCP সার্ভার গ্রহণ করে (Android Studio, Replit, ChatGPT custom MCP), সেগুলো এই stdio সার্ভারটি চালাতে পারে না; সেখানে স্কিল এবং CLI ব্যবহার করুন। কোনো ইন্টিগ্রেশন ছাড়াই এজেন্টকে বলুন: *"`rosettex guide` চালাও এবং তা অনুসরণ করো।"*
</details>

## হাতে-কলমে ইনস্টলেশন

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

আপনার Python 3.11 বা তার নতুন সংস্করণ এবং [uv](https://docs.astral.sh/uv/) প্রয়োজন। rosettex Linux, macOS এবং Windows-এ চলে।

### TeX

rosettex-এর একটি LaTeX ইনস্টলেশন প্রয়োজন, এবং `rosettex setup` সেটি সামলায়:

- আপনার কাছে আগে থেকেই TeX Live বা TinyTeX থাকলে (এমনকি সেটি আপনার PATH-এ না থাকলেও), rosettex সেটিই ব্যবহার করে এবং শুধু অনুপস্থিত প্যাকেজগুলো `~/.rosettex`-এ ডাউনলোড করে। আপনার নিজস্ব TeX ইনস্টলেশনে কখনো কোনো পরিবর্তন করা হয় না;
- ব্যবহারযোগ্য কোনো TeX না থাকলে, এটি `~/.rosettex`-এ একটি ছোট ব্যক্তিগত TinyTeX ইনস্টল করার প্রস্তাব দেয় (ডাউনলোডের জন্য প্রায় 105 MB) এবং আপনার উত্তরের অপেক্ষা করে;
- কোনো নির্দিষ্ট গবেষণাপত্র বা ভাষার জন্য যে প্যাকেজগুলো দরকার হয়, `build`-এর প্রথমবার প্রয়োজনের সময় সেগুলো স্বয়ংক্রিয়ভাবে ইনস্টল হয়ে যায়।

কোনো sudo বা সিস্টেম প্যাকেজের প্রয়োজন নেই।

### সেটিংস

- `ROSETTEX_HOME`: যেখানে rosettex তার TeX এবং স্টেট রাখে (ডিফল্ট `~/.rosettex`)।
- `ROSETTEX_TEXBIN`: rosettex যে TeX `bin` ফোল্ডারটি খুঁজে পাবে তার বদলে ব্যবহার করার জন্য একটি ফোল্ডার।

### আপডেট ও আনইনস্টল

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

আপনি যদি কোনো প্লাগইন ইনস্টল করে থাকেন বা এজেন্টে MCP এন্ট্রি যোগ করে থাকেন, তবে সেটিও সরিয়ে ফেলুন।

## ভাষা

প্রায় 50টি লক্ষ্য ভাষার জন্য ভাষাগত ডেটা রয়েছে (`src/rosettex/data/langs/`)। এই ভাষাগুলোতে শুরু থেকে শেষ পর্যন্ত পূর্ণ অনুবাদ করা হয়েছে:

| লিপি | ভাষা |
|---|---|
| লাতিন | ভিয়েতনামী, ফরাসি |
| সিরিলিক | রুশ |
| হান, কানা, হাঙ্গুল | চীনা (সরলীকৃত ও প্রথাগত), জাপানি, কোরীয় |
| আরবি (ডান থেকে বাম) | আরবি, ফার্সি, উর্দু |
| ভারতীয় (Indic) | হিন্দি, বাংলা, গুজরাটি, কন্নড়, তামিল, তেলুগু |
| দক্ষিণ-পূর্ব এশীয় | থাই, বর্মী |
| ইথিওপীয় | আমহারিক |

এই ভাষাগুলোর প্রতিটিরই বৈজ্ঞানিক লেখার জন্য নিজস্ব স্টাইল নিয়ম রয়েছে (`src/rosettex/data/langs/`-এ থাকা নিজ নিজ ফাইলে)। এই লিপিগুলোর ফন্ট (Noto এবং Vazirmatn) rosettex-এর সাথেই দেওয়া আছে, এবং আউটপুট PDF-এ লক্ষ্য ভাষায় অনুসন্ধান ও কপি করা যায়।

## সীমাবদ্ধতা

- PDF পদ্ধতির জন্য প্রকৃত টেক্সট লেয়ারযুক্ত PDF প্রয়োজন। স্ক্যান করা গবেষণাপত্র (যার জন্য OCR দরকার হয়) সমর্থিত নয়।
- PDF পদ্ধতি মূল লেখার দিক বজায় রাখে, তাই এটি বাম-থেকে-ডান গবেষণাপত্রকে ডান-থেকে-বামে রূপান্তর করতে পারে না। এর জন্য TeX সোর্স ব্যবহার করুন।
- PDF পদ্ধতিতে সারণির (tables) ভেতরের লেখা মূল ভাষাতেই থেকে যায়।
- উল্লম্ব (vertical) লেখা এবং PDF ফর্ম সমর্থিত নয়।
- খুব আঁটসাঁট লেআউটের জন্য ছোট অনুবাদের প্রয়োজন হতে পারে, যা `build` চেয়ে নেবে।
- `prepare --pages` কেবল PDF পদ্ধতিতেই কাজ করে (TeX পদ্ধতি সবসময় পুরো গবেষণাপত্র অনুবাদ করে)।
- পেওয়াল, লগইন বা বট যাচাইয়ের আড়ালে থাকা গবেষণাপত্র ডাউনলোড করা হয় না; আপনার এজেন্ট একটি উন্মুক্ত কপি খোঁজার চেষ্টা করবে, অথবা আপনি নিজেই গবেষণাপত্রটি ডাউনলোড করে স্থানীয় পাথ দিতে পারেন।

## গোপনীয়তা

rosettex আপনার কম্পিউটারেই চলে। কোনো সার্ভার, অ্যাকাউন্ট বা টেলিমেট্রি নেই। এটি কেবল আপনার চাওয়া জিনিসগুলো ডাউনলোড করতেই অনলাইনে যায়: arxiv.org থেকে গবেষণাপত্র, api.openalex.org ও api.crossref.org থেকে DOI মেটাডেটা, www.ebi.ac.uk থেকে ওপেন-অ্যাক্সেস পূর্ণ টেক্সট (Europe PMC, কেবল PDF পদ্ধতিতে), আপনার দেওয়া প্রকাশক বা URL হোস্ট থেকে ফাইল, github.com ও mirror.ctan.org থেকে TeX প্যাকেজ (শুধুমাত্র আপনার সম্মতির পর), এবং `uvx` যখন MCP সার্ভার চালু করে তখন PyPI থেকে rosettex প্যাকেজ। স্থানীয় গবেষণাপত্র কখনোই আপলোড করা হয় না।

অনুবাদের কাজটি আপনার AI এজেন্ট নিজেই করে, তাই সে তার মডেল প্রদানকারীর কাছে যে টেক্সট পাঠায় তা ওই প্রদানকারীর শর্তাবলির অধীন। বিস্তারিত জানতে দেখুন [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md)।

## লাইসেন্স

MIT, দেখুন [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)। সাথে থাকা ফন্টগুলো SIL Open Font License 1.1-এর অধীন (`src/rosettex/data/fonts/LICENSES/`)। সংস্করণগুলোর মধ্যকার পরিবর্তনসমূহ [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md)-এ রয়েছে।
