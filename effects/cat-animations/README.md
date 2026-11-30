# Catch a Cat Cafe cat animations

Our cats have no animation asset files and no Roblox animation ids. Every cat animation is made by code while the game runs: each frame the code turns the cat's body, head, legs, tail, ears and eyes a little. So this zip has two parts:

- `videos/` has a short preview of each animation.
- `code/` has the code that makes them, copied from the main branch on Nov 29, 2026 (commit c86b0d3c).

All the numbers for each animation (angles, speeds, timing) are in `code/client/Effects/Presets.luau`. The cat idles are in the `Presets.motion` table.

## The animations

| Animation | Preview video | Code | Numbers in Presets.luau |
|---|---|---|---|
| Walk and gallop (strays, cafe cats) | stretch-and-walk.mp4 | Effects/Cats.luau, Effects/Pose.luau | motion.gait |
| Walk as companion (follows the player, hops when they jump, sits and grooms when they stop) | companion-walk.mp4 | Effects/Follower.luau, Controllers/FollowerController.luau, shared/FollowLogic.luau | follower |
| Cafe walk (working cat leaves its station, can carry a tray on its head) | cafe-walk-with-tray.mp4 | Effects/CafeWalk.luau | cafeWalk, slotWalk, bedWalk |
| Sleep (curled up nap, belly breathing, floating z's) | sleep-stretch-paws.mp4 | Effects/Cats.luau, Effects/Pose.luau | motion.nap |
| Doze standing (upright cats at night) | none | Effects/Cats.luau | motion.doze |
| Loaf (sits up from the nap, paws tucked, looks around) | none | Effects/Cats.luau, Effects/Pose.luau | motion.loaf |
| Stretch | stretch-and-walk.mp4, sleep-stretch-paws.mp4 | Effects/Cats.luau | motion.stretch |
| Paw lick and groom | paw-lick-groom.mp4 | Effects/Cats.luau | motion.lick |
| Blink and ear flick | in every video | Effects/Pose.luau | motion.blink, motion.ears |
| Pant after a sprint | none | Effects/Cats.luau | motion.pant |
| Work idles at the cafe stations | work-station-idles.mp4 | Effects/Cats.luau, Effects/Pose.luau | catPoses, motion.entertainer |
| Stuck in a trap (struggle) | stuck-in-trap.mp4 | Effects/Cats.luau, Effects/StuckCall.luau | motion.stuck, stuckCall |
| Held in the player's arms | held-cat-carry.mp4, carry-pose-turntable.mp4 | shared/HeldCat.luau, Effects/Avatar.luau | motion.held, carryPose |
| Balloon Cat bob | balloon-cat-bob.mp4 | Effects/Cats.luau | motion.float |
| Bellhop Cat bell, cap tip and bow | none | Effects/Bellhop.luau | bellhop |
| Hiss hop and startled spring on a missed catch | none | Effects/CatchReact.luau | catchReact |
| Being petted | none | Effects/PetCat.luau | petCat |
| Waiting cat | none | Effects/WaitingCat.luau | waitingCat |
| Lucky Cat | none | Effects/LuckyCat.luau | luckyCat |
| Christmas cats | none | Effects/ChristmasCats.luau | christmasCats |
| Companion unlock scene (trots in, then loafs) | none | Effects/CompanionUnlockCut.luau, Controllers/CompanionSceneController.luau | companionCut |

`Effects/Logic.luau` holds the shared math behind all of them. `Effects/README.md` describes every effect in the game.

## About the videos

- companion-walk.mp4, cafe-walk-with-tray.mp4 and held-cat-carry.mp4 are cut from the game page video, recorded Nov 19.
- The other videos are Motion-FX test renders from early November. The motion is the same today, but some cats may wear older models or outfits.
