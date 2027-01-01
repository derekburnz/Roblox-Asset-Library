# Store page video, final cut, version 2 (issue 1798)

**File:** clean-a-cat-page-video-77bec4d.mp4
- 24.1 s, 1920x1080, 16:9, 30 fps, H.264, with AAC sound, 10.3 MB.
- Recorded by Sync-Agent on the launch build (main at 77bec4d) with a fresh test save.
- Version 2 follows Derek's notes from 2026-12-08: no mouse cursor, better music, a stronger score card moment and a less dull ending.

| Time | Shot |
|---|---|
| 0 to 2.3 s | Close on muddy Maple being scrubbed clean, sped up |
| 2.3 to 4.2 s | A customer walks in with a crate |
| 4.2 to 7.9 s | Brush with sparkles |
| 7.9 to 10.3 s | The bow goes on, "Too cute!" |
| 10.3 to 10.8 s | Photo bubble wipe |
| 10.8 to 13.6 s | The 5 of 5 star card punches in on the music's big hit |
| 13.6 to 18.75 s | Four more cats, close up, muddy to clean |
| 18.75 to 19.7 s | The counter with customers waiting |
| 19.7 to 24.1 s | Two cats with bows, "Too cute!", the last one held with a slow push in on the final hit, then a fade |

**Music: "Bubble Pop."**
- New for this video, 128 BPM, cut on the beat.
- Made only from the game's own synth instruments (`video-tools/page-video/trailer_music.py`), so it is ours.
- No lyrics and no voice.
- The band stops and hits on the score card, a snare roll leads into the end, and two big hits finish it.
- The WAV is saved here as music-bubble-pop.wav.

**Clean up (all of it is camera and edit work; no game graphics were added or changed):**
- Studio's mouse arrow, which sits over the game's yellow hand, is found in every frame and painted out from the pixels around it (`nopointer.py`).
- Studio's red click rings are painted out the same way (`noring.py`).
- The HUD is out of frame in the walk-in, counter and card shots: those are zoomed in, with a small blur on the goal box edge above the card. The bath shots are zoomed in on the cat.

**No added text and no logo.** The words on screen are the game's own UI.

**Limits:**
- The takes were captured at 1504x800, and the zoomed shots are 2x, so it is soft up close.
- Where a click ring sat on the cat, a faint ghost of it can show for one frame.

**Next:** Review-QA checks it. Then Derek watches it and uploads it under the group. Nothing has been uploaded.
