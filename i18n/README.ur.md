<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <b>اردو</b> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**کسی سائنسی مقالے کا دوسری زبان میں ترجمہ کریں اور ایسی PDF حاصل کریں جو بالکل اصل جیسی دکھائی دے۔**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-ur.png" alt="انگریزی میں ایک تحقیقی مقالے کا صفحہ 1 (بائیں) اور rosettex کے ذریعے اردو میں ترجمہ شدہ وہی صفحہ (دائیں)" width="900">

<sub>بائیں: اصل مقالہ۔ دائیں: اس کے TeX سورس سے rosettex کے ذریعے بنایا گیا اردو نسخہ۔ وہی لے آؤٹ، وہی شکل، فارمولے اور حوالے برقرار۔ مقالہ: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0)۔</sub>

</div>

<div dir="rtl">

## یہ کیا ہے

rosettex اے آئی کوڈنگ ایجنٹس (Claude Code، Codex، Copilot، Gemini CLI، Antigravity اور دیگر) کے لیے ایک ٹول ہے۔ آپ اپنے ایجنٹ کو TeX سورس، arXiv ID، DOI، لنک یا PDF کی صورت میں کوئی مقالہ دیتے ہیں اور مطلوبہ زبان بتاتے ہیں۔ ترجمہ ایجنٹ کرتا ہے، جبکہ rosettex اس کے اردگرد کا سارا کام سنبھالتا ہے:

- یہ مقالے کو چھوٹی نمبر شدہ شیٹس میں تقسیم کرتا ہے اور فارمولوں، حوالوں، ریفرنسز اور لنکس کو پلیس ہولڈرز سے بدل دیتا ہے، تاکہ ایجنٹ کو صرف نثر نظر آئے؛
- یہ ایجنٹ کو بتاتا ہے کہ ہدف زبان میں کیسے لکھنا ہے: اسلوب، رموزِ اوقاف اور فاصلے، اور اس زبان کے شائع شدہ اسٹائل گائیڈز کے مطابق تکنیکی اصطلاحات، ناموں اور اعداد کو کیسے برتنا ہے؛
- کچھ بھی بلڈ کرنے سے پہلے ہر ترجمہ شدہ سطر کی جانچ کرتا ہے: پلیس ہولڈرز برقرار رہیں، اعداد نہ بدلیں، فرہنگ (glossary) کی اصطلاحات کی پابندی ہو، کوئی حصہ بغیر ترجمے کے نہ رہے، اور کوئی سطر اصل سے بہت زیادہ لمبی نہ ہو؛
- مقالے کے اپنے لے آؤٹ میں PDF تیار کرتا ہے اور اگر متن پورا نہ آئے تو ایجنٹ کو بالکل بتاتا ہے کہ کن سطروں کو مختصر کرنا ہے۔

نتیجے میں موجود فارمولے، حوالے اور لنکس حقیقی ہوتے ہیں، تصویریں نہیں: آپ انہیں منتخب کر سکتے ہیں، کاپی کر سکتے ہیں اور ان پر کلک کر سکتے ہیں۔

## دو طریقے

| | TeX سورس | PDF |
|---|---|---|
| **ان پٹ** | ایک فولڈر، آرکائیو، arXiv ID یا لنک، DOI، یا سورس URL | ٹیکسٹ لیئر والی PDF (مقامی `.pdf`، DOI، براہِ راست PDF URL، یا بغیر سورس والا arXiv مقالہ) |
| **آؤٹ پٹ** | ہدف زبان میں دوبارہ کمپائل کیا گیا مقالہ، اپنی ہی کلاس اور پیکجز کے ساتھ | اصل صفحات، جن کے انہی خانوں میں ترجمہ شدہ متن لکھا گیا ہو |
| **کب استعمال کریں** | جب سورس دستیاب ہو، اور تحریر کی سمت بدلنے (مثلاً انگریزی سے عربی) کے لیے ہمیشہ | جب سورس دستیاب نہ ہو |

rosettex خود راستہ منتخب کرتا ہے: `rosettex fetch` کوئی arXiv مقالہ، DOI یا URL قبول کرتا ہے اور جب TeX سورس دستیاب ہو تو اسے استعمال کرتا ہے، ورنہ PDF پر منتقل ہو جاتا ہے۔ جب کوئی DOI کسی PDF کی طرف اشارہ کرے، تو `fetch` مقالے کے مکمل متن کے لیے Europe PMC بھی چیک کرتا ہے تاکہ `prepare` پیراگراف، سرخیوں اور ان لائن فارمولوں کو زیادہ صفائی سے الگ کر سکے۔ PDF طریقے میں، `rosettex prepare --pages 1-3,7` صرف انہی صفحات کا ترجمہ کرتا ہے اور باقی کو اصل زبان میں رہنے دیتا ہے۔

## فوری آغاز

یہ پیغام اپنے کوڈنگ ایجنٹ کو بھیجیں:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

سب کچھ آپ کے ہوم فولڈر میں انسٹال ہوتا ہے، اور ایجنٹ کوئی بھی چیز ڈاؤن لوڈ کرنے سے پہلے آپ سے پوچھتا ہے۔ اس کے بعد کسی مقالے کا کہیں، مثلاً: *«arXiv 1512.03385 کا آسان چینی میں ترجمہ کرو اور اسے `~/papers/resnet.zh.pdf` کے طور پر محفوظ کرو۔»*

ایجنٹ مقالہ لاتا ہے، اس شعبے کے لیے فرہنگ تیار کرتا ہے، شیٹ بہ شیٹ ترجمہ کرتا ہے، `check` جن خامیوں کی نشاندہی کرے انہیں ٹھیک کرتا ہے، PDF بلڈ کرتا ہے، `build` جن سطروں کو چھوٹا کرنے کا کہے انہیں مختصر کرتا ہے، اور آپ کو بتاتا ہے کہ فائل کہاں ہے۔

## یہ کیسے کام کرتا ہے

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

یہی مراحل دستی طور پر:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

ہر کمانڈ `--json` قبول کرتی ہے اور ایجنٹ کو بتاتی ہے کہ آگے کیا چلانا ہے، اس لیے ترجمے کو کسی بھی وقت روکا اور دوبارہ وہیں سے شروع کیا جا سکتا ہے۔

## اپنے ایجنٹ کو جوڑیں

ریپوزٹری کی جڑ (root) ایک پلگ ان ہے: ایک اسکل اور ایک MCP سرور۔ MCP سرور PyPI پر موجود ریلیز سے `uvx` کے ذریعے چلتا ہے، اس لیے [uv](https://docs.astral.sh/uv/) کا آپ کے PATH میں ہونا ضروری ہے۔ پہلی بار جب اسے TeX کی ضرورت ہوتی ہے، rosettex خود اسے سیٹ اپ کر لیتا ہے (نیچے [TeX](#tex) دیکھیں)۔

### پلگ ان کے طور پر انسٹال کریں

| ہارنس | کمانڈ |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`، پھر `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`، پھر `/plugins` (یا ایپ کی Plugins ڈائریکٹری) سے `rosettex` انسٹال کریں |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | ریپوزٹری URL کے ساتھ *Chat: Install Plugin from Source*، یا `chat.plugins.marketplaces` میں `20235106-huynk/rosettex` شامل کریں |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`، پھر `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`؛ cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`، پھر `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`، پھر `/plugins` میں `rosettex` کو فعال کریں |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`، پھر `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install 20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (صرف اسکل؛ نیچے *اپنی MCP نحو والے ہارنس* سے `goose` کی انٹری بھی `config.yaml` میں شامل کریں) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### اسکل + MCP سرور (دیگر تمام ہارنس)

1. اسکل انسٹال کریں: `rosettex install-skill` (`~/.agents/skills`، `~/.claude/skills`، `~/.gemini/config/skills`، اور اگر Cline، Kiro، Qoder، Trae اور CodeBuddy کے اسکل فولڈر موجود ہوں تو ان میں لکھتا ہے)، یا `npx skills add 20235106-huynk/rosettex`۔
2. MCP سرور شامل کریں۔ زیادہ تر ہارنس (Cursor، Cline، Kiro، Qoder، Kimi Code، Pi، CodeBuddy، Warp، Junie، Auggie، Tabnine، Trae، JetBrains AI Assistant) اپنی MCP سیٹنگز میں یہ معیاری بلاک قبول کرتے ہیں:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>اپنی MCP نحو والے ہارنس</b></summary>

| ہارنس | کہاں | انٹری |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` کے ساتھ `name = "rosettex"`، `transport = "stdio"`، `command = "uvx"`، `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | `"zencoder.mcpServers"` معیاری بلاک کے ساتھ |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | ریپوزٹری Settings › Copilot › MCP servers | `"type": "local"`، `"tools": ["*"]`، اور `copilot-setup-steps.yml` میں uv انسٹال کریں |

وہ ہارنس جو صرف ریموٹ MCP سرور قبول کرتے ہیں (Android Studio، Replit، ChatGPT custom MCP) اس stdio سرور کو نہیں چلا سکتے؛ وہاں اسکل اور CLI استعمال کریں۔ کسی انضمام کے بغیر، ایجنٹ سے کہیں: *«`rosettex guide` چلاؤ اور اس پر عمل کرو۔»*
</details>

## دستی تنصیب

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

آپ کو Python 3.11 یا اس سے نیا ورژن اور [uv](https://docs.astral.sh/uv/) درکار ہے۔ rosettex لینکس (Linux)، macOS اور Windows پر چلتا ہے۔

### TeX

rosettex کو LaTeX انسٹالیشن کی ضرورت ہوتی ہے، اور `rosettex setup` اس کا انتظام کرتا ہے:

- اگر آپ کے پاس پہلے سے TeX Live یا TinyTeX موجود ہے (چاہے وہ آپ کے PATH میں نہ ہو)، تو rosettex اسی کو استعمال کرتا ہے اور صرف کم پڑنے والے پیکجز `~/.rosettex` میں ڈاؤن لوڈ کرتا ہے۔ آپ کی اپنی TeX انسٹالیشن میں کبھی کوئی تبدیلی نہیں کی جاتی؛
- اگر کوئی قابلِ استعمال TeX موجود نہ ہو، تو یہ `~/.rosettex` میں ایک چھوٹا نجی TinyTeX انسٹال کرنے کی پیشکش کرتا ہے (ڈاؤن لوڈ کے لیے تقریباً 105 MB) اور آپ کے جواب کا انتظار کرتا ہے؛
- کسی خاص مقالے یا زبان کو جن پیکجز کی ضرورت ہوتی ہے، وہ پہلی بار `build` کی ضرورت پڑنے پر خودکار طور پر انسٹال ہو جاتے ہیں۔

نہ sudo کی ضرورت ہے اور نہ سسٹم پیکجز کی۔

### ترتیبات

- `ROSETTEX_HOME`: جہاں rosettex اپنا TeX اور اسٹیٹ محفوظ رکھتا ہے (ڈیفالٹ `~/.rosettex`)۔
- `ROSETTEX_TEXBIN`: TeX کا ایک `bin` فولڈر جو rosettex کے تلاش کردہ فولڈر کی بجائے استعمال کیا جائے۔

### اپ ڈیٹ اور ان انسٹال

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

اگر آپ نے کوئی پلگ ان انسٹال کیا تھا یا اپنے ایجنٹ میں MCP انٹری شامل کی تھی، تو اسے بھی ہٹا دیں۔

## زبانیں

تقریباً 50 ہدف زبانوں کے لیے لسانی ڈیٹا موجود ہے (`src/rosettex/data/langs/`)۔ ان زبانوں کا اول تا آخر مکمل ترجمہ کیا جا چکا ہے:

| رسم الخط | زبانیں |
|---|---|
| لاطینی | ویتنامی، فرانسیسی |
| سیریلیک | روسی |
| ہان، کانا، ہنگول | چینی (آسان اور روایتی)، جاپانی، کوریائی |
| عربی (دائیں سے بائیں) | عربی، فارسی، اردو |
| ہندی (Indic) | ہندی، بنگالی، گجراتی، کنڑ، تمل، تیلگو |
| جنوب مشرقی ایشیائی | تھائی، برمی |
| ایتھوپیائی | امہاری |

ان میں سے ہر زبان کے سائنسی تحریر کے لیے اپنے اسلوبی قواعد موجود ہیں (`src/rosettex/data/langs/` میں اس کی فائل میں)۔ ان رسم الخطوط کے فونٹس (Noto اور Vazirmatn) rosettex کے ساتھ آتے ہیں، اور نتیجے میں بننے والی PDF میں ہدف زبان میں تلاش اور کاپی کیا جا سکتا ہے۔

## حدود

- PDF طریقے کے لیے ایسی PDF درکار ہے جس میں حقیقی ٹیکسٹ لیئر ہو۔ اسکین کیے گئے مقالے (جن کے لیے OCR درکار ہو) معاونت یافتہ نہیں ہیں۔
- PDF طریقہ اصل تحریر کی سمت برقرار رکھتا ہے، اس لیے یہ بائیں سے دائیں والے مقالے کو دائیں سے بائیں میں تبدیل نہیں کر سکتا۔ اس کے لیے TeX سورس استعمال کریں۔
- PDF طریقے میں جدولوں (tables) کے اندر کا متن اصل زبان میں رہتا ہے۔
- عمودی تحریر اور PDF فارمز معاونت یافتہ نہیں ہیں۔
- بہت تنگ لے آؤٹس میں مختصر تراجم کی ضرورت پڑ سکتی ہے، جن کا مطالبہ `build` کرے گا۔
- `prepare --pages` صرف PDF طریقے میں کام کرتا ہے (TeX طریقہ ہمیشہ پورے مقالے کا ترجمہ کرتا ہے)۔
- پے وال، لاگ ان یا بوٹ چیک کے پیچھے موجود مقالے ڈاؤن لوڈ نہیں کیے جاتے؛ آپ کا ایجنٹ کھلی دستیاب کاپی تلاش کرنے کی کوشش کرے گا، یا آپ خود مقالہ ڈاؤن لوڈ کر کے مقامی راستہ دے سکتے ہیں۔

## رازداری

rosettex آپ کے کمپیوٹر پر چلتا ہے۔ اس کا کوئی سرور، کوئی اکاؤنٹ اور کوئی ٹیلی میٹری نہیں ہے۔ یہ صرف وہی چیزیں ڈاؤن لوڈ کرنے کے لیے آن لائن جاتا ہے جن کا آپ نے کہا ہو: arxiv.org سے کوئی مقالہ، api.openalex.org اور api.crossref.org سے DOI میٹا ڈیٹا، www.ebi.ac.uk سے اوپن ایکسس مکمل متن (Europe PMC، صرف PDF طریقے میں)، آپ کے دیے ہوئے پبلشر یا URL ہوسٹ سے فائل، github.com اور mirror.ctan.org سے TeX پیکجز (صرف آپ کی رضامندی کے بعد)، اور جب `uvx` MCP سرور شروع کرے تو PyPI سے rosettex پیکج۔ مقامی مقالے کبھی اپ لوڈ نہیں کیے جاتے۔

ترجمہ خود آپ کا اے آئی ایجنٹ کرتا ہے، اس لیے وہ جو متن اپنے ماڈل فراہم کنندہ کو بھیجتا ہے وہ اس فراہم کنندہ کی شرائط کے تابع ہوتا ہے۔ مزید تفصیل [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md) میں ہے۔

## لائسنس

MIT، دیکھیں [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)۔ ساتھ دیے گئے فونٹس SIL Open Font License 1.1 کے تحت ہیں (`src/rosettex/data/fonts/LICENSES/`)۔ مختلف ورژنز کے درمیان تبدیلیاں [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md) میں درج ہیں۔

</div>
