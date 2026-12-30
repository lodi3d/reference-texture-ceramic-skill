# Перевірте синю смугу на звороті вази

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **Українська** · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

До чернетки на сайті ChatGPT вдалося додати GLB вази й зразок. Tripo Studio MCP створив текстуру. Blender перевіряє синю смугу зі 180 напрямків, зокрема ззаду.

| [GLB](examples/white.glb) | [PNG](examples/reference.png) | [GLB · 0°](examples/textured.glb) | [GLB · 180°](docs/back.jpg) |
|:---:|:---:|:---:|:---:|
| ![Clay](docs/white.jpg) | ![Reference](examples/reference.png) | ![Front](docs/front.jpg) | ![Back](docs/back.jpg) |

## Запуск прикладу на комп’ютері

Запустіть команди з теки проєкту в Blender 5.2.2. Перша перевіряє експорт, друга імітує дефект у пам’яті й має повернути помилку.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## Що перевірити

Синій є в усіх 180 напрямках. Після вилучення сектора 20° залишається 170. Білі хвилі перевірте візуально.

`180 / 180` · `21 / 21 (160°–200°)`

![360° · 180](docs/profile.svg)

[JSON ✓](docs/sample.json) · [JSON ✗](docs/control.json) · [ChatGPT Web](docs/attachment-check.json)

[Результати вимірювань](docs/results.md) · [Послідовність дій і виправлення помилок](docs/workflow.md) · [Вказівки для агента](SKILL.md)

## Як створити власну модель

Після встановлення залежностей приклад працює без інтернету. Для створення моделі використовуйте Tripo Studio MCP у сумісному агенті. Вставте запит нижче, лише якщо підключення ще немає.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Увійдіть через браузер і перевірте список інструментів. До запуску хмарного завдання підтвердьте вхідні дані та очікувані витрати кредитів. Не надсилайте облікові дані в чат.

[Tripo Studio MCP · Налаштування](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m36_b_readme_v1) · [Приклад створено за допомогою ШІ](NOTICE.md) · [JSON](docs/run.json)
