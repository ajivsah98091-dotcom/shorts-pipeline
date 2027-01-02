Wed Dec 23 00:17:58 UTC 2026
2026-12-23 00:21 UTC builder v2: started
2026-12-23 00:33 UTC builder v2: drafted #40 for 2026-12-23 14:30
2026-12-23T08:51:49Z builder v2: started
2026-12-23T09:08:30Z builder v2: drafted #41 for 2026-12-23 18:30. Note: draft #40 (ee7d4800) shows no planned time in vidIQ
2026-12-23 10:51 builder v2: started
2026-12-23T11:02:26Z builder v2: drafted #42 for 2026-12-23 23:30
2026-12-23 12:51 builder v2: started
2026-12-23T13:12:39Z builder v2: STOPPED, nothing drafted. #43 for 2026-12-24 14:30: r1, r2, r3 all failed qa_voice check 4 (just under the 95% words-heard limit; whisper mishears 'Bag' and 'American' under the music, no audio is cut). All other gates PASS. Slot released to list6; details in kit/usvseu_43/sources.md
2026-12-23T19:51Z builder v2: started
2026-12-23T20:00Z builder v2: drafted #43 for 2026-12-24 14:30
2026-12-24T07:10Z 3D pipeline live: drafted #44 for 2026-12-24 18:30; daily run 10:43 Berlin builds one 3D story for the next day
2026-12-24T09:45Z 3D daily: started
2026-12-24T11:25Z 3D daily: 3d-07-r1 UNKNOWN: all 1040 pictures rendered, but installing ffmpeg on the finish machine took 24 min and hit the 25 min limit; starting again as r2
2026-12-24T12:22Z 3D daily: 3d-07-r2 PASS but not used: label 1.8 m away from its line, blurry snowflake over the sign, captions over the lid; fixed, r3 started
2026-12-24T13:12Z 3D: #44 swapped for the paper look version on YouTube (vc2r_3f26HI; old upload n51zmzK5naA is private, no publish time), Instagram and Facebook, still 2026-12-24 18:30
2026-12-24T13:26Z 3D daily: 07 NOT PUBLISHED, stage stays DRAFTED (post 40b86d5e-a301-4a3d-9567-532fe52b527e, #45, slot 2026-12-25 18:30, video 3d-07-paper-r1 passed all checks). Reason: publishAt was sent 3 times (create, update on the post, update on the destination); each answer showed the slot, but draft_get and post_status show scheduledFor empty every time, also after 90 s, and publishing with an empty time could put it live at once. Waiting for Ajiv's yes, else the next run checks it again. Never make a second draft. Visual issue of 07: kit3d finish() measures label positions for a landscape picture, so labels drift to the middle; scene.py of 07 sets S.render.resolution_x,y=720,1280 before finish(): do the same in new episodes
2026-12-24T13:41Z 3D daily: scheduled #45 for 2026-12-25 18:30 (slot=2026-12-25 18:30; job=3d-07-paper-r1; post=40b86d5e-a301-4a3d-9567-532fe52b527e; minutes=236; attempts=3; fails=0; unknown=1; issue=labels drifted to the middle (fixed in kit3d))
2026-12-24T13:45Z 3D: #44 published early at Ajiv's request (YouTube 14:45, Instagram + Facebook 14:52 Berlin instead of 18:30)
2026-12-24T14:41Z 10K 3D: started
2026-12-24T16:16Z 10K 3D: scheduled #35 for 2026-12-25 18:30 (slot=2026-12-25 18:30; job=10k-01-r2; post=484437260; minutes=94; attempts=10k-01-r1,10k-01-r2; fails=0; unknown=0; stills=6; issue=overlapping wall parts: rail across the window and dark seams, only seen in the full render)
2026-12-24T19:47Z daily check: OK, but YouTube of US vs Europe not re-checked today (vidIQ has 1 credit left, daily credits already used)
2026-12-25T01:55Z 3D: opening test set up (Ajiv: "Yes compare"): side by side 12, 14, 20 against normal 04, 10, 17; queue order 12 04 14 10 20 17; rules and winner rule in lab3d/GUIDE.md
2026-12-25T09:45Z 3D daily: started
2026-12-25T10:49Z 3D daily: scheduled #46 for 2026-12-26 18:30 (slot=2026-12-26 18:30; job=3d-12-r2; post=eb2c2253-3085-444b-b7c8-512743b8c5eb; minutes=64; attempts=3d-12-r1,3d-12-r2; fails=0; unknown=0; stills=5; open=side; issue=country tag wrong for one frame at two cuts: where-times must be rounded down to the picture of the cut (r2 only new tags, no new render))
2026-12-25T12:21Z 10K 3D: 11 and 12 held on purpose (Ajiv): Germany 1923 is built by hand in the realistic look; Monday 2026-12-28 has nothing to make
2026-12-25T13:34Z 10K 3D: story 11 first scene in the realistic look is ready (real-thief-c1), waiting for Ajiv's opinion
2026-12-25T14:06Z 10K 3D: Ajiv likes the realistic look ("Great"); building the rest of story 11 by hand, he sees it before it is scheduled
2026-12-25T17:02Z 10KF story 11 (realistic, built in chat): scheduled #36 for 2026-12-29 18:30 (post=485752456 th=485752537); Ajiv's yes in chat 2026-12-25 after the rough version
2026-12-25T18:26Z 10KF #36 moved to 2026-12-25 19:23 (Ajiv: "Post it now"); new ids post=485840636 th=485840652; slot 2026-12-29 is empty again. Threads post of #35 failed (Container Publication failed), not posted again
2026-12-25T19:42Z daily check: OK
2026-12-26T01:25Z audit in chat (Ajiv: make sure everything works as planned): queue dry run OK for US 35 36 37 04 and 10KF 12 13 14 15; words.json of 12-15 fixed (was a plain list, comp3d.py needs dur/words); all seven pass comp3d.py with test pictures; realistic renderer OK (real-audit-1226); Drive and Kokoro lines in the tasks corrected
2026-12-26T09:45:05Z 3D daily: started
2026-12-26T10:47:52Z 3D daily: story 35 (EP47) rendered (3d-35-r1 PASS) and all checks passed; publish call answered verification_required (youtube_mfa): only Ajiv can do it; nothing uploaded to YouTube, draft 266e75b8-a474-42c8-8df9-3982465108e2 waits for slot 2026-12-27 18:30. Instagram/Facebook post follows once YouTube is scheduled. Stills: 7 rounds; issue=objects outside the picture (can, truck, orange hydrant) until the camera angles were worked out
2026-12-26T13:46:53Z 35: two YouTube verification links expired before Ajiv used them; asked vidIQ for a separate sign-in link (vidiq_authorize_with_youtube). Post still an unsent draft. YouTube publishing stops for every video until this sign-in works
2026-12-26T18:19:32Z 35: tried again in chat, vidIQ still asks for the YouTube sign-in; draft unsent, slot 2026-12-27 18:30
2026-12-26T18:21Z 3D daily: scheduled #47 for 2026-12-27 18:30 (slot=2026-12-27 18:30; job=3d-35-r2; post=266e75b8-a474-42c8-8df9-3982465108e2; minutes=516; attempts=3d-35-r1,3d-35-r2; fails=0; unknown=0; stills=7; issue=things out of the picture (can, truck, orange hydrant) until the camera angles were right; r2 = quieter music and effects on Ajiv's wish; YouTube sign-in needed before publishing)
2026-12-26T18:22:18Z 35: Ajiv signed in, YouTube scheduled 2026-12-27 18:30 (Dv4jdlf4p08), Instagram + Facebook 487116908
2026-12-26T19:42Z daily check: OK
2026-12-26T21:47Z 10K 3D: scheduled #37 for 2026-12-26 18:30 (slot=2026-12-26 18:30; job=10k-26-r3; post=487358857; minutes=186; attempts=10k-26-r1,10k-26-r2,10k-26-r3; fails=0; unknown=0; stills=5; issue=too slow at 55 s: pauses in the voice; shortened with retime.py)
2026-12-27T09:45Z 3D daily: started
2026-12-27T11:10Z 3D daily: scheduled #48 for 2026-12-28 18:30 (slot=2026-12-28 18:30; job=3d-36-r2; post=1a38aa75-7e66-4900-9166-fd8bc013f527; minutes=85; attempts=3d-36-r1,3d-36-r2; fails=0; unknown=0; stills=7; issue=country tag one picture too long at a cut (where-time 42.6 lies after the picture at 42.583: use the picture's own time, rounded down); movements that cross a cut were frozen by cut_holds until they ended before the cut)
2026-12-27T14:41:58Z 10K 3D: started
2026-12-27T16:43Z 10K 3D: scheduled #38 for 2026-12-27 18:30 (slot=2026-12-27 18:30; job=10k-24-r2; post=488441404; minutes=1125; attempts=10k-24-r1,10k-24-r2; fails=0; unknown=0; stills=7; issue=two rats floated beside the pile in the last shot, only seen in the full render; check the height of everything that sits on a pile)
2026-12-27T18:11Z 10K 3D: scheduled #39 for 2026-12-28 18:30 (slot=2026-12-28 18:30; job=10k-17-r1; post=488565349; minutes=88; attempts=10k-17-r1; fails=0; unknown=0; stills=6; issue=things on the table ran into each other during the swaps, found in the every-6th-picture check before the render)
2026-12-27T19:42Z daily check: OK
2026-12-28T09:45Z 3D daily: started
2026-12-28T11:17Z 3D daily: scheduled #49 for 2026-12-29 18:30 (slot=2026-12-29 18:30; job=3d-37-r1; post=83d2e62b-812d-4fd1-8b20-150017401ddb; minutes=92; attempts=3d-37-r1; fails=0; unknown=0; stills=7; issue=movements whose last key sat exactly on a cut stood still for the whole shot (airplane, bikes, smoke): end them 0.06 s before the cut; black corners where two boxes of one front lie in the same plane)
2026-12-28T14:42Z 10K 3D: started
2026-12-28T16:01Z 10K 3D: scheduled #40 for 2026-12-29 18:30 (slot=2026-12-29 18:30; job=10k-14-r1; post=490273796; minutes=79; attempts=10k-14-r1; fails=0; unknown=0; stills=6; issue=the banker's coat stuck through the open chest lid and sheets of paper vanished in the air, both found in the every-6th-picture check before the render)
2026-12-28T19:10:49Z MM 3D: started
2026-12-28T19:42Z daily check: OK
2026-12-28T20:49Z MM 3D: scheduled #2 for 2026-12-29 15:00 (slot=2026-12-29 15:00; job=mm-02-r1; post=490811417; minutes=99; attempts=1; fails=0; unknown=0; stills=6; issue=a lathe() ring closes with a flat cap and hid the leaf in the pan: use an open strip for rings; a rolling coin dips into the pan for a few pictures at 20.4 s, seen only in the full render)
2026-12-28T22:03Z MM 3D: scheduled #3 for 2026-12-31 15:00 (slot=2026-12-31 15:00; job=mm-10-r1; post=490938163; minutes=113; attempts=1; fails=0; unknown=0; note=flagship made in the chat with Ajiv)
2026-12-29 09:44 UTC 3D daily: started
2026-12-29T10:36Z MM 3D: #2 moved from 15:00 to 11:40 because Ajiv wrote 'Upload it now'; new Metricool id 491807885
2026-12-29T11:18Z 3D daily: scheduled #50 for 2026-12-30 18:30 (slot=2026-12-30 18:30; job=3d-03-r2; post=633cae41-2390-48f1-95eb-2be3ad14e7ef; minutes=93; attempts=3d-03-r1,3d-03-r2; fails=0; unknown=0; stills=6; issue=children parented after visible() stayed visible in the first shot; flag made of square cells had a jagged edge; walls and floors too short showed slivers of sky, seen only full size in r1)
2026-12-29T14:41Z 10K 3D: started
2026-12-29T17:06Z 10K 3D: scheduled #41 for 2026-12-30 18:30 (slot=2026-12-30 18:30; job=10k-25-r2; post=492485967; minutes=144; attempts=10k-25-r1,10k-25-r2; fails=0; unknown=0; stills=7; issue=shadows behind a door jumped to full size because their first key lay just before the cut, seen only in the full render; put the first key on the cut)
2026-12-29T19:41Z daily check: OK
2026-12-29T21:31Z MM 3D: scheduled #4 for 2026-12-31 15:00 (slot=2026-12-31 15:00; job=mm-11-r4; post=492955344; minutes=116)
2026-12-30T09:45Z 3D daily: started
2026-12-30T11:14Z 3D daily: scheduled #51 for 2026-12-31 18:30 (slot=2026-12-31 18:30; job=3d-04-r2; post=5be060a0-e33d-4a97-b472-37e45baafd67; minutes=89; attempts=3d-04-r1,3d-04-r2; fails=0; unknown=0; stills=7; open=one; issue=the straight apostrophe of the font stood alone on the road and read as the letter I, seen only in the full render r1; use the round apostrophe from glyph() in ep 04)
2026-12-30T14:41Z 10K 3D: started
2026-12-30T15:56Z 10K 3D: scheduled #42 for 2026-12-31 18:30 (slot=2026-12-31 18:30; job=10k-18-c1; post=494394652; minutes=75; attempts=10k-18-r1,10k-18-c1; fails=0; unknown=0; stills=6; issue=the headline covered the man's face in the first picture and slid over the first cut; fixed by a lower camera aim and head_end 0.4 s before the cut)
2026-12-30T19:11Z MM 3D: started
2026-12-30T19:42Z daily check: 10KF Instagram was disconnected at 18:30, posted again 19:52 (published); all other posts OK; tomorrow ready
2026-12-30T22:06Z MM 3D: scheduled #5 for 2027-01-02 15:00 (slot=2027-01-02 15:00; job=mm-04-r2; post=495059815; minutes=175; attempts=mm-04-r1,mm-04-r2; fails=0; unknown=0; stills=9; issue=Hanuman stood 4 cm above the floor, seen only full size in r1; measure the lowest foot point and set the root height)
2026-12-30T22:55Z MM 3D: #5 (04 Hanuman pearls) posted now instead of 2027-01-02, with devotional music (mm-04-r3), YouTube and Instagram mythical__minds77, on Ajiv's word in the chat 2026-12-30; the slot 2027-01-02 is free again
2026-12-31T09:45Z 3D daily: started
2026-12-31T12:06Z 3D daily: scheduled #52 for 2027-01-01 18:30 (slot=2027-01-01 18:30; job=3d-45-r2; post=82c12725-d392-49cc-8892-0d82a4f7cd69; minutes=141; attempts=3d-45-r1,3d-45-r2; fails=0; unknown=0; stills=6; issue=the man in the window stood exactly behind the walker's head and looked like red ears, seen only in the full render r1; check who stands behind a head. Maps of Michigan need lab3d/maps/great_lakes_states.json (see ep 45), else the lakes are land)
2026-12-31T13:09Z MM: #6 (12 Bhishma, pillow of arrows, picture story with music, mm12-final-r2) scheduled for 2027-01-12 15:00, YouTube and Instagram mythical__minds77, Metricool 496106455, on Ajiv's word in the chat
2026-12-31T14:42 10K 3D: started
2026-12-31T16:20Z 10K 3D: scheduled #43 for 2027-01-01 18:30 (slot=2027-01-01 18:30; job=10k-19-r1; post=496423949; minutes=98; attempts=10k-19-r1; fails=0; unknown=0; stills=6; issue=the headline covered the visitor's face in the first shot and blue sky showed through the floor gaps, both seen only in the stills with the paper look; fixed with head_y 285 and a plate under the floors)
2026-12-31T19:42Z daily check: long video KzntUFFajH4 (wood houses) is already public on YouTube, plan was Saturday 2027-01-02 21:00; Ajiv must decide; all daily posts OK, tomorrow ready
2026-12-31T20:05Z long_01: Ajiv made KzntUFFajH4 public himself (his word in the chat), nothing to fix
2027-01-01T09:45Z 3D daily: started
2027-01-01T11:20Z 3D daily: scheduled #53 for 2027-01-02 18:30 (slot=2027-01-02 18:30; job=3d-10-r2; post=32a486cf-9fac-415a-b631-08b169d44fd6; minutes=95; attempts=3d-10-r1,3d-10-r2; fails=0; unknown=0; stills=7; open=one; issue=the heap of noodles hovered over the plate (the core ended above it) and one shot stood still for 0.8 s, seen only in the full render r1; let every heap touch its plate and keep something moving until the cut)
2027-01-01T14:42Z 10K 3D: started
2027-01-01T16:59Z 10K 3D: 10k-20-r1 UNKNOWN: two slow render machines hit the 60-minute limit (1151 of 1287 pictures); scene made a third cheaper (no light tree, glowing tickets are not lamps), started again as r2
2027-01-01T17:51Z 10K 3D: scheduled #44 for 2027-01-02 18:30 (slot=2027-01-02 18:30; job=10k-20-r2; post=498082020; minutes=189; attempts=10k-20-r1,10k-20-r2; fails=0; unknown=1; stills=6; issue=render too slow: thousands of glowing tickets counted as lamps, two machines hit the 60-minute limit; switched off lamp sampling and the light tree, a third faster with the same look)
2027-01-01T19:11Z MM 3D: started
2027-01-01T19:45Z daily check: OK
2027-01-01T20:01Z 10K 3D: scheduled #45 for 2027-01-03 18:30 (slot=2027-01-03 18:30; job=10k-28-c2; post=498275134; minutes=0; test=sculta_props_20s)
2027-01-01T22:06Z 10K 3D: scheduled #46 for 2027-01-04 18:30 (slot=2027-01-04 18:30; job=10k-29-r1; post=498447733; minutes=; look=realistic; made=chat)
2027-01-01T22:53Z 10K 3D: scheduled #47 for 2027-01-06 18:30 (slot=2027-01-06 18:30; job=10k-30-r1; post=498509656; minutes=0; look=realistic; made=chat)
2027-01-01T23:17Z MM 3D: scheduled #7 for 2027-01-02 15:00 (slot=2027-01-02 15:00; job=mm07-final-r3; post=498537902; minutes=246; attempts=mm-07-r1,mm-07-r2,mm07-final-r3; fails=0; unknown=0; stills=9; issue=a tear popped up in the middle of the air and three bare chested pupils without beards looked like women, both seen only in the full render r1; start falling things outside the frame, give men beards in near shots)
2027-01-01T23:30Z MM 3D: Ajiv asked to upload 07 at once; YouTube refused at 00:23 Berlin (Metricool: Quota exceeded, Video Uploads per day); nothing went live; same post moved back to 2027-01-02 15:00, its id is now 498554030
2027-01-01T23:50Z MM 3D: Ajiv asked in the chat for story 07 on Instagram too (only this video): live since 00:43 Berlin, Metricool post 498567036; YouTube stays at 15:00 (post 498554030)
2027-01-02T09:45Z 3D daily: started
2027-01-02T10:19Z MM 3D: 07 live on YouTube since 11:10 Berlin (asked by Ajiv), https://www.youtube.com/shorts/TxICoxGNF80, post 499187474; nothing is left for 15:00
2027-01-02T11:35Z 3D daily: scheduled #54 for 2027-01-03 18:30 (slot=2027-01-03 18:30; job=3d-38-r2; post=02e20505-4741-436c-80de-b6be02fa5d27; minutes=110; attempts=3d-38-r1,3d-38-r2; fails=0; unknown=0; stills=7; issue=brick rows and a board appeared in the middle of the air and a stack of bricks had a black gap, seen only in the full render r1; let falling things start above the picture. Rain and drops are flat: seen from the side use rainx() of ep 38)
2027-01-02T14:42:06Z 10K 3D: started
2027-01-02T14:42:20Z 10K 3D: stopped, nothing to make (state.py next = NONE): slots 2027-01-03, 01-04 and 01-06 already have videos 28, 29 and 30; next free slot is Fri 2027-01-08
