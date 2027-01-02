# mythical_Minds in 3D: Hindi devotional stories, Tuesday, Thursday, Saturday 15:00 Berlin (19:30 in India)

**HOOK AND STORY RULE, FIRST OF ALL (Ajiv, 2026-12-30: "This is the most important part"): read `kit/HOOK_STORY.md` completely before any script, scene or opening picture, and fill `hook.json` in the episode folder. It wins over every older hook or opening rule in this file. `state.py set .. RENDERING` and the render itself refuse a video without a passed card (`python3 kit/hook_gate.py <folder>`). Waiting stories: points and first picture are in `kit/hook_openings.md`.**


Ajiv, 2026-12-28: "Automate this too. As this is also connected to metricool. As i say content hook and script is the best effort choose best devotional hindi voice also. Keep the GitHub computing power in mind". Building, sound, rendering, saving and recovery: `lab3d/GUIDE.md` (work order 1 to 6). This file has what is different. S = `CH=mm python3 lab3d/state.py`. Order: `lab3d/queue_mm.md`.

## CAPTIONS ARE ENGLISH (Ajiv, 2027-01-02: "for every hindi videos the captions will be in english from tomorrow ... each current word is highlighted in yellow")
Later the same day: "from next rendering, leave as is the finished ones": the finished Bhishma reel (12) and the long Ugna Mahadev video keep Hindi captions.
Wins over every older line here and in the task texts ("Hindi captions", "spelled as in script.txt"). Voice, headline, labels, title and description stay Hindi. File `captions_en.txt` in the episode folder, rules in lab3d/GUIDE.md, section TRANSLATED CAPTIONS. In the final check compare the captions with captions_en.txt. `hot` in spec.json no longer colours anything here.

## Goal
YouTube monetization of a channel whose subscribers mostly came from paid promotion, so every video must win strangers in the feed. Best Shorts so far: "Krishna vs Creator" (54K), "3 secrets of Shivratri" (44K); the others 1.2K to 4K. Maha Shivratri is 2027-03-06.
YouTube refuses channels that look mass-produced: every video has its own place, light, first picture and ending. Never reuse a whole shot of an earlier episode.

## OUR FIRST HIT: story 10, sindoor (Instagram insights from Ajiv, 2026-12-29, 18 h after posting)
306,737 views, 210,535 viewers, 18,400 likes, 326 new followers, average 23 of 47 s, skip rate 18.9 %. Shares not shown. Ajiv also reports about 50 new YouTube subscribers from the three 3D videos.
Who was still watching: 100 % at 0 s, 64 % at 8 to 9 s, about 61 % at 13 s, 50 % at 14 s, 39 % at 18 s, then almost flat, about 33 % at 47 s. So:
1. Biggest loss = 13 to 18 s, right after the jump from the statue to "Ayodhya": new place, calm picture, the exciting thing (falling sindoor) is gone. When a story jumps to the past, carry the object of the hook into the first picture there and let it move, name the new danger or secret in the first sentence, and be at the first action within 2 s.
2. Second loss = 3 to 7 s: place and year right after the hook. Put the "why?" question directly after the hook; place and year only as a label.
3. Whoever heard the question AND the first act stayed to the end. Joke, question of Rama, embrace: keep this second half as it is.
4. What pulled people in: a thing everybody knows from the temple does something impossible, then "why do we do this?". One video is a hint, not proof: compare with the next ones. Never copy whole shots of story 10.
Voices are never changed for this; use it in pictures now, and in new scripts.

## What passed a million (vidIQ, 2026-12-28; read before new scripts)
59 Shorts above 1M views on channels under 300K subscribers, almost all from the last two months. Stories, not songs: Hanuman and the sindoor 8.7M in 6 days (channel 13.1K subscribers), 4.9M (20.2K), 2.8M (24.3K); Hanuman burns Lanka and finds Shani 5.3M (13.6K); why Ganesha has an elephant head 4.6M (76K); Vamana's three steps 2.8M (76K); Ram shares his meal with Hanuman 2.6M (24.3K). Pattern: Hanuman and Ram, one tender or funny act of love, "why do we do this today?" about a thing everybody knows from the temple, 30 to 60 s. The usual video of these channels had a few thousand views: a hit is possible for a small channel, not the rule.
Never copy their first picture or line: find an own opening (story 10: the sindoor shell that falls off an old statue).
Reusable parts in `lab3d/ep/mm_10_sindoor/parts.py`: sculpt() (organic bodies), statue and shell in pieces, hanuman2() from behind with real muscles, arms(), dusted()/thr() (colour runs down a body), ramface(), courtier(), flame(), skygrad(). Orange stands out against dark blue, never against orange walls. Head tilt: x minus = down, plus = up.

## Material (never write, voice, cut or speed up again in a scheduled run)
`kit/v3d/mm_<NN>_<slug>/`: script.txt, voice.mp3 (already shortened), words.json, facts.md (headline, title, sources, what the caption MUST say, what the picture must not show), storyboard.md (LOOPS and shot list). Copy script.txt, voice.mp3, words.json, facts.md to `lab3d/ep/mm_<NN>_<slug>/`. Queue lines NEEDS_VOICE are not ready: never build them, never call ElevenLabs.
Voice since 2026-12-28 (Ajiv about Yatin: "Choose some heavy strong and fast. Voice these both are too slow"): ElevenLabs "Shardul K, Hindu Mythology Storyteller", 6EphsklDopDQ6eRkwNHT, eleven_v4, prompt starts "[powerful, commanding, intense, fast-paced]", the text in one block with commas and "!" instead of "..." and line breaks (those make it slow), one take, only in a chat with Ajiv. Ajiv, same night: "Shardul-k is perfect even with expressions". Never Yatin. (Story 1 had Raunak M.) New voice: `jobs/<id>.sh` = `bash ~/kit/voice_mm.sh <folder> "<url>"`.

## Look
- Model for look and craft: `lab3d/ep/mm_01_ram_stone` (scene.py, spec.json). Start scene.py with the usual three lines, then `from myth3d import *` (rock, hand, ram, hanuman, vanara, lanka; lib3d and nature3d come with it). New figures and props go into myth3d.py when a later story can use them.
- Gods and holy persons NEVER with simple dot eyes and never comic: from behind, as silhouette, hands, feet, light. No blood, no wounds, no weapon hitting a body. Respect rules in facts.md win over the storyboard.
- No real temple, no copy of a film, TV series, comic or known painting.
- THE FIRST THREE SECONDS as in GUIDE.md: the impossible thing happens in one shot, finished by 3 s, clear without sound. Then a new picture every 2 to 4 s, at least three places, one with other light.
- spec.json: "lang":"hi"; "head" two short Hindi lines (top of facts.md); "head_end"; "where": []; "hot" = 8 to 12 key words; labels in Hindi; beds and sounds. No "| US vs EU", no country tags.
- Hindi text on screen: look at it full size: matras and joined letters whole, nothing cut off, spelling exactly as in script.txt.

## Computing power (GitHub, shared with two daily channels)
- The repo is public, so the machines are free, but at most 20 run at once and one render takes 19. A second render at the same time only waits. US vs Europe renders from about 11:00, 10,000 Futures from about 16:30, this channel from about 21:00.
- Before every render: `gh run list -R ajivsah98091-dotcom/shorts-pipeline -w video3d -s in_progress` (and `-s queued`). If another render is running, wait (look every 5 minutes, at most 60) instead of starting a second one.
- Test at home first (small stills, every 6th picture at PCT=24 SAMPLES=4): aim for one render, r2 only for a real fault. A 45% test still stays under 10 s; water, mist and many blades in at most two shots. Changed sound only: recomp3d.sh, no new render.
- Length 39 to 48 s: the voice is fast, so the pictures change faster too.

## Title, caption, posting
- Title: from facts.md, at most 100 characters. Caption: strange claim in one line; two or three short lines; the MUST sentence of facts.md; one easy question 👇; "जिसे यह कथा सुननी चाहिए, उसे भेजिए 📤"; "स्रोत: ..."; "🤖 AI से बना वीडियो: 3D दृश्य Blender से, आवाज़ ElevenLabs (AI)। ध्वनियाँ: ज़्यादातर असली रिकॉर्डिंग।"; 5 hashtags. Example: lab3d/ep/mm_01_ram_stone/caption.txt.
- Metricool brand 9335946 "mythicalminds", YouTube only (channel UCpZvgc6Wxc-Wk3YUygiKDvA). Never another brand, never Instagram in a scheduled run. Instagram posts asked for in a chat: TRIAL_REEL (lab3d/GUIDE.md, TRIAL REELS).
- AI label on: youtubeData isAiGeneratedContent true.
- Metricool is paid until 2027-01-24: last slot 2027-01-23.

## Maps (since 2026-12-29)
Almost never here. Rules in lab3d/GUIDE.md, section MAPS. Never a map with modern borders and never the outline of India (wrong borders hurt viewers and are a legal risk there). A route from a holy story only as a drawn, borderless picture, and only when facts.md calls it tradition.

## New tools (2026-12-29, story 11)
- `lab3d/squirrel3d.py`: furry palm squirrel in real size (15 cm), blinks, ears, sits, runs, shakes; stripes, glow, wet and sand by `val()`. `lab3d/vanar3d.py`: furry vanaras with faces (`face`, `gaze`, `laugh`), heavy walk `strut`, `ram2` = Ram from behind. Figures in the distance: dens .4 to .55 (longer, wilder hairs, so that they still look like vanaras and never like people); never the darkest kinds far away.
- `lab3d/look3d.py`: glow, warm colour grading, soft dark edge; only when spec.json has `"look":{"bloom":0.5,"warm":0.6,"vig":0.22}`. Haze over the sea: `haze()` in `lab3d/ep/mm_11_squirrel/scene.py` (colour follows the time of day).
- spec.json `"head_y"` moves the headline (default 384, 258 = higher). In the first picture the headline must never cover the head of the main figure.
- Music: normally none (Ajiv, 2026-12-26). For story 11 he asked in the chat (2026-12-29): "Just add background devotional music which matches story". Only this video until he says more. How: one ElevenLabs track for the story (eleven_music_v2_5, instrumental, 37 s = 278 credits, only in a chat with him), check that it is not silent in the first seconds, then `lab3d/post_music.sh` on the runner (no new render).
- Camera: `const(cam)` freezes the camera moves, write `const(cam.data)`. `motioncheck.py` now reports "jump beside a cut"; `dejump.py` repairs single wrong pictures in a finished video.

## New tools (2026-12-30, story 04)
- `lab3d/hanuman3d.py`: `hanu()` = Hanuman from behind with real fur and hands that grip (his feet hang 4 cm above his root: set root z to -FT as in scene.py of story 04), `bighand()` for close pictures (furry or human), `pearl`, `half`, `psim` (falling pearls with physics and the moments of the hits), `fly`, `man`/`putman` (a whole court for little memory, heads turn).
- `rays`, `raymat`, `rimglow` in lab3d/ep/mm_04_hanuman_pearls/scene.py: soft rays of light, holy figures as shining silhouettes without faces. The green marble hall belongs to story 04: use another place and colour next time.

## Picture stories (since 2026-12-31, first: 12, the pillow of arrows; Ajiv saw it, "Use 11 labs audio", "Bg music?", "Okay go on")
Only in a chat with Ajiv, never in a scheduled run; the daily stories stay 3D. Still pictures from Higgsfield, only free ones (soul_cinematic, 9:16, use_free_gens true, one at a time, 0 credits), set in motion by `lab3d/pics3d.py` (figure apart from the background, flying pieces, arrows that strike, dust); film list = `film.py` in the episode, all times come from words.json, so another voice needs no new work. Then comp3d.py (captions, real sounds), music with `lab3d/long_music.py` and `<kit folder>/music/cues.json`. Model for the runner: jobs/mm12-final-r2.sh.
Look at every picture for wrong signs: Yama came with a trident (Shiva's) and got a mace; arrows in the ground have feathers up; the number of arrows must fit the text. First a free test voice (`kit/voice_kokoro_hi.py`, only for previews), he watches, then one ElevenLabs take.
Story 12 is on Instagram mythical__minds77 too (now connected to brand 9335946). To learn: compare its first 3 s and shares on 2027-01-14 with the 3D stories.
Makar Sankranti 2027 is on 15 January in India: story 09 must not say "today" on the 14th.

## New tools (2027-01-02, story 07)
`lab3d/ep/mm_07_one_grain/camp.py` (put its folder on sys.path, then `from camp import *`): `people(name,child,points,spans)` = ten thousand figures in eight objects; `disciple(i,pose)`, `hermit()` with `g["bel"]`, `beard3`, `fitsash`; `krishna2(sit)`, `draupadi`, `durvasa`, `staff` from behind; `vessel` (really hollow), `heap`, `leafplate`, `grainmesh`; `tree`, `tuft`, `leafmat` for a forest; `mist([(t,colour,k)])` one air for all materials; `cosmos()` + `paintall()` = a body full of stars (use once, story 08 needs its own picture); `faster()` before finish() = about a third less render time, same look.
- Test the WHOLE scene before the render, not only parts with ONLY=: a helper that builds two things and uses one leaves the other at (0,0,0).
- A thing that falls into the picture must start outside the frame, also in a view from above. Hide nothing behind the caption: it covers 70 to 78 % of the height.
- Temple bell, drum or fire only when they can be seen: changed afterwards without a render with fixsound.py + jobs/mm07-final-r3.sh.
