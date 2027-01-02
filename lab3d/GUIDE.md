# Daily 3D Short: how one episode is made (since 2026-12-24)

**HOOK AND STORY RULE, FIRST OF ALL (Ajiv, 2026-12-30: "This is the most important part"): read `kit/HOOK_STORY.md` completely before any script, scene or opening picture, and fill `hook.json` in the episode folder. It wins over every older hook or opening rule in this file. `state.py set .. RENDERING` and the render itself refuse a video without a passed card (`python3 kit/hook_gate.py <folder>`). Waiting stories: points and first picture are in `kit/hook_openings.md`.**


One story a day, rendered in Blender. `lab3d/ep/01_box_springs/` is the reference episode: open its scene.py and spec.json before you start, and match or beat its look.
BEST VIDEO SO FAR and the model for all new US vs Europe videos: `lab3d/ep/07_invisible_hydrant/` (Ajiv, 2026-12-25: "The fire hydrant is the best video till yet. Keep this format for further new videos"). Read its scene.py, spec.json and script.txt too, and follow its way of telling, its pace and its look. The US vs Europe format stays exactly as it is: never use the realistic look (`lab3d/real/`) on this channel.
Weekly learnings (2026-12-26, details at the top of kit/FORMAT.md, S-WEEK 2026-12-26): new stories = one visible object that hides or does something unexpected, no paperwork/contract/fee topics; one sequel per hit (>= 5x median); post title = object + impossible claim, max 6 words before " | US vs EU #NN". The opening test below is not affected.

## EUROPE IS NOT ONLY GERMANY (Ajiv, 2026-12-27: "Its biased as if only Germany is whole europe")
- At least every second video shows a European country other than Germany. New scripts follow the same rule.
- Texts about the channel say "Europe", not "Germany". A German story says "Germany" in caption and headline, never "Europe".
- Fair to both sides: no line in which America is only the loser. If the voice of an older story leans (11 power lines, 23 sink machine), the caption adds one true good thing about the American way, with a source.

## OPENING TEST, 6 videos (Ajiv, 2026-12-25: "Yes compare")
Question: do more people stay when the first picture shows the American and the German object next to each other? Why: 25 of 33 older videos ended at 1,000 to 1,800 views; the only breakout (13.5K) kept about 69% after the swipe, the usual video 48%. A high average watched alone did not help.
- ENDED 2026-12-30: the opening test below is over. Side by side (12) lost 29 % within 3 s, one object 19 to 25 %. Stories 14, 20, 10 and 17 use ONE object, see kit/hook_openings.md. The queue order was sorted by hook points on 2026-12-30.
- SIDE (side-by-side opening): stories 12, 14, 20. ONE (normal opening with one subject, as in the look rules): stories 04, 10, 17. The queue order alternates them; do not change it before all six are out. (Pause of three days: Ajiv put 35, 36 and 37 on 27, 28 and 29 December; the five test stories left follow from 30 December in the same order.) If one of them ends as HELD or FAILED, go on without it and say so in the result.
- SIDE means, from the first frame to the end of the first sentence: one shot, one camera, both objects at the same height and the same distance, American left and German right, each about 40% of the picture's width, a clear split in wall or floor colour; `where` starts with [0,"both"] (draws both country tags) and switches to "us" or "de" at the first cut. The difference must be clear in one second without sound. One of the two moves within 0.3 s. At most one short label per side, only with words or numbers from the Drive document.
  12: American outlet and German outlet ("120 volts" / "230 volts"). 14: American toilet, bowl full of water, and German toilet with little water; the water starts to move. 20: American window with the blinds inside and German window with the shutter outside, rolling down.
- ONE videos must not show both countries in the first shot. Everything else stays the same in all six: headline, voice, length, captions, kind of sound, posting time. Change nothing else on purpose.
- Log: add `open=side` or `open=one` to `state.py done` for these six.
- Winner rule, fixed before the test: stayed % = engagedViews / views (vidiq_channel_analytics, dimension video, 5 credits, one call for all six). SIDE becomes the normal opening for stories that really have both sides if its median stayed % is at least 5 points above ONE and its median average % viewed is not more than 5 points lower. Otherwise nothing changes. Three against three is a direction, not proof; say that.
- Result: the first daily run on or after 2027-01-11 (moved from 01-07, because 38, 40, 41 and 45 stand between the test stories since 2026-12-27; they do not count for the test) (when all six have been public for 3 days or more) makes that call, writes a table (story, opening, views, stayed %, average % viewed, likes, shares) and the verdict here in place of this line, one line "OPENING TEST RESULT: ..." in kit/builder_runlog.md, and tells Ajiv the result in simple words at the top of its report. If the numbers are not there yet, try again the next day.

## THE FIRST THREE SECONDS: rule from our own numbers (2026-12-26), for every new US vs Europe video
Fire hydrant (07) on Instagram, 6 hours after posting: 59,954 views, 83 shares, only 18.4 % left within 3 s. Middle of 22 earlier reels: 35 %. Openings about ordinary objects 25 to 36 %, openings with prices and salaries 33 to 60 %. YouTube says the same: people stayed at 54 to 69 % for home, laundry, windows, trains, sinks, kettles, but 34 to 40 % for bathroom fees, lay-offs, internet contracts. So:
1. FIRST PICTURE = the object of the story, big in the middle under the headline, bright daylight, plain background, already moving. No empty street, no person thinking, no logo.
2. The object itself DOES the impossible thing, and it is finished by 3 s, in one shot without a cut (07: the hydrant sinks into the ground and the lid slides over it).
3. First spoken sentence: the object in the first words, then the impossible claim, at most about 11 words. No date, no "imagine", no question first.
4. Headline = the same claim in two short lines, so that it works without sound.
5. Check before the render: four small stills at 0, 1, 2 and 3 s, without captions and sound. Would a stranger say "wait, what?"? If not, change the shot. Never re-voice an existing recording for this: with the Drive stories only the picture and the headline follow this rule.
Exception: stories of the OPENING TEST keep their planned opening.

## Stories 35 and up: material is in this project, NOT in Google Drive (Ajiv, 2026-12-26: new scripts "better or equal to the fire hydrant")
For these numbers this section replaces step 3 of the task: take script.txt, voice.mp3 and words.json from `kit/v3d/<NN>_<slug>/` (for 35, 36 and 37 they are already in `lab3d/ep/<NN>_<slug>/` too, in the right form; tested on 2026-12-26 with comp3d.py: words matched 0.98 to 0.99, headline and labels fit). `facts.md` there takes the place of the Drive document: every claim, link and the sentences the caption must have. `storyboard.md` is the picture plan: follow it shot by shot; you may improve a shot, but keep the first picture, the BIG MOMENT and every action. The country tag exists only for "us" and "de": elsewhere leave `where` empty and use the place label. Never re-voice. For 38 to 45 storyboard.md holds only the anchors and the last picture: write the shot list with seconds yourself first; their special words are spoken "bo-TEE-ho", "VROTS-wahf", "FAH-loon", captions keep the normal spelling. Their caption must have the MUST lines of facts.md. The bar for all of them is the fire hydrant (07): more movement than there, one idea per shot, no still pictures.

## Files of an episode: lab3d/ep/<NN>_<slug>/
- `script.txt` spoken words, copied exactly from the Drive document. `voice.mp3` from Drive. Never re-voice, cut or speed up the voice.
- `words.json` = {"dur":..,"words":[{"w","s","e"}]}: entry "<NN>" of `word_timings.json` in the Drive folder.
- `scene.py` starts with the same three lines as episode 01, then `from kit3d import *`. Ends with `shots(...)` and `finish(END, labels)`. END = voice length + 0.2 to 0.6 s.
- `spec.json` title, `hot` words (yellow in the captions), `labels` [key, text, start, end, yellow 0/1], `beds` and `sfx` (see SOUND below).

- Paper look, REQUIRED in every video of both channels (Ajiv, 2026-12-24: "apply this new format on each and every video including the 10 futures"; without it the render ends as FAIL; example: spec.json of episode 01), added after the render: `head` = two short lines, together at most about 32 letters, the surprise in plain words (the same as the post title); `head_end` = the end of the first sentence, 2 to 3 s; `where` = [[second, "us" | "de" | "both" | ""], ...], the country in the picture, changed exactly at the cut ("both" for a side-by-side picture, "" when it is open). The country tag, the headline and the yellow labels are drawn from that. Keep the upper 30% of the first shot free of anything that must be seen. `STILLS=1,66,430 python3 lab3d/comp3d.py <ep> <frames> <outfolder>` shows single pictures with everything on them.

## PEOPLE WHO SPEAK, REAL EARTH, CLOUD DIVE (since 2026-12-30, Ajiv: "Fix this", "Find any already existing repos or animated characters which can be used")
Tested on 2026-12-30. Optional tools: use them when the story needs them, never only because they exist. They do not replace the simple look of the daily Shorts; a whole video with these people needs Ajiv's yes first.
- `lab3d/earth3d.py` (needs only bpy, works in every scene.py): `earth(...)` real Earth from NASA pictures with sea, clouds, air, night lights; `.turn`, `.route` (glowing line), `.pin`; `cloud_dive(t)` = flight through clouds, put the cut exactly at t. Example: kit/earth_test/scene.py. In the caption: "Earth pictures: NASA Earth Observatory".
- `lab3d/real/rbox.py`: 115 ready people (men, women, children, office, police, fire, medical, cook, builder, pilot) of Microsoft Rocketbox, MIT licence, 176 face shapes, 417 body movements (talk, listen, phone, walk, sit, wait, laugh, shrug ..; names in lab3d/real/rocketbox_files.txt). `p=rbox("Adults/Male_Adult_12"); p.play("m_gestic_talk_neutral_01"); p.say(words); p.blink(end); p.face(t,{..}); p.smile(t,v)`. Example: lab3d/real/rbox_talk.py. In the caption: "Characters: Microsoft Rocketbox (MIT)". No Indian clothes. Look at badges, flags and logos on the clothes before use and never show a real company or police force. Only in the realistic workflow (real3d), about 26 s per picture and machine.
- `lab3d/real/talk.py`: mouth shapes from words.json for English, German and Hindi, also for MPFB people (packs visemes02 and faceunits01).

## SOUND since 2026-12-26: only the real sounds of the picture, no music
Ajiv: "Turn of the clap sound and bg music in the future videos instead use realistic scenarios matching sound effects keep every second sync in mind". Valid for every new video of both channels. This replaces every older line about music, music_vol, sfx_vol, whoosh, impact, ding, tick, riser and cash, also in the task texts. The caption no longer says "Music AI-generated"; its AI line ends "... Voice AI-generated (ElevenLabs). Sound effects: mostly real recordings."
- `python3 lab3d/sound3d.py list` shows all names (116 single sounds, about 45 long ones; real recordings, CC0, free). Never ElevenLabs or another paid tool for sounds.
- THE PLACE: spec.json `"beds": [[0,"street",1],[12.4,"warehouse",1],...]`. One from second 0, a new one exactly at every cut to another place. Ask: what would a microphone hear here? Inside = room or warehouse, never silence. Same place = same bed, also after a cut back.
- THE ACTIONS: `snd("wood_heavy",T,1)` in scene.py, right beside the movement and with the SAME time variable, so that picture and sound can't drift apart (`"sfx"` in spec.json works too). The given second is the contact: the foot on the floor, the lid on the barrel, the drop in the water. `walk(...,step="step_wood",seen=(from,to))` makes the footsteps by itself. Long actions: `snd("pour",19.3,.8,dur=2.2)`, as long as you see them, not longer.
- EVERY SECOND: go through the video second by second. What moves? What does it touch? What is it made of? How big and how near is it? Big and heavy = lower: pitch .4 to .7. Small or far away = quieter, volume .3 to .5. The big moment of the story = 1.5 and nothing else at that moment.
- Only what you see, or what is certainly just outside of the picture (a seagull at the sea). No sound for a cut, a headline, a label, a number or the camera. If a thing can't be heard in real life (a sign, a number), it stays silent.
- The voice stays clearly in front: the mixer makes places and actions quieter while somebody speaks. Never more than three sounds at the same moment.
- CHECK (all in the log and in lab3d/jobs/<id>-sound.jpg): the machine stops before the render when a name is wrong, a place is missing or an artificial sound is used. After the render look at <id>-sound.jpg with Read: one picture per second with its sounds. Every sound must belong to what you see in that picture, at the moment it happens; every visible hit, step, splash and door must have one. The log line SOUND names the seconds in which only the background can be heard: more than 2 s are only right if really nothing happens there.
- NEW SINCE 2026-12-31 (Ajiv: "Use these 3 github repos in the pipeline for sound effects"): Openverse finds real CC0 recordings, earshot listens and picks the one that fits, the hearing model of Clipwing real-sfx says which sound the voice drowns.
  - A sound is missing in `sound3d.py list`? Never take a wrong one. Write `lab3d/sounds/wish_<story>.txt` (`name | hit or run | search words | what it must sound like`), then a job with the one line `bash ~/kit/sfx_job.sh lab3d/sounds/wish_<story>.txt` (about 10 minutes, before the 3D render; only the first 8 names are searched in Openverse because of its limit, the others are made by earshot; the same list again on another day replaces the made ones by recordings). Afterwards `git pull`: the names are in the list, author and licence in lab3d/sounds/extra.json. NOTHING in the table = leave the sound out.
  - Read "note" and "title" of a sound in extra.json before you use it: a recording with voices or announcements belongs to its country.
  - The log line AUDIBLE names sounds under "HARD TO HEAR": correct the ones that matter for the story (volume, or 0.1 to 0.3 s into a pause when the picture allows it); footsteps in the background may stay quiet. A hint, not an error.
  - Still valid: no whoosh, no riser, no ding, no music, also when these repos offer them. "made" in extra.json = made by earshot, only for things without a good recording.
- To change only the sound: correct spec.json, then a job `bash ~/kit/recomp3d.sh <run id> <episode folder>` (3 minutes, no new render). Sounds written with snd() are in anchors.json of the old render, so for that kind use a new render or move them to spec.json first.

## MAPS (Ajiv, 2026-12-29: "Great suggestion implement it from next rendering"), all channels
Tool: `from map3d import *` (lab3d/map3d.py, read its first lines): turning globe, 3D map of Europe, the USA (with states), the world or any place; countries rise and light up, pins, routes, true-size comparison. Free data (Natural Earth, public domain).
- USE ONE when the place itself carries the story: which countries do it which way, where it happened, how far, how big. Not for decoration: most stories need none, and one map per Short is the limit.
- Length 2 to 4 s, on the word that names the place, always with movement (a country rises, a line grows, the globe turns). NEVER the first picture of a Short (the object of the story stays there) and never the last.
- Every coloured country needs a source in facts.md or the Drive document. "Europe does it" is never coloured as all of Europe unless the source says so: colour only the countries the source names. No source, no map.
- Portrait picture: make the map taller than wide (W=4, H=5.8), the camera about 45 degrees above it, the country in the middle, above the captions. Name the place with one paper label: `finish(END,{"IT":m.anchor("ITA")})` and "labels" in spec.json.
- Call `m.done(spans)` last. Sounds come with it (wood on wood). Example with three maps: lab3d/maps/example_scene.py.
- Borders are political. Crimea is shown with Ukraine (as the UN does). Never make a disputed border the subject, never colour Kashmir, Taiwan, Kosovo, Western Sahara or Palestine/Israel as part of a claim.
- Existing stories and their storyboards stay as they are; a map may replace one shot if it fits these rules. The stories of the OPENING TEST keep their opening.

## SCULTA PROPS (Ajiv, 2027-01-01: "Implement it"), for hard objects that open, split or get cut
Tool: `from sculta3d import *` (lab3d/sculta3d.py, read its first lines). Ready models: `lab3d/props/<set>/`, list with `python3 lab3d/sculta3d.py <set>`. Example: `lab3d/ep/test_sculta_props/scene.py`.
- USE IT when the object of the story is hard and exact AND the story shows it cut, opened, split or taken apart: coin, lock, socket, safe, valve, machine, scale. Two parts from one cut always fit together without a gap.
- DO NOT use it for people, animals, gods, cloth, food, plants, rooms and simple boxes: kit3d, lib3d and the other tools stay the first choice. Never rebuild a finished episode for it.
- Look in `lab3d/props/` first. New model: `lab3d/props/<set>/<set>.sculta`, then `bash lab3d/props/build.sh <set>` (one second, needs node), look at the parts, commit BOTH files. The render only reads the .glb; Sculta does not run on GitHub.
- Parts that touch or overlap with the same plane flicker black: cut one from the other (`cut`, `intersect`) or join them (`add`). Round lettering: draw it with `extrude2d`, its `text3d` looks blocky.
- The model is a claim too: parts, layers and material must be in facts.md. No copies of real coins, banknotes, logos or product designs.
- If a prop makes trouble on a daily run, build the object with kit3d and go on: no video waits for Sculta.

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
From 37 (2026-12-28): `split(name, colour left, colour right)` in `lab3d/ep/37_door_two_countries/scene.py` = one material with two countries and a glowing border that slides over every surface (move the empty LINE). A movement must END 0.06 s before a cut (never `t1=cut`), otherwise cut_holds() freezes the whole movement. Two boxes with the same front plane must not overlap (black corners).
Newer and faster (2026-12-26): `from lib3d import *` (lab3d/lib3d.py, both channels): lathe, plate, boxes, paving, figure with eyes, walk, pose, keys, jet (water or syrup), puddle, light, daylight, cut_holds([cuts]) right before finish().
mat, bump, fabric, wood; M[...] materials; box, cyl, curve, rrect, empty, parent, mattress, text3d; puff (cushions, duvets), sheetcloth, collider, settle; room, sidewalls, nightstand(x,material,style), lamp, plant, bedroom_light, area, world; move, place, grow, spin, visible, ease, shots, finish. Curves and extruded profiles (`curve`, from_pydata) cover pipes, bottles (lathe a profile), signs and coils.

## Truth rules
Say and show only what the Drive document says (stories 35 and up: facts.md of the story), with the sources listed there. Neutral to both countries. If a picture would claim something the sources don't (a number, a place, a brand), leave it out.

## Posting notes
- AI label ON everywhere (Ajiv's rule of 2026-10-30, "Mark AI EVERYWHERE"): the YOUTUBE destination of vidiq_social_post_draft_create always gets containsSyntheticMedia true (also when an existing draft is updated before publishing); Instagram isAiGenerated true; the caption keeps its "🤖 AI-generated video" line. Metricool and vidIQ have no AI switch for Facebook: only Ajiv can set it there by hand, so never report the Facebook label as done.
- vidiq_social_post_list does not show unpublished drafts and does not show the planned time of a published post. The post id in the queue line is the only way back to a draft: write it down at once. Which slots are taken is decided by the queue, not by that list.
- One story = one post id. Calling vidiq_social_post_publish again with the same postId and revision is safe by vidIQ's own description (a destination that already started is returned as it is). A second draft or a second upload for the same story is what makes a double post.
- After publishing, status "completed" with a postUrl counts as scheduled, although scheduledFor is null: vidIQ has uploaded the video and YouTube keeps it private until the slot. Never wait for the word "scheduled".
- The planned time (seen twice on 2026-12-24): only the answer of draft_create or draft_update shows scheduledFor; vidiq_social_post_draft_get and post_status can show null although the time is there. So: send vidiq_social_post_draft_update with the postId and publishAt = SLOT as the last step, read scheduledFor in THAT answer (it must be the slot, at least 30 minutes ahead), and publish at once with the revision of THAT answer. The revision contains the time: if the time were lost, vidIQ would refuse. Afterwards vidiq_user_videos (this channel, private, limit 5; 5 credits, claim the free daily credits first if needed) must show scheduledPublishAt = the slot in UTC. If the video is public or has no time: vidiq_update_video privacyStatus private at once, set the line to HELD and tell Ajiv.

## TRANSLATED CAPTIONS (Ajiv, 2027-01-02; wins over every older line, also in the task texts)
The voice never changes, only the text in the picture. The word being spoken is yellow (comp3d.py does this by itself). Before every render: `python3 lab3d/caps.py <episode folder>`; state.py starts no render without a PASS.
- **Hindi videos (mythical_Minds, Shorts and long): captions in ENGLISH.** File `captions_en.txt`. Headline and labels stay Hindi. Ready for stories 03, 05, 06, 08, 09 and the long video of the hunter (not for Ugna Mahadev, GUIDE_LONG.md): copy `captions_en.txt` from kit/v3d/<folder>/ together with script.txt.
- **US vs Europe: two versions of the same render.** YouTube = `final.mp4`, English, as before. Instagram and Facebook = `final_de.mp4`, German captions, headline and labels. Needed in the episode folder: `captions_de.txt`, and in spec.json `"head_de":["ZEILE 1","ZEILE 2"]` and `"labels_de":{"<English label>":"<German label>"}` for every label. The render machine then makes both files; the status file says `GERMAN: PASS <link>`. Example: lab3d/ep/38_leaning_house.
- German letters are smaller than the English ones and in normal spelling, not all capitals (Ajiv: "smaller letter"). Good natural German, "du", real umlauts, no word-for-word translation; check every noun and every claim against facts.md.
- File format, one phrase per line: `words of script.txt | translation`. The left sides together are script.txt, word for word. Cut at commas and full stops, 2 to 8 words per phrase, so that the yellow word stays close to the voice. Names as on the channel (Shiva, Bhishma, Mahadev). Speech in "quotation marks".
- A line `CAPTION FAST` above 6 words a second: shorten the translation.
- Valid from the next render on (Ajiv, 2027-01-02: "from next rendering, leave as is the finished ones"): never change finished or scheduled videos for this.
- Only captions new, pictures stay: `bash ~/kit/recomp3d.sh <run> <folder>`, with `CAPS=de` in front for German.

## TRIAL REELS on Instagram (since 2027-01-02; wins over every older line, also over "instagramData {type REEL, showReelOnFeed true}" in the task texts)
- Every new Instagram Reel: `instagramData {type TRIAL_REEL, isAiGenerated true}`, without showReelOnFeed. Only the Instagram type changes: Facebook stays REEL; YouTube, TikTok, caption and time stay as they are.
- Instagram allows it only for a public account with 200 followers or more: US vs Europe and mythical_Minds yes. 10,000 Futures not yet: normal REEL there until it has 200 followers, otherwise the post fails.
- A trial reel is shown to non-followers only and is not on the profile. The Metricool tool cannot switch on automatic sharing (tested 2027-01-02: shareTrialAutomatically stays false), so followers see it only after the owner taps share in the Instagram app. Never report that it is shared by itself.
- Refused as a trial ("does not meet the trial reel follower requirement" or "maximum number of trial reels"): do not post it as a normal Reel instead, report the exact reason.
- After creating the post read it back: type must be TRIAL_REEL.

## Instagram + Facebook (Ajiv, 2026-12-24; last slot 2027-01-23)
Since 2027-01-03 these two get the GERMAN file: `final_de.mp4`, the link behind `GERMAN: PASS` in lab3d/jobs/<job>.status. Look at 12 pictures of it first (spelling, umlauts, nothing cut off). No German file or GERMAN: FAIL: repair it with recomp3d.sh; if that fails, post the English final.mp4 and say so in the report. The post text stays as in caption.txt. Videos scheduled before this rule (up to story 38) stay as they are.
Only for videos that are SCHEDULED on YouTube. `python3 lab3d/state.py meta` lists what is still missing. For each DUE line: look in Metricool (getScheduledPosts, brand 7740729, that day) first; if a post is there already, only save its id; otherwise create ONE post for that slot, then `python3 lab3d/state.py meta NN <id>`. A problem here never stops or delays YouTube.

## MAP AND SPEAKING PERSON: default in every video where they fit (Ajiv, 2026-12-31: "Should be used on every videos where it fits without saying")
US vs Europe, 10,000 Futures, Dingkunde, long videos; in chat and scheduled. Decide for EVERY new story, while writing the storyboard, and write it into spec.json (`"fit"`, checked by `python3 kit/fit_gate.py <episode folder>`; state.py does not start a render without it). mythical_Minds: no maps with borders, no such people (GUIDE_MM.md).
**Map: YES when** the place carries the story: it names where something happened, a border, a route, a distance, a size, or which countries do it. **NO when** the country is only mentioned.
| What the shot has to show | Tool |
|---|---|
| a real place, a border, a route, from far away down to the town | `sat.py` with lab3d/satmap.py (first choice) |
| a flag lying on its country, an old story as a paper map, countries coloured by numbers | `mapcast.json` (lab3d/satshots.py, first lines) |
| the map as an object in the 3D scene, true-size comparison | lab3d/map3d.py |
| the Earth from space, dive through the clouds | lab3d/earth3d.py |
- sat.py / mapcast.json lie in the episode folder; the render puts them in by itself. Times = seconds of the finished video. Cut on the words; scene.py needs a cut at the same second before and after. 2 to 5 s, one map shot per Short, never the first and never the last picture; section MAPS stays valid (source for every coloured country, no disputed borders).
- The status file of the render shows lines "CAPTION CREDIT": they MUST go into the caption. With osm_area.py also "Borders: © OpenStreetMap contributors".
- Every thing on the map is a claim: in the finished pictures check that each flag stands on its own country and each pin on the right place.
- Our own tool: allowed pictures are NASA, Sentinel-2 cloudless 2016, PDOK (Netherlands), USGS (USA, not tested yet). Never Google Earth, Bing, Esri, Sentinel-2 cloudless 2018 and later. Single houses only in the Netherlands; elsewhere stop at zoom 12. Example: lab3d/maps/example_satmap.py.
- result=UNKNOWN with "map pictures did not load": start the same job again under a new id. Down a second time: take the shot out, use map3d or nothing.
**Speaking person: YES when** a line of the script is something a person says or thinks: a quote, a question to the viewer, a salesman, an official, a customer. 2 to 4 s on exactly these words, waist up. **NO when** nobody speaks, or the object carries the shot better.
- `from speak3d import *` (first lines of lab3d/speak3d.py): 115 people, lips follow words.json. NEVER as a real, named person and never as the "real witness" of a true story: they are examples. Clothes and time must fit (they wear clothes of today: no historical stories). No close-up of the face alone. No logos or badges readable. Not in the first picture as long as we have no numbers that it holds.
- Caption: "Characters: Microsoft Rocketbox (MIT)".
- Working example with both: lab3d/ep/test_map_people.

