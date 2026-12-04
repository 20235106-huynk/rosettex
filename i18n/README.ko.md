<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <b>한국어</b> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**학술 논문을 다른 언어로 번역하고, 원본과 동일한 레이아웃의 PDF로 받아보세요.**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-ko.png" alt="영어 논문 1페이지(왼쪽)와 rosettex로 한국어로 번역한 동일 페이지(오른쪽)" width="900">

<sub>왼쪽: 원본 논문. 오른쪽: TeX 소스에서 rosettex로 만든 한국어 버전. 동일한 레이아웃, 동일한 그림, 수식과 인용이 그대로 유지됩니다. 논문: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0).</sub>

</div>

## 소개

rosettex는 AI 코딩 에이전트(Claude Code, Codex, Copilot, Gemini CLI, Antigravity 등)를 위한 도구입니다. TeX 소스, arXiv ID, DOI, 링크 또는 PDF로 논문을 에이전트에게 전달하고 원하는 언어를 지정하면 됩니다. 번역은 에이전트가 수행하고, rosettex는 그 외의 모든 과정을 처리합니다.

- 논문을 번호가 매겨진 작은 시트로 분할하고 수식, 인용, 참조 및 링크를 자리표시자(placeholder)로 대체하여 에이전트가 본문 텍스트만 보도록 합니다.
- 해당 언어의 출판된 스타일 가이드를 따라 문체, 문장부호와 띄어쓰기, 전문 용어, 고유명사 및 숫자 처리 등 대상 언어로 작성하는 방법을 에이전트에게 지시합니다.
- 빌드하기 전에 번역된 모든 줄을 검사합니다. 자리표시자가 유지되었는지, 숫자가 변경되지 않았는지, 용어집의 용어를 준수했는지, 번역되지 않은 부분이 없는지, 원문보다 지나치게 길지 않은지 확인합니다.
- 논문 고유의 레이아웃으로 PDF를 빌드하며, 텍스트가 들어가지 않는 경우 줄여야 할 정확한 줄을 에이전트에게 알려줍니다.

결과물의 수식, 인용 및 링크는 이미지가 아닌 실제 요소이므로 선택, 복사 및 클릭할 수 있습니다.

## 두 가지 입력 방식

| | TeX 소스 | PDF |
|---|---|---|
| **입력** | 폴더, 아카이브, arXiv ID 또는 링크, DOI, 또는 소스 URL | 텍스트 레이어가 있는 PDF(로컬 `.pdf`, DOI, 직접 PDF URL 또는 소스가 없는 arXiv 논문) |
| **출력** | 자체 클래스와 패키지를 사용하여 대상 언어로 다시 컴파일된 논문 | 원본 페이지의 동일한 상자 안에 번역된 텍스트가 기록된 PDF |
| **사용 시기** | 소스를 사용할 수 있는 경우, 그리고 쓰기 방향이 바뀌는 경우(예: 영어에서 아랍어)에는 항상 사용 | 소스가 없는 경우 |

rosettex가 경로를 스스로 선택합니다. `rosettex fetch`는 arXiv 논문, DOI 또는 URL을 받아 TeX 소스를 사용할 수 있을 때는 소스를 사용하고, 그렇지 않으면 PDF로 폴백합니다. DOI가 PDF로 연결되는 경우 `fetch`는 `prepare`가 문단, 제목 및 인라인 수식을 더 깔끔하게 분할할 수 있도록 Europe PMC에서 논문의 전문(full text)도 확인합니다. PDF 경로에서는 `rosettex prepare --pages 1-3,7`로 해당 페이지만 번역하고 나머지는 원본 언어로 남겨 둘 수 있습니다.

## 빠른 시작

코딩 에이전트에게 다음 내용을 보내세요:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

모든 항목은 홈 폴더에 설치되며, 에이전트는 무언가를 다운로드하기 전에 먼저 사용자에게 묻습니다. 그런 다음 논문을 요청하세요. 예: *"arXiv 1512.03385를 중국어 간체로 번역해서 ~/papers/resnet.zh.pdf로 저장해 줘."*

에이전트는 논문을 가져오고, 해당 분야의 용어집을 설정하며, 시트별로 번역하고, `check`에서 지적한 문제를 수정한 뒤 PDF를 빌드하고, `build`가 요청한 줄을 줄여서 파일 위치를 알려줍니다.

## 작동 방식

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

동일한 단계를 수동으로 실행하는 방법:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

모든 명령은 `--json`을 지원하며 에이전트에게 다음에 실행할 작업을 알려주므로, 언제든지 번역을 중단하고 다시 이어서 진행할 수 있습니다.

## 에이전트 연결

저장소 루트는 하나의 스킬과 하나의 MCP 서버로 구성된 플러그인입니다. MCP 서버는 PyPI 릴리스에서 `uvx`로 실행되므로 PATH에 [uv](https://docs.astral.sh/uv/)가 있어야 합니다. TeX가 처음 필요할 때 rosettex가 이를 설정합니다(아래 [TeX](#tex) 참조).

### 플러그인으로 설치

| 하네스 | 명령어 |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`, 그다음 `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`, 그다음 `/plugins`(또는 앱의 Plugins 디렉터리)에서 `rosettex` 설치 |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | 저장소 URL로 *Chat: Install Plugin from Source* 실행 또는 `chat.plugins.marketplaces`에 `20235106-huynk/rosettex` 추가 |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`, 그다음 `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`, 그다음 `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`, 그다음 `/plugins`에서 `rosettex` 활성화 |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`, 그다음 `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install https://github.com/20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (스킬 전용. 아래 *고유한 MCP 구문을 사용하는 하네스*에서 `goose` 항목을 `config.yaml`에 추가하세요) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### 스킬 + MCP 서버 (그 외 모든 하네스)

1. 스킬 설치: `rosettex install-skill` (`~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`, 그리고 Cline, Kiro, Qoder, Trae, CodeBuddy 스킬 폴더가 있는 경우 해당 폴더에 기록), 또는 `npx skills add 20235106-huynk/rosettex`.
2. MCP 서버 추가. 대부분의 하네스(Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant)는 MCP 설정에 표준 블록을 사용합니다:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>고유한 MCP 구문을 사용하는 하네스</b></summary>

| 하네스 | 위치 | 항목 |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]`에 `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | 표준 블록을 사용한 `"zencoder.mcpServers"` |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | 저장소 Settings › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, 그리고 `copilot-setup-steps.yml`에 uv 설치 |

원격 MCP 서버만 허용하는 하네스(Android Studio, Replit, ChatGPT custom MCP)는 이 stdio 서버를 실행할 수 없으므로 스킬과 CLI를 사용하세요. 통합 기능이 없는 경우 에이전트에게 *"`rosettex guide`를 실행하고 그에 따르세요."*라고 지시하세요.
</details>

## 수동 설치

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

Python 3.11 이상과 [uv](https://docs.astral.sh/uv/)가 필요합니다. rosettex는 Linux, macOS 및 Windows에서 실행됩니다.

### TeX

rosettex에는 LaTeX 설치가 필요하며 `rosettex setup`이 이를 처리합니다:

- 이미 TeX Live 또는 TinyTeX가 있는 경우(PATH에 없더라도), rosettex는 이를 사용하고 누락된 패키지만 `~/.rosettex`에 다운로드합니다. 기존의 TeX 설치는 변경되지 않습니다.
- 사용 가능한 TeX가 없는 경우, `~/.rosettex`에 소형 전용 TinyTeX(다운로드 크기 약 105 MB)를 설치할지 묻고 응답을 기다립니다.
- 특정 논문이나 언어에 필요한 패키지는 `build`가 처음 필요로 할 때 자동으로 설치됩니다.

sudo나 시스템 패키지가 필요하지 않습니다.

### 설정

- `ROSETTEX_HOME`: rosettex가 TeX와 상태를 보관하는 위치(기본값 `~/.rosettex`).
- `ROSETTEX_TEXBIN`: rosettex가 자동으로 찾는 경로 대신 사용할 TeX `bin` 폴더.

### 업데이트 및 제거

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

에이전트에 플러그인을 설치했거나 MCP 항목을 추가했다면 해당 항목도 제거하세요.

## 지원 언어

약 50개의 대상 언어에 대한 언어 데이터(`src/rosettex/data/langs/`)가 포함되어 있습니다. 다음 언어들은 처음부터 끝까지 전체 번역이 검증되었습니다:

| 문자 | 언어 |
|---|---|
| 라틴 문자 | 베트남어, 프랑스어 |
| 키릴 문자 | 러시아어 |
| 한자, 가나, 한글 | 중국어(간체 및 번체), 일본어, 한국어 |
| 아랍 문자(오른쪽에서 왼쪽) | 아랍어, 페르시아어, 우르두어 |
| 인도계 문자 | 힌디어, 벵골어, 구자라트어, 칸나다어, 타밀어, 텔루구어 |
| 동남아시아 문자 | 태국어, 버마어 |
| 에티오피아 문자 | 암하라어 |

이 언어들에는 각각 과학 논문 작성을 위한 자체 스타일 규칙(`src/rosettex/data/langs/` 내 해당 파일)이 있습니다. 이 문자들을 위한 글꼴(Noto 및 Vazirmatn)이 rosettex에 포함되어 있으며, 출력된 PDF는 대상 언어로 검색하고 복사할 수 있습니다.

## 제한 사항

- PDF 경로는 실제 텍스트 레이어가 있는 PDF가 필요합니다. 스캔된 논문(OCR이 필요한 경우)은 지원되지 않습니다.
- PDF 경로는 원본의 쓰기 방향을 유지하므로, 왼쪽에서 오른쪽으로 쓰는 논문을 오른쪽에서 왼쪽으로 바꿀 수 없습니다. 이 경우에는 TeX 소스를 사용하세요.
- PDF 경로에서는 표 안의 텍스트가 원본 언어로 유지됩니다.
- 세로쓰기 및 PDF 양식은 지원되지 않습니다.
- 매우 좁은 레이아웃에서는 더 짧은 번역이 필요할 수 있으며, `build`가 이를 요청합니다.
- `prepare --pages`는 PDF 경로에서만 작동합니다(TeX 경로는 항상 논문 전체를 번역합니다).
- 페이월, 로그인 또는 봇 확인 뒤에 있는 논문은 다운로드되지 않습니다. 에이전트가 공개 사본을 찾으려 시도하거나, 사용자가 직접 논문을 다운로드해 로컬 경로를 전달할 수 있습니다.

## 개인정보 보호

rosettex는 사용자의 컴퓨터에서 실행됩니다. 서버, 계정 및 원격 측정(telemetry)이 없습니다. 사용자가 요청한 항목을 다운로드할 때만 온라인에 연결됩니다: arxiv.org의 논문, api.openalex.org 및 api.crossref.org의 DOI 메타데이터, www.ebi.ac.uk의 오픈 액세스 전문(Europe PMC, PDF 경로 전용), 지정한 출판사 또는 URL 호스트의 파일, github.com 및 mirror.ctan.org의 TeX 패키지(동의 후에만), 그리고 `uvx`가 MCP 서버를 시작할 때 PyPI의 rosettex 패키지입니다. 로컬 논문은 절대 업로드되지 않습니다.

번역 자체는 AI 에이전트가 수행하므로 모델 제공업체로 전송되는 텍스트는 해당 제공업체의 약관이 적용됩니다. 자세한 내용은 [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md)를 참조하세요.

## 라이선스

MIT이며 [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)를 참조하세요. 번들로 제공되는 글꼴은 SIL Open Font License 1.1(`src/rosettex/data/fonts/LICENSES/`)을 따릅니다. 버전 간 변경 사항은 [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md)에 있습니다.
