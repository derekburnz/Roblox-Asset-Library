# Page video r14 (2026-12-16), 26.9 s (r13 was 29.7 s)

Derek 2026-12-16: speed everything up 1.2x except the bow and camera scene, the cat hotel and the outro. Then line the
music up with the camera shot and the outro, and add gentle sound effects.

Build: tools/video/page-video/title/build_r14.sh (picture), then finish_r14.sh (song, effects, mix, title, numbers).

| Scene | Take | Source s | Speed (r13) | Frames |
|---|---|---|---|---|
| 1 door | takes-2026-12-14/s1_counter_r12 | 1.12 to 3.22 | 1.92 (1.6) | 0 to 32 |
| 1 counter | takes-2026-12-14/s1b_counter_r14 | 0.3 to 4.0 | 1.56 (1.3) | 33 to 103 |
| 2 scrub, shake | takes-2026-12-14/s23_wash_bow_photo_r12 | 0 to 5.72, 5.9 to 7.0 | 1.92 (1.6) | 104 to 209 |
| 3 bow | same take | 7.0 to 11.2 | 5 (same) | 210 to 234 |
| 3 camera | takes-2026-12-14/s3_camera_r14 | 0 to 0.1, 1.15 to 2.95 at 2x, 2.95 to 4.0 | same | 235 to 295 |
| 4 hotel | takes-2026-12-13-r8/s4_hotel_r9 | 3.0 to 10.2 | 1.9 (same) | 296 to 409 |
| 5 looks | takes-2026-12-14/s5_looks_in_r12 | 0 to 5.35 | 1.2 (1) | 410 to 543 |
| 6 cat swap | takes-2026-12-14/s7_swap_r12 | 0 to 4.5 | 1.56 (1.3) | 544 to 630 |
| 7 outro | takes-2026-12-13/s12_tree_r8 | 2.1 to 6.0 + 1.98 s hold | 1 (same) | 631 to 806 |

The bow drag now carries the number 3 on the numbered copy (it was 2), since Derek calls bow and camera one scene.

Music: Snow Bells retimed (tools/video/page-video/snow_bells_r14.py), 122.93 BPM so seven bars sit between the two
hits. Flash hit at 9.167 s (first bright frame 275). Title hit at 22.833 s (last letter lands on frame 685); a bell
plays as each letter lands. In r13 the title hit was about 0.33 s late. Checked on the finished mp4: both hits within
1 ms of the frame. The hotel is a softer music box passage; a small bell marks each look change.

Sound effects (tools/video/page-video/sfx_r14.py), all the game's own files, about 9 LU under the music:
door chime (frame 5), crate thud (53), meow (70), sponge loop with small pops (107 to 183), fur shake and step chime
(184, 187), bow pop (210), bow tie (232), camera pop in (238), shutter on the flash (275), two purrs in the hotel
(300, 354), a soft pop on each look change (436, 464, 489, 518) and on each cat swap (555 to 620).

Mix: tools/video/page-video/mix_r14.py. Final sound -15.8 LUFS, true peak -1.6 dB. Not listened to by ear (cloud
thread): levels and timing are measured only.
