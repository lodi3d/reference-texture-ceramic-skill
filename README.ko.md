# 도자기 뒷면까지 파란 띠가 이어지는지 확인하기

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · **한국어** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

ChatGPT 웹 입력창에서 꽃병 GLB와 참고 이미지를 함께 첨부했습니다. Tripo Studio MCP로 색을 입히고 Blender에서 뒷면을 포함한 180개 방향을 검사했습니다.

| [GLB](examples/white.glb) | [PNG](examples/reference.png) | [GLB · 0°](examples/textured.glb) | [GLB · 180°](docs/back.jpg) |
|:---:|:---:|:---:|:---:|
| ![Clay](docs/white.jpg) | ![Reference](examples/reference.png) | ![Front](docs/front.jpg) | ![Back](docs/back.jpg) |

## 로컬에서 예제 실행

Blender 5.2.2로 저장소 폴더에서 실행합니다. 첫 명령은 실제 파일을 검사하고 두 번째는 메모리에서 오류를 만들어 실패해야 합니다.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## 확인할 항목

180개 방향에서 파란색이 검출됩니다. 20°를 지우면 170개만 남습니다. 흰 물결은 눈으로 확인하세요.

`180 / 180` · `21 / 21 (160°–200°)`

![360° · 180](docs/profile.svg)

[JSON ✓](docs/sample.json) · [JSON ✗](docs/control.json) · [ChatGPT Web](docs/attachment-check.json)

[측정 결과](docs/results.md) · [작업 순서와 문제 해결](docs/workflow.md) · [에이전트 지침](SKILL.md)

## 내 모델 만들기

필요한 도구를 설치하면 예제는 오프라인으로 실행됩니다. 새 모델을 만들 때는 호환되는 에이전트에서 Tripo Studio MCP를 사용하세요. 아직 연결하지 않았다면 아래 요청을 붙여넣으세요.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

브라우저에서 로그인하고 도구 목록부터 확인하세요. 클라우드 작업 전에는 입력과 예상 크레딧을 확인하세요. 채팅에 인증 정보를 올리지 마세요.

[Tripo Studio MCP · 연결 가이드](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m36_b_readme_v1) · [AI 생성 예제](NOTICE.md) · [JSON](docs/run.json)
