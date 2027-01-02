# 10,000 Futures in 3D: true, strange money stories, ONE VIDEO A DAY since 2026-12-27

**HOOK AND STORY RULE, FIRST OF ALL (Ajiv, 2026-12-30: "This is the most important part"): read `kit/HOOK_STORY.md` completely before any script, scene or opening picture, and fill `hook.json` in the episode folder. It wins over every older hook or opening rule in this file. `state.py set .. RENDERING` and the render itself refuse a video without a passed card (`python3 kit/hook_gate.py <folder>`). Waiting stories: points and first picture are in `kit/hook_openings.md`.**


## THREE A WEEK FROM 2027-01-04 (Ajiv, 2026-12-29, "Okay schedule" to this plan)
Until 2027-01-03 one video a day; from Monday 2027-01-04 only Monday, Wednesday, Friday 18:30. The saved time goes into long videos. This wins over every "one a day" below and in task texts; state.py gives only these days. `NONE` on another day is normal: stop quietly.
Why: the four true stories with numbers so far had 1,479 to 3,253 Instagram views (calculations: about 1,376) but only 3 shares and about 2 new followers together.

Building, rendering, saving and recovery: `lab3d/GUIDE.md`. This file has what is different. S = `CH=10kf python3 lab3d/state.py`. Order: `lab3d/queue_10kf.md`. Older rules (realistic look, calculations, two a week) are in `lab3d/archive/` and are not valid.

## SIMPLE LOOK SINCE 2026-12-26 (Ajiv: "Simple look like hydrant can also work here. Just script and hook and storytelling is key here").
- New videos use the simple 3D look of US vs Europe: models are `lab3d/ep/10k_26_syrup_heist` (first of all), `lab3d/ep/07_invisible_hydrant` and `lab3d/ep/35_hydrant_code`. Build, test, render and check exactly as in `lab3d/GUIDE.md`, work order 1 to 6; render job `lab3d/jobs/10k-<NN>-r1.txt`, `bash lab3d/wait3d.sh 10k-<NN>-r1 9`. No clip.sh, no try.sh, no lab3d/real.
- It must still be clearly this channel: no country tags, no `where`, the money of the story always gold #FFD166, own headline.
- The time goes into the opening and the story, not into skin and cloth: first picture = the object doing the impossible thing, finished by 3 s; every sentence one visible action; the last picture is the first one, seen differently.
- Storyboards of 12 to 15 stay the shot list (their light and "animals not possible" notes were for the realistic look; simple animals are fine).
- ONE A DAY, 18:30 Berlin, from 2026-12-27 (Ajiv, 2026-12-26: "If script is ready the upload will be started from tomorrow"). Order in queue_10kf.md. Stories 02 to 10 (calculations) stay off.
- Stories 16 to 27: open-loop scripts, ElevenLabs voices, facts.md, words.json and storyboard.md are ready in `kit/v3d/10k_<NN>_<slug>/`. screen.txt becomes script.txt in the episode folder. Title idea and headline are at the top of facts.md. Never voice again.
- Tools: start scene.py with the three usual lines, then `from lib3d import *` (lab3d/lib3d.py: figures with eyes, walk, keys, water and syrup jets, puddles, `daylight`, `light`, `cut_holds`). Reference: `lab3d/ep/10k_26_syrup_heist/scene.py`. Call `cut_holds([all cuts])` right before finish(), or figures glide from one shot into the next.
- More ready parts since 2026-12-27: in lib3d.py `ik`, `hold2` (hands reach a thing), `hand`, `tube`, `rope`, `bake`+`inst` (crowds), `visible_j` (use it instead of visible: `import lib3d; visible=lib3d.visible=visible_j`). To copy from the scenes: rats, colonial street, sewer cut, office, farm (10k_24); wooden houses, garden, concert, shelf room, film studio, prairie town, crowd, truck, snow globes (10k_17).
- From 10k_14 (2026-12-28), to copy from its scene.py: people of 1650 (`person`, `banker`, light crowd `static`+`folk` with waving arms), stepped-gable houses with or without snow (`house`), cobbles, snowbanks, falling snow, sailing ship and quay, bank room, printing press, court, prison, `toss` (things that fly and bounce), `flut` (paper that sways down), `arw` (a hand reaches a point of the world), house of cards. Paper that lands must stay or land on a pile, never vanish in the air.
- From 10k_25 (2026-12-29): in lib3d.py `fist` (knocking hand), `rain`. To copy from its scene.py: people of 1931 (`person`: fedora, flat cap, cloche, toque, visor, head mirror, suit with tie), wooden shop street and sandstone bank (`store`, `stonewall`), fir trees (`tree`, `grove`), room with a window to a rainy forest (`roomset`), printing press with lid (`press`, `stamp`), old car, newspaper, umbrella, letters that pile up, map shot of the USA.
- From 10k_18 (2026-12-30): `from people3d import *` (lab3d/people3d.py): `person` with hats, tie, face, light crowds (`static`, `folk`), `toss`, `flut`, room light, and new: `stance` (stands, bends from the hips, kneels), `reach` (hand on a point of the world, also when the person leans). To copy from its scene.py: tank cut open with water, oil and hatch (`tank_cut`), fish and bubbles, harbour with 138 tanks and ship, big kitchen with a glass, glass pipes under the ground with a running liquid, line of 51 people falling like dominoes, pile of money, magnifying glass, barrels on the USA map. Call `visible()` on a parent only after all its children are attached. The headline needs 0.35 s to leave: `head_end` at least 0.4 s before the first cut.
- From 10k_19 (2026-12-31), to copy from its scene.py: round vault door that opens (`DR`), cheese wheel with or without a cut piece (`cheese`), a wheel that rolls along a path and stops with the right side up (`rollpath`), racks as copies (`bay`), `mouse`, `cow` (head, jaw and tail move), tractor that rusts and loses a wheel, Italian farm and town houses (`casa`, `gable`), prison cell with falling bars and lock, market stall, calendar that loses its leaves, colours that change over time (`colkey`). spec.json `"head_y":285` lifts the headline when it would cover a face. Put a dark plate under stone floors, or the sky shines blue through the gaps.
- From 10k_20 (2027-01-01), to copy from its scene.py: `heap` (a heap of slips that grows, scale z), `fly` (slips that fly and land flat), `scatter`, `thumb` (fist with thumb up), lottery machine with slot, shop with shelves (`goods`), red clock with hands and day counter, brick corner store with roller shutter and awning, city with high-rises, print hall, warehouse of pallets, ball drum with number balls, stage with curtain, blackboard study where years run past.
- RENDER TIME: many small glowing things make every picture slow (10k-20-r1: two machines hit the 60-minute limit, result UNKNOWN). Copy the last lines of 10k_20 before `shots(...)`: `emission_sampling="NONE"` for all materials and `S.cycles.use_light_tree=False`; same look, a third faster. Measure three pictures at PCT=100 before the render: over 60 s each on this computer is too much.
- A movement whose first key lies BEFORE a cut stands still after the cut and then jumps (the shadows in 10k-25-r1). Put the first key exactly on the cut time.
- Before the render, look at every 6th picture of the whole video at PCT=24 SAMPLES=4 (about 9 minutes): it shows floating things, collisions and still moments that single stills miss.

## SOUND since 2026-12-26: no music, no clap, only the real sounds of the picture
Rules, names and check: section SOUND in `lab3d/GUIDE.md`. It is also valid where a task text still speaks of music, music_vol or sfx_vol: leave those out.
Story 26: only job 10k-26-r3 (45 seconds, real sounds) or a newer one may be scheduled; -r1 and -r2 have the old music, -s1 is the slow 55-second version. Its spec.json is the example for a full sound list.

## NATURE AND BIG PLACES since 2026-12-26 (Ajiv: "If it really makes better implement your suggestions for 10k futures as test")
Tested on story 13, before and after: `lab3d/ep/test_nature_13`, pictures `lab3d/jobs/test-nature-r1.jpg`. Clearly better, so it is used, as a test, in the four stories whose place is nature: 13 (sea), 22 (hills and river mist), 25 (forest and rain), 27 (snow and frozen river). Tools: `from nature3d import *` (lab3d/nature3d.py; its first lines explain everything): rock with moss, terrain, moving sea, light under water, mist, thousands of blades, sky colours.
- For the PLACE only. People, hands and the object of the story stay in the simple look; the object stays the brightest and biggest thing. If the eye goes to the water or the hills first, it is too much.
- One or two such places per video; mist or light rays in at most two shots. Indoor and town shots stay as they are.
- Every material belongs to one shot when `depth()` is used on it, or the water colour appears on the boat in the next shot (seen in the test). Things far away need clearly different brightness: the palms in the test vanished against the hill.
- About 2 to 3 times the render time of a simple shot. A 45% test still must stay under 16 s.
- Judge after these four videos: first 3 seconds, shares and followers against the other daily videos. No difference = back to the plain look, because it costs building time.

## QUALITY = THE FIRE HYDRANT VIDEO (Ajiv, 2026-12-26: "It should be same quality of fire hydrant")
Compared picture by picture, #37 (syrup) lost against the hydrant video for one reason: half of its shots stood in an empty blue studio. So:
- NO EMPTY STUDIO. Every shot is a real place of the story, with a foreground, the object and a background that lives: walls with windows and shutters, paving, plants, tools, sky. Also comparisons, sums and close-ups: they happen on the pavement, on a table, against a house wall.
- At least three different places per video, one of them with another light (evening, night, inside, under the ground).
- Before the render put stills next to `lab3d/jobs/3d-07-r3.jpg`: is every picture as rich as those? A picture that could belong to any video is not finished.
- Story 24 is prepared: follow `lab3d/ep/10k_24_rat_tails/plan.md` (its short voice is already in that folder; do not copy the material from kit/v3d over it).
- Own music per story (ElevenLabs) is only a TEST: never without Ajiv's yes, never made by a scheduled task.
- Speed (Ajiv, same evening: "Currently it's slow"): about 40 to 47 seconds. First `python3 lab3d/retime.py <episode folder> 46 voice`, then build the scene on the new word times.

## Story and voice
- Script, ElevenLabs voice, words.json, facts.md and storyboard.md of stories 12 to 27 are ready in `kit/v3d/10k_<NN>_<slug>/`. Never write, voice, cut or speed up again; the scheduled task never calls ElevenLabs. If a spoken sentence turns out wrong: HELD and tell Ajiv.
- New stories only with Ajiv's yes, by `.claude/skills/shorts-storytelling/SKILL.md`: true, two sources, six steps, OPEN LOOPS, 120 to 155 words, 46 to 55 s, the last line turns the hook round. Never calculations: 37 of those brought 11 subscribers and 4 shares.
- THE FIRST THREE SECONDS: 1) first picture = the object of the story, big in the middle under the headline, bright, already moving; 2) the strange thing happens by about 1 s and is finished by 3 s, one shot, no cut; 3) headline = the same claim; 4) check stills at 0, 1, 2, 3 s without text: would a stranger say "wait, what?" Numbers behind it: the fire hydrant lost 18.4 % of the viewers in 3 s, the realistic story 11 33.8 %, money questions 35 to 62 %.
- Fill the pictures with people who do something. Time and place must look right. No real person's likeness, flags, party symbols, weapons, brands or copies of real banknotes.

## Headline, title, caption
- `head` (top of facts.md), `head_end` = end of the first sentences; no `where`; labels: place and year in the first seconds ("Quebec, 2012"), last value 1 = gold.
- Title: the strange fact, then "| 10,000 Futures #<EP>" (at most 70 characters).
- Caption: the fact in one line with one emoji; two or three short lines of story; every sentence that facts.md asks for after CAPTION:; one easy question 👇; "Send this to someone who loves strange stories 📤"; "Sources: ..."; "🤖 AI-generated video: 3D scenes made with Blender by AI. Voice AI-generated (ElevenLabs). Sound effects: mostly real recordings."; 5 hashtags including #10000futures and #history. Example: `lab3d/ep/10k_26_syrup_heist/caption.txt`. Ledger type: true_story.
- After seven daily videos (from 2027-01-03) compare shares and new followers per 1,000 views with the earlier videos and tell Ajiv plainly what works. In every report give shares and new followers next to the views.

## Posting (Metricool brand 7610598 "Aadi"; never brand 7740729)
YouTube 10,000 Futures, Instagram, Facebook, TikTok (all 10000futuressimulated) in ONE post; its id goes into the queue line: post=<id>. Never Threads. Instagram type stays REEL for now: trial reels (lab3d/GUIDE.md, TRIAL REELS) need 200 followers. Look first (getScheduledPosts for that day), create once, write the id down at once.
AI label ON everywhere (Ajiv's rule of 2026-10-30): youtubeData isAiGeneratedContent true, instagramData isAiGenerated true, tiktokData isAigc true, and the "🤖 AI-generated video" line in the text. Metricool has no AI switch for Facebook: only Ajiv can set it there by hand, so never report the Facebook label as done.

## Map and speaking person: default where they fit (since 2026-12-31)
Rule, tools and the check in spec.json "fit": lab3d/GUIDE.md, section MAP AND SPEAKING PERSON. Read it for every story.
## Sculta props (since 2027-01-01)
`from sculta3d import *`: coins, safes, locks and machines that are cut open or split. Rule: lab3d/GUIDE.md, section SCULTA PROPS. Ready: `coin_set` (coin with and without ridges, whole, cut, split in layers, blade).
## Maps (since 2026-12-29)
`from map3d import *`, rules in lab3d/GUIDE.md, section MAPS. Good here: where a true story happened, or its route (2 to 4 s, never the first or the last picture, place and route must be in facts.md).
