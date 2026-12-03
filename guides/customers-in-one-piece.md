# Walking NPCs that never come apart

Notes from a deep dive into Catch a Cat Cafe (`derekburnz/Cat-Cafe` at c86b0d3, 2026-11-29) and its library, made on
2026-11-30 because Clean a Cat's customers kept dropping legs and heads apart from their bodies. Cat Cafe's customers
walked, sat and left for weeks with no part ever floating. This page records why, so the next game copies the parts
that matter.

## How Cat Cafe does it

1. **The client owns the customer.** `code/client/Controllers/CustomerController.luau` clones each customer from
   `ReplicatedStorage.Assets` on the client, walks it in, sits it, walks it out and destroys it. The server never
   creates, moves or touches a customer part. The server only owns the facts: the plot's attributes (a rich visit,
   tip piles, the mystery visitor) and the coins. Every client draws its own copy of every nearby cafe's customers.
   Nothing about a customer replicates, so no server write can land on half of a body.
2. **One model, loose anchored parts, no joint Models.** A customer (`models/npcs/`) is a flat Model of anchored
   parts on one pivot at the feet. There are no child Models for the head, arms or legs, so there is no stored
   WorldPivot that can fall out of step with its parts.
3. **One draw writes every part.** `effects/luau-effects/CustomerWalk.luau` takes each part's CFrame in the pivot's
   frame once (`rest`), sorts the parts into body, legs and arms by where they sit (`Logic.customerPiece`: under
   `legTop` and inside `legHalfWidth` is a leg, out past `armFrom` between `armBottom` and `armTop` is an arm), and
   every step lays out all of them from the ground frame with one `Workspace:BulkMoveTo`. A part is never moved
   relative to where it was last frame, only from its rest, so an error can not build up.
4. **The walk moves the ground frame, not the parts.** `code/shared/Mover.luau` steps the model's pivot along the
   floor and hands the frame to the draw hook (`walkTo(..., draw)`). Past the animation radius or in low
   performance mode the hook says no and Mover moves the model whole.
5. **Parts that come and go are picked up.** A dish handed over rides in the customer's hands. `DescendantAdded`
   and `DescendantRemoving` mark the rig dirty and `resync` adds new parts at their current spot round the pivot.
6. **The feet stay put.** `Logic.customerFeet` works the feet back out of the pivot and the last drop, so the body
   never sinks or tilts over many frames, and a whole-model turn (`Mover.face`) keeps the same feet frame.
7. **Seated twins.** Sitting swaps the standing model for its `_Sit` twin on the chair's pivot and back, so no
   pose has to bend a standing rig into a chair.
8. **Clean up.** `model.Destroying:Once(forget)` clears the rig's tables. A rig holds its own model, so a weak table
   alone would never free it (#3918).

## What went wrong in Clean a Cat (2026-11-30)

Clean a Cat's customers mix three owners on one model:

- The server builds each customer (`FigureService`) under the plot, so the model and every part replicate. It also
  turns the carry arm (`armModel:PivotTo`), parents the carrier under the arm, seats and moves the cat and redraws the
  line in place.
- The client walks the whole model (`CustomerWalkController`), poses the joints (`Effects/CustomerMotion`), hides
  waiting customers with `LocalTransparencyModifier`, and on leaving clones the figure, hides the original and walks
  the copy (`Effects/CustomerLeave`).
- The joints are child Models whose stored WorldPivot was read and written every frame until `jointParts` (issue
  1240) changed that to rest frames and `BulkMoveTo`.

When a server write, a replication update or a hide lands on some parts of a body that the client is moving, the
parts split. `jointParts` fixed the pivot drift, but the split owners remain.

## The rule for the next game

- A decorative NPC belongs to one side. If it only shows something, the client builds it from data the server sends
  and the server never holds its parts.
- Build it as one Model of loose parts on one pivot, or as a real Motor6D rig. Never animate child Models through
  their pivots.
- Write every part from its rest offset in one `BulkMoveTo`, never from where it was last frame.
- Hide and show the whole model in one place, and re-hide any part added while hidden.

## Files

| File | What |
|---|---|
| `code/client/Controllers/CustomerController.luau` | Cat Cafe's client-only customers: spawn, walk in, order, sit, leave, rich and mystery visitors |
| `code/shared/Mover.luau` | Steps a model's pivot along the floor with a draw hook (server strays and client customers) |
| `effects/luau-effects/CustomerWalk.luau` | The one-draw walk: rest offsets, leg and arm swing, drop and roll, settle |
| `effects/luau-effects/Logic.luau` | `customerPiece`, `customerFeet`, `customerStep` (and the other effect maths) |
| `effects/luau-effects/Presets.luau` | `Presets.customerWalk`: leg and arm bands, hip and shoulder heights, stride, swing, roll |
| `effects/luau-effects/Pose.luau` | Cat poses with either loose parts or a Motor6D rig (`Transform`, which does not replicate) |
| `models/npcs/` | The customers and their `_Sit` twins as loose part models |
| `code/tests/specs/EffectsCustomerWalk.spec.luau` | The walk's tests |

Logic, Presets and Context were refreshed to Cat Cafe c86b0d3 at the same time; they had moved on since the
2026-11-22 pack.
