# Thumbnails and icons

The store icon, the thumbnails, the ad pictures and the group art of Clean a Cat, round by round. Every picture is the game's own: drawn from its models in Blender, or made with Google Flow from the game's own cats where the name ends in `-flow`. Tag: Reference, lessons Generic.

| Folder | What |
|---|---|
| [store-page-uploads/](store-page-uploads/README.md) | The set that went on the store page, sorted by Roblox slot with the upload order: icon, 8 detail page pictures, 4 Home thumbnails, the event picture, the first update picture. `GATE-STATUS.txt` is the image gate's result |
| [home-thumbnails/picked-2026-12-09/](home-thumbnails/picked-2026-12-09/README.md) | The Home thumbnail round of Dec 9: the picks and the sheets that judge them at real Home size |
| [home-thumbnails/ads-2026-12-24/](home-thumbnails/ads-2026-12-24/README.md) | The ad test of Dec 24 as small JPGs with its gate sheet |
| [ads-2026-12-24-full-set/](ads-2026-12-24-full-set/) | The same ad test at full size: `CATS/`, `SPA/`, `STYLE/` and `all-12-ads.jpg` |
| [store/](store/) | The first picked set (Nov 26), the store description of Dec 8 and Dec 10, and the social profile picture |
| [history/](history/) | Older rounds with their before and after sheets: Nov 26, Nov 27 (with image gate sheets), Nov 28, Nov 29, the second set and the final icon and thumbnails |
| [group-and-social/](group-and-social/) | The group's icon and banner options from two rounds with a review sheet, and the social profile picture. `model/source/` has the two scripts that drew the group art and `Fredoka-OFL.txt`, the font's license (the font file itself is not here) |
| [event-picture/](event-picture/) | The winter event picture at full size |

## The scripts that drew them
In [../models/blender-generators/](../models/blender-generators/README.md): `store_art.py` and `store_compose.py` (renders and layouts), `thumb_round.py` (a round of Home thumbnails with judge sheets), `ad_round.py` and `ad_style.py` (ad pictures), `store_page.py`, `event_picture.py`, `hud_icons.py`. They run after an unpack, like the model build.

## The lessons
- How a picture is judged before upload (full size, 150 px, 48 px, 24 px, black and white, bottom tenth covered): [the image gate](../guides/library/areas/review-qa/image-gate.md).
- Traps when drawing pictures from models: [drawn pictures](../guides/library/areas/model/traps/drawn-pictures.md).
- Home recommendations, ad basics, tests and store copy: [the growth playbooks](../guides/library/areas/growth/playbooks/README.md).
- The ad test plan and how to read it: [ad-test-2026-12-24.md](../guides/docs/growth/ad-test-2026-12-24.md). The numbers were kept out of the repo on purpose.
- What Derek wants from store art: [the vault's game and store page](../../vault/preferences/game-and-store.md).

The first pack's `thumbnails-and-icons/` at the top level has `RESULTS.md`, the read of what worked for Catch a Cat Cafe.
