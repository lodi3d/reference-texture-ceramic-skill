# Texture checks in Blender 5.2.2

## How far around the vase does the blue band run?

The source and output both contain 19,548 triangles. The exported color map measures 2,048 × 2,048. The test looks at the exterior between 20% and 54% of the height. With +Z up in Blender, it sends 101 horizontal rays toward the center for each two-degree increment. All 18,180 rays reached a triangle. Barycentric interpolation locates each hit on the UV map.

For this particular palette, a blue pixel in sRGB must have B above 0.23, above 1.34 times R and above 1.18 times G. We require at least 12 blue samples in each direction. Our result ranges from 23 to 36. A wave motif can be white without breaking the whole stripe.

The center height is the midpoint of the 5th and 95th percentiles of colored hits. Its largest step between neighboring angles was 0.816% of the vase height. That is inside the 3% limit. The wrap from 358° to 0° is included. Relative to the front render, all 21 directions within 20° of the back contained enough blue.

## Intentional failure

The synthetic control removes blue detections from 170° up to but excluding 190°. It leaves 170 of 180 passing columns and an empty arc of 20°. The original is unchanged. The white input also fails as an output because it lacks UVs.

[Measured profile](profile.svg) · [Plot script](../scripts/plot.py)

This is a sampled color check, not proof of seamless artwork. Narrower gaps, wrongly shaped waves and distortion can survive. Inspect the front and rear renders. For a different palette or shape, change the RGB predicate, axis, height interval and band width first.

[Front](front.jpg) · [Back](back.jpg) · [Recorded output](sample.json) · [Negative control](control.json) · [Check script](../scripts/check.py)

## Execution boundary

The cloud run used the actual GLB and reference image via Tripo Studio MCP in Codex. The web attachment test did not submit a ChatGPT message. The renders use the output mesh with the same camera elevation and opposite azimuths. Only the base color map was present. A separate PBR attempt on the reference-textured asset failed. The task result gave no cause.
