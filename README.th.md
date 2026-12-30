# ตรวจแถบสีน้ำเงินด้านหลังแจกันเซรามิก

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · **ไทย**

ช่องพิมพ์บนเว็บ ChatGPT รับ GLB แจกันและภาพอ้างอิงพร้อมกันได้ Tripo Studio MCP สร้างพื้นผิว แล้วใช้ Blender ตรวจแถบสีน้ำเงินจาก 180 ทิศทางรวมด้านหลัง

| [GLB](examples/white.glb) | [PNG](examples/reference.png) | [GLB · 0°](examples/textured.glb) | [GLB · 180°](docs/back.jpg) |
|:---:|:---:|:---:|:---:|
| ![Clay](docs/white.jpg) | ![Reference](examples/reference.png) | ![Front](docs/front.jpg) | ![Back](docs/back.jpg) |

## รันตัวอย่างบนเครื่อง

ใช้ Blender 5.2.2 เรียกคำสั่งในโฟลเดอร์โครงการ คำสั่งแรกตรวจไฟล์จริง คำสั่งที่สองจำลองข้อผิดพลาดในหน่วยความจำและควรรายงานข้อผิดพลาด

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## สิ่งที่ต้องตรวจสอบ

พบสีน้ำเงินครบ 180 ทิศทาง เมื่อลบช่วง 20° จะเหลือ 170 ทิศทาง ตรวจลายคลื่นสีขาวด้วยตาอีกครั้ง

`180 / 180` · `21 / 21 (160°–200°)`

![360° · 180](docs/profile.svg)

[JSON ✓](docs/sample.json) · [JSON ✗](docs/control.json) · [ChatGPT Web](docs/attachment-check.json)

[ผลการวัด](docs/results.md) · [ขั้นตอนและการแก้ปัญหา](docs/workflow.md) · [คำแนะนำสำหรับเอเจนต์](SKILL.md)

## สร้างโมเดลของคุณเอง

เมื่อติดตั้งเครื่องมือแล้วจะรันตัวอย่างแบบออฟไลน์ได้ หากต้องการสร้างโมเดลใหม่ ให้ใช้ Tripo Studio MCP ในเอเจนต์ที่รองรับ วางคำขอด้านล่างเฉพาะเมื่อยังไม่ได้เชื่อมต่อ

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

เข้าสู่ระบบผ่านเบราว์เซอร์แล้วตรวจสอบรายการเครื่องมือ ยืนยันข้อมูลนำเข้าและจำนวนเครดิตโดยประมาณก่อนเริ่มงานบนคลาวด์ อย่าส่งข้อมูลเข้าสู่ระบบในแชต

[Tripo Studio MCP · วิธีเชื่อมต่อ](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m36_b_readme_v1) · [ตัวอย่างที่สร้างด้วย AI](NOTICE.md) · [JSON](docs/run.json)
