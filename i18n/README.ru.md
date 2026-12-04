<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <b>Русский</b> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**Переведите научную статью на другой язык и получите PDF, который выглядит так же, как оригинал.**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-ru.png" alt="Первая страница статьи на английском языке (слева) и та же страница, переведённая на русский язык с помощью rosettex (справа)" width="900">

<sub>Слева: исходная статья. Справа: русская версия, созданная с помощью rosettex из её исходников TeX. Та же вёрстка, тот же рисунок, формулы и цитаты сохранены. Статья: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0).</sub>

</div>

## Что это

rosettex — инструмент для ИИ-агентов программирования (Claude Code, Codex, Copilot, Gemini CLI, Antigravity и других). Вы передаёте агенту статью в виде исходников TeX, идентификатора arXiv, DOI, ссылки или PDF и указываете нужный язык. Агент выполняет перевод, а rosettex берёт на себя всё остальное:

- разбивает статью на небольшие пронумерованные листы и заменяет формулы, цитаты, ссылки и гиперссылки плейсхолдерами, чтобы агент видел только текст;
- указывает агенту, как писать на целевом языке: регистр, пунктуация и пробелы, работа с техническими терминами, именами и числами в соответствии с опубликованными руководствами по стилю для этого языка;
- проверяет каждую переведённую строку перед сборкой: сохранность плейсхолдеров, неизменность чисел, соблюдение глоссария, отсутствие непереведённых фрагментов и чрезмерного удлинения по сравнению с оригиналом;
- собирает PDF с исходной вёрсткой статьи и точно указывает агенту, какие строки нужно сократить, если текст не помещается.

Формулы, цитаты и ссылки в результате остаются настоящими элементами, а не картинками: их можно выделять, копировать и открывать по клику.

## Два способа работы

| | Исходники TeX | PDF |
|---|---|---|
| **Вход** | папка, архив, идентификатор или ссылка arXiv, DOI или URL исходников | PDF с текстовым слоем (локальный `.pdf`, DOI, прямая ссылка на PDF или статья arXiv без исходников) |
| **Выход** | статья, заново скомпилированная на целевом языке со своим классом и пакетами | исходные страницы, на которых переведённый текст записан в те же блоки |
| **Когда использовать** | когда доступны исходники, а также всегда при смене направления письма (например, с английского на арабский) | когда исходников нет |

rosettex сам выбирает подходящий путь: `rosettex fetch` принимает статью arXiv, DOI или URL и использует исходники TeX, когда они доступны, а иначе переходит к PDF. Когда DOI ведёт на PDF, `fetch` также проверяет Europe PMC на наличие полного текста статьи, чтобы `prepare` точнее разбивал абзацы, заголовки и встроенные формулы. На пути PDF команда `rosettex prepare --pages 1-3,7` переводит только указанные страницы, оставляя остальные на языке оригинала.

## Быстрый старт

Отправьте это своему агенту:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

Всё устанавливается в ваш домашний каталог, и агент спрашивает разрешение перед любой загрузкой. Затем попросите перевести статью, например: *«Переведи arXiv 1512.03385 на упрощённый китайский и сохрани как ~/papers/resnet.zh.pdf».*

Агент скачает статью, составит глоссарий для предметной области, переведёт лист за листом, исправит замечания `check`, соберёт PDF, сократит строки по подсказкам `build` и сообщит, где лежит готовый файл.

## Как это работает

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

Те же шаги вручную:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

Каждая команда поддерживает `--json` и подсказывает агенту следующий шаг, поэтому перевод можно остановить и продолжить в любой момент.

## Подключение агента

Корень репозитория является плагином: он содержит один навык (skill) и один MCP-сервер. MCP-сервер запускается через `uvx` из пакета на PyPI, поэтому [uv](https://docs.astral.sh/uv/) должен быть в PATH. При первом обращении к TeX rosettex настроит его сам (см. раздел [TeX](#tex) ниже).

### Установка как плагина

| Среда | Команда |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`, затем `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`, затем установить `rosettex` из `/plugins` (или каталога Plugins в приложении) |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | *Chat: Install Plugin from Source* с URL репозитория или добавить `20235106-huynk/rosettex` в `chat.plugins.marketplaces` |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`, затем `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; в облаке: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`, затем `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`, затем включить `rosettex` в `/plugins` |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`, затем `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install https://github.com/20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (только навык; также добавьте запись `goose` в `config.yaml` из раздела *Среды с собственным синтаксисом MCP* ниже) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### Навык + MCP-сервер (все остальные среды)

1. Установите навык: `rosettex install-skill` (записывает в `~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`, а также в каталоги навыков Cline, Kiro, Qoder, Trae и CodeBuddy, если они существуют), либо `npx skills add 20235106-huynk/rosettex`.
2. Добавьте MCP-сервер. Большинство сред (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) принимают стандартный блок в настройках MCP:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>Среды с собственным синтаксисом MCP</b></summary>

| Среда | Где настраивается | Запись |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` с `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | `"zencoder.mcpServers"` со стандартным блоком |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | Настройки репозитория › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, а также установка uv в `copilot-setup-steps.yml` |

Среды, поддерживающие только удалённые MCP-серверы (Android Studio, Replit, ChatGPT custom MCP), не могут запускать этот stdio-сервер; используйте там навык и CLI. Без какой-либо интеграции скажите агенту: *«Выполни `rosettex guide` и следуй инструкциям».*
</details>

## Ручная установка

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

Потребуются Python 3.11 или новее и [uv](https://docs.astral.sh/uv/). rosettex работает на Linux, macOS и Windows.

### TeX

rosettex требуется установленный LaTeX, и `rosettex setup` берёт это на себя:

- если у вас уже есть TeX Live или TinyTeX (даже если его нет в PATH), rosettex использует его и догрузит только недостающие пакеты в `~/.rosettex`. Ваша основная установка TeX при этом не меняется;
- если подходящего TeX нет, утилита предложит установить небольшой отдельный TinyTeX в `~/.rosettex` (около 105 МБ для загрузки) и дождётся вашего ответа;
- пакеты, нужные для конкретной статьи или языка, устанавливаются автоматически при первом вызове `build`.

Без sudo и без системных пакетов.

### Настройки

- `ROSETTEX_HOME`: каталог, где rosettex хранит свой TeX и состояние (по умолчанию `~/.rosettex`).
- `ROSETTEX_TEXBIN`: каталог `bin` TeX, который нужно использовать вместо найденного автоматически.

### Обновление и удаление

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

Если вы устанавливали плагин или добавляли запись MCP в настройки агента, удалите их тоже.

## Языки

В проекте есть языковые данные примерно для 50 целевых языков (`src/rosettex/data/langs/`). Полный сквозной перевод проверен для следующих языков:

| Письменность | Языки |
|---|---|
| Латиница | Вьетнамский, Французский |
| Кириллица | Русский |
| Иероглифы, кана, хангыль | Китайский (упрощённый и традиционный), Японский, Корейский |
| Арабское письмо (справа налево) | Арабский, Персидский, Урду |
| Индийское письмо | Хинди, Бенгальский, Гуджарати, Каннада, Тамильский, Телугу |
| Юго-Восточная Азия | Тайский, Бирманский |
| Эфиопское письмо | Амхарский |

Для каждого из этих языков предусмотрены собственные правила стиля научной речи (в соответствующем файле в `src/rosettex/data/langs/`). Шрифты для этих письменностей (Noto и Vazirmatn) поставляются вместе с rosettex, а в итоговом PDF работают поиск и копирование текста на целевом языке.

## Ограничения

- Для обработки PDF нужен файл с настоящим текстовым слоем. Отсканированные статьи (где требуется OCR) не поддерживаются.
- Путь PDF сохраняет направление письма оригинала, поэтому не может превратить статью с письмом слева направо в документ справа налево. Для этого используйте исходники TeX.
- При обработке PDF текст внутри таблиц остаётся на языке оригинала.
- Вертикальное письмо и PDF-формы не поддерживаются.
- Для очень плотной вёрстки может потребоваться более краткий перевод, о чём сообщит `build`.
- `prepare --pages` работает только на пути PDF (путь TeX всегда переводит статью целиком).
- Статьи за пейволлом, страницей входа или проверкой на ботов не скачиваются; ваш агент попытается найти открытую копию, либо вы можете скачать статью самостоятельно и передать локальный путь.

## Конфиденциальность

rosettex работает локально на вашем компьютере. У него нет своего сервера, учётных записей и телеметрии. В сеть он выходит только за тем, что вы сами запросили: скачать статью с arxiv.org, метаданные DOI с api.openalex.org и api.crossref.org, полный текст в открытом доступе с www.ebi.ac.uk (Europe PMC, только на пути PDF), файл с сайта издателя или указанного вами URL, пакеты TeX с github.com и mirror.ctan.org (только с вашего согласия) и пакет rosettex с PyPI при запуске MCP-сервера через `uvx`. Локальные статьи никуда не загружаются.

Сам перевод выполняет ваш ИИ-агент, поэтому текст, который он отправляет провайдеру модели, регулируется условиями этого провайдера. Подробнее в [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md).

## Лицензия

MIT, см. [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE). Поставляемые шрифты распространяются по лицензии SIL Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`). История изменений между версиями приведена в [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md).
