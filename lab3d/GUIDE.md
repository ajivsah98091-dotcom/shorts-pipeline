# Daily 3D Short: how one episode is made (since 2026-12-24)

One story a day, rendered in Blender. `lab3d/ep/01_box_springs/` is the reference episode: open its scene.py and spec.json before you start, and match or beat its look.

## Files of an episode: lab3d/ep/<NN>_<slug>/
- `script.txt` spoken words, copied exactly from the Drive document. `voice.mp3` from Drive. Never re-voice, cut or speed up the voice.
- `words.json` = {"dur":..,"words":[{"w","s","e"}]}: entry "<NN>" of `word_timings.json` in the Drive folder.
- `scene.py` starts with the same three lines as episode 01, then `from kit3d import *`. Ends with `shots(...)` and `finish(END, labels)`. END = voice length + 0.2 to 0.6 s.
- `spec.json` title, `hot` words (yellow in the captions), `labels` [key, text, start, end, yellow 0/1], `sfx` [name, second, volume].

## Work order
1. Print the sentences with their start and end times. Write a shot list first: one shot per idea, 2 to 4.5 s each, 9 to 14 shots.
2. Model the objects, then the action, then the camera. Everything is timed in seconds of the voice.
3. `python3 scene.py` must print `SCENE ok`. Then small stills locally: `PCT=45 SAMPLES=10 python3 ../../render3d.py 0 1 1,13,61,...` (about 5 s each, two or more per shot, frame = second x 24 + 1), montage them, LOOK at them with Read and fix. Expect 3 to 5 rounds.
4. Commit the episode folder and `lab3d/jobs/3d-<NN>-r1.txt` (one line: the folder name). The job file must be in the newest commit of the push. Then `bash lab3d/wait3d.sh 3d-<NN>-r1` (repeat while it says still rendering; about 40 min).
5. The status must say `rc=0` and `QA3D: PASS`. Look at `lab3d/jobs/3d-<NN>-r1.jpg` (one picture per second). A fix gets a new id: -r2, -r3.

## Look rules
- Something big moves in the first 0.3 s, and the first picture already shows the subject. No empty opening, no logo, no title card.
- The object of the sentence fills at least half of the picture's width. Come close (lens 31.5, 2 to 3.5 m from a bed-sized object; use smaller distances for small objects). Keep subjects out of the lowest quarter: captions sit there.
- Show, don't tell: every sentence has a visible action (open, drop, fold, roll, melt, pop out). Prefer a cutaway or explosion view when the surprise is inside something.
- Hard cut on a new idea, slow push or orbit inside a shot. `shots()` never stands still.
- Real sizes in metres, real materials (`wood`, `fabric`, `mat`, `bump`), rounded edges (`bev`), warm key + cool fill light (`bedroom_light`, `area`). Strong, separate colours for the American set (blue, cream, walnut) and the German set (warm tan or green, light oak).
- People only when the story needs them, as simple, friendly figures seen from behind or far away, or as hands. Never a real person's likeness.
- No logos, brand lettering, mascots or copied product designs: build a neutral object of the same kind. No readable private data.
- `text3d` for one key word at most twice per video. Labels: at most two at the same time, short, never repeating the caption.
- `visible(o, spans)` hides things that belong to another moment (nothing may lie on the floor by accident). `place()` at a cut, `move()` inside a shot, `grow()` to pop in.
- Vary the sets: no two days in a row with the same room, colours or opening move.
- Budget: under about 1,500 objects, no glass-heavy or volumetric scenes; small test stills should stay under 8 s each.

## Kit cheat sheet (kit3d.py)
mat, bump, fabric, wood; M[...] materials; box, cyl, curve, rrect, empty, parent, mattress, text3d; puff (cushions, duvets), sheetcloth, collider, settle; room, sidewalls, nightstand(x,material,style), lamp, plant, bedroom_light, area, world; move, place, grow, spin, visible, ease, shots, finish. Curves and extruded profiles (`curve`, from_pydata) cover pipes, bottles (lathe a profile), signs and coils.

## Truth rules
Say and show only what the Drive document says, with the sources listed there. Neutral to both countries. If a picture would claim something the sources don't (a number, a place, a brand), leave it out.

## Posting notes
- After vidiq_social_post_publish the status is "completed" with scheduledFor null, although the draft had a publish time: vidIQ has uploaded the video, and YouTube keeps it private until the slot (seen with #39 and #44). "completed" plus a postUrl counts as scheduled: do not wait for the word "scheduled" and never publish again.
- Before publishing, the draft must show the slot in scheduledFor. If it shows null there, set publishAt again first: otherwise it goes public at once.
