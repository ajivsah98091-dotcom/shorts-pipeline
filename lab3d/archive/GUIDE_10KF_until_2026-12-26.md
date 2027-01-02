# ARCHIVE, not valid any more (realistic look, calculation stories, two a week). Valid: lab3d/GUIDE_10KF.md

# 10,000 Futures in 3D (since 2026-12-24; ONE VIDEO A DAY since 2026-12-27)

The channel answers one question about ordinary money with one 3D story. Everything about building, rendering, saving and recovery is in `lab3d/GUIDE.md` (work order steps 2 to 6, saving and recovery, look rules, kit cheat sheet). This file has what is different. S = `CH=10kf python3 lab3d/state.py`.

## SIMPLE LOOK SINCE 2026-12-26. Wins over REALISTIC LOOK below and over the task text.
- New videos use the simple 3D look of US vs Europe: models are `lab3d/ep/07_invisible_hydrant` and `lab3d/ep/35_hydrant_code` (hydrant as a character, water, truck, figures, fast `cyl`/`ball`). Build, test, render and check exactly as in `lab3d/GUIDE.md`, work order 1 to 6; render job `lab3d/jobs/10k-<NN>-r1.txt`, `bash lab3d/wait3d.sh 10k-<NN>-r1 9`. No clip.sh, no try.sh, no lab3d/real.
- It must still be clearly this channel: no country tags, no `where`, the money of the story always gold #FFD166, own headline.
- The time goes into the opening and the story, not into skin and cloth: first picture = the object doing the impossible thing, finished by 3 s; every sentence one visible action; the last picture is the first one, seen differently.
- Storyboards of 12 to 15 stay the shot list (their light and "animals not possible" notes were for the realistic look; simple animals are fine).
- ONE A DAY, 18:30 Berlin, from 2026-12-27 (2026-12-26). Order in queue_10kf.md. Stories 02 to 10 (calculations) stay off.
- Stories 16 to 27: open-loop scripts, ElevenLabs voices, facts.md, words.json and storyboard.md are ready in `kit/v3d/10k_<NN>_<slug>/`. screen.txt becomes script.txt in the episode folder. Title idea and headline are at the top of facts.md. Never voice again.
- Tools: start scene.py with the three usual lines, then `from lib3d import *` (lab3d/lib3d.py: figures with eyes, walk, keys, water and syrup jets, puddles, `daylight`, `light`, `cut_holds`). Reference: `lab3d/ep/10k_26_syrup_heist/scene.py`. Call `cut_holds([all cuts])` right before finish(), or figures glide from one shot into the next. Put "music_vol":0.12 and "sfx_vol":0.8 in spec.json.

## VOICE AND OPENING, the newest rules (2026-12-26). They win over everything below and over the task text.
- Voice of stories 12 to 15 = ElevenLabs, the same voice as US vs Europe, already recorded in `kit/v3d/10k_<NN>_<slug>/voice.mp3`. Never re-voice, cut or speed it up; the task itself never calls ElevenLabs. If a sentence turns out wrong: HELD and tell the owner, do not replace it with Kokoro.
- AI line in caption: "🤖 AI-generated video: 3D scenes made with Blender by AI. Voice AI-generated (ElevenLabs). Music AI-generated (ElevenLabs)." (Kokoro only if `voice_source.txt` says kokoro.)
- `storyboard.md` in the same folder is the picture plan: follow it shot by shot. You may improve a shot or leave out what cannot be made well, but keep the first picture, the BIG MOMENT and the last picture.
- THE FIRST THREE SECONDS. Our numbers: of 37 reels of this channel the realistic story 11 kept viewers longest (22.6 s on average, usual 8 to 15) and lost the fewest at the start, but still 33.8 % in 3 s; money questions lost 35 to 62 %. The fire hydrant of the other channel lost only 18.4 % and got 60,000 views in 6 hours. Difference: there the object itself does the impossible thing at once; in story 11 the thief needed 2.5 s before anything happened. So: 1) first picture = the object, big in the middle under the headline, bright, already moving; 2) the strange thing happens by about 1 s and is finished by 3 s, one shot, no cut; 3) headline = the same claim; 4) check four stills at 0, 1, 2, 3 s without text: would a stranger say "wait, what?"

## REALISTIC LOOK, REQUIRED for every new video (2026-12-25)
This section wins over every older line here about the look (no doll figures, no navy night) and over render3d.py, wait3d.sh and lab3d/jobs. Reference: story 11. Look at its pictures first: `lab3d/real/jobs/real-thief-c2.jpg`, `real-fac-c2.jpg`, `real-cafe-c1.jpg`, `real-old-c2.jpg`, `real-town-c2.jpg`, `real-end-c1.jpg`; its files are the scene scripts in `lab3d/real/` and `lab3d/ep/10k_11_toy_money/`.
1. Read `.claude/skills/realistic-3d/SKILL.md`, then act.py, base.py, room.py, crew.py, cafe.py and factory.py in `lab3d/real/`.
2. Shot list from words.json: 12 to 18 shots of 1.5 to 3.5 s, grouped in 4 to 6 scene files of 5 to 10 s, named `s<NN>_<part>.py` (letters, digits, underscore). Count in pictures (24 per second): the parts together must be voice length + 0.4 to 0.6 s. Every shot = a person doing something, or an object that changes; close pictures of hands and faces between the wide ones.
3. Leave out what cannot be made well: there are no animal models, and children are untested. Show the idea in another way (an empty harness, a rope, a gate, a sale list), never a poor model.
4. Test pictures: `bash lab3d/real/try.sh <new id> "s<NN>_<part>.py <frames>" "<f1,f2,...>" 20` in the background; look at `/tmp/m_<id>.png`. Several may run at once. 3 to 5 rounds per part, until every shot is right: hands touch what they hold, nothing floats or pokes through, faces visible with an expression, people differ, warm light with shadows, upper third free in the first shot, captions sit at 74 % of the height so the important thing is above that.
5. Full pictures: `bash lab3d/real/clip.sh real-<NN>-<part>-c1 "s<NN>_<part>.py <frames>"`, one call per part, about 35 minutes each, all parts together 2 to 3 hours. Ready when `lab3d/real/jobs/<id>.status` exists on GitHub and frames= is complete. Look at every contact sheet; repeat only the part with a fault, under a new id (-c2).
6. Final video: copy `jobs/10k-11-r2.sh` to `jobs/10k-<NN>-r1.sh`, change folder, parts, number of pictures and label places, save, `bash ci/wait.sh 10k-<NN>-r1 9`. It must print QA3D PASS; use a different job id for every try; the public link is in `jobs/10k-<NN>-r1.urls`. Download it completely (compare the size with the ffprobe line; try again if it is shorter) before looking at it.
7. Keep the paper headline, captions, labels, music and sounds as in story 11 (spec.json there).
Calculation stories 02 to 10: only after 12 to 15; they get this realistic look too.

## TRUE MONEY STORIES (stories 11 and up; they come first; 2026-12-25)
Why: 37 YouTube videos with calculations brought 11 subscribers and 4 shares. People share true, strange stories about people, not sums. For stories 11 and up this section wins over everything else here and over the caption and check wording in the task:
- Story craft: read `.claude/skills/shorts-storytelling/SKILL.md` in this project; it is newer than the account skill of the same name.
- SIX STEPS, in this order (2026-12-25; formula from claude-animated-shorts, MIT): 1 HOOK: an absurd true fact in one or two sentences, no introduction. 2 PLACE: where and when. 3 WORSE: three or four moments, each bigger, always a person doing something. 4 QUESTION: what the viewer is thinking. 5 CLICK: one simple explanation from daily life. 6 LAST LINE: goes back to the hook with a twist; stop on it.
- Present tense, short spoken sentences, 125 to 155 words, 40 to 56 s. Only true jokes. No "A or B", no 7% line, no growth calculation, no "follow". The steps of each story are listed at the end of its facts.md: build at least one shot for every step, and give step 6 the first picture again, seen differently. QA type: skip qa_topic.py.
- Gate before the scene: does the first line make a stranger say "wait, what?"; is every moment a person doing something you can see; is it clear with the sound off; would you tell the last line to a friend? One "no" = fix the story first.
- Script, voice, words and sources are ready in `kit/v3d/10k_<NN>_<slug>/` like the others: copy them, do not write or voice again. Read every remark in facts.md; what it says about the caption and the picture must be done.
- First picture = the strangest picture of the story, already moving, understandable without sound (see stories_10kf.md). Fill it with people: groups, a crowd, hands, animals, weather. Not an empty room with one object.
- The time and the place must look right: clothes, tools, buildings, light. Simple, friendly figures, no real person's likeness, no flags or party symbols, no weapons. Make them move (walk, carry, turn, throw); a crowd = copies of three or four figures with different colours, sizes and timing.
- The look may leave the navy night: each story has its own light and weather. Gold #FFD166 stays the colour of the money, so that the channel is recognisable.
- Headline (`head`): the strange fact in plain words, for example "KIDS PLAYED WITH / REAL MONEY". Labels: place and year in the first seconds ("Germany, 1923").
- Title: the strange fact, then "| 10,000 Futures #<EP>". Caption: the fact in one line with one emoji; the story in two or three short lines; what facts.md asks to add; one easy question ("Would you have accepted it?"); "Send this to someone who loves strange history 📤"; "Not financial advice." is not needed; "Sources: ..."; the AI line; 5 hashtags including #10000futures and #history. Ledger type: true_story.
- The test: after story 15 has been online for three days, compare shares and new followers per 1,000 views of 11 to 15 with the earlier videos and tell the owner plainly: go on, or stop this channel and put everything into one. In every report give shares and new followers next to the views.

## Story (calculation stories 01 to 10)
- One question, two paths of the viewer's own money, one surprise, one landing. The final number comes in the last third. Tell it as a small story with a person and an object, not as a list of numbers.
- 60 to 85 words, 24 to 40 seconds. The first sentence (at most 9 words) is the choice or the surprise. No "Here's why", no "On paper", no recap, no spoken "follow", "share" or "tomorrow".
- At most four spoken numbers, written as words for the voice ("one hundred and seventy-eight thousand dollars"). On screen they may be digits, one at a time.
- Kind and neutral: no guilt, no fear, no "trap", no promise of returns, no advice to buy or sell anything. Say "at seven percent a year" or show "illustrative, 7% a year". Never the words simulation or simulated.
- Facts only from primary or strong sources (Fed, BLS, Census, IRS, NRF, AAA ...), newest release, with the date. Write facts.md: every claim, the source, the link, the date, and the Python lines that compute the numbers. A number that can't be sourced isn't used.
- `mkdir -p /home/user && ln -sfn $PWD/kit /home/user/kit; python3 kit/qa_topic.py 10kf "<topic + numbers>" --type dilemma_ab` must pass (see the story list for the one exception).

## Scripts and voices are READY for all 10 stories (2026-12-24)
`kit/v3d/10k_<NN>_<slug>/` holds script.txt (spoken), screen.txt (the same with digits), voice.mp3, words.json and facts.md. So steps 3 and 4 of the task are done: do NOT write a new script and do NOT make a new voice. Make `lab3d/ep/10k_<NN>_<slug>/` (the same name) and copy voice.mp3, words.json and facts.md into it, and screen.txt as script.txt. Follow every remark in facts.md (assumptions to show, things to say in the caption).
Only if a source has a newer number that would make a spoken sentence wrong: change script.txt and screen.txt, update facts.md and make that one voice again as below.

## Kokoro voice job (only for a calculation story 02 to 10 whose number became wrong; NEVER for stories 11 to 15, see the top section)
Write `kit/v3d/<folder>/script.txt`, then the job `jobs/10k-voice-<NN>-r1.sh` with the single line `bash ~/kit/voice3d.sh <folder>`; save both with S save, push, `bash ci/wait.sh 10k-voice-<NN>-r1 9`. It writes voice.mp3 and words.json. Copy voice.mp3 and words.json to `lab3d/ep/<folder>/`. The script.txt there is the caption version: the same sentences word for word, but numbers as digits ("$890", "7%", "65"), because the captions show it and the word check compares it with what was heard (below 0.70 the render fails). The WORDS line of the log shows what was heard: a wrong or unclear word means another wording and a new job id (free). Never cut, stretch or speed up the voice.

## Episode
- Folder `lab3d/ep/10k_<NN>_<slug>/`, render job `lab3d/jobs/10k-<NN>-r1.txt`.
- The look must be clearly this channel, not US vs Europe: deep navy night world with warm gold light, brand colours gold #FFD166, green #5EF0B0, red #FF5C6C and white all visible during the video. No flags, no US-versus-Germany rooms.
- Money becomes things: bills, coins, crates, piles, a house, a road. Bills are neutral (green or gold paper with a plain "$"), never a copy of a real banknote. At most one or two `text3d` numbers.
- REQUIRED: the paper headline of `lab3d/GUIDE.md` (`head`, `head_end` in spec.json: the question or the stake). No `where`: there are no countries here. Labels become paper strips by themselves (last value 1 = gold).
- The two paths always keep the same side and colour (A = gold, left; B = green, right), so that nobody gets lost.

## Posting (Metricool brand 7610598 = 10,000 Futures; never brand 7740729)
YouTube 10,000 Futures, Instagram, Facebook, TikTok (all 10000futuressimulated) in ONE post; its id goes into the queue line: post=<id>. Never Threads (2026-12-25). Look first (getScheduledPosts for that day), create once, write the id down at once.
AI label ON everywhere (2026-10-30): youtubeData isAiGeneratedContent true, instagramData isAiGenerated true, tiktokData isAigc true, and the "🤖 AI-generated video" line in the text. Metricool has no AI switch for Facebook: only the owner can set it there by hand, so never report the Facebook label as done.
