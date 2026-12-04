<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <b>日本語</b> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**学術論文を別の言語に翻訳し、元のレイアウトを保った PDF を出力します。**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-ja.png" alt="英語論文の1ページ目（左）と rosettex で日本語に翻訳した同じページ（右）" width="900">

<sub>左：元の論文。右：TeX ソースから rosettex で作成した日本語版。同じレイアウト、同じ図、数式や引用も保持。論文：Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0)。</sub>

</div>

## 概要

rosettex は AI コーディングエージェント（Claude Code、Codex、Copilot、Gemini CLI、Antigravity など）向けのツールです。TeX ソース、arXiv ID、DOI、リンク、または PDF として論文をエージェントに渡し、翻訳先の言語を指定します。翻訳自体はエージェントが行い、rosettex はその周辺処理をすべて担当します。

- 論文を番号付きの小さなシートに分割し、数式、引用、参照、リンクをプレースホルダーに置き換えるため、エージェントには本文のみが渡されます。
- 対象言語での記述方法（文体、句読点とスペース、専門用語・固有名詞・数値の扱い）を、その言語で公刊されているスタイルガイドに従ってエージェントに指示します。
- ビルド前に翻訳済みのすべての行を検証します。プレースホルダーが維持されているか、数値が変わっていないか、用語集の用語が守られているか、未翻訳の部分がないか、原文より大幅に長くなっていないかを確認します。
- 論文本来のレイアウトで PDF をビルドし、テキストが収まらない場合は短縮すべき行を正確にエージェントへ指示します。

結果の PDF に含まれる数式、引用、リンクは画像ではなく実際の要素であるため、選択、コピー、クリックが可能です。

## 2つの入力方式

| | TeX ソース | PDF |
|---|---|---|
| **入力** | フォルダー、アーカイブ、arXiv ID またはリンク、DOI、またはソース URL | テキスト層を持つ PDF（ローカル `.pdf`、DOI、PDF の直接 URL、またはソースのない arXiv 論文） |
| **出力** | 元のクラスやパッケージを使用して対象言語で再コンパイルされた論文 | 元のページに対し、同じ枠内に翻訳文を書き込んだもの |
| **使い分け** | ソースが利用可能な場合、および書字方向が変わる場合（例：英語からアラビア語）は常にこちら | ソースがない場合 |

rosettex は方式を自動選択します。`rosettex fetch` は arXiv 論文、DOI、または URL を受け付け、TeX ソースが利用可能な場合はそれを使用し、そうでない場合は PDF にフォールバックします。DOI が PDF を指す場合、`fetch` は Europe PMC で論文の全文も確認し、`prepare` が段落、見出し、インライン数式をより正確に分割できるようにします。PDF 方式では、`rosettex prepare --pages 1-3,7` と指定すると対象ページのみを翻訳し、残りは元の言語のまま残します。

## クイックスタート

次の指示をコーディングエージェントに送信してください。

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

すべてホームフォルダーにインストールされ、ダウンロードの前にはエージェントが確認を求めます。その後、たとえば次のように論文の翻訳を依頼します。*「arXiv 1512.03385 を簡体字中国語に翻訳して ~/papers/resnet.zh.pdf に保存して。」*

エージェントは論文を取得し、分野の用語集を作成してシートごとに翻訳し、`check` で指摘された箇所を修正して PDF をビルドし、`build` が短縮を求めた行を短くして、ファイルの保存場所を教えてくれます。

## 仕組み

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

同じ手順を手動で実行する場合は次のとおりです。

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

すべてのコマンドは `--json` を受け付け、次に実行すべきコマンドをエージェントに伝えるため、翻訳作業はいつでも中断して再開できます。

## エージェントとの連携

リポジトリのルートはプラグイン（スキル 1 つと MCP サーバー 1 つ）になっています。MCP サーバーは PyPI のリリースから `uvx` で起動されるため、[uv](https://docs.astral.sh/uv/) が PATH に通っている必要があります。TeX が初めて必要になったときに、rosettex が自動的にセットアップします（下記の [TeX](#tex) を参照）。

### プラグインとしてインストール

| ハーネス | コマンド |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`、次に `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`、次に `/plugins`（またはアプリの Plugins ディレクトリ）から `rosettex` をインストール |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | *Chat: Install Plugin from Source* でリポジトリ URL を指定、または `chat.plugins.marketplaces` に `20235106-huynk/rosettex` を追加 |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`、次に `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`、cloud の場合は Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`、次に `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`、次に `/plugins` で `rosettex` を有効化 |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`、次に `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install https://github.com/20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git`（スキルのみ。下記の *独自の MCP 構文を持つハーネス* から `goose` の設定も `config.yaml` に追加してください） |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### スキル + MCP サーバー（その他のハーネス）

1. スキルをインストールします：`rosettex install-skill`（`~/.agents/skills`、`~/.claude/skills`、`~/.gemini/config/skills`、および Cline、Kiro、Qoder、Trae、CodeBuddy のスキルフォルダーが存在する場合はそこへ書き込みます）、または `npx skills add 20235106-huynk/rosettex` を実行します。
2. MCP サーバーを追加します。ほとんどのハーネス（Cursor、Cline、Kiro、Qoder、Kimi Code、Pi、CodeBuddy、Warp、Junie、Auggie、Tabnine、Trae、JetBrains AI Assistant）は、MCP 設定に次の標準ブロックを使用します。

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>独自の MCP 構文を持つハーネス</b></summary>

| ハーネス | 設定場所 | 記述内容 |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` で `name = "rosettex"`、`transport = "stdio"`、`command = "uvx"`、`args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | 標準ブロックを用いた `"zencoder.mcpServers"` |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | リポジトリの Settings › Copilot › MCP servers | `"type": "local"`、`"tools": ["*"]`、および `copilot-setup-steps.yml` で uv をインストール |

リモート MCP サーバーのみを受け付けるハーネス（Android Studio、Replit、ChatGPT カスタム MCP）ではこの stdio サーバーを実行できないため、スキルと CLI を使用してください。連携機能がない場合は、エージェントに *「`rosettex guide` を実行してその指示に従って。」* と伝えてください。
</details>

## 手動インストール

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

Python 3.11 以降と [uv](https://docs.astral.sh/uv/) が必要です。rosettex は Linux、macOS、Windows で動作します。

### TeX

rosettex には LaTeX 環境が必要で、`rosettex setup` がそれを処理します。

- すでに TeX Live または TinyTeX を持っている場合（PATH に含まれていないものでも可）、rosettex はそれを利用し、不足しているパッケージのみを `~/.rosettex` にダウンロードします。既存の TeX 環境は変更されません。
- 利用可能な TeX がない場合は、`~/.rosettex` に小型の専用 TinyTeX（ダウンロードサイズ約 105 MB）をインストールするかどうか確認し、回答を待ちます。
- 特定の論文や言語に必要なパッケージは、`build` が初めて必要としたときに自動的にインストールされます。

sudo やシステムパッケージは不要です。

### 設定

- `ROSETTEX_HOME`：rosettex が TeX や状態を保存する場所（デフォルトは `~/.rosettex`）。
- `ROSETTEX_TEXBIN`：rosettex が自動検出するものの代わりに使用する TeX の `bin` フォルダー。

### 更新とアンインストール

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

エージェントにプラグインをインストールしたり MCP エントリを追加した場合は、それらも削除してください。

## 対応言語

約 50 の対象言語用の言語データ（`src/rosettex/data/langs/`）が用意されています。以下はエンドツーエンドで翻訳検証済みの言語です。

| 文字体系 | 言語 |
|---|---|
| ラテン文字 | ベトナム語、フランス語 |
| キリル文字 | ロシア語 |
| 漢字、仮名、ハングル | 中国語（簡体字・繁体字）、日本語、韓国語 |
| アラビア文字（右から左） | アラビア語、ペルシア語、ウルドゥー語 |
| インド系文字 | ヒンディー語、ベンガル語、グジャラート語、カンナダ語、タミル語、テルグ語 |
| 東南アジア文字 | タイ語、ビルマ語 |
| エチオピア文字 | アムハラ語 |

これらの各言語には、学術論文執筆のための独自のスタイルルール（`src/rosettex/data/langs/` 内の各ファイル）が用意されています。これらの文字体系用のフォント（Noto および Vazirmatn）は rosettex に同梱されており、出力された PDF は対象言語で検索およびコピーできます。

## 制限事項

- PDF 方式では、実際のテキスト層を持つ PDF が必要です。スキャンされた論文（OCR が必要なもの）はサポートされていません。
- PDF 方式は元の文書の書字方向を維持するため、左から右への論文を右から左へ変換することはできません。その場合は TeX ソースを使用してください。
- PDF 方式では、表内のテキストは元の言語のまま残ります。
- 縦書きおよび PDF フォームはサポートされていません。
- 非常に詰まったレイアウトではより短い訳文が必要になる場合があり、`build` が短縮を求めます。
- `prepare --pages` は PDF 方式でのみ動作します（TeX 方式は常に論文全体を翻訳します）。
- ペイウォール、ログイン、またはボット確認の背後にある論文はダウンロードされません。エージェントがオープンなコピーを探そうとするか、ご自身で論文をダウンロードしてローカルパスを指定できます。

## プライバシー

rosettex はお使いのコンピューター上で動作します。サーバー、アカウント、テレメトリーはありません。オンライン通信を行うのは、あなたが指示したものをダウンロードするときのみです：arxiv.org からの論文、api.openalex.org および api.crossref.org からの DOI メタデータ、www.ebi.ac.uk からのオープンアクセス全文（Europe PMC、PDF 方式のみ）、指定した出版社または URL ホストからのファイル、github.com および mirror.ctan.org からの TeX パッケージ（同意後のみ）、そして `uvx` が MCP サーバーを起動する際の PyPI からの rosettex パッケージです。ローカルの論文がアップロードされることはありません。

翻訳自体は AI エージェントが行うため、モデルプロバイダーに送信されるテキストはそのプロバイダーの規約に従います。詳細は [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md) をご覧ください。

## ライセンス

MIT です。[LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE) を参照してください。同梱フォントは SIL Open Font License 1.1（`src/rosettex/data/fonts/LICENSES/`）の下にあります。バージョン間の変更点は [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md) に記載されています。
