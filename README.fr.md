# Vérifier le motif au dos d’un vase en céramique

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · **Français** · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Le champ web de ChatGPT a accepté le GLB du vase et la référence ensemble. Tripo Studio MCP a généré la texture. Blender contrôle la bande bleue dans 180 directions, y compris au dos.

| [GLB](examples/white.glb) | [PNG](examples/reference.png) | [GLB · 0°](examples/textured.glb) | [GLB · 180°](docs/back.jpg) |
|:---:|:---:|:---:|:---:|
| ![Clay](docs/white.jpg) | ![Reference](examples/reference.png) | ![Front](docs/front.jpg) | ![Back](docs/back.jpg) |

## Lancer l’exemple en local

Depuis le dossier du projet avec Blender 5.2.2, lancez ces commandes. La première vérifie le fichier réel. La seconde simule un défaut en mémoire et doit échouer.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## Points à vérifier

Le bleu apparaît dans les 180 directions, puis dans 170 si l’on retire 20°. Vérifiez les vagues blanches à l’œil.

`180 / 180` · `21 / 21 (160°–200°)`

![360° · 180](docs/profile.svg)

[JSON ✓](docs/sample.json) · [JSON ✗](docs/control.json) · [ChatGPT Web](docs/attachment-check.json)

[Résultats mesurés](docs/results.md) · [Procédure et dépannage](docs/workflow.md) · [Consignes pour l’agent](SKILL.md)

## Créer votre propre modèle

Une fois les outils installés, l’exemple fonctionne hors ligne. Pour créer un modèle, utilisez Tripo Studio MCP dans un agent compatible. Copiez la demande ci-dessous uniquement si la connexion manque.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Connectez-vous dans le navigateur et vérifiez les outils. Confirmez les entrées et le coût estimé en crédits avant de lancer une tâche en ligne. Ne partagez jamais vos identifiants dans la conversation.

[Tripo Studio MCP · Guide de connexion](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m36_b_readme_v1) · [Exemple généré par IA](NOTICE.md) · [JSON](docs/run.json)
