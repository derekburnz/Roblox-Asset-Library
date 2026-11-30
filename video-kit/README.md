# Video kit

The kit Growth used for the short story videos (TikTok, Shorts) in Nov 2026: a Roblox style character with swappable faces, the world sets built from our own models, a camera and cut pipeline, and the worked videos.

| Folder | What is in it |
|---|---|
| `rs/PLAYBOOK.md` | Read first. The numbers to hit (words per second, cuts per minute), the script formula and the shot list rules. |
| `rs/rbx/` | Blender scene code: `chars.py` (the blocky character and rig), `sets.py`, `world.py`, `world2.py`, `locs.py` (world sets), `acting.py` (poses and moves), `fx.py`, `story.py` and `v4.py` (shot list to frames), `catbridge.py` (brings in the game's cat models). |
| `rs/assets/faces/` | Face sets (eyes and mouth layers) for the character, with a preview. |
| `rs/assets/tex/` | Textures made by `tools/make_textures*.py`. |
| `rs/tools/` | Render, cut, mix, voice, retempo and contact sheet tools. |
| `rs/music/` | One of our own jukebox tracks (made from code, original). |
| `rs/videos/` | Each finished video's shot list and script, as worked examples. |
| `scr/` | Shell scripts that assemble the final cuts with ffmpeg. |

## Setup
- Needs Blender (or the `bpy` pip module) and ffmpeg.
- `catbridge.py` reads the cat models through `CATCAFE_BLENDER`. Point it at `models/blender-generators/` here, or the game's `assets/cat-cafe/blender`.
- Voice: `tools/eleven.py` reads `ELEVENLABS_API_KEY` from the environment only. No key is in this repo. The voice we picked was Kokoro "adam" pitched up 4 semitones with a wobble; no cloning of real voices.

## Left out on purpose
- `rs/sfx/` sound effects: their licenses are not known, so they are not here. `tools/sfxprep.py` and `tools/mix.py` still expect an `sfx/` folder; fill it with sounds you have the rights to.
- Rendered frames and big video files. Rerun the tools to rebuild them.

Tag: Reskin (swap faces, sets and cats for the next game).
