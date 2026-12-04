<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <b>Tiếng Việt</b> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**Dịch bài báo khoa học sang ngôn ngữ khác và nhận lại tệp PDF vẫn giữ nguyên bố cục như bản gốc.**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-vi.png" alt="Trang 1 của một bài báo bằng tiếng Anh (bên trái) và cùng trang đó được rosettex dịch sang tiếng Việt (bên phải)" width="900">

<sub>Trái: bài báo gốc. Phải: bản tiếng Việt tạo bằng rosettex từ mã nguồn TeX. Cùng bố cục, cùng hình vẽ, giữ nguyên công thức và trích dẫn. Bài báo: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0).</sub>

</div>

## Giới thiệu

rosettex là công cụ dành cho các tác nhân lập trình AI (Claude Code, Codex, Copilot, Gemini CLI, Antigravity và các công cụ khác). Bạn đưa cho tác nhân một bài báo dưới dạng mã nguồn TeX, mã arXiv, DOI, liên kết hoặc tệp PDF, rồi chỉ định ngôn ngữ muốn dịch. Tác nhân thực hiện việc dịch; rosettex lo toàn bộ phần còn lại:

- chia bài báo thành các trang nhỏ đánh số và thay thế công thức, trích dẫn, tham chiếu và liên kết bằng phần giữ chỗ, để tác nhân chỉ thấy văn bản thuần;
- hướng dẫn tác nhân cách viết bằng ngôn ngữ đích: văn phong, dấu câu và khoảng cách, cách xử lý thuật ngữ chuyên ngành, tên riêng và chữ số, tuân theo các cẩm nang văn phong đã xuất bản cho ngôn ngữ đó;
- kiểm tra từng dòng đã dịch trước khi dựng PDF: giữ nguyên phần giữ chỗ, không sai lệch số liệu, tuân thủ bảng thuật ngữ, không bỏ sót phần chưa dịch và không dài hơn quá nhiều so với bản gốc;
- dựng tệp PDF theo đúng bố cục của bài báo gốc và chỉ rõ cho tác nhân những dòng cần rút gọn nếu văn bản bị tràn.

Công thức, trích dẫn và liên kết trong kết quả đều là thành phần thật, không phải ảnh: bạn có thể bôi đen, sao chép và nhấp vào chúng.

## Hai cách xử lý

| | Mã nguồn TeX | PDF |
|---|---|---|
| **Đầu vào** | thư mục, tệp nén, mã arXiv hoặc liên kết, DOI, hoặc URL mã nguồn | tệp PDF có lớp văn bản (tệp `.pdf` cục bộ, DOI, URL PDF trực tiếp, hoặc bài báo arXiv không có mã nguồn) |
| **Đầu ra** | bài báo được biên dịch lại bằng ngôn ngữ đích, với class và các gói riêng của nó | các trang gốc, với văn bản đã dịch được ghi vào đúng các khung cũ |
| **Dùng khi** | có sẵn mã nguồn, và luôn dùng khi đổi chiều viết (ví dụ tiếng Anh sang tiếng Ả Rập) | không có mã nguồn |

rosettex tự chọn hướng xử lý: `rosettex fetch` chấp nhận bài báo arXiv, DOI hoặc URL và dùng mã nguồn TeX khi có sẵn, còn không thì chuyển sang dùng PDF. Khi một DOI trỏ tới tệp PDF, `fetch` cũng kiểm tra Europe PMC để lấy toàn văn bài báo giúp `prepare` tách đoạn văn, tiêu đề và công thức nội tuyến gọn gàng hơn. Trên hướng xử lý PDF, `rosettex prepare --pages 1-3,7` chỉ dịch các trang đó và giữ nguyên ngôn ngữ gốc cho phần còn lại.

## Bắt đầu nhanh

Gửi nội dung sau cho tác nhân lập trình của bạn:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

Mọi thứ được cài vào thư mục cá nhân của bạn, và tác nhân sẽ hỏi ý kiến trước khi tải bất kỳ thứ gì. Sau đó hãy yêu cầu dịch một bài báo, ví dụ: *"Dịch arXiv 1512.03385 sang tiếng Trung giản thể và lưu tại ~/papers/resnet.zh.pdf."*

Tác nhân sẽ tải bài báo, lập bảng thuật ngữ theo chuyên ngành, dịch từng trang, sửa các lỗi mà `check` báo, dựng tệp PDF, rút gọn những dòng mà `build` yêu cầu, rồi báo lại vị trí tệp cho bạn.

## Cách hoạt động

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

Các bước tương ứng khi chạy thủ công:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

Mọi lệnh đều hỗ trợ `--json` và chỉ dẫn lệnh tiếp theo cho tác nhân, nên quá trình dịch có thể dừng lại và tiếp tục bất kỳ lúc nào.

## Kết nối với tác nhân

Thư mục gốc của kho mã nguồn là một plugin: gồm một skill và một máy chủ MCP. Máy chủ MCP được khởi chạy bằng `uvx` từ bản phát hành trên PyPI, vì vậy [uv](https://docs.astral.sh/uv/) phải nằm trong PATH. Lần đầu cần đến TeX, rosettex sẽ tự thiết lập (xem mục [TeX](#tex) bên dưới).

### Cài dưới dạng plugin

| Tác nhân / Môi trường | Lệnh |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`, sau đó `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`, sau đó cài `rosettex` từ `/plugins` (hoặc mục Plugins của ứng dụng) |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | *Chat: Install Plugin from Source* với URL kho mã nguồn, hoặc thêm `20235106-huynk/rosettex` vào `chat.plugins.marketplaces` |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`, sau đó `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; trên cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`, sau đó `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`, sau đó bật `rosettex` trong `/plugins` |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`, sau đó `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install https://github.com/20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (chỉ có skill; hãy thêm mục `goose` vào `config.yaml` theo bảng *Các môi trường có cú pháp MCP riêng* bên dưới) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### Skill + máy chủ MCP (cho mọi môi trường khác)

1. Cài đặt skill: `rosettex install-skill` (ghi vào `~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`, cùng các thư mục skill của Cline, Kiro, Qoder, Trae và CodeBuddy nếu tồn tại), hoặc `npx skills add 20235106-huynk/rosettex`.
2. Thêm máy chủ MCP. Hầu hết các môi trường (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) dùng khối cấu hình chuẩn trong phần cài đặt MCP:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>Các môi trường có cú pháp MCP riêng</b></summary>

| Môi trường | Vị trí | Cấu hình |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` với `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | `"zencoder.mcpServers"` với khối cấu hình chuẩn |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | Settings của kho › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, và cài uv trong `copilot-setup-steps.yml` |

Các môi trường chỉ hỗ trợ máy chủ MCP từ xa (Android Studio, Replit, ChatGPT custom MCP) không chạy được máy chủ stdio này; hãy dùng skill và CLI ở đó. Nếu không dùng tích hợp nào, hãy bảo tác nhân: *"Hãy chạy `rosettex guide` và làm theo hướng dẫn."*
</details>

## Cài đặt thủ công

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

Bạn cần Python 3.11 trở lên và [uv](https://docs.astral.sh/uv/). rosettex chạy trên Linux, macOS và Windows.

### TeX

rosettex cần một bộ cài LaTeX, và `rosettex setup` sẽ lo việc này:

- nếu máy bạn đã có TeX Live hoặc TinyTeX (kể cả chưa nằm trong PATH), rosettex sẽ dùng lại và chỉ tải thêm những gói còn thiếu vào `~/.rosettex`. Bộ cài TeX sẵn có của bạn hoàn toàn không bị thay đổi;
- nếu chưa có TeX dùng được, công cụ sẽ hỏi ý kiến trước khi cài một bản TinyTeX nhỏ gọn riêng vào `~/.rosettex` (tải xuống khoảng 105 MB);
- các gói riêng mà từng bài báo hoặc ngôn ngữ cần đến sẽ được tự động cài đặt ở lần đầu tiên `build` cần dùng.

Không cần sudo, không cài gói hệ thống.

### Thiết lập

- `ROSETTEX_HOME`: nơi rosettex lưu TeX và trạng thái hoạt động (mặc định `~/.rosettex`).
- `ROSETTEX_TEXBIN`: thư mục `bin` của TeX dùng thay cho thư mục rosettex tự tìm.

### Cập nhật và gỡ cài đặt

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

Nếu bạn đã cài plugin hoặc thêm mục MCP vào tác nhân, hãy gỡ bỏ phần đó nữa.

## Ngôn ngữ hỗ trợ

Hiện có dữ liệu cho khoảng 50 ngôn ngữ đích (`src/rosettex/data/langs/`). Những ngôn ngữ dưới đây đã được dịch thử nghiệm hoàn chỉnh từ đầu đến cuối:

| Hệ chữ | Ngôn ngữ |
|---|---|
| Latinh | Tiếng Việt, Tiếng Pháp |
| Kirin | Tiếng Nga |
| Hán, Kana, Hangul | Tiếng Trung (Giản thể và Phồn thể), Tiếng Nhật, Tiếng Hàn |
| Ả Rập (phải sang trái) | Tiếng Ả Rập, Tiếng Ba Tư, Tiếng Urdu |
| Ấn Độ | Tiếng Hindi, Tiếng Bengal, Tiếng Gujarat, Tiếng Kannada, Tiếng Tamil, Tiếng Telugu |
| Đông Nam Á | Tiếng Thái, Tiếng Miến Điện |
| Ethiopia | Tiếng Amhara |

Mỗi ngôn ngữ này đều có bộ quy tắc văn phong riêng cho văn viết khoa học (trong tệp tương ứng tại `src/rosettex/data/langs/`). Phông chữ cho các hệ chữ này (Noto và Vazirmatn) được đóng gói sẵn cùng rosettex, và tệp PDF đầu ra có thể tìm kiếm cũng như sao chép văn bản bằng ngôn ngữ đích.

## Giới hạn

- Hướng xử lý PDF đòi hỏi tệp PDF có lớp văn bản thật. Bài báo dạng ảnh quét (cần OCR) không được hỗ trợ.
- Hướng xử lý PDF giữ nguyên chiều viết của bản gốc, nên không thể chuyển bài báo viết từ trái sang phải thành từ phải sang trái. Hãy dùng mã nguồn TeX cho trường hợp đó.
- Trên hướng xử lý PDF, văn bản bên trong bảng biểu vẫn giữ nguyên ngôn ngữ gốc.
- Chữ viết dọc và biểu mẫu PDF không được hỗ trợ.
- Các bố cục quá chật có thể cần bản dịch ngắn hơn, và `build` sẽ thông báo cụ thể.
- `prepare --pages` chỉ hoạt động trên hướng xử lý PDF (hướng xử lý TeX luôn dịch toàn bộ bài báo).
- Bài báo sau tường thu phí, yêu cầu đăng nhập hoặc kiểm tra bot sẽ không được tải xuống; tác nhân của bạn sẽ thử tìm một bản mở, hoặc bạn có thể tự tải bài báo rồi truyền đường dẫn cục bộ.

## Quyền riêng tư

rosettex chạy trực tiếp trên máy tính của bạn. Không có máy chủ trung gian, không tài khoản và không thu thập dữ liệu sử dụng. Công cụ chỉ kết nối mạng để tải những gì bạn yêu cầu: bài báo từ arxiv.org, siêu dữ liệu DOI từ api.openalex.org và api.crossref.org, toàn văn truy cập mở từ www.ebi.ac.uk (Europe PMC, chỉ trên hướng xử lý PDF), tệp từ nhà xuất bản hoặc máy chủ URL bạn cung cấp, các gói TeX từ github.com và mirror.ctan.org (chỉ sau khi bạn đồng ý), và gói rosettex từ PyPI khi `uvx` khởi chạy máy chủ MCP. Bài báo trên máy bạn không bao giờ bị tải lên.

Bản thân việc dịch do tác nhân AI của bạn thực hiện, vì vậy văn bản mà tác nhân gửi đến nhà cung cấp mô hình tuân theo điều khoản của nhà cung cấp đó. Xem thêm tại [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md).

## Giấy phép

Giấy phép MIT, xem [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE). Các phông chữ đi kèm tuân theo giấy phép SIL Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`). Chi tiết thay đổi giữa các phiên bản có trong [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md).
