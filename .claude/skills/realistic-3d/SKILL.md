---
name: "realistic-3d"
description: "Build realistic 3D scenes with human people, period clothes, streets and natural movement for Ajiv's Shorts, free and fully scripted (Blender, MPFB people, Poly Haven materials, rendered on GitHub). Not used at the moment: since 2026-12-26 both channels use the simple look. Use only when Ajiv asks for a realistic video."
---

# Realistic 3D

Status 2026-12-25: chosen by Ajiv for every new 10,000 Futures video. Never for US vs Europe. Work order: `lab3d/GUIDE_10KF.md`, section REALISTIC LOOK. The section "Whole video" at the end is the newest.

## Where it runs
- The people and materials are downloaded on the GitHub runner only (lab3d/real/setup.sh). This session's shell cannot reach those sites. Never commit downloaded files.
- Stills: a job in jobs/ like jobs/real-t2-r1.sh (setup, scene script, still.py with a few frames at 50 %, 32 samples). About 5 minutes. Pictures land in kit/real_test.
- Moving clip: lab3d/real/jobs/<id>.txt with one line "<script>.py <frames>" starts .github/workflows/real3d.yml on 18 machines. Result: Release <id>/final.mp4 (silent) and lab3d/real/jobs/<id>.status and .jpg.
- Measured: about 2 minutes per picture at 75 % size, 40 samples. 46 seconds = 1,104 pictures = 2 to 2.5 hours.

## Building blocks (lab3d/real)
- people.py: human(name, gender, age, weight, muscle, height, skin, clothes, hair). Only adults have been tested.
- walk.py: walk() without sliding feet (arms swing, push or carry), stand() with small movements. Running, grabbing, throwing and turning still have to be made.
- ph.py: tex() materials, sky(), model() objects from Poly Haven.
- street.py: the Berlin 1923 example (houses, lamps, cart, notes, haze, camera).

## Licences
- Use only the CC0 packs listed in setup.sh. Packs named cc-by need a credit in the caption.
- Good for the 1920s: toigo suits, wool pants, fisherman sweater, newsboy cap, fedora, cloche hat, flapper dress. Not usable: shirts with logos, modern shoes, the political cap, fantasy boots.

## Rules learned
- Give every person clothes, hair and skin on purpose; picking by keyword produced a man in shorts.
- Cameras: close-ups of hands, faces and objects, then wide. One long shot from far away feels empty.
- Something big happens in every shot: run, drop, grab, turn round.
- Faces need an expression and a direction to look; without it they stare.
- Colour: one warm light against the cool street. Grey fog everywhere looks dull.
- Money must read as money: printed notes on top, bands, loose notes. No copy of a real note.
- Close the end of a street with a building or fog, never with a bare wall.
- Look at stills before every clip. Judge walking in the moving clip, not in stills.

## Second test: thief.py (real-thief-c1, 8 s, five shots), much better; copy its methods
- berlin.py = the shared street; act.py = Actor: pose(), run(), grip() (hands follow an object), curl() for fingers, tr() for soft timing, cutkeys() so that nothing smears over a cut.
- Faces: expr() with the face targets of MPFB; animate one of them (mouth_corner_puller) for a grin. Load them before the clothes.
- Falling money: real physics from the moving suitcase, then baked to keys.
- MPFB deletes unused materials: give every material a fake user before adding people. Caps have no material of their own: use cap(). Suits need under() to hide the skin.
- Light: low warm sun at the end of the street, wet stones, one soft warm lamp on the actor.
- Keep the upper third of the first shot free: the headline must not cover the face (it did in this test).
- Still to improve: walkers move a little stiffly, the woman's suit is too purple, suit arms stand off the body.
- Cost of these 8 seconds: about 35 minutes of building with four rounds of stills, 35 minutes of rendering.

## Whole video (first one: story 11, 2026-12-25)
- One scene file per part in `lab3d/real/` (thief, factory, cafe, oldman, town, end); shared: base.py, crew.py, room.py (rooms, cups, tables, bread, sitting, `point`, `grey` hair), act.py (hands follow an empty with `grip`/`hold`: always key 0 in shots where they must not follow).
- Test pictures: `try.sh` (several at once are fine). Full clip: `clip.sh <id> "<scene.py> <frames>"` (about 35 min each, clips queue). Join + captions: see `jobs/10k-11-r2.sh` (it makes the ignored anchors.json itself).
- Look for: objects that float beside a hand (move the person closer, arms reach about 0.5 m), stacks that do not touch, clothes shining through a hem (`tuck`), faces hidden by caps or fringes, planes that must face the camera, upper third free in the first shot for the headline.
- Download the published file completely and compare its size before posting.

## Ready people who speak (2026-12-30)
First choice for modern people: lab3d/real/rbox.py (115 people, movements, mouth shapes), see lab3d/GUIDE.md, section PEOPLE WHO SPEAK. MPFB stays the choice for Indian and historical figures. Skin lesson: a colour multiplied into every skin map turns red or orange; use the skin map as it is or change it once.
