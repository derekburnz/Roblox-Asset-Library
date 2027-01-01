# Effects

94 client effect modules of Clean a Cat, all in [luau-effects/](luau-effects/README.md). Client only and cosmetic: no effect changes the game's state. Tag: Generic after renames.

| Kind | Modules |
|---|---|
| The engine | `init.luau` (device tier, pooled emitters, `stream`, `stopStream`, `burst`), `Presets.luau` (every effect as data per tier, with budget caps), `Tier.luau` (tier pick, less motion) |
| Cats | `CatPose`, `CatMotion`, `CatIdle`, `CatWalkOut`, `WaitIdle`, `SleepZ`, `ZCloud`, `FurRipple`, `PetFollow`, `PetGait` |
| People | `CustomerPose`, `CustomerMotion`, `CustomerFigure`, `CustomerLeave`, `StaffPose`, `StaffCarry`, `OwnerSit`, `VisitorArrival` |
| Carrying | `Carry`, `CarryShared`, `Hop`, `CounterHop` |
| Washing | `FoamBuild`, `FoamCoat`, `FoamWrap`, `FoamStick`, `FoamDrop`, `GrimeCoat`, `BubbleVeil`, `BubbleWipe`, `ShowerStream`, `PerfumeJet`, `BrushShine`, `ClawGlow`, `CleanSparkle`, `WashPops`, `WashGlide`, `TubLife` |
| Rewards and reveals | `Crate`, `CrateReveal`, `RevealFx`, `RewardBurst`, `RollBurst`, `FuseBurst`, `GainPop`, `ClaimCoins`, `ClaimFx`, `CoinBump`, `Pop`, `BowPop`, `PhotoFx` |
| Cameras and scenes | `WashCamera`, `CalmCamera`, `SteadyView`, `SceneView`, `OpeningScene`, `BuildScene`, `BuildMoment`, `FinaleStage`, `QuestFinale`, `TruckDrop` |
| Guides | `TrailLine` (floor line to the next spot), `BoxPointer`, `PickupPointer`, `Attention` (a button that asks to be pressed) |
| World | `Sky`, `TownSky`, `WinterFx`, `GardenAmbience`, `GlassDoors`, `HotelRing`, `HotelStroll`, `WindowWalk` |

How they are built, so they carry over:
- Motion is code, not uploaded animations. A pose module (`CatPose`, `CustomerPose`) is pure curves with a spec, and a motion module turns the model's joint parts from it in one loop. It needs the pivoted joints of the models in [../models/](../models/README.md).
- Every effect has a low and a high tier in `Presets.luau` and honours Roblox's reduced motion setting.
- The rules and numbers sit in pure `<Thing>Rules` modules in [../code/shared/](../code/shared/README.md) with specs in [../code/tests/](../code/tests/README.md).
- `Controllers/EffectsController.luau` in [../code/client/](../code/client/README.md) binds them to the game's moments.

To read with them: [the effects list](../guides/docs/vfx/clean-a-cat/effects-list.md) (what each effect is, with measured budgets), [the motion and effects area guide](../guides/library/areas/motion-fx/CONTEXT.md) with its pages on [animation](../guides/library/areas/motion-fx/animation.md), [effects](../guides/library/areas/motion-fx/vfx.md) and [motion hooks](../guides/library/areas/motion-fx/motion-hooks.md), and the Blender sheets that check an effect's look before Studio in [its tools](../guides/library/areas/motion-fx/tools/).

The first pack's `effects/` at the top level holds the older cat animations with a preview video of each.
