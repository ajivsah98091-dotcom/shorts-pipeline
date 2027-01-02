# shorts-pipeline: notes for Claude sessions

This repo is Ajiv's Shorts kit for three channels: 10,000 Futures (10KF), US vs Europe (US vs EU) and mythical_Minds (MM, last section). Valid now: both channels make one 3D story a day (`lab3d/GUIDE.md` for US vs EU, `lab3d/GUIDE_10KF.md` for 10,000 Futures; sections "Since 2026-12-24" and "10,000 Futures again" below). `kit/FORMAT.md` holds the rules of the older 2D formats; account ids are in `kit/POSTING.md`.

## FIRST RULE FOR EVERY VIDEO: hook and story (Ajiv, 2026-12-30)
"whichever video, whenever we make a new video, either in chat or scheduled, it should use that skills or the rule ... This is the most important part, because some videos got almost 500,000 views, but some are 1,000 only."
Before any script, voice, scene or opening picture, on every channel (US vs Europe, 10,000 Futures, mythical_Minds, Dingkunde, any new one) and also for long videos: read `kit/HOOK_STORY.md`, fill `hook.json`, run `python3 kit/hook_gate.py <episode folder>`. In a chat: show Ajiv the 5 hooks with points and the script before a voice is recorded. Examples of winners and before/after: `kit/hook_examples.md`. Waiting stories: `kit/hook_openings.md`. Results: `kit/hook_log.csv` (`kit/hook_learn.py`).

## SECOND RULE FOR EVERY VIDEO: map and speaking person where they fit (Ajiv, 2026-12-31)
"Should be used on every videos where it fits without saying". For every new story (US vs Europe, 10,000 Futures, Dingkunde, long videos), in chat or scheduled: decide about a satellite map shot and a speaking 3D person, never ask him. When yes, when no, tools: `lab3d/GUIDE.md`, section MAP AND SPEAKING PERSON. The decision goes into spec.json `"fit"`; `kit/fit_gate.py` checks it and `lab3d/state.py` starts no render without it. mythical_Minds: neither. mapcast (github.com/21prnv/mapcast, MIT) was allowed by Ajiv on 2026-12-31 for flag, paper and number maps, only in the version fixed in `lab3d/satshots.py`.

## Captions in another language, spoken word yellow (Ajiv, 2027-01-02)
"for every hindi videos the captions will be in english from tomorrow the burn in caption each current word is highlighted in yellow"; for US vs Europe "the caption will be in german", then "great implement this" to two versions: German for Instagram and Facebook, English for YouTube; German in "smaller letter". Rules: `lab3d/GUIDE.md`, section TRANSLATED CAPTIONS; check `python3 lab3d/caps.py <episode folder>`.

## Instagram: every Reel as a trial reel (since 2027-01-02)
US vs Europe and mythical_Minds: Metricool type TRIAL_REEL; 10,000 Futures stays REEL until it has 200 followers (Instagram's minimum). Rules: `lab3d/GUIDE.md`, section TRIAL REELS.

## Sounds: three free tools (Ajiv, 2026-12-31)
"Use these 3 github repos in the pipeline for sound effects": WordPress/openverse (its public search, CC0 only), Leonxlnx/earshot (MIT, fixed version in `kit/sfx_job.sh`), Clipwing/skills real-sfx (MIT, only its hearing model, `lab3d/vendor/maskmodel.py`). When a story needs a sound that is not in `python3 lab3d/sound3d.py list`: `lab3d/GUIDE.md`, section SOUND, "NEW SINCE 2026-12-31". The rule of 2026-12-26 stays: only real sounds of the picture, no music, no whoosh.

## Where things run

**In this session (local):**
- Text edits and the git work.
- Pure-Python gates: `python3 kit/qa_script.py <script.txt>` and `python3 kit/qa_topic.py ...`.
- For identical paths, run `ln -sfn $PWD/kit ~/kit; ln -sfn $PWD/hf ~/hf` once.

**On the GitHub runner (anything that needs the toolchain: voice download, whisper, HyperFrames, ffmpeg QA):**
1. Write `jobs/<id>.sh`, usually one line:
   - US vs EU: `bash ~/kit/usvseu_job.sh <NN> "<REASON>" "<voice url>"`
   - 10KF: `bash ~/kit/tenkf_job.sh <topic>_<MMDD> "<REASON>" "<voice url>" auto`
2. Commit, then `git pull --rebase` and `git push`.
3. Run `bash ci/wait.sh <id>`.
4. Look at `kit/<episode>/snap.jpg` and `frames.jpg` with the Read tool.
5. Take the mp4 URL from `jobs/<id>.urls`.

**Voice (S37):** pass `kokoro` instead of the voice URL to use the free open-source voice. From 2026-12-23 to 2026-12-26 it was the only voice.
Update 2026-12-26: Ajiv bought ElevenLabs Starter ("Use the credit wisely"; 40,022 credits until 25 January 2027, about 370 per story). Use it only in a chat with him and for new stories of both channels he agreed to: voice hxPRa8HUuKYsm1kiWDEi, eleven_v4, prompt starts "[confident, intriguing, clear]", generations_count 1, one take, facts and script finished before. Scheduled tasks still never call ElevenLabs; Ajiv, 2026-12-26: "Use the elevenlabs voice for other channel 10k futures too. And work in same pattern": 10,000 Futures stories 12 to 15 are recorded with it.

## Job ids

`usvseu-<NN>-r1`, `usvseu-<NN>-r2` and so on; `10kf-<topic>_<MMDD>-r1`. Use a new id for every attempt.

## Never

- Use the Higgsfield sandbox or Higgsfield uploads for this pipeline.
- Commit secrets.
- Commit mp4 files; they go to Releases.
- Make a second ElevenLabs take for a re-run; the first take is in git.

## Since 2026-12-24: one 3D story a day

New US vs EU videos are 3D (Blender) and follow `lab3d/GUIDE.md`; the order is in `lab3d/queue.md`. Pushing `lab3d/jobs/<id>.txt` starts the render (`.github/workflows/video3d.yml`). The voices were made in advance and are in Ajiv's Google Drive.
Ajiv, 2026-12-24: the daily 3D video is posted automatically once it passes every check. This covers only that one video a day on the US vs EU YouTube channel.
Ajiv, 2026-12-24 (12:27): "Update all these channel same like usvsyoutube", so until 2027-01-23 the same daily video also goes to the US vs EU Instagram and Facebook accounts through Metricool, at the same time and with the same caption. Never to the 10,000 Futures accounts (Metricool brand "Aadi") or TikTok.

## 10,000 Futures again (since 2026-12-24)
Ajiv, 2026-12-24 (12:40): "Revive 10k futures on each platform too"; he then chose "3D stories, 2 a week" and "Automatic from the first one". Rules in `lab3d/GUIDE_10KF.md`, queue `lab3d/queue_10kf.md` (every day 18:30 from 2026-12-27 until 2027-01-22; before that Tuesday and Friday), tool `CH=10kf python3 lab3d/state.py`. These videos go only to the 10,000 Futures accounts (Metricool brand "Aadi"), US vs Europe videos only to theirs.
Ajiv, 2026-12-25, about true, strange money stories instead of calculations: "This niche is good". Stories 11 to 15 come first; rules at the top of `lab3d/GUIDE_10KF.md`. Everything else (slots, automatic posting, accounts) stays the same.
Ajiv, 2026-12-25: "Remove threads": 10,000 Futures goes only to YouTube, Instagram, Facebook and TikTok.
Project skills (2026-12-25): `.claude/skills/shorts-storytelling` (six story steps, newer than the account copy) and `.claude/skills/realistic-3d` (realistic look).
Ajiv, 2026-12-25: "Keep the usvseu format as it is and update this new video format for 10k futures only": US vs Europe stays in the simple 3D look, model = the fire hydrant video (`lab3d/ep/07_invisible_hydrant`); 10,000 Futures uses the realistic look for every new video.
Ajiv, 2026-12-26 (evening): "Simple look like hydrant can also work here. Just script and hook and storytelling is key here": 10,000 Futures uses the simple 3D look again (GUIDE_10KF.md, first section); this replaces "realistic look for every new video" above.
Ajiv, 2026-12-26 (19:37), after 12 new true stories and a plan for one video a day: "work on each script and focus on tiny details ... If script is ready the upload will be started from tomorrow": 10,000 Futures posts one video a day from 2026-12-27, automatically once every check passes; stories 16 to 27 are voiced with ElevenLabs. Story rule: open loops (skill shorts-storytelling).
Ajiv, 2026-12-26 (21:00): "Turn of the clap sound and bg music in thr future videos instead use realistic scenarios matching sound effects keep every second sync in mind": both channels, every new video: no music, no artificial effects, real sounds timed to the picture (`lab3d/sound3d.py`, section SOUND in `lab3d/GUIDE.md`).

## mythical_Minds: third channel (since 2026-12-28)
Ajiv, 2026-12-28: "Automate this too. As this is also connected to metricool": Hindi devotional 3D stories on YouTube (UCpZvgc6Wxc-Wk3YUygiKDvA), Tuesday, Thursday, Saturday 15:00 Berlin, through Metricool brand 9335946 only, posted automatically once every check passes, until 2027-01-23. Rules `lab3d/GUIDE_MM.md`, queue `lab3d/queue_mm.md`, tool `CH=mm python3 lab3d/state.py`, voice Shardul K, heavy and fast (one take, only in a chat with Ajiv). Renders in the evening so that the two daily channels never wait.

## Maps (since 2026-12-29)
Ajiv, 2026-12-29, about animated maps in the videos: "Great suggestion implement it from next rendering". Tool `lab3d/map3d.py`, rules in `lab3d/GUIDE.md`, section MAPS: only where the place carries the story, 2 to 4 s, never the first picture, every coloured country with a source.

## Long videos (since 2026-12-29)
Ajiv, 2026-12-29: "Every Saturday morning one long video on us vs eu ?", "Go with number one. Just schedule it", "Great review the script and schedule it". First one: "Why American Houses Are Made of Wood", US vs Europe YouTube, Saturday 2027-01-02 15:00 Berlin (moved from 01-09, Ajiv 2026-12-29 evening), made by its own scheduled task (29 December to 2 January, 04:37). Rules, tools and the STATUS line: `lab3d/GUIDE_LONG.md`. Later long videos need his yes to script and voice first.
Ajiv, 2026-12-29 (evening): "Schedule long video too": one long Hindi video for mythical_Minds, the hunter of Shivratri, Saturday 2027-02-13 15:00 Berlin, made by its own scheduled task (1 to 10 February). STATUS line at the end of `lab3d/GUIDE_LONG.md`. 10,000 Futures posts only Monday, Wednesday, Friday from 2027-01-04.

## Research before every new story, vidIQ credits (Ajiv, 2026-12-29)
"Use it very wisely. Only for content research creation. Each content should be searched first like we did for hanuman video. And should try to match the quality more better with best retention". 2,000 vidIQ credits until 2027-01-29. Before a new script: two or three outlier searches on the topic (5 credits each; Hindi Shorts: leave language out, write the keyword in English or Hinglish), watch the one to four best winners (10 each), then an own angle, never a copy; about 60 credits per story. No vidIQ credits for generating pictures, video, voice or titles. The small calls the daily tasks need to check a post stay allowed. Newest findings: `kit/mm_next_ideas.md`.

## Ugna Mahadev video, realistic (Ajiv, 2026-12-30)
Ajiv about the first realistic shot: "Looks great to me", and "Yes use higgsfield for face": only for long_mm_02 (Ugna Mahadev) face pictures may be made with Higgsfield, only with the free image generations (0 credits), never paid ones, never the Higgsfield sandbox or uploads. Everything else stays 3D. All other videos: rules as before.
