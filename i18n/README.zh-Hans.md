<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <b>简体中文</b> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**将科研论文翻译成其他语言，并生成仍保持原版排版样式的 PDF。**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-zh-Hans.png" alt="英文论文第 1 页（左）与由 rosettex 翻译为简体中文的同一页（右）" width="900">

<sub>左图：原始论文。右图：使用 rosettex 从其 TeX 源码生成的简体中文版本。相同排版、相同插图，公式与引文均完整保留。论文：Liu et al.，Swin Transformer，arXiv:2103.14030（CC BY 4.0）。</sub>

</div>

## 简介

rosettex 是面向 AI 编程智能体（Claude Code、Codex、Copilot、Gemini CLI、Antigravity 等）的工具。你只需向智能体提供一篇论文（TeX 源码、arXiv ID、DOI、链接或 PDF）并说明目标语言。智能体负责翻译，其余环节全部由 rosettex 处理：

- 将论文拆分为带编号的小页，并用占位符替换公式、引文、交叉引用和链接，使智能体只处理纯文本；
- 告知智能体如何用目标语言写作：语域、标点与空格、专业术语、人名及数字的处理方式，遵循该语言已出版的体例规范；
- 在编译生成前逐行校验译文：占位符完整保留、数字未变动、遵循术语表、无遗漏未译内容，且篇幅不比原文过长；
- 按照论文原有版式编译生成 PDF，并在文字溢出时准确提示智能体需要精简哪几行。

成品中的公式、引文和链接均为真实元素而非图片：你可以选中、复制和点击。

## 两种输入方式

| | TeX 源码 | PDF |
|---|---|---|
| **输入** | 文件夹、压缩包、arXiv ID 或链接、DOI 或源码 URL | 含文字层的 PDF（本地 `.pdf`、DOI、PDF 直链或无源码的 arXiv 论文） |
| **输出** | 使用论文自身的文档类和宏包重新编译的目标语言论文 | 保留原始页面，将译文写入原有文本框 |
| **适用场景** | 有源码可用时，以及所有需要改变书写方向的情况（例如英文译为阿拉伯语） | 没有源码时 |

rosettex 会自动选择路径：`rosettex fetch` 支持 arXiv 论文、DOI 或 URL，有 TeX 源码时优先使用源码，否则回退至 PDF。当 DOI 解析为 PDF 时，`fetch` 还会查询 Europe PMC 获取论文全文，使 `prepare` 能更准确地拆分段落、标题和行内公式。在 PDF 路径下，`rosettex prepare --pages 1-3,7` 仅翻译指定页面，其余页面保留原文语言。

## 快速开始

将下面这段话发送给你的编程智能体：

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

所有内容都会安装到你的主目录中，且智能体在下载任何内容前都会先征询你的同意。之后即可让它翻译论文，例如：*“把 arXiv 1512.03385 翻译成简体中文并保存为 ~/papers/resnet.zh.pdf。”*

智能体会获取论文、建立该领域的术语表、逐页翻译、修复 `check` 报告的问题、构建 PDF、按 `build` 的要求精简超长行，然后告诉你文件所在位置。

## 工作流程

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

手动执行相同步骤：

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

每个命令都支持 `--json` 并会提示智能体下一步该运行什么命令，因此翻译过程可随时中断并在任意节点继续。

## 连接你的智能体

仓库根目录本身即为一个插件，包含一个技能（skill）和一个 MCP 服务器。MCP 服务器通过 `uvx` 从 PyPI 发布的版本启动，因此需要将 [uv](https://docs.astral.sh/uv/) 加入 PATH。首次需要 TeX 时，rosettex 会自动完成配置（见下文 [TeX](#tex)）。

### 作为插件安装

| 工具 / 环境 | 命令 |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`，然后 `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`，然后从 `/plugins`（或应用的 Plugins 目录）安装 `rosettex` |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | 使用仓库 URL 执行 *Chat: Install Plugin from Source*，或将 `20235106-huynk/rosettex` 添加到 `chat.plugins.marketplaces` |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`，然后 `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`；cloud 版：Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`，然后 `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`，然后在 `/plugins` 中启用 `rosettex` |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`，然后 `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install https://github.com/20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git`（仅含技能；还需按下方*使用自有 MCP 语法的环境*将 `goose` 条目添加到 `config.yaml`） |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### 技能 + MCP 服务器（其他所有环境）

1. 安装技能：`rosettex install-skill`（会写入 `~/.agents/skills`、`~/.claude/skills`、`~/.gemini/config/skills`，以及已存在的 Cline、Kiro、Qoder、Trae 和 CodeBuddy 技能目录），或运行 `npx skills add 20235106-huynk/rosettex`。
2. 添加 MCP 服务器。大多数环境（Cursor、Cline、Kiro、Qoder、Kimi Code、Pi、CodeBuddy、Warp、Junie、Auggie、Tabnine、Trae、JetBrains AI Assistant）在 MCP 设置中直接填入标准配置块即可：

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>使用自有 MCP 语法的环境</b></summary>

| 环境 | 位置 | 配置条目 |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` 配合 `name = "rosettex"`、`transport = "stdio"`、`command = "uvx"`、`args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | `"zencoder.mcpServers"` 配合标准配置块 |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | 仓库 Settings › Copilot › MCP servers | `"type": "local"`、`"tools": ["*"]`，并在 `copilot-setup-steps.yml` 中安装 uv |

仅支持远程 MCP 服务器的环境（Android Studio、Replit、ChatGPT custom MCP）无法运行此 stdio 服务器；在这些环境中请使用技能与 CLI。如果没有任何集成，直接告诉智能体：*“运行 `rosettex guide` 并按其指引操作。”*
</details>

## 手动安装

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

需要 Python 3.11 或更高版本以及 [uv](https://docs.astral.sh/uv/)。rosettex 支持 Linux、macOS 和 Windows。

### TeX

rosettex 需要 LaTeX 环境，`rosettex setup` 会自动处理：

- 如果机器上已有 TeX Live 或 TinyTeX（即使不在 PATH 中），rosettex 会直接复用，仅将缺少的宏包下载到 `~/.rosettex`。你原有的 TeX 安装不会被改动；
- 如果没有可用的 TeX，它会询问你是否在 `~/.rosettex` 中安装一个精简的私有 TinyTeX（约需下载 105 MB），并等待你的确认；
- 某篇论文或某种语言所需的宏包，会在 `build` 首次需要时自动安装。

无需 sudo，也不安装系统级软件包。

### 设置

- `ROSETTEX_HOME`：rosettex 存放其 TeX 与状态数据的位置（默认为 `~/.rosettex`）。
- `ROSETTEX_TEXBIN`：用于替代 rosettex 自动查找结果的 TeX `bin` 目录。

### 更新与卸载

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

如果你安装了插件或在智能体中添加了 MCP 配置条目，请一并移除。

## 支持语言

目前已内置约 50 种目标语言的语言数据（`src/rosettex/data/langs/`）。以下语言已完成端到端翻译验证：

| 书写系统 | 语言 |
|---|---|
| 拉丁字母 | 越南语、法语 |
| 西里尔字母 | 俄语 |
| 汉字、假名、谚文 | 中文（简体和繁体）、日语、韩语 |
| 阿拉伯字母（从右到左） | 阿拉伯语、波斯语、乌尔都语 |
| 印度系文字 | 印地语、孟加拉语、古吉拉特语、卡纳达语、泰米尔语、泰卢固语 |
| 东南亚文字 | 泰语、缅甸语 |
| 埃塞俄比亚文字 | 阿姆哈拉语 |

每种语言都有其各自的学术写作体例规则（位于 `src/rosettex/data/langs/` 中对应的文件内）。这些文字对应的字体（Noto 与 Vazirmatn）随 rosettex 一同提供，生成的 PDF 支持以目标语言进行搜索和复制。

## 局限性

- PDF 路径要求 PDF 必须包含真实文字层。不支持扫描版论文（需要 OCR 的文件）。
- PDF 路径会保留原文的书写方向，因此无法将从左到右书写的论文转为从右到左。此类情况请使用 TeX 源码。
- 在 PDF 路径下，表格内的文字会保留为原文语言。
- 不支持竖排文字与 PDF 表单。
- 排版非常紧凑的页面可能需要更精简的译文，届时 `build` 会给出提示。
- `prepare --pages` 仅适用于 PDF 路径（TeX 路径始终翻译整篇论文）。
- 不会下载需要付费墙、登录或人机验证的论文；你的智能体会尝试寻找开放获取副本，或者你也可以自行下载论文并传入本地路径。

## 隐私

rosettex 在你的本地计算机上运行，没有服务器、没有账号体系，也不收集遥测数据。它仅在响应你的请求时联网：从 arxiv.org 下载论文、从 api.openalex.org 和 api.crossref.org 获取 DOI 元数据、从 www.ebi.ac.uk 获取开放获取全文（Europe PMC，仅限 PDF 路径）、从你提供的出版商或 URL 主机下载文件、从 github.com 和 mirror.ctan.org 下载 TeX 宏包（仅在你同意后），以及在 `uvx` 启动 MCP 服务器时从 PyPI 获取 rosettex 包。本地论文绝不会被上传。

翻译本身由你的 AI 智能体完成，因此它发送给模型提供商的文本受该提供商服务条款的约束。详见 [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md)。

## 许可证

采用 MIT 许可证，详见 [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)。随附字体遵循 SIL Open Font License 1.1（`src/rosettex/data/fonts/LICENSES/`）。各版本间的变更记录位于 [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md)。
