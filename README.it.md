# Controlla la fascia blu sul retro del vaso

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

ChatGPT sul web ha accettato il GLB del vaso e il riferimento nello stesso messaggio in bozza. Tripo Studio MCP ha applicato la texture. Blender controlla la fascia da 180 direzioni, incluso il retro.

| [GLB](examples/white.glb) | [PNG](examples/reference.png) | [GLB · 0°](examples/textured.glb) | [GLB · 180°](docs/back.jpg) |
|:---:|:---:|:---:|:---:|
| ![Clay](docs/white.jpg) | ![Reference](examples/reference.png) | ![Front](docs/front.jpg) | ![Back](docs/back.jpg) |

## Eseguire l’esempio in locale

Esegui i comandi dalla cartella del progetto con Blender 5.2.2. Il primo verifica il file reale. Il secondo simula un difetto in memoria e deve fallire.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## Cosa controllare

Tutte le 180 direzioni mostrano il blu. Rimuovendo 20° ne restano 170. Controlla a vista le onde bianche.

`180 / 180` · `21 / 21 (160°–200°)`

![360° · 180](docs/profile.svg)

[JSON ✓](docs/sample.json) · [JSON ✗](docs/control.json) · [ChatGPT Web](docs/attachment-check.json)

[Risultati delle misurazioni](docs/results.md) · [Procedura e risoluzione dei problemi](docs/workflow.md) · [Istruzioni per l’agente](SKILL.md)

## Creare un modello

Dopo aver installato le dipendenze, l’esempio funziona offline. Per creare un modello, usa Tripo Studio MCP con un agente compatibile. Incolla la richiesta qui sotto solo se non è ancora collegato.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Accedi dal browser e verifica gli strumenti. Conferma i dati e la stima dei crediti prima di avviare un’attività nel cloud. Non condividere credenziali nella chat.

[Tripo Studio MCP · Guida alla connessione](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m36_b_readme_v1) · [Esempio generato con IA](NOTICE.md) · [JSON](docs/run.json)
