<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <b>繁體中文</b> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**將學術論文翻譯成另一種語言，並取得仍保有原版排版樣式的 PDF。**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-zh-Hant.png" alt="英文論文第 1 頁（左）與由 rosettex 翻譯為繁體中文的同一頁（右）" width="900">

<sub>左圖：原始論文。右圖：使用 rosettex 從其 TeX 原始碼製作的繁體中文版本。相同版面、相同圖表，公式與引文皆完整保留。論文：Liu et al.，Swin Transformer，arXiv:2103.14030（CC BY 4.0）。</sub>

</div>

## 簡介

rosettex 是專為 AI 程式開發代理（Claude Code、Codex、Copilot、Gemini CLI、Antigravity 等）設計的工具。你只需將論文（TeX 原始碼、arXiv ID、DOI、連結或 PDF）交給代理，並指定目標語言。代理負責翻譯，其餘工作都交由 rosettex 處理：

- 將論文拆分為帶有編號的小頁，並以佔位符取代公式、引文、交叉引用與連結，讓代理只處理純文字；
- 告知代理如何以目標語言撰寫：語域、標點與空格、專業術語、人名及數字的處理方式，遵循該語言已出版的風格指南；
- 在建置前逐行檢查譯文：佔位符是否完整保留、數字是否未變、是否遵循術語表、有無遺漏未譯之處，以及長度是否比原文過長；
- 依照論文自身的版面編譯產出 PDF，並在文字超出範圍時精確告知代理需要縮短哪些行。

成品中的公式、引文與連結都是真正的元素，而非圖片：你可以選取、複製與點擊。

## 兩種輸入方式

| | TeX 原始碼 | PDF |
|---|---|---|
| **輸入** | 資料夾、壓縮檔、arXiv ID 或連結、DOI 或原始碼 URL | 含有文字層的 PDF（本機 `.pdf`、DOI、PDF 直接 URL 或無原始碼的 arXiv 論文） |
| **輸出** | 使用論文原本的 class 與套件重新編譯的目標語言論文 | 保留原始頁面，將譯文寫入原有的文字框 |
| **適用時機** | 取得原始碼時，以及所有需要改變書寫方向的情況（例如英文譯為阿拉伯文） | 沒有原始碼時 |

rosettex 會自行判斷路徑：`rosettex fetch` 接受 arXiv 論文、DOI 或 URL，有 TeX 原始碼時使用原始碼，否則改用 PDF。當 DOI 解析為 PDF 時，`fetch` 也會查詢 Europe PMC 取得論文全文，讓 `prepare` 能更乾淨地切分段落、標題與行內公式。在 PDF 路徑下，`rosettex prepare --pages 1-3,7` 僅翻譯這些頁面，其餘部分保持原文語言。

## 快速開始

將這段指示傳送給你的程式開發代理：

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

所有檔案都會安裝在你的家目錄中，且代理在下載任何項目之前都會先徵求你的同意。接著即可請它翻譯論文，例如：*「將 arXiv 1512.03385 翻譯成簡體中文並儲存為 ~/papers/resnet.zh.pdf。」*

代理會抓取論文、建立該領域的術語表、逐頁翻譯、修正 `check` 回報的問題、建置 PDF、依 `build` 的要求縮短過長的行，最後告訴你檔案位置。

## 運作方式

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

手動執行相同步驟：

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

每個指令都支援 `--json` 並會提示代理下一步該執行什麼，因此翻譯作業隨時都能暫停並在任意階段接續進行。

## 連接你的代理

儲存庫根目錄本身就是一個外掛：包含一個技能（skill）與一個 MCP 伺服器。MCP 伺服器會透過 `uvx` 從 PyPI 釋出版本啟動，因此 [uv](https://docs.astral.sh/uv/) 必須位於 PATH 中。首次需要 TeX 時，rosettex 會自動完成設定（見下方 [TeX](#tex)）。

### 安裝為外掛

| 工具 / 環境 | 指令 |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`，接著 `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`，接著從 `/plugins`（或應用程式的 Plugins 目錄）安裝 `rosettex` |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | 使用儲存庫 URL 執行 *Chat: Install Plugin from Source*，或將 `20235106-huynk/rosettex` 加入 `chat.plugins.marketplaces` |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`，接著 `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`；cloud 版：Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`，接著 `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`，接著在 `/plugins` 中啟用 `rosettex` |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`，接著 `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install https://github.com/20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git`（僅含技能；亦請依照下方*使用自有 MCP 語法的環境*將 `goose` 項目加入 `config.yaml`） |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### 技能 + MCP 伺服器（其他所有環境）

1. 安裝技能：`rosettex install-skill`（會寫入 `~/.agents/skills`、`~/.claude/skills`、`~/.gemini/config/skills`，以及已存在的 Cline、Kiro、Qoder、Trae 與 CodeBuddy 技能資料夾），或執行 `npx skills add 20235106-huynk/rosettex`。
2. 加入 MCP 伺服器。多數環境（Cursor、Cline、Kiro、Qoder、Kimi Code、Pi、CodeBuddy、Warp、Junie、Auggie、Tabnine、Trae、JetBrains AI Assistant）在 MCP 設定中填入標準區塊即可：

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>使用自有 MCP 語法的環境</b></summary>

| 環境 | 位置 | 設定項目 |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` 搭配 `name = "rosettex"`、`transport = "stdio"`、`command = "uvx"`、`args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | `"zencoder.mcpServers"` 搭配標準區塊 |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | 儲存庫 Settings › Copilot › MCP servers | `"type": "local"`、`"tools": ["*"]`，並在 `copilot-setup-steps.yml` 中安裝 uv |

僅支援遠端 MCP 伺服器的環境（Android Studio、Replit、ChatGPT custom MCP）無法執行此 stdio 伺服器；在這些環境請改用技能與 CLI。若沒有任何整合方式，請直接告訴代理：*「執行 `rosettex guide` 並依其指示操作。」*
</details>

## 手動安裝

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

你需要 Python 3.11 或更新版本以及 [uv](https://docs.astral.sh/uv/)。rosettex 可在 Linux、macOS 與 Windows 上執行。

### TeX

rosettex 需要 LaTeX 環境，`rosettex setup` 會負責處理：

- 若系統中已有 TeX Live 或 TinyTeX（即使不在 PATH 中），rosettex 會直接沿用，只將缺少的套件下載到 `~/.rosettex`。你原本的 TeX 安裝絕不會被更動；
- 若找不到可用的 TeX，它會詢問是否要在 `~/.rosettex` 安裝一個精簡的私有 TinyTeX（約需下載 105 MB），並等候你的回覆；
- 特定論文或語言所需的套件，會在 `build` 首次需要時自動安裝。

無需 sudo，也不會安裝系統套件。

### 設定

- `ROSETTEX_HOME`：rosettex 存放其 TeX 與狀態資料的位置（預設為 `~/.rosettex`）。
- `ROSETTEX_TEXBIN`：用來取代 rosettex 自動搜尋結果的 TeX `bin` 資料夾。

### 更新與解除安裝

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

若你曾安裝外掛或在代理中加入過 MCP 設定項目，也請一併移除。

## 支援語言

目前已備有約 50 種目標語言的語言資料（`src/rosettex/data/langs/`）。以下語言已完成端到端翻譯測試：

| 書寫系統 | 語言 |
|---|---|
| 拉丁字母 | 越南語、法語 |
| 西里爾字母 | 俄語 |
| 漢字、假名、諺文 | 中文（簡體與繁體）、日語、韓語 |
| 阿拉伯字母（由右至左） | 阿拉伯語、波斯語、烏爾都語 |
| 印度系文字 | 印地語、孟加拉語、古吉拉特語、康納達語、坦米爾語、泰盧固語 |
| 東南亞文字 | 泰語、緬甸語 |
| 衣索比亞文字 | 阿姆哈拉語 |

每種語言都有其各自的學術寫作風格規則（位於 `src/rosettex/data/langs/` 中對應的檔案內）。這些文字對應的字型（Noto 與 Vazirmatn）皆隨 rosettex 附帶，產出的 PDF 也支援以目標語言進行搜尋與複製。

## 限制

- PDF 路徑要求 PDF 必須具備真正的文字層。不支援掃描版論文（需要 OCR 的檔案）。
- PDF 路徑會保留原文的書寫方向，因此無法將由左至右書寫的論文轉為由右至左。這類需求請使用 TeX 原始碼。
- 在 PDF 路徑下，表格內的文字會保持原文語言。
- 不支援直書排版與 PDF 表單。
- 版面非常緊湊的頁面可能需要較簡短的譯文，`build` 會對此提出要求。
- `prepare --pages` 僅適用於 PDF 路徑（TeX 路徑一律翻譯整篇論文）。
- 不會下載受付費牆、登入或機器人驗證限制的論文；你的代理會嘗試尋找開放取用版本，或者你也可以自行下載論文並提供本機路徑。

## 隱私

rosettex 在你的電腦上本機執行，沒有伺服器、沒有帳號，也不會蒐集遙測資料。它只會在你要求時連線：從 arxiv.org 下載論文、從 api.openalex.org 與 api.crossref.org 取得 DOI 中繼資料、從 www.ebi.ac.uk 取得開放取用全文（Europe PMC，僅限 PDF 路徑）、從你提供的出版商或 URL 主機下載檔案、從 github.com 與 mirror.ctan.org 下載 TeX 套件（僅在徵得你同意後），以及在 `uvx` 啟動 MCP 伺服器時從 PyPI 取得 rosettex 套件。本機論文絕不會被上傳。

翻譯本身由你的 AI 代理執行，因此代理傳送給模型供應商的文字受該供應商條款的規範。詳情請參閱 [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md)。

## 授權條款

採用 MIT 授權條款，詳見 [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)。隨附字型採用 SIL Open Font License 1.1（`src/rosettex/data/fonts/LICENSES/`）。各版本之間的變更內容載於 [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md)。
