# From one GLB and one image to a checked texture

## What the ChatGPT test tells you

In a temporary ChatGPT web draft, we could attach the untextured GLB and the PNG reference simultaneously. The composer showed both files and the image label ended in .webp. We removed both attachments before sending. This does not establish whether any particular ChatGPT client can read, edit or return a 3D file. [Sanitized attachment record](attachment-check.json).

If your client has file access and the required tools, try this request. Otherwise open a compatible agent in this directory and connect Tripo Studio MCP. We used Codex for the actual two-input workflow. Start with a desktop preview of the provided files.

```text
Use examples/white.glb and examples/reference.png to texture this vase. Wrap a cobalt band around the body and keep the mouth clear. Inspect the back and show me the widest sampled gap in the blue band.
```

## Reproduce the two-input run

1. Inspect [the untextured model](../examples/white.glb) and [the original reference](../examples/reference.png). Keep copies. Check orientation, surfaces and permission to send both files. Confirm the current credit estimate.
2. For this test, we exported a white model, then uploaded that GLB again. Request `tripo_create_model_upload_grant` for its exact byte size with format `glb`. Use the returned upload method and required headers and send the file only to its designated upload URL. Pass the returned object key as `resource_key` to `tripo_import_model`.
3. Wait for a successful import. Take the new model ID. Use `tripo_create_image_upload_grant` for the PNG with the exact file size and type. Upload the original PNG using its grant. Avoid exposing these temporary credentials.
4. Use `tripo_texture_model` with the imported `source_model_id` and uploaded `image_key`. Use one reference input. Our settings were `texture_mode=native`, `texture_quality=standard`, `delight=true` and `texture_alignment=geometry`. Check the live tool definition and task result. Use distinct idempotency keys for the import, texturing and export.
5. Wait for completion, then export the new model to GLB. Do not replace the original. Compare it to [the measured output](../examples/textured.glb). The stored [settings](run.json) record the generation, import and texturing tasks.
6. Start a clean Blender process for a single self-contained mesh. This script expects one material and a direct color image on its Principled BSDF. A failed control should not prevent the real asset check from being run separately.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --file new.glb --original examples/white.glb --out new-report.json
```

If you see a missing UV or material error, check the export and active UV layer first. If dimensions change, compare the source and output scales before applying the texture to an existing animation. A color image alone does not supply normal or metallic-roughness maps. An additional `tripo_generate_pbr` task for this texture returned a failure without a diagnostic cause. The example preserves the successful color step.


## Using the task skill

Download this repository, or clone it into a new directory.

```sh
git clone https://github.com/lodi3d/reference-texture-ceramic-skill.git
```

Open the folder in a coding agent that supports local files and ask it to read [SKILL.md](../SKILL.md) and run only the bundled sample first. To register it permanently, follow your client's skill installation instructions and keep the example files alongside the skill. The Studio connector and this local project are separate installations. A chat that cannot access local files can still help you follow the steps manually.
