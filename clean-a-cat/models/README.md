# Models

1,120 models of Clean a Cat, every one built from Parts by Python. None was modelled by hand and none needs an upload.

Look first: each family folder has a `sheet.jpg` that shows all of its models with their names.

| Folder | Models | What |
|---|---|---|
| [cats/](cats/) | 762 | 109 cats, 7 files each: walking, `_Sit`, `_Loaf` (held), `_Loaf_Lite` (light sleeping twin), and the dirty `_Dirty`, `_Dirty_Sit`, `_Dirty_Loaf`. Sheets: [walking](cats/sheet-walk.jpg), [dirty](cats/sheet-dirty.jpg), [sitting](cats/sheet-sit.jpg), [held](cats/sheet-loaf.jpg) |
| [pets/](pets/) | 41 | Crate pets on the cat body, each with star 2 and star 3 looks inside ([sheet](pets/sheet.jpg)) |
| [npcs/](npcs/) | 45 | Customers, townsfolk with winter looks, spa staff, the builder and helper kittens, hats and bags ([sheet](npcs/sheet.jpg)) |
| [props/](props/) | 91 | Carriers, crates, stands, boards, stalls, a delivery truck, coins, build tools ([sheet](props/sheet.jpg)) |
| [areas/](areas/) | 32 | Spa plots in two sizes, the street in four layouts, backdrops, the town ring, garden, Cat Hotel, VIP room, wash room ([sheet](areas/sheet.jpg)) |
| [themes/](themes/) | 30 | Room looks: wallpapers, seasonal roofs and lights, counters ([sheet](themes/sheet.jpg)) |
| [outfits/](outfits/) | 29 | Things a cat wears: hats, collars, glasses, wings ([sheet](outfits/sheet.jpg)) |
| [builds/](builds/) | 29 | What a player builds in the spa: counters in 4 tiers, rinsers, signs, seats, decor ([sheet](builds/sheet.jpg)) |
| [tools/](tools/) | 25 | Wash tools with a `Handle` part: sponges, brushes, showers, dryers, clippers ([sheet](tools/sheet.jpg)) |
| [stations/](stations/) | 15 | Tubs in 5 looks, brush table, dryer, bubble bath, front desk, wash stands, each with a `CatSeat` ([sheet](stations/sheet.jpg)) |
| [bows/](bows/) | 12 | The bow in 3 colours and 4 grades ([sheet](bows/sheet.jpg)) |
| [decor/](decor/) | 7 | Door sign trims ([sheet](decor/sheet.jpg)) |
| [data/](data/) | 2 | `CleanACat_IdlePoses.json` (idle poses as joint turns) and `CleanACat_CoatTable.json` |

Inside a family folder: the `.model.json` files, `fbx/` (the mesh version, for the models that have one) and `previews/` (Blender renders, 480 px, for the models that have one).

## Use a model
- **In Studio with no tools:** drag a file from [studio-files/](studio-files/) into the viewport or Explorer. Each `.rbxm` holds a whole family as real instances (built by Rojo 7.7.1 from these files with `_pack/studio-files.sh`; they were not opened in Studio when the pack was made).
- **In a Rojo project:** copy `.model.json` files into the folder your project maps to `ReplicatedStorage.Assets`. The file name is the model's name.
- **As a mesh:** import the `.fbx` with Studio's 3D Importer, Scale Unit Studs.

## How the models are made to be used
- Every joint of a cat is its own pivoted part (Body, Head, eyes, ears, tail, four legs), so code can pose and animate it with no rig upload. `data/CleanACat_IdlePoses.json` holds poses as turns of those parts.
- Gameplay spots are Attachments with plain names: `CatSeat`, `Handle`, `BowSlot`, `HatSlot`, `WorkerSpot`, `SpotFrontGarden`. Code finds the spot by name, so a model can be swapped with no code change.
- Numbers the game needs ride on the model as attributes: `Rarity`, `Scale`, `MudCount`, `DirtLevels`.
- A dirty cat holds its mud and tangles as child Models (`_Mud07`, `_Tangle01`), so washing removes them piece by piece.
- Front is -Z. The pivot is at the feet.

## Change or rebuild them
[blender-generators/](blender-generators/README.md) holds the 99 Python files that build every model, with the palette, the Part exporter, the gates and the flicker check. They run with the `bpy` pip module, no Blender app needed. They expect the game repo's layout, so unpack first:

```sh
python3 -I clean-a-cat/_pack/unpack.py /tmp/cac clean-a-cat/models/blender-generators clean-a-cat/models/data clean-a-cat/models/build-report
cd /tmp/cac && python3 -m venv .venv && .venv/bin/pip install bpy==5.2.4 numpy pillow
cd assets/clean-a-cat/blender && ../../../.venv/bin/python build_all.py --only Tool_Sponge --no-fbx
```

That run was tried from this pack on 2026-12-31: four sponges built and passed their gate.

- [build-report/](build-report/): the last full build's `manifest.json` and `gates.md`, and the palette textures.
- [concepts/](concepts/): contact sheets and before and after pictures from the game's model work.
- The model area's guide, its traps by kind of model and its check tools: [../guides/library/areas/model/](../guides/library/areas/model/CONTEXT.md). The style guide: [../guides/docs/art/style-guide.md](../guides/docs/art/style-guide.md).
- `_pack/sheets.py` draws the sheets again from the model files.
