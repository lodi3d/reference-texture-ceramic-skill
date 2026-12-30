"""Draw a compact diagnostic from the measured columns. No third-party libraries."""
import json
from pathlib import Path
import sys


def profile(sample, control):
    w = 1040
    colors = ["#0f5fae", "#c35a32"]
    pieces = ['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="360" viewBox="0 0 1040 360">',
              '<title>Cobalt samples around the vase and a synthetic break at the back</title>',
              '<rect width="1040" height="360" rx="18" fill="#f7f5ef"/>',
              '<g font-family="system-ui,sans-serif" fill="#23354a">',
              '<text x="40" y="43" font-size="23" font-weight="650">Blue samples per angle</text>',
              '<text x="998" y="43" text-anchor="end" font-size="16">101 rays per column</text>']
    bottom = 261
    for count in (0,10,20,30,40):
        y = bottom - count*4.5
        pieces.append(f'<path d="M64 {y}H984" stroke="#cfd6dc"/>')
        pieces.append(f'<text x="48" y="{y+5}" font-size="14" text-anchor="end">{count}</text>')
    for col in sample["columns"]:
        x = 64 + (col["degrees"]+1)*920/360
        top = bottom-min(col["blue_samples"],40)*4.5
        pieces.append(f'<path d="M{x:.1f} {bottom}V{top:.1f}" stroke="{colors[0]}" stroke-width="4"/>')
    for angle,title in [(0,"0°"),(90,"90°"),(180,"180° · back"),(270,"270°"),(360,"360°")]:
        x = 64 + angle*920/360
        pieces.append(f'<text x="{x:.2f}" y="290" font-size="15" text-anchor="middle">{title}</text>')
    steps = [c for c in control["columns"] if c["height_fraction"] is None]
    for col in steps:
        x = 64 + col["degrees"]*920/360
        pieces.append(f'<rect x="{x:.2f}" y="80" width="5.2" height="182" fill="#ef7644" opacity=".28"/>')
    pieces.extend([f'<rect x="64" y="315" width="16" height="16" rx="3" fill="{colors[0]}"/>',
        '<text x="92" y="330" font-size="17">Painted vase</text>',
        '<rect x="287" y="315" width="16" height="16" rx="3" fill="#eea073"/>',
        '<text x="315" y="330" font-size="17">Control only · blue removed over 20°</text>',
        '</g></svg>'])
    return "\n".join(pieces)


if __name__ == "__main__":
    folder = Path(__file__).resolve().parents[1] / "docs"
    a,b = [json.loads((folder/f"{n}.json").read_text()) for n in ("sample","control")]
    assert len(a["columns"]) == len(b["columns"]) == 180
    print(profile(a,b))

