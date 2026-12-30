# Sprawdź niebieski pas z tyłu wazonu

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · **Polski** · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

W wersji internetowej ChatGPT udało się załączyć GLB wazonu i wzór. Tripo Studio MCP utworzył teksturę. Blender sprawdza niebieski pas ze 180 kierunków, także z tyłu.

| [GLB](examples/white.glb) | [PNG](examples/reference.png) | [GLB · 0°](examples/textured.glb) | [GLB · 180°](docs/back.jpg) |
|:---:|:---:|:---:|:---:|
| ![Clay](docs/white.jpg) | ![Reference](examples/reference.png) | ![Front](docs/front.jpg) | ![Back](docs/back.jpg) |

## Uruchom przykład lokalnie

Uruchom polecenia w katalogu projektu w Blenderze 5.2.2. Pierwsze sprawdza eksport. Drugie symuluje błąd w pamięci i powinno zwrócić błąd.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## Co sprawdzić

Niebieski występuje we wszystkich 180 kierunkach. Po usunięciu 20° zostaje 170. Białe fale sprawdź wzrokowo.

`180 / 180` · `21 / 21 (160°–200°)`

![360° · 180](docs/profile.svg)

[JSON ✓](docs/sample.json) · [JSON ✗](docs/control.json) · [ChatGPT Web](docs/attachment-check.json)

[Wyniki pomiarów](docs/results.md) · [Instrukcje i rozwiązywanie problemów](docs/workflow.md) · [Instrukcje dla agenta](SKILL.md)

## Utwórz własny model

Po zainstalowaniu zależności przykład działa bez internetu. Aby utworzyć nowy model, użyj Tripo Studio MCP w zgodnym agencie. Wklej poniższe polecenie tylko wtedy, gdy nie masz jeszcze połączenia.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Zaloguj się w przeglądarce i sprawdź listę narzędzi. Przed zadaniem w chmurze potwierdź dane wejściowe i szacowany koszt w kredytach. Nie podawaj danych logowania na czacie.

[Tripo Studio MCP · Konfiguracja](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m36_b_readme_v1) · [Przykład wygenerowany przez AI](NOTICE.md) · [JSON](docs/run.json)
