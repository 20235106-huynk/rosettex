<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <b>فارسی</b> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**یک مقاله علمی را به زبان دیگری ترجمه کنید و یک PDF تحویل بگیرید که همچنان شبیه نسخه اصلی است.**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-fa.png" alt="صفحه ۱ یک مقاله علمی به انگلیسی (چپ) و همان صفحه ترجمه‌شده به فارسی با rosettex (راست)" width="900">

<sub>چپ: مقاله اصلی. راست: نسخه فارسی ساخته‌شده با rosettex از منبع TeX آن. همان صفحه‌آرایی، همان شکل، و فرمول‌ها و استنادها حفظ شده‌اند. مقاله: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0).</sub>

</div>

<div dir="rtl">

## چیست و چه می‌کند

rosettex ابزاری برای عامل‌های کدنویسی هوش مصنوعی (Claude Code، Codex، Copilot، Gemini CLI، Antigravity و دیگران) است. مقاله را به‌صورت منبع TeX، شناسه arXiv، DOI، پیوند یا PDF به عامل خود می‌دهید و زبان مورد نظر را مشخص می‌کنید. عامل کار ترجمه را انجام می‌دهد و rosettex بقیه کارها را بر عهده می‌گیرد:

- مقاله را به برگه‌های کوچک شماره‌گذاری‌شده تقسیم می‌کند و فرمول‌ها، استنادها، ارجاع‌ها و پیوندها را با جانگهدارها جایگزین می‌کند تا عامل فقط متن را ببیند؛
- به عامل می‌گوید چگونه به زبان مقصد بنویسد: لحن و سطح زبان، نشانه‌گذاری و فاصله‌گذاری، و نحوه برخورد با اصطلاحات فنی، نام‌ها و اعداد، بر اساس راهنماهای شیوه‌نامه منتشرشده برای آن زبان؛
- پیش از ساخت هر خروجی، تک‌تک سطرهای ترجمه‌شده را بررسی می‌کند: حفظ جانگهدارها، تغییر نکردن اعداد، رعایت اصطلاحات واژه‌نامه، ترجمه‌نشده نماندن هیچ بخشی و بلندتر نشدن بیش از حد متن نسبت به نسخه اصلی؛
- فایل PDF را با چیدمان خود مقاله می‌سازد و اگر متنی جا نشود، دقیقاً به عامل می‌گوید کدام سطرها باید کوتاه‌تر شوند.

فرمول‌ها، استنادها و پیوندها در خروجی واقعی هستند، نه تصویر: می‌توانید آن‌ها را انتخاب و کپی کنید و رویشان کلیک کنید.

## دو روش ورودی

| | منبع TeX | PDF |
|---|---|---|
| **ورودی** | یک پوشه، یک آرشیو، یک شناسه یا پیوند arXiv، یک DOI یا یک URL منبع | یک PDF دارای لایه متنی (فایل `.pdf` محلی، DOI، URL مستقیم PDF یا مقاله arXiv بدون منبع) |
| **خروجی** | مقاله که دوباره به زبان مقصد و با کلاس و بسته‌های خودش کامپایل شده است | صفحات اصلی، با متن ترجمه‌شده که در همان کادرها نوشته شده است |
| **چه زمانی استفاده شود** | وقتی منبع در دسترس است، و همیشه برای تغییر جهت نوشتار (مثلاً از انگلیسی به عربی) | وقتی منبعی وجود ندارد |

rosettex خودش مسیر را انتخاب می‌کند: `rosettex fetch` یک مقاله arXiv، DOI یا URL را می‌پذیرد و در صورت در دسترس بودن منبع TeX از آن استفاده می‌کند و در غیر این صورت سراغ PDF می‌رود. وقتی یک DOI به فایل PDF اشاره کند، `fetch` همچنین Europe PMC را برای متن کامل مقاله بررسی می‌کند تا `prepare` بتواند پاراگراف‌ها، سرعنوان‌ها و فرمول‌های درون‌خطی را تمیزتر جدا کند. در مسیر PDF، دستور `rosettex prepare --pages 1-3,7` تنها همان صفحات را ترجمه می‌کند و بقیه را به زبان اصلی باقی می‌گذارد.

## شروع سریع

این متن را برای عامل کدنویسی خود بفرستید:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

همه‌چیز در پوشه خانگی شما نصب می‌شود و عامل پیش از بارگیری هر چیزی از شما اجازه می‌گیرد. سپس یک مقاله درخواست کنید، مثلاً: *«مقاله arXiv 1512.03385 را به چینی ساده‌شده ترجمه کن و در `~/papers/resnet.zh.pdf` ذخیره کن.»*

عامل مقاله را دریافت می‌کند، یک واژه‌نامه برای آن حوزه می‌سازد، برگه به برگه ترجمه می‌کند، هر موردی را که `check` گزارش دهد اصلاح می‌کند، PDF را می‌سازد، سطرهایی را که `build` می‌خواهد کوتاه‌تر می‌کند و مسیر فایل را به شما اطلاع می‌دهد.

## نحوه کار

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

همین مراحل به‌صورت دستی:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

هر دستور `--json` را می‌پذیرد و به عامل می‌گوید گام بعدی چیست، بنابراین ترجمه را می‌توان در هر نقطه‌ای متوقف کرد و دوباره از سر گرفت.

## اتصال به عامل

ریشه مخزن یک افزونه (plugin) است: یک مهارت (skill) و یک سرور MCP. سرور MCP با `uvx` از روی نسخه منتشرشده در PyPI اجرا می‌شود، پس [uv](https://docs.astral.sh/uv/) باید در PATH شما باشد. نخستین باری که به TeX نیاز باشد، rosettex آن را راه‌اندازی می‌کند (بخش [TeX](#tex) در پایین را ببینید).

### نصب به‌عنوان افزونه

| محیط | دستور |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`، سپس `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`، سپس `rosettex` را از `/plugins` (یا پوشه Plugins برنامه) نصب کنید |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | *Chat: Install Plugin from Source* با نشانی مخزن، یا `20235106-huynk/rosettex` را به `chat.plugins.marketplaces` اضافه کنید |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`، سپس `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`؛ cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`، سپس `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`، سپس `rosettex` را در `/plugins` فعال کنید |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`، سپس `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install 20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (فقط مهارت؛ ورودی `goose` را هم از بخش *محیط‌هایی با نحو MCP اختصاصی* در پایین به `config.yaml` اضافه کنید) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### مهارت + سرور MCP (سایر محیط‌ها)

1. مهارت را نصب کنید: `rosettex install-skill` (در صورت وجود مسیرهای `~/.agents/skills`، `~/.claude/skills`، `~/.gemini/config/skills` و پوشه‌های مهارت Cline، Kiro، Qoder، Trae و CodeBuddy، در آن‌ها می‌نویسد)، یا `npx skills add 20235106-huynk/rosettex`.
2. سرور MCP را اضافه کنید. بیشتر محیط‌ها (Cursor، Cline، Kiro، Qoder، Kimi Code، Pi، CodeBuddy، Warp، Junie، Auggie، Tabnine، Trae، JetBrains AI Assistant) بلوک استاندارد زیر را در تنظیمات MCP خود می‌پذیرند:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>محیط‌هایی با نحو MCP اختصاصی</b></summary>

| محیط | محل | ورودی |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` با `name = "rosettex"`، `transport = "stdio"`، `command = "uvx"`، `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | `"zencoder.mcpServers"` با بلوک استاندارد |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | تنظیمات مخزن › Copilot › MCP servers | `"type": "local"`، `"tools": ["*"]`، و uv را در `copilot-setup-steps.yml` نصب کنید |

محیط‌هایی که فقط سرورهای MCP راه‌دور را می‌پذیرند (Android Studio، Replit، ChatGPT custom MCP) نمی‌توانند این سرور stdio را اجرا کنند؛ در آن‌ها از مهارت و ابزار خط فرمان استفاده کنید. بدون هیچ یکپارچه‌سازی، به عامل بگویید: *«`rosettex guide` را اجرا کن و طبق آن پیش برو.»*
</details>

## نصب دستی

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

به Python 3.11 یا جدیدتر و [uv](https://docs.astral.sh/uv/) نیاز دارید. rosettex روی Linux، macOS و Windows اجرا می‌شود.

### TeX

rosettex به یک نصب LaTeX نیاز دارد و `rosettex setup` آن را انجام می‌دهد:

- اگر از قبل TeX Live یا TinyTeX دارید (حتی اگر در PATH نباشد)، rosettex از همان استفاده می‌کند و فقط بسته‌های کمبود را در `~/.rosettex` بارگیری می‌کند. نصب TeX خودتان هیچ‌گاه تغییر نمی‌کند؛
- اگر TeX قابل استفاده‌ای وجود نداشته باشد، پیشنهاد نصب یک TinyTeX کوچک و خصوصی در `~/.rosettex` (حدود 105 MB برای بارگیری) را می‌دهد و منتظر پاسخ شما می‌ماند؛
- بسته‌هایی که یک مقاله یا زبان خاص نیاز دارد، نخستین باری که `build` به آن‌ها نیاز پیدا کند به‌طور خودکار نصب می‌شوند.

بدون نیاز به sudo و بدون بسته‌های سیستمی.

### تنظیمات

- `ROSETTEX_HOME`: محلی که rosettex فایل‌های TeX و وضعیت را نگه می‌دارد (پیش‌فرض `~/.rosettex`).
- `ROSETTEX_TEXBIN`: پوشه `bin` مربوط به TeX برای استفاده به‌جای مسیری که rosettex پیدا می‌کند.

### به‌روزرسانی و حذف نصب

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

اگر افزونه‌ای نصب کرده یا ورودی MCP به عامل خود اضافه کرده‌اید، آن را هم حذف کنید.

## زبان‌ها

داده‌های زبانی برای حدود 50 زبان مقصد موجود است (`src/rosettex/data/langs/`). این زبان‌ها به‌طور کامل از ابتدا تا انتها ترجمه شده‌اند:

| خط | زبان‌ها |
|---|---|
| لاتین | ویتنامی، فرانسوی |
| سیریلیک | روسی |
| هان، کانا، هانگول | چینی (ساده‌شده و سنتی)، ژاپنی، کره‌ای |
| عربی (راست‌به‌چپ) | عربی، فارسی، اردو |
| هندی | هندی، بنگالی، گجراتی، کانادا، تامیل، تلوگو |
| جنوب شرق آسیا | تایلندی، برمه‌ای |
| اتیوپیایی | امهری |

هر یک از این زبان‌ها قواعد شیوه‌نامه خاص خود را برای نگارش علمی دارد (در پرونده مربوط به آن در `src/rosettex/data/langs/`). قلم‌های این خط‌ها (Noto و Vazirmatn) همراه rosettex ارائه می‌شوند و PDF خروجی به زبان مقصد قابل جست‌وجو و کپی است.

## محدودیت‌ها

- مسیر PDF به فایلی نیاز دارد که لایه متنی واقعی داشته باشد. مقالات اسکن‌شده (که به OCR نیاز دارند) پشتیبانی نمی‌شوند.
- مسیر PDF جهت نوشتار نسخه اصلی را حفظ می‌کند، بنابراین نمی‌تواند یک مقاله چپ‌به‌راست را به راست‌به‌چپ تبدیل کند. برای این کار از منبع TeX استفاده کنید.
- در مسیر PDF، متن درون جدول‌ها به زبان اصلی باقی می‌ماند.
- نوشتار عمودی و فرم‌های PDF پشتیبانی نمی‌شوند.
- چیدمان‌های بسیار فشرده ممکن است به ترجمه‌های کوتاه‌تری نیاز داشته باشند که `build` آن‌ها را درخواست می‌کند.
- `prepare --pages` فقط در مسیر PDF کار می‌کند (مسیر TeX همیشه کل مقاله را ترجمه می‌کند).
- مقاله‌های پشت دیوار پرداخت، صفحه ورود یا بررسی ربات بارگیری نمی‌شوند؛ عامل شما تلاش می‌کند نسخه دسترسی باز بیابد، یا می‌توانید خودتان مقاله را بارگیری کرده و مسیر محلی آن را بدهید.

## حریم خصوصی

rosettex روی رایانه خودتان اجرا می‌شود. هیچ سرور، حساب کاربری یا تله‌متری وجود ندارد. تنها برای بارگیری مواردی که خودتان خواسته‌اید به اینترنت متصل می‌شود: یک مقاله از arxiv.org، فراداده DOI از api.openalex.org و api.crossref.org، متن کامل با دسترسی باز از www.ebi.ac.uk (Europe PMC، فقط در مسیر PDF)، فایل از ناشر یا میزبان URLی که داده‌اید، بسته‌های TeX از github.com و mirror.ctan.org (فقط پس از موافقت شما)، و بسته rosettex از PyPI هنگام اجرای سرور MCP با `uvx`. مقالات محلی هرگز بارگذاری نمی‌شوند.

خودِ ترجمه توسط عامل هوش مصنوعی شما انجام می‌شود، بنابراین متنی که به ارائه‌دهنده مدل می‌فرستد تابع شرایط همان ارائه‌دهنده است. اطلاعات بیشتر در [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md).

## مجوز

MIT، فایل [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE) را ببینید. قلم‌های همراه تحت مجوز SIL Open Font License 1.1 هستند (`src/rosettex/data/fonts/LICENSES/`). تغییرات میان نسخه‌ها در [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md) آمده است.

</div>
