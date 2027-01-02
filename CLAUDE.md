# shorts-pipeline: notes for Claude sessions

Shorts kit for three channels: 10,000 Futures (10KF), US vs Europe (US vs EU) and mythical_Minds (MM, last section). Valid now: both daily channels make 3D stories (`lab3d/GUIDE.md` for US vs EU, `lab3d/GUIDE_10KF.md` for 10,000 Futures; sections "Since 2026-12-24" and "10,000 Futures again" below). `kit/FORMAT.md` holds the rules of the older 2D formats; account ids are in `kit/POSTING.md`.

## PUBLIC REPO: workflow rules only (since 2027-01-02)
Everybody can read this repo, its commit messages and its pull requests. Write only what a session needs to do the work.
- Never write a person's name, a quote from a chat, who asked for something and when, email addresses, private links, session links, subscription or credit balances, or personal plans. This is valid for files, comments in code, commit messages, pull request texts, release notes and run logs.
- Write a decision as a neutral rule with its date: "Since 2027-01-02: captions of Hindi videos are English." Not who said it and not in which words.
- "The owner" = the person who runs the channels. "Needs the owner's yes" = ask in the chat or the report and wait.
- Private notes belong in the project memory, never here. Check before every push: `python3 ci/private_check.py`.

## FIRST RULE FOR EVERY VIDEO: hook and story (since 2026-12-30)
The most important part: it decides most of the reach. Before any script, voice, scene or opening picture, on every channel (US vs Europe, 10,000 Futures, mythical_Minds, Dingkunde, any new one), in a chat or scheduled, and also for long videos: read `kit/HOOK_STORY.md`, fill `hook.json`, run `python3 kit/hook_gate.py <episode folder>`. In a chat: show the 5 hooks with points and the script for approval before a voice is recorded. Examples of winners and before/after: `kit/hook_examples.md`. Waiting stories: `kit/hook_openings.md`. Results: `kit/hook_log.csv` (`kit/hook_learn.py`).

## SECOND RULE FOR EVERY VIDEO: map and speaking person where they fit (since 2026-12-31)
For every new story (US vs Europe, 10,000 Futures, Dingkunde, long videos), in chat or scheduled: decide about a satellite map shot and a speaking 3D person without asking. When yes, when no, tools: `lab3d/GUIDE.md`, section MAP AND SPEAKING PERSON. The decision goes into spec.json `"fit"`; `kit/fit_gate.py` checks it and `lab3d/state.py` starts no render without it. mythical_Minds: neither. mapcast (github.com/21prnv/mapcast, MIT) is allowed for flag, paper and number maps, only in the version fixed in `lab3d/satshots.py`.

## Captions in another language, spoken word yellow (since 2027-01-02)
Hindi videos: burned-in captions in English. US vs Europe: two versions, German for Instagram and Facebook, English for YouTube; German in smaller letters. The word being spoken is yellow. Valid from the next render on; finished videos stay as they are. Rules: `lab3d/GUIDE.md`, section TRANSLATED CAPTIONS; check `python3 lab3d/caps.py <episode folder>`.

## Instagram: every Reel as a trial reel (since 2027-01-02)
US vs Europe and mythical_Minds: Metricool type TRIAL_REEL; 10,000 Futures stays REEL until it has 200 followers (Instagram's minimum). Rules: `lab3d/GUIDE.md`, section TRIAL REELS.

## Sounds: three free tools (since 2026-12-31)
Openverse (WordPress/openverse, its public search, CC0 only), earshot (Leonxlnx/earshot, MIT, fixed version in `kit/sfx_job.sh`), Clipwing/skills real-sfx (MIT, only its hearing model, `lab3d/vendor/maskmodel.py`). When a story needs a sound that is not in `python3 lab3d/sound3d.py list`: `lab3d/GUIDE.md`, section SOUND, "NEW SINCE 2026-12-31". The rule of 2026-12-26 stays: only real sounds of the picture, no music, no whoosh.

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
Since 2026-12-26: ElevenLabs, used sparingly (about 370 credits per story), only in a chat with the owner and for approved new stories of both channels: voice hxPRa8HUuKYsm1kiWDEi, eleven_v4, prompt starts "[confident, intriguing, clear]", generations_count 1, one take, facts and script finished before. Scheduled tasks never call ElevenLabs. 10,000 Futures works in the same pattern; its stories 12 to 15 are recorded with it.

## Job ids

`usvseu-<NN>-r1`, `usvseu-<NN>-r2` and so on; `10kf-<topic>_<MMDD>-r1`. Use a new id for every attempt.

## Never

- Use the Higgsfield sandbox or Higgsfield uploads for this pipeline.
- Commit secrets or private details (section PUBLIC REPO above).
- Commit mp4 files; they go to Releases.
- Make a second ElevenLabs take for a re-run; the first take is in git.
- Change an old `jobs/*.sh`, `lab3d/jobs/*.txt` or `lab3d/real/jobs/*.txt` on main: every change starts that job again.

## Since 2026-12-24: one 3D story a day

New US vs EU videos are 3D (Blender) and follow `lab3d/GUIDE.md`; the order is in `lab3d/queue.md`. Pushing `lab3d/jobs/<id>.txt` starts the render (`.github/workflows/video3d.yml`). The voices were made in advance and are in the owner's Google Drive.
The daily 3D video is posted automatically once it passes every check. This covers only that one video a day on the US vs EU YouTube channel.
Until 2027-01-23 the same daily video also goes to the US vs EU Instagram and Facebook accounts through Metricool, at the same time and with the same caption. Never to the 10,000 Futures accounts (Metricool brand 7610598) or TikTok.

## 10,000 Futures again (since 2026-12-24)
3D stories, posted automatically once every check passes, on every platform of the channel. Rules in `lab3d/GUIDE_10KF.md`, queue `lab3d/queue_10kf.md` (18:30; every day from 2026-12-27 to 2027-01-03, from 2027-01-04 to 2027-01-22 only Monday, Wednesday, Friday), tool `CH=10kf python3 lab3d/state.py`. These videos go only to the 10,000 Futures accounts (Metricool brand 7610598), US vs Europe videos only to theirs.
- Content (since 2026-12-25): true, strange money stories instead of calculations; rules at the top of `lab3d/GUIDE_10KF.md`.
- Platforms: only YouTube, Instagram, Facebook and TikTok, never Threads.
- Project skills: `.claude/skills/shorts-storytelling` (six story steps, newer than the account copy; story rule: open loops) and `.claude/skills/realistic-3d` (realistic look).
- Look: both channels use the simple 3D look, model = the fire hydrant video (`lab3d/ep/07_invisible_hydrant`). For 10,000 Futures since 2026-12-26 (GUIDE_10KF.md, first section); it replaces the realistic look of 2026-12-25. Script, hook and storytelling are the key.
- Stories 16 to 27 are voiced with ElevenLabs. Check the tiny details of every script.
- Sound (since 2026-12-26, both channels, every new video): no music, no clap, no artificial effects; real sounds timed to the picture, in sync every second (`lab3d/sound3d.py`, section SOUND in `lab3d/GUIDE.md`).

## mythical_Minds: third channel (since 2026-12-28)
Hindi devotional 3D stories on YouTube (UCpZvgc6Wxc-Wk3YUygiKDvA), Tuesday, Thursday, Saturday 15:00 Berlin, through Metricool brand 9335946 only, posted automatically once every check passes, until 2027-01-23. Rules `lab3d/GUIDE_MM.md`, queue `lab3d/queue_mm.md`, tool `CH=mm python3 lab3d/state.py`, voice Shardul K, heavy and fast (one take, only in a chat with the owner). Renders in the evening so that the two daily channels never wait.

## Maps (since 2026-12-29)
Animated maps in the videos: tool `lab3d/map3d.py`, rules in `lab3d/GUIDE.md`, section MAPS: only where the place carries the story, 2 to 4 s, never the first picture, every coloured country with a source.

## Long videos (since 2026-12-29)
US vs Europe, YouTube. First one: "Why American Houses Are Made of Wood", slot Saturday 2027-01-02, made by its own scheduled task. Rules, tools and the STATUS line: `lab3d/GUIDE_LONG.md`. Later long videos need the owner's yes to script and voice first.
mythical_Minds: one long Hindi video, the hunter of Shivratri, Saturday 2027-02-13 15:00 Berlin, made by its own scheduled task (1 to 10 February). STATUS line at the end of `lab3d/GUIDE_LONG.md`.

## Research before every new story (since 2026-12-29)
vidIQ credits only for content research, used sparingly. Before a new script: two or three outlier searches on the topic (5 credits each; Hindi Shorts: leave language out, write the keyword in English or Hinglish), watch the one to four best winners (10 each), then an own angle, never a copy; match their quality with better retention; about 60 credits per story. No vidIQ credits for generating pictures, video, voice or titles. The small calls the daily tasks need to check a post stay allowed. Newest findings: `kit/mm_next_ideas.md`.

## Ugna Mahadev video, realistic (since 2026-12-30)
Only for long_mm_02 (Ugna Mahadev): realistic look, and face pictures may be made with Higgsfield, only with the free image generations (0 credits), never paid ones, never the Higgsfield sandbox or uploads. Everything else stays 3D. All other videos: rules as before.
