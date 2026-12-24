# Daily 3D Short: how one episode is made (since 2026-12-24)

One story a day, rendered in Blender. `lab3d/ep/01_box_springs/` is the reference episode: open its scene.py and spec.json before you start, and match or beat its look.

## Files of an episode: lab3d/ep/<NN>_<slug>/
- `script.txt` spoken words, copied exactly from the Drive document. `voice.mp3` from Drive. Never re-voice, cut or speed up the voice.
- `words.json` = {"dur":..,"words":[{"w","s","e"}]}: entry "<NN>" of `word_timings.json` in the Drive folder.
- `scene.py` starts with the same three lines as episode 01, then `from kit3d import *`. Ends with `shots(...)` and `finish(END, labels)`. END = voice length + 0.2 to 0.6 s.
- `spec.json` title, `hot` words (yellow in the captions), `labels` [key, text, start, end, yellow 0/1], `sfx` [name, second, volume].

- Paper look, REQUIRED in every video of both channels (Ajiv, 2026-12-24: "apply this new format on each and every video including the 10 futures"; without it the render ends as FAIL; example: spec.json of episode 01), added after the render: `head` = two short lines, together at most about 32 letters, the surprise in plain words (the same as the post title); `head_end` = the end of the first sentence, 2 to 3 s; `where` = [[second, "us" | "de" | ""], ...], the country in the picture, changed exactly at the cut ("" when it is open). The country tag, the headline and the yellow labels are drawn from that. Keep the upper 30% of the first shot free of anything that must be seen. `STILLS=1,66,430 python3 lab3d/comp3d.py <ep> <frames> <outfolder>` shows single pictures with everything on them.

## Work order
1. Print the sentences with their start and end times. Write a shot list first: one shot per idea, 2 to 4.5 s each, 9 to 14 shots.
2. Model the objects, then the action, then the camera. Everything is timed in seconds of the voice.
3. `python3 scene.py` must print `SCENE ok`. Then small stills locally: `PCT=45 SAMPLES=10 python3 ../../render3d.py 0 1 1,13,61,...` (about 5 s each, two or more per shot, frame = second x 24 + 1), montage them, LOOK at them with Read and fix. Expect 3 to 5 rounds.
4. Save the episode (`state.py save`, below) as soon as the scene works, and again when it is final. Then start the render: write `lab3d/jobs/3d-<NN>-r1.txt` (one line: the folder name), `state.py set <NN> <run> RENDERING job=3d-<NN>-r1`, `state.py save "render 3d-<NN>-r1" lab3d/ep/<folder> lab3d/jobs/3d-<NN>-r1.txt`, then `bash lab3d/wait3d.sh 3d-<NN>-r1` (repeat on exit 3; about 40 min).
5. Read `result=`: PASS = go on. FAIL = the episode has a fault: fix it, new id -r2, -r3 (three FAILs = give up). UNKNOWN (also wait3d exit 4 or 5) = GitHub or a machine had a problem: the episode is not to blame and it does not count as one of the three; if a video link is printed, use it, otherwise start the same episode once more with a new id, at most twice.
6. Look at `lab3d/jobs/<id>.jpg` (one picture per second) and `lab3d/jobs/<id>-motion.jpg` (flagged moments, then two pictures before and after every cut). Every "LOOK AT" moment is either meant that way or gets fixed: things must slide, drop or grow into view, never pop in or vanish inside a shot. (Episode 01 had such a pop at 15.6 s: `visible()` began before the object had moved out of the picture.)

## Saving and recovery (lab3d/state.py)
- The queue line is the memory of the run. Set the new stage right after each step, not at the end: an interrupted run is continued from that line the next day.
- Never `git add -A`: save with `state.py save "<message>" <the paths of this episode>`; queue, guide and logs are always included. If it reports SAVE CLASH or PUSH FAILED, solve that first; never publish while the last save is not on GitHub.
- "Failed" and "unknown" are different. Failed = there is a clear error. Unknown = no answer, a timeout, or an answer that doesn't say. After an unknown result look first (render status, post status), never repeat blindly.

## Look rules
- Something big moves in the first 0.3 s, and the first picture already shows the subject. No empty opening, no logo, no title card.
- The object of the sentence fills at least half of the picture's width. Come close (lens 31.5, 2 to 3.5 m from a bed-sized object; use smaller distances for small objects). Captions sit at three quarters of the height. The floor below them is often a third of the picture and empty: aim the camera lower or come closer, so that the object reaches down to the captions.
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
- AI label ON everywhere (Ajiv's rule of 2026-10-30, "Mark AI EVERYWHERE"): the YOUTUBE destination of vidiq_social_post_draft_create always gets containsSyntheticMedia true (also when an existing draft is updated before publishing); Instagram isAiGenerated true; the caption keeps its "🤖 AI-generated video" line. Metricool and vidIQ have no AI switch for Facebook: only Ajiv can set it there by hand, so never report the Facebook label as done.
- vidiq_social_post_list does not show unpublished drafts and does not show the planned time of a published post. The post id in the queue line is the only way back to a draft: write it down at once. Which slots are taken is decided by the queue, not by that list.
- One story = one post id. Calling vidiq_social_post_publish again with the same postId and revision is safe by vidIQ's own description (a destination that already started is returned as it is). A second draft or a second upload for the same story is what makes a double post.
- After publishing, status "completed" with a postUrl counts as scheduled, although scheduledFor is null: vidIQ has uploaded the video and YouTube keeps it private until the slot. Never wait for the word "scheduled".
- The planned time (seen twice on 2026-12-24): only the answer of draft_create or draft_update shows scheduledFor; vidiq_social_post_draft_get and post_status can show null although the time is there. So: send vidiq_social_post_draft_update with the postId and publishAt = SLOT as the last step, read scheduledFor in THAT answer (it must be the slot, at least 30 minutes ahead), and publish at once with the revision of THAT answer. The revision contains the time: if the time were lost, vidIQ would refuse. Afterwards vidiq_user_videos (this channel, private, limit 5; 5 credits, claim the free daily credits first if needed) must show scheduledPublishAt = the slot in UTC. If the video is public or has no time: vidiq_update_video privacyStatus private at once, set the line to HELD and tell Ajiv.

## Instagram + Facebook (Ajiv, 2026-12-24; last slot 2027-01-23)
Only for videos that are SCHEDULED on YouTube. `python3 lab3d/state.py meta` lists what is still missing. For each DUE line: look in Metricool (getScheduledPosts, brand 7740729, that day) first; if a post is there already, only save its id; otherwise create ONE post for that slot, then `python3 lab3d/state.py meta NN <id>`. A problem here never stops or delays YouTube.
