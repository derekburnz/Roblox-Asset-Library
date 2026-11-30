# Weekend videos cast kit (#5697, Model-Agent, Nov 24)

Later-game cats for the Nov 27 to 29 story videos, plus a rainbow coat that matches the game exactly.

## Cast (all models in the repo at assets/cat-cafe/rbx/)
| Video | Role | Cat (model) | Why |
|---|---|---|---|
| cannon_commute | the Rare Park cat at the landing | Explorer Cat (CatCafe_Cat_Bengal), Rare, Park | safari hat and backpack read as "adventure" next to the cannon. Spare: Birdwatcher Cat (CatCafe_Cat_Birdwatch), Rare, Park |
| rainbow_coat | the rainbow hero | Mage Cat (CatCafe_Cat_Mage), Epic, Castle, with the rainbow coat | clearest bands of the six tried (red head, green body, blue tail) and the wizard hat keeps its own colours. Spare: Queen Cat |
| rainbow_coat | "ordinary cats" in the montage | Fennec, Camel (Desert), Jester, Rogue (Castle), Hieroglyph, Torch (Ruins) (CatCafe_Cat_Fennec, _Camel, _Jester, _Rogue, _Glyph, _Torch), all Rare | later areas, not the starter Tabby set |
| snow_globe | 8 dark shapes | the 8 Christmas cats: cut-outs already in Model-Agent/christmas-home-2026-12-01/src/cut/ | dark shapes only until Dec 1 20:00 UTC |

cast_sheet.png shows Explorer, Birdwatcher, Fennec, Camel, Jester, Rogue, Hieroglyph and Torch in that order.

## Facing
Every cat model's nose points to -Z in Roblox space, which is -Y in Blender after rbx_preview.build(). So a cat walking toward +Y in Blender must be turned 180 degrees about Z. Props and the backpack sit at +Y (behind).

## Rainbow coat (src/rainbow_coat.py)
The same rule as Effects/Rainbow.luau: six hues flowing nose to tail, one lap every 3 s, darker bands where stripes and patches are, and the eyes, nose, blush and props left alone.
- Still: `python3 src/rainbow_coat.py in.model.json out.model.json [t]`. Ready-made stills (t = 0) are in rainbow_models/ (Mage, Queen, Knight, Pharaoh, Fennec, Bengal).
- Flowing, in Blender: `RC.keyframe_flow(rbx_preview.build(path, "cat"), RC.plan(path), fps=30, start=1, end=150)` keyframes each coat part's colour.
The game also adds a soft white glow, an outline in the band colour and rainbow sparkles behind a walking rainbow cat; a light glow and a sparkle trail in the edit match it.
Odds line: Config.RainbowChanceNet = 0.015 (1.5% per stray, rolled when it spawns). Use that number only.
