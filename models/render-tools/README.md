# Render tools

Small Blender scripts that turn the `.model.json` files in this library into pictures. They made the Home thumbnails, update posters, cast sheets and held cat pictures from Nov 2026.

| Script | What it does |
|---|---|
| `cut.py` | Cut-out PNG of one or more models on a clear background. `python cut.py out.png 1024 "CatCafe_Cat_Tabby@0,0,0,30,1;Prop_FoodBowl@2,0,0,0,1"`. Camera from `CUT_AZ`, `CUT_EL`, `CUT_LENS`; `CUT_HIDE` hides parts by name. |
| `scene.py` | Same idea with a full lit scene (floor, sky, light) for posters and thumbnails. |
| `rainbow_coat.py` | Paints a cat model with the in-game rainbow coat (6 hues, 3 s loop) for one frame or as Blender keyframes. |
| `held_pose.py` | Turns a cat model into the "loaf" pose it has when a player carries it. `python held_pose.py in.model.json out.model.json` (no Blender needed). |

## Setup
- Run `cut.py` and `scene.py` with Blender's Python or the `bpy` pip module.
- They load `common.py` and `rbx_preview.py` from `../blender-generators/` by default. Set `CATCAFE_BLENDER` to use another copy.
- Models are found by name anywhere under `models/`. Set `CUT_RBX` to a flat folder (like the game's `assets/cat-cafe/rbx`) to use that instead.
- Facing: a cat's nose points to -Z in Roblox, which is -Y in Blender.

Tag: Generic.
