"""Check a single embedded base color GLB in a background Blender session."""
import argparse
import json
from math import cos, sin, radians
from pathlib import Path
import sys

import bpy
from mathutils import Vector, geometry
from mathutils.bvhtree import BVHTree
import numpy as np


def array(data, key, width, dtype=np.float32):
    flat = np.empty(len(data)*width, dtype=dtype)
    data.foreach_get(key, flat)
    return flat.reshape(-1, width)


def mesh_data(name):
    # A separate factory-default process is required. Never open or save a project.
    if not bpy.app.background or bpy.data.filepath:
        raise ValueError("Use Blender -b --factory-startup in a new process")
    if name.suffix.lower() != ".glb" or not name.is_file():
        raise ValueError("Expected an existing self-contained .glb")
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(name), import_pack_images=True, merge_vertices=False)
    models = [ob for ob in bpy.data.objects if ob not in before and ob.type == 'MESH']
    if len(models) != 1:
        raise ValueError("This check expects one mesh")
    ob = models[0]
    mesh = ob.data
    mesh.calc_loop_triangles()
    verts = array(mesh.vertices, "co", 3).astype(float)
    mat = np.array(ob.matrix_world)
    coords = verts @ mat[:3, :3].T + mat[:3, 3]
    faces = array(mesh.loop_triangles, "vertices", 3, np.int32)
    if len(faces) == 0 or not np.isfinite(coords).all():
        raise ValueError("Empty or nonfinite geometry")
    return mesh, coords, faces


def pixels_uv(mesh):
    if not mesh.uv_layers.active or len(mesh.materials) != 1:
        raise ValueError("Need one material and an active UV set")
    mat = mesh.materials[0]
    if not mat or not mat.node_tree:
        raise ValueError("Missing material node tree")
    bsdf = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if not bsdf or not bsdf.inputs['Base Color'].is_linked:
        raise ValueError("No connected base-color image")
    tex = bsdf.inputs["Base Color"].links[0].from_node
    if tex.type != "TEX_IMAGE" or not tex.image:
        raise ValueError("Expected a direct image texture input")
    img = tex.image
    w, h = img.size
    if not w or not h:
        raise ValueError("Image is missing")
    data = np.empty(w*h*4, dtype=np.float32)
    img.pixels.foreach_get(data)
    loops = array(mesh.loop_triangles, "loops", 3, np.int32)
    uv = array(mesh.uv_layers.active.data, "uv", 2)[loops].astype(float)
    if not np.isfinite(uv).all():
        raise ValueError("UV contains nonfinite values")
    return data.reshape(h,w,4)[:,:,:3], uv


def lookup(pixels, uv):
    h, w = pixels.shape[:2]
    x, y = np.multiply(uv, [w, h]).astype(int).T
    linear = np.clip(pixels[y.clip(0,h-1),x.clip(0,w-1)],0,1)
    return np.where(linear < .0031308, linear*12.92, 1.055*np.power(linear,1/2.4)-.055)



def audit(coords, faces, pixels, uv, control):
    if (uv < -1e-5).any() or (uv > 1.00001).any():
        raise ValueError("Use a single UV tile")
    tree = BVHTree.FromPolygons(coords.tolist(),faces.tolist(),all_triangles=True)
    lower, upper = coords.min(axis=0),coords.max(axis=0)
    center = (lower+upper)/2
    radius = float(np.linalg.norm(upper-lower))
    # The photo is rendered with Blender azimuth 18 degrees. Opposite = 198.
    angles = list(range(0,360,2))
    frac = np.linspace(.20,.54,101)
    sample_uv, cells = [],[]
    for j, angle in enumerate(angles):
        phi = radians(angle+18)
        outward = Vector((sin(phi),-cos(phi),0))
        for i,height in enumerate(frac):
            point = Vector((center[0], center[1], lower[2]+height*(upper[2]-lower[2])))
            hit,_,idx,_ = tree.ray_cast(point+outward*radius, -outward, radius)
            if hit is None:
                continue
            tri = [Vector(v) for v in coords[faces[idx]]]
            tex = [Vector((u,v,0)) for u,v in uv[idx]]
            here = geometry.barycentric_transform(hit,*tri,*tex)
            sample_uv.append((here.x,here.y))
            cells.append((j,i))
    if not cells:
        raise ValueError("No samples on the vase exterior")
    rgba = lookup(pixels,np.asarray(sample_uv))
    r,g,b = rgba.T
    # Blue is defined here in sRGB. Keep white waves and cream glaze out of the mask.
    blue = (b>r*1.34)&(b>g*1.18)&(b>.23)
    mask = np.zeros((len(angles),len(frac)),dtype=bool)
    mask[tuple(np.asarray(cells).T)] = blue
    if control:
        # Remove the blue samples from a 20-degree sector straddling the back.
        mask[(np.array(angles)>=170)&(np.array(angles)<190)] = False
    # Demand enough pigment in a column, while allowing the cream motif through.
    counts = mask.sum(axis=1)
    present = counts>=12
    levels = np.full(len(angles),np.nan)
    for i in np.flatnonzero(present):
        values = frac[mask[i]]
        levels[i] = (np.percentile(values,5)+np.percentile(values,95))/2
    max_run, run = 0,0
    for missing in np.tile(~present,2):
        run = run+1 if missing else 0
        max_run = min(len(present),max(max_run,run))
    changes = np.abs(np.roll(levels,-1)-levels)
    abrupt = float(np.nanmax(changes)) if np.isfinite(changes).any() else None
    rear = (np.array(angles)>=160)&(np.array(angles)<=200)
    return {
        "ok":bool(present.all() and abrupt is not None and abrupt<=.03),
        "test":"cobalt-band",
        "angular_step_deg":2,
        "probe_count":len(angles),
        "surface_hits":len(sample_uv),
        "columns_with_blue":int(present.sum()),
        "back_columns":int(rear.sum()),
        "back_with_blue":int(present[rear].sum()),
        "largest_empty_arc_deg":2*max_run,
        "max_adjacent_height_step_fraction":abrupt,
        "limit":.03,
        "columns":[{"degrees":angle,"blue_samples":int(counts[i]),
             "height_fraction":round(float(levels[i]),6) if present[i] else None} for i,angle in enumerate(angles)]
    }



def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument("--file",type=Path,default=root/"examples/textured.glb")
    parser.add_argument("--original", type=Path,default=root/"examples/white.glb")
    parser.add_argument("--control",action="store_true")
    parser.add_argument("--out",type=Path)
    argv = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    args = parser.parse_args(argv)
    _, raw, raw_faces = mesh_data(args.original.resolve())
    mesh, coords, faces = mesh_data(args.file.resolve())
    pixels, uv = pixels_uv(mesh)
    result = audit(coords,faces,pixels,uv,args.control)
    result["control"] = args.control
    result["triangles_before"] = len(raw_faces)
    result["triangles_after"] = len(faces)
    result["before_size"] = np.ptp(raw,axis=0).tolist()
    result["after_size"] = np.ptp(coords,axis=0).tolist()
    result["base_color_pixels"] = list(pixels.shape[1::-1])
    if args.out:
        with args.out.open("x",encoding="utf-8") as dest:
            json.dump(result,dest,ensure_ascii=False,indent=2,allow_nan=False)
            dest.write("\n")
    print("CHECK",json.dumps({k:v for k,v in result.items() if k not in ("columns","largest_brown_deltas")},allow_nan=False))
    if not result["ok"]:
        raise RuntimeError("The check rejected this asset. A deliberate --control should fail.")


if __name__ == "__main__":
    main()
