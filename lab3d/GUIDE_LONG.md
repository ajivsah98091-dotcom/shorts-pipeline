# Long 16:9 videos for US vs Europe (Ajiv, 2026-12-29: "Every Saturday morning one long video", "Go with number one. Just schedule it", "Great review the script and schedule it")

**HOOK AND STORY RULE, FIRST OF ALL (Ajiv, 2026-12-30: "This is the most important part"): read `kit/HOOK_STORY.md` completely before any script, scene or opening picture, and fill `hook.json` in the episode folder. It wins over every older hook or opening rule in this file. `state.py set .. RENDERING` and the render itself refuse a video without a passed card (`python3 kit/hook_gate.py <folder>`). Waiting stories: points and first picture are in `kit/hook_openings.md`.**

One long video, first slot Saturday 2027-01-02, 21:00 Berlin (15:00 until Ajiv changed it on 2026-12-30; moved from 01-09; Ajiv, 2026-12-29 evening: "Okay good suggestion appply it"), only on the US vs Europe YouTube channel. Topics after that need Ajiv's yes to the script and to the voice first.
GUIDE.md stays valid for look, sound, truth and saving; this file says what is different. Never touch the daily queues; a daily render always goes first.

## Tools (built and tested 2026-12-29)
- A long video is made of PARTS. Each part is a normal episode folder lab3d/ep/long_01_p1 .. p6 (voice.mp3, words.json, script.txt are already cut to length). spec.json has "wide":true, "where":[], "beds", "labels", "hot"; "head" only in p1.
- "wide":true makes the kit render 1280x720, lens 46, captions at the bottom, output 1920x1080. comp3d.py, render3d.py and the render machine know it. Vertical videos are not changed.
- scene.py: END = length of the part minus 1/24 (finish() adds one picture). p1 30.500, p2 44.125, p3 49.500, p4 41.917, p5 53.292, p6 37.708 s.
- Sets are seen much wider than in a Short: the picture shows about 65 degrees sideways. Build sets wide enough, no edges, no empty sides.
- Render: lab3d/jobs/long-01-p1-r1.txt with the folder name, one part at a time, only when no other video3d run is running or queued (about 30 to 50 minutes each; daily ones start about 11:00, 16:30, 21:00).
- Join, on GitHub: jobs/long-01-join-r1.sh with  `bash ~/kit/join_long.sh long-01-p1-r1 long-01-p2-r1 ...`  then bash ci/wait.sh. The url is in jobs/<id>.urls. Test at home: python3 lab3d/long.py join out.mp4 a.mp4 b.mp4
- Figures, houses, fire (nature3d, lib3d `flame` in ep/mm_01), Chicago and London streets: put what several parts need into lab3d/long01.py, so that all parts look the same.

- Learned with long_01 (2026-12-30): ready to use in lab3d/long01.py: houses (old, London, Chicago, Sweden, suburb, brick skin), frames, fire, smoke, sparks, tornado (part 6), ship, train, people with hats, trees, mood([(t,"day"),..]) for light per shot, `with Set((a,b)):` = things seen only in these seconds. A movement may run on through a cut there. A part of 30 to 53 s renders in 30 to 40 minutes.
- vidIQ takes a video by link only up to 299 MB: write `CRF=19 bash ~/kit/join_long.sh ...` in the join job (4:17 = 250 MB). The thumbnail goes with the draft (vidiq_upload_image, then thumbnailImageId).

- Music: normally none, only when Ajiv asks (2026-12-30 for long_01: "Add bg music Not same but different at different places"). Tool lab3d/long_music.py + <folder>/music/cues.json: a different short track per chapter (ElevenLabs music 13 to 22 s each, 10 tracks = 1,463 credits, only in a chat with him), no new render.

## Story material: kit/v3d/long_01_wood_house (script.txt, facts.md, storyboard.md, parts.json). Never re-voice.

## Only one run at a time: a run writes run=<its start> seen=<Berlin time> into STATUS at its start and after every step. If another run was seen less than 75 minutes ago, stop at once and change nothing.
## Stages: the line below is the memory. Change it right after every step and save.
STATUS long_01 | slot=2027-01-02T21:00 | run=none seen=none | voice=done | p1=rendered:long-01-p1-r2 | p2=rendered:long-01-p2-r1 | p3=rendered:long-01-p3-r1 | p4=rendered:long-01-p4-r1 | p5=rendered:long-01-p5-r1 | p6=rendered:long-01-p6-r1 | join=long-01-withmusic-r3 | thumb=done | upload=done:40af5c65-5138-48b9-b971-b7e599d9228b:KzntUFFajH4 | notes=version with music, live Saturday 21:00 Berlin (Ajiv 2026-12-30: "Reschedule the video with music on Saturday at 9"). Old video zrEq33ZSZiQ is private, without a time, never publish it. Own thumbnail was not taken by YouTube: channel probably not verified by phone
Values: open > built (scene ready, stills looked at) > rendering:<job> > rendered:<job> ; join and upload > the url or post id.

## Checks before the upload (all must be true)
Every part PASS; the whole joined video looked at with one picture per second, every joint with 4 pictures before and after; captions spelled as in script.txt; the hook (empty house burns, a hand lifts one nail out of the ashes) is clear without sound; a new picture every 3 to 4 s; no part looks weaker than the others; every claim, label and number is in facts.md; Germany label says "permits 2024"; map only as in the storyboard; fires show houses, light and smoke, never people suffering; voice in sync at 0:10, 2:10 and 4:10; no click at the joints.

# mythical_Minds: long Hindi video for Maha Shivratri (Ajiv, 2026-12-29: "Schedule long video too")
Story: kit/v3d/long_mm_01_hunter (script.txt, facts.md, storyboard.md). Slot Saturday 2027-02-13, 15:00 Berlin (19:30 in India), three weeks before 6 March, only YouTube mythical_Minds (UCpZvgc6Wxc-Wk3YUygiKDvA, Metricool brand 9335946). Same tools and checks as above, with these differences:
- GUIDE_MM.md wins for look, respect, Hindi text and caption (section OUR FIRST HIT: the object of the hook travels through the whole video). spec.json also has "lang":"hi"; headline, labels and captions in Hindi at 16:9 were tested as stills on 2026-12-29 and fit.
- Voice: DONE on 2026-12-29 after Ajiv's yes (Shardul K, one take, 1,666 credits; every line heard correctly). Never again. Tool for other long Hindi voices: kit/voice_long_hi.sh. Parts are cut: lab3d/ep/long_mm_01_p1 .. p6 = 49.625, 46.083, 53.000, 31.500, 36.625, 45.083 s, END in scene.py = that minus 1/24.
- Shared things: lab3d/longmm01.py. Jobs: long-mm-01-p1-r1 and so on, long-mm-01-join-r1.
- Metricool was paid until 2027-01-24. If it cannot post on 13 February, Ajiv uploads the finished file by hand in YouTube Studio.
STATUS long_mm_01 | slot=2027-02-13T15:00 | script=approved | voice=done | p1=open | p2=open | p3=open | p4=open | p5=open | p6=open | join=open | thumb=open | upload=open | notes=

# mythical_Minds long 2: Ugna Mahadev (Ajiv, 2026-12-30: "Great suggestions go ahead" to script, slot and music)
Story: kit/v3d/long_mm_02_ugna (script.txt, facts.md, storyboard.md, parts.json, music/). Slot Sunday 2027-01-17, 15:00 Berlin (19:30 in India), only YouTube mythical_Minds through Metricool brand 9335946. The rules of the hunter section above are valid too (Hindi, respect, GUIDE_MM.md first), with these differences:
- 7 parts: lab3d/ep/long_mm_02_p1 .. p7 = 34.500, 46.458, 44.625, 38.333, 46.667, 35.958, 40.750 s; END in scene.py = that minus 1/24. Never cut or voice again (one take, 1,845 credits).
- Shared things: lab3d/longmm02.py. Jobs: long-mm-02-p1-r1 and so on, long-mm-02-join-r1.
- MUSIC yes (mix tested on 2026-12-30 with the voice only), only added after the join: `python3 lab3d/long_music.py long_mm_02_ugna <joined.mp4> <out.mp4>` on the runner, as in jobs/long-01-withmusic-r3.sh. Tracks and cues.json are ready (9 tracks, 1,605 credits). No music from 200.0 to 210.6 s: the empty courtyard.
- LOOK, Ajiv 2026-12-30 (afternoon): "Make it realistical using tools and skills". This wins over the simple look of mm_10 for this video. Skill .claude/skills/realistic-3d, base file lab3d/real/ubase.py (Indian skin, cloth from the body mesh `wrap`, jata locks, brass lota with the green spot, water stream and drops, cracked ground, hills, dead tree), first shot lab3d/real/ugna_hook.py = 0 to 4.04 s of part 1. Kneeling pose, face behind the hair, camera and light: keep.
- How: stills `bash lab3d/real/utry.sh <id> "<scene.py frames>" "<f1,f2>"` (5 minutes, several rounds); moving picture: one line "<scene.py> <frames>" in lab3d/real/jobs/<id>.txt starts 18 machines, 97 pictures = 13 minutes, a whole part about 2 hours: only when no other render runs. The clip is silent: sound, captions and headline are added after it. This session cannot download artifacts, only releases.
- Hook done on 2026-12-30: ugna-hook-c3 (c2 showed the side of the head; hair is now built for both ends of the movement, headat()) (pleated dhoti, stronger wringing, water over the rim). `pleats()` = hanging cloth, `wrap()` = cloth from the body, both in ubase.py.
- Look approved by Ajiv 2026-12-30: "Looks great to me". FACES: "Yes use higgsfield for face": pictures of the poet and Sushila from Higgsfield, free generations only (0 credits), no sandbox, no uploads. Never a face for Ugna or Mahadev.
- FACES, tested 2026-12-30 (18 free pictures): the tool draws another man every time, with a reference picture even another place. Usable and looking like one couple: kit/v3d/long_mm_02_ugna/faces/poet_1.jpg (day, plain), t_sing.jpg (night, lamp), wife_1.jpg (courtyard, stove). Use only these three, each at most twice with another crop, light and slow camera move (cut the man out and move him against the background, add dust, smoke, flicker). All other moments: 3D from behind, hands, feet, silhouettes, objects. Never two different men as the poet. No new Higgsfield pictures in a scheduled run.
- A face picture needs no 3D render, only ffmpeg or a small Blender scene: this saves machine time.
STATUS long_mm_02 | slot=2027-01-17T15:00 | script=approved | voice=done | music=done | p1=clips-done:ugna-hook-c3(0-4.04s),ugna-p1b-c1(4.04-8.25s);next=8.25s | p2=open | p3=open | p4=open | p5=open | p6=open | p7=open | join=open | thumb=open | upload=open | notes=run=chat-2026-12-30T2030 seen=2026-12-30T20:45
