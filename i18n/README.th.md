<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <a href="README.fr.md">Français</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <b>ไทย</b> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**แปลบทความวิจัยเป็นภาษาอื่น แล้วได้ไฟล์ PDF ที่ยังคงหน้าตาเหมือนต้นฉบับกลับมา**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-th.png" alt="หน้า 1 ของบทความวิจัยภาษาอังกฤษ (ซ้าย) และหน้าเดียวกันที่แปลเป็นภาษาไทยด้วย rosettex (ขวา)" width="900">

<sub>ซ้าย: บทความต้นฉบับ ขวา: ฉบับภาษาไทยที่สร้างด้วย rosettex จากซอร์ส TeX เค้าโครงเดิม รูปภาพเดิม คงสมการและการอ้างอิงไว้ครบถ้วน บทความ: Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0)</sub>

</div>

## rosettex คืออะไร

rosettex เป็นเครื่องมือสำหรับเอเจนต์เขียนโค้ด AI (Claude Code, Codex, Copilot, Gemini CLI, Antigravity และอื่นๆ) คุณส่งบทความให้เอเจนต์ในรูปแบบซอร์ส TeX, รหัส arXiv, DOI, ลิงก์ หรือไฟล์ PDF แล้วระบุภาษาที่ต้องการ เอเจนต์จะทำหน้าที่แปล ส่วน rosettex จะจัดการงานที่เหลือทั้งหมด:

- แยกบทความออกเป็นแผ่นงานย่อยที่มีหมายเลขกำกับ และแทนที่สมการ การอ้างอิง เลขอ้างอิง และลิงก์ด้วยตัวยึดตำแหน่ง (placeholder) เพื่อให้เอเจนต์เห็นเฉพาะข้อความเนื้อหา
- บอกเอเจนต์ถึงวิธีการเขียนในภาษาเป้าหมาย ทั้งระดับภาษา เครื่องหมายวรรคตอนและการเว้นวรรค รวมถึงวิธีจัดการคำศัพท์เฉพาะทาง ชื่อเฉพาะ และตัวเลข ตามคู่มือการเขียนที่เผยแพร่สำหรับภาษานั้นๆ
- ตรวจสอบข้อความที่แปลแล้วทุกบรรทัดก่อนสร้างไฟล์จริง: ตัวยึดตำแหน่งยังอยู่ครบ ตัวเลขไม่เปลี่ยนแปลง ใช้คำศัพท์ตามอภิธานศัพท์ ไม่มีส่วนที่ยังไม่ได้แปล และไม่ยาวกว่าต้นฉบับมากเกินไป
- สร้าง PDF ด้วยเลย์เอาต์เดิมของบทความ และแจ้งเอเจนต์อย่างชัดเจนว่าต้องย่อบรรทัดไหนให้สั้นลงหากข้อความล้นกรอบ

สมการ การอ้างอิง และลิงก์ในผลลัพธ์เป็นองค์ประกอบจริง ไม่ใช่รูปภาพ คุณสามารถเลือก คัดลอก และคลิกได้

## สองรูปแบบขาเข้า

| | ซอร์ส TeX | PDF |
|---|---|---|
| **อินพุต** | โฟลเดอร์ ไฟล์บีบอัด รหัสหรือลิงก์ arXiv, DOI หรือ URL ของซอร์ส | PDF ที่มีชั้นข้อความ (ไฟล์ `.pdf` ในเครื่อง, DOI, URL ของ PDF โดยตรง หรือบทความ arXiv ที่ไม่มีซอร์ส) |
| **เอาต์พุต** | บทความที่คอมไพล์ใหม่ในภาษาเป้าหมาย โดยใช้คลาสและแพ็กเกจของบทความเอง | หน้าต้นฉบับที่เขียนข้อความแปลลงในกรอบเดิม |
| **ควรใช้เมื่อ** | มีซอร์สให้ใช้งาน และต้องใช้เสมอเมื่อมีการเปลี่ยนทิศทางการเขียน (เช่น ภาษาอังกฤษเป็นภาษาอาหรับ) | ไม่มีซอร์ส |

rosettex จะเลือกเส้นทางให้เอง: `rosettex fetch` รับบทความ arXiv, DOI หรือ URL และจะใช้ซอร์ส TeX เมื่อมีให้ใช้งาน หากไม่มีจึงจะเปลี่ยนไปใช้ PDF แทน เมื่อ DOI ชี้ไปยังไฟล์ PDF `fetch` จะตรวจสอบข้อความฉบับเต็มของบทความบน Europe PMC ด้วย เพื่อให้ `prepare` แยกย่อหน้า หัวข้อ และสมการในบรรทัดได้แม่นยำยิ่งขึ้น สำหรับเส้นทาง PDF คำสั่ง `rosettex prepare --pages 1-3,7` จะแปลเฉพาะหน้าเหล่านั้นและคงส่วนที่เหลือไว้เป็นภาษาต้นฉบับ

## เริ่มต้นใช้งานอย่างรวดเร็ว

ส่งข้อความนี้ให้เอเจนต์เขียนโค้ดของคุณ:

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

ทุกอย่างจะถูกติดตั้งในโฟลเดอร์โฮมของคุณ และเอเจนต์จะถามคุณก่อนดาวน์โหลดสิ่งใดๆ จากนั้นขอให้แปลบทความ เช่น *"ช่วยแปล arXiv 1512.03385 เป็นภาษาจีนตัวย่อ แล้วบันทึกเป็น ~/papers/resnet.zh.pdf"*

เอเจนต์จะดึงบทความ ตั้งค่าอภิธานศัพท์สำหรับสาขานั้น แปลทีละแผ่นงาน แก้ไขสิ่งที่ `check` แจ้งเตือน สร้างไฟล์ PDF ย่อบรรทัดตามที่ `build` ร้องขอ แล้วแจ้งตำแหน่งไฟล์ให้คุณทราบ

## หลักการทำงาน

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

ขั้นตอนเดียวกันเมื่อทำด้วยตนเอง:

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

ทุกคำสั่งรองรับ `--json` และจะบอกเอเจนต์ว่าต้องรันคำสั่งใดต่อไป จึงสามารถหยุดพักการแปลแล้วกลับมาทำต่อได้ทุกเมื่อ

## เชื่อมต่อกับเอเจนต์ของคุณ

รูตของรีโพซิทอรีเป็นปลั๊กอินที่ประกอบด้วย 1 สกิล และ 1 เซิร์ฟเวอร์ MCP โดยเซิร์ฟเวอร์ MCP จะถูกรันด้วย `uvx` จากรีลีสบน PyPI ดังนั้นจึงต้องมี [uv](https://docs.astral.sh/uv/) อยู่ใน PATH ของคุณ เมื่อต้องใช้ TeX เป็นครั้งแรก rosettex จะติดตั้งให้เอง (ดูหัวข้อ [TeX](#tex) ด้านล่าง)

### ติดตั้งเป็นปลั๊กอิน

| ฮาร์เนส | คำสั่ง |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex` จากนั้น `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex` จากนั้นติดตั้ง `rosettex` จาก `/plugins` (หรือไดเรกทอรี Plugins ของแอป) |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | ใช้ *Chat: Install Plugin from Source* ด้วย URL ของรีโพซิทอรี หรือเพิ่ม `20235106-huynk/rosettex` ลงใน `chat.plugins.marketplaces` |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes` จากนั้น `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex`; สำหรับ cloud: Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex` จากนั้น `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex` จากนั้นเปิดใช้งาน `rosettex` ใน `/plugins` |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex` จากนั้น `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install https://github.com/20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (เฉพาะสกิล; ให้เพิ่มรายการ `goose` ลงใน `config.yaml` จากหัวข้อ *ฮาร์เนสที่มีไวยากรณ์ MCP ของตัวเอง* ด้านล่างด้วย) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### สกิล + เซิร์ฟเวอร์ MCP (ฮาร์เนสอื่นๆ ทั้งหมด)

1. ติดตั้งสกิล: `rosettex install-skill` (เขียนลงใน `~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills` และโฟลเดอร์สกิลของ Cline, Kiro, Qoder, Trae และ CodeBuddy หากมีอยู่) หรือ `npx skills add 20235106-huynk/rosettex`
2. เพิ่มเซิร์ฟเวอร์ MCP ฮาร์เนสส่วนใหญ่ (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) ใช้บล็อกมาตรฐานในการตั้งค่า MCP:

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>ฮาร์เนสที่มีไวยากรณ์ MCP ของตัวเอง</b></summary>

| ฮาร์เนส | ตำแหน่ง | รายการ |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` โดยกำหนด `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | `"zencoder.mcpServers"` พร้อมบล็อกมาตรฐาน |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | รีโพซิทอรี Settings › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]` และติดตั้ง uv ใน `copilot-setup-steps.yml` |

ฮาร์เนสที่รับเฉพาะเซิร์ฟเวอร์ MCP ระยะไกล (Android Studio, Replit, ChatGPT custom MCP) ไม่สามารถรันเซิร์ฟเวอร์ stdio นี้ได้ ให้ใช้สกิลและ CLI แทน หากไม่มีการเชื่อมต่อใดๆ ให้บอกเอเจนต์ว่า: *"รัน `rosettex guide` แล้วทำตามนั้น"*
</details>

## ติดตั้งด้วยตนเอง

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

คุณต้องมี Python 3.11 ขึ้นไป และ [uv](https://docs.astral.sh/uv/) โดย rosettex ทำงานได้บน Linux, macOS และ Windows

### TeX

rosettex จำเป็นต้องมีชุดติดตั้ง LaTeX และ `rosettex setup` จะจัดการให้:

- หากคุณมี TeX Live หรือ TinyTeX อยู่แล้ว (แม้จะไม่ได้อยู่ใน PATH) rosettex จะใช้งานชุดนั้นและดาวน์โหลดเฉพาะแพ็กเกจที่ขาดไปยัง `~/.rosettex` โดยจะไม่มีการแก้ไขชุดติดตั้ง TeX เดิมของคุณ
- หากไม่มี TeX ที่ใช้งานได้ ระบบจะเสนอให้ติดตั้ง TinyTeX ส่วนตัวขนาดเล็กใน `~/.rosettex` (ขนาดดาวน์โหลดประมาณ 105 MB) และรอคำตอบจากคุณ
- แพ็กเกจที่บทความหรือภาษาใดๆ ต้องการจะถูกติดตั้งโดยอัตโนมัติในครั้งแรกที่ `build` ต้องใช้งาน

ไม่ต้องใช้ sudo และไม่ต้องติดตั้งแพ็กเกจระดับระบบ

### การตั้งค่า

- `ROSETTEX_HOME`: ตำแหน่งที่ rosettex เก็บ TeX และสถานะการทำงาน (ค่าเริ่มต้น `~/.rosettex`)
- `ROSETTEX_TEXBIN`: โฟลเดอร์ `bin` ของ TeX ที่ต้องการให้ใช้แทนโฟลเดอร์ที่ rosettex ค้นหาเจอเอง

### อัปเดตและถอนการติดตั้ง

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

หากคุณได้ติดตั้งปลั๊กอินหรือเพิ่มรายการ MCP ไว้ในเอเจนต์ ให้ลบส่วนนั้นออกด้วย

## ภาษาที่รองรับ

มีข้อมูลภาษาสำหรับภาษาเป้าหมายประมาณ 50 ภาษา (`src/rosettex/data/langs/`) ภาษาต่อไปนี้ผ่านการทดสอบแปลครบวงจรตั้งแต่ต้นจนจบแล้ว:

| ชุดตัวอักษร | ภาษา |
|---|---|
| ละติน | เวียดนาม, ฝรั่งเศส |
| ซีริลลิก | รัสเซีย |
| ฮั่น, คานะ, ฮันกึล | จีน (ตัวย่อและตัวเต็ม), ญี่ปุ่น, เกาหลี |
| อาหรับ (ขวาไปซ้าย) | อาหรับ, เปอร์เซีย, อูรดู |
| อินเดีย | ฮินดี, เบงกาลี, คุชราต, กันนาดา, ทมิฬ, เตลูกู |
| เอเชียตะวันออกเฉียงใต้ | ไทย, พม่า |
| เอธิโอปิก | อัมฮาริก |

แต่ละภาษาเหล่านี้มีกฎรูปแบบการเขียนเชิงวิทยาศาสตร์เป็นของตนเอง (ในไฟล์ของภาษานั้นๆ ภายใต้ `src/rosettex/data/langs/`) ฟอนต์สำหรับชุดตัวอักษรเหล่านี้ (Noto และ Vazirmatn) มาพร้อมกับ rosettex และ PDF ที่ได้สามารถค้นหาและคัดลอกข้อความในภาษาเป้าหมายได้

## ข้อจำกัด

- เส้นทาง PDF ต้องใช้ไฟล์ PDF ที่มีชั้นข้อความจริง ไม่รองรับบทความที่มาจากการสแกน (ซึ่งต้องใช้ OCR)
- เส้นทาง PDF จะคงทิศทางการเขียนของต้นฉบับไว้ จึงไม่สามารถเปลี่ยนบทความที่เขียนจากซ้ายไปขวาให้เป็นขวาไปซ้ายได้ ให้ใช้ซอร์ส TeX สำหรับกรณีนั้น
- ในเส้นทาง PDF ข้อความภายในตารางจะยังคงเป็นภาษาต้นฉบับ
- ไม่รองรับการเขียนแนวตั้งและแบบฟอร์ม PDF
- เลย์เอาต์ที่แน่นมากอาจต้องใช้คำแปลที่สั้นลง ซึ่ง `build` จะแจ้งให้ปรับ
- `prepare --pages` ใช้ได้เฉพาะบนเส้นทาง PDF เท่านั้น (เส้นทาง TeX จะแปลทั้งบทความเสมอ)
- ระบบจะไม่ดาวน์โหลดบทความที่ติดเพย์วอลล์ ต้องเข้าสู่ระบบ หรือมีการตรวจสอบบอต เอเจนต์ของคุณจะลองค้นหาฉบับเปิดอ่านเสรี หรือคุณสามารถดาวน์โหลดบทความด้วยตนเองแล้วส่งพาธไฟล์ในเครื่องให้ได้

## ความเป็นส่วนตัว

rosettex ทำงานบนคอมพิวเตอร์ของคุณเอง ไม่มีเซิร์ฟเวอร์ ไม่มีบัญชีผู้ใช้ และไม่มีการเก็บข้อมูลการใช้งาน ระบบจะเชื่อมต่ออินเทอร์เน็ตเฉพาะเมื่อดาวน์โหลดสิ่งที่คุณสั่งเท่านั้น: บทความจาก arxiv.org, เมทาดาทา DOI จาก api.openalex.org และ api.crossref.org, ข้อความฉบับเต็มแบบเข้าถึงได้เสรีจาก www.ebi.ac.uk (Europe PMC, เฉพาะเส้นทาง PDF), ไฟล์จากสำนักพิมพ์หรือโฮสต์ URL ที่คุณระบุ, แพ็กเกจ TeX จาก github.com และ mirror.ctan.org (เฉพาะหลังจากที่คุณตกลง) และแพ็กเกจ rosettex จาก PyPI เมื่อ `uvx` เริ่มการทำงานของเซิร์ฟเวอร์ MCP บทความในเครื่องของคุณจะไม่ถูกอัปโหลดออกไป

การแปลดำเนินการโดยเอเจนต์ AI ของคุณ ดังนั้นข้อความที่ส่งไปยังผู้ให้บริการโมเดลจึงอยู่ภายใต้เงื่อนไขของผู้ให้บริการรายนั้น ดูรายละเอียดเพิ่มเติมได้ที่ [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md)

## สัญญาอนุญาต

MIT ดูรายละเอียดที่ [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE) ฟอนต์ที่รวมมาด้วยอยู่ภายใต้สัญญาอนุญาต SIL Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`) การเปลี่ยนแปลงระหว่างเวอร์ชันดูได้ใน [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md)
