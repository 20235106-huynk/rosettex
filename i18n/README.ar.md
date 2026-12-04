<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <b>العربية</b> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**ترجم ورقة علمية إلى لغة أخرى واحصل على ملف PDF يبدو كالأصل تماماً.**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-ar.png" alt="الصفحة 1 من ورقة علمية بالإنجليزية (يسار) والصفحة نفسها مترجمة إلى العربية بواسطة rosettex (يمين)" width="900">

<sub>اليسار: الورقة الأصلية. اليمين: النسخة العربية المنشأة بواسطة rosettex من مصدرها TeX. نفس التخطيط، نفس الشكل، مع الحفاظ على المعادلات والاستشهادات. الورقة: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0).</sub>

</div>

<div dir="rtl">

## ما هو rosettex

rosettex أداة لوكلاء البرمجة بالذكاء الاصطناعي (Claude Code وCodex وCopilot وGemini CLI وAntigravity وغيرها). تُعطِي وكيلك ورقة علمية، كمصدر TeX أو معرّف arXiv أو DOI أو رابط أو ملف PDF، وتحدد اللغة التي تريدها. يتولى الوكيل الترجمة، بينما يتولى rosettex كل ما حولها:

- يقسّم الورقة إلى صفحات مرقّمة صغيرة ويستبدل المعادلات والاستشهادات والإحالات والروابط بعناصر نائبة، فلا يرى الوكيل سوى النص؛
- يوجّه الوكيل إلى كيفية الكتابة باللغة الهدف: الأسلوب، وعلامات الترقيم والمسافات، وكيفية التعامل مع المصطلحات التقنية والأسماء والأرقام، وفقاً لأدلة الأسلوب المنشورة لتلك اللغة؛
- يتحقق من كل سطر مترجم قبل بناء أي شيء: بقاء العناصر النائبة، ثبات الأرقام، احترام مصطلحات المسرد، عدم ترك أي جزء دون ترجمة، وعدم تجاوز الطول الأصلي بشكل كبير؛
- يبني ملف PDF بتخطيط الورقة نفسه ويخبر الوكيل بالضبط أيّ الأسطر يجب تقصيرها إذا لم يتّسع النص.

المعادلات والاستشهادات والروابط في النتيجة حقيقية وليست صوراً: يمكنك تحديدها ونسخها والنقر عليها.

## طريقتان للإدخال

| | مصدر TeX | PDF |
|---|---|---|
| **المدخل** | مجلد أو أرشيف أو معرّف أو رابط arXiv أو DOI أو رابط URL للمصدر | ملف PDF يحتوي على طبقة نصية (ملف `.pdf` محلي، أو DOI، أو رابط PDF مباشر، أو ورقة arXiv بدون مصدر) |
| **المخرج** | الورقة مُجمَّعة من جديد باللغة الهدف، مع فئتها وحزمها الخاصة | الصفحات الأصلية مع كتابة النص المترجم في الصناديق نفسها |
| **متى يُستخدم** | عندما يكون المصدر متاحاً، ودائماً عند تغيير اتجاه الكتابة (من الإنجليزية إلى العربية مثلاً) | عندما لا يتوفر مصدر |

يختار rosettex المسار بنفسه: يقبل `rosettex fetch` ورقة arXiv أو DOI أو رابط URL ويستخدم مصدر TeX عندما يكون متاحاً، وينتقل إلى PDF في غير ذلك. وعندما يشير DOI إلى ملف PDF، يتحقق `fetch` أيضاً من Europe PMC للحصول على النص الكامل للورقة حتى يتمكّن `prepare` من تقسيم الفقرات والعناوين والمعادلات المضمّنة بشكل أدق. في مسار PDF، يترجم `rosettex prepare --pages 1-3,7` تلك الصفحات فقط ويترك الباقي باللغة الأصلية.

## البدء السريع

أرسل هذا إلى وكيل البرمجة لديك:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

يُثبَّت كل شيء في مجلدك الرئيسي، ويستأذنك الوكيل قبل تنزيل أي شيء. بعد ذلك اطلب ترجمة ورقة، مثلاً: *«ترجم arXiv 1512.03385 إلى الصينية المبسطة واحفظه باسم `~/papers/resnet.zh.pdf`».*

يجلب الوكيل الورقة، ويُعدّ مسرداً للمجال، ويترجم صفحةً بصفحة، ويصلح ما يشتكي منه `check`، ويبني ملف PDF، ويقصّر الأسطر التي يطلبها `build`، ثم يخبرك بمكان الملف.

## كيف يعمل

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

الخطوات نفسها يدوياً:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

يقبل كل أمر الخيار `--json` ويخبر الوكيل بما يجب تشغيله تالياً، لذا يمكن إيقاف الترجمة واستئنافها في أي وقت.

## ربط وكيلك

جذر المستودع هو إضافة (plugin): مهارة واحدة وخادم MCP واحد. يبدأ خادم MCP عبر `uvx` من الإصدار المنشور على PyPI، لذا يجب أن يكون [uv](https://docs.astral.sh/uv/) في PATH لديك. وفي أول مرة يحتاج فيها إلى TeX، يقوم rosettex بإعداده (انظر [TeX](#tex) أدناه).

### التثبيت كإضافة

| البيئة | الأمر |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`، ثم `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`، ثم ثبّت `rosettex` من `/plugins` (أو مجلد Plugins في التطبيق) |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | *Chat: Install Plugin from Source* مع رابط المستودع، أو أضف `20235106-huynk/rosettex` إلى `chat.plugins.marketplaces` |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`، ثم `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`؛ cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`، ثم `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`، ثم فعّل `rosettex` في `/plugins` |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`، ثم `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install 20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (المهارة فقط؛ أضف أيضاً إدخال `goose` إلى `config.yaml` من *بيئات بصيغة MCP الخاصة بها* أدناه) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### المهارة + خادم MCP (لجميع البيئات الأخرى)

1. ثبّت المهارة: `rosettex install-skill` (يكتب في `~/.agents/skills` و`~/.claude/skills` و`~/.gemini/config/skills` ومجلدات مهارات Cline وKiro وQoder وTrae وCodeBuddy عندما تكون موجودة)، أو `npx skills add 20235106-huynk/rosettex`.
2. أضف خادم MCP. تقبل معظم البيئات (Cursor وCline وKiro وQoder وKimi Code وPi وCodeBuddy وWarp وJunie وAuggie وTabnine وTrae وJetBrains AI Assistant) الكتلة القياسية في إعدادات MCP الخاصة بها:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>بيئات بصيغة MCP الخاصة بها</b></summary>

| البيئة | المكان | الإدخال |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` مع `name = "rosettex"` و`transport = "stdio"` و`command = "uvx"` و`args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | `"zencoder.mcpServers"` مع الكتلة القياسية |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | إعدادات المستودع › Copilot › MCP servers | `"type": "local"` و`"tools": ["*"]`، وثبّت uv في `copilot-setup-steps.yml` |

البيئات التي لا تقبل إلا خوادم MCP البعيدة (Android Studio وReplit وChatGPT custom MCP) لا يمكنها تشغيل خادم stdio هذا؛ استخدم المهارة وأداة سطر الأوامر هناك. ومن دون أي تكامل، قل للوكيل: *«شغّل `rosettex guide` واتبعه.»*
</details>

## التثبيت يدوياً

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

تحتاج إلى Python 3.11 أو أحدث و[uv](https://docs.astral.sh/uv/). يعمل rosettex على Linux وmacOS وWindows.

### TeX

يحتاج rosettex إلى تثبيت LaTeX، ويتولى `rosettex setup` ذلك:

- إذا كان لديك بالفعل TeX Live أو TinyTeX (حتى لو لم يكن في PATH)، يستخدمه rosettex وينزّل الحزم الناقصة فقط في `~/.rosettex`. لا يُعدَّل تثبيت TeX الخاص بك أبداً؛
- إذا لم يوجد TeX صالح للاستخدام، يعرض تثبيت TinyTeX خاص وصغير في `~/.rosettex` (نحو 105 MB للتنزيل) وينتظر ردك؛
- الحزم التي تحتاجها ورقة معينة أو لغة معينة تُثبَّت تلقائياً في أول مرة يحتاجها `build`.

لا حاجة إلى `sudo` ولا إلى حزم النظام.

### الإعدادات

- `ROSETTEX_HOME`: حيث يحفظ rosettex ملفات TeX والحالة (الافتراضي `~/.rosettex`).
- `ROSETTEX_TEXBIN`: مجلد `bin` لـ TeX يُستخدم بدلاً من المجلد الذي يعثر عليه rosettex.

### التحديث وإلغاء التثبيت

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

إذا كنت قد ثبّتَّ إضافة أو أضفت إدخال MCP إلى وكيلك، فأزل ذلك أيضاً.

## اللغات

توجد بيانات لغوية لنحو 50 لغة هدف (`src/rosettex/data/langs/`). وقد تُرجمت هذه اللغات بشكل كامل من البداية إلى النهاية:

| نظام الكتابة | اللغات |
|---|---|
| اللاتينية | الفيتنامية، الفرنسية |
| السيريلية | الروسية |
| هان، كانا، هانغول | الصينية (المبسطة والتقليدية)، اليابانية، الكورية |
| العربية (من اليمين إلى اليسار) | العربية، الفارسية، الأردية |
| الهندية | الهندية، البنغالية، الكجراتية، الكنادية، التاميلية، التيلوغوية |
| جنوب شرق آسيا | التايلاندية، البورمية |
| الإثيوبية | الأمهرية |

لكلّ واحدة من هذه اللغات قواعد أسلوبها الخاصة للكتابة العلمية (في ملفها ضمن `src/rosettex/data/langs/`). الخطوط الخاصة بهذه النظم (Noto وVazirmatn) مرفقة مع rosettex، ويمكن البحث في ملف PDF الناتج ونسخ النص منه باللغة الهدف.

## القيود

- يحتاج مسار PDF إلى ملف PDF يحتوي على طبقة نصية حقيقية. الأوراق الممسوحة ضوئياً (التي تحتاج إلى OCR) غير مدعومة.
- يحافظ مسار PDF على اتجاه الكتابة الأصلي، لذا لا يمكنه تحويل ورقة من اليسار إلى اليمين إلى ورقة من اليمين إلى اليسار. استخدم مصدر TeX لذلك.
- في مسار PDF، يبقى النص داخل الجداول باللغة الأصلية.
- الكتابة العمودية ونماذج PDF غير مدعومة.
- قد تحتاج التخطيطات الضيقة جداً إلى ترجمات أقصر يطلبها `build`.
- يعمل `prepare --pages` على مسار PDF فقط (مسار TeX يترجم الورقة كاملة دائماً).
- لا تُنزَّل الأوراق المحمية بجدار دفع أو تسجيل دخول أو تحقق من البوتات؛ سيحاول وكيلك العثور على نسخة مفتوحة، أو يمكنك تنزيل الورقة بنفسك وتمرير المسار المحلي.

## الخصوصية

يعمل rosettex على حاسوبك. لا يوجد خادم ولا حساب ولا تتبّع للبيانات. لا يتصل بالإنترنت إلا لتنزيل ما طلبته: ورقة من arxiv.org، وبيانات DOI الوصفية من api.openalex.org وapi.crossref.org، والنص الكامل ذو الوصول المفتوح من www.ebi.ac.uk (Europe PMC، لمسار PDF فقط)، والملف من الناشر أو مضيف الرابط الذي قدّمته، وحزم TeX من github.com وmirror.ctan.org (فقط بعد موافقتك)، وحزمة rosettex من PyPI عند بدء خادم MCP عبر `uvx`. لا تُرفع الأوراق المحلية أبداً.

تتم الترجمة نفسها بواسطة وكيل الذكاء الاصطناعي لديك، لذا فإن النص الذي يرسله إلى مزوّد النموذج يخضع لشروط ذلك المزوّد. المزيد في [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md).

## الترخيص

MIT، انظر [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE). الخطوط المرفقة خاضعة لرخصة SIL Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`). التغييرات بين الإصدارات موجودة في [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md).

</div>
