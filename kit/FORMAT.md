# === S-WEEK 2026-12-26 RETENTION LEARNINGS (OVERRIDES older format rules where they conflict) ===
#   EVIDENCE (vidIQ 2026-12-26; YT analytics only up to 12-23, so the 3D videos have public view counts but no stayed % yet):
#     3D story #45 The Invisible Fire Hydrant = 31,633 views in ~27 h = 29x the median list video (1,080; #32-#39). 3D #44 box springs 1,278 @~55 h.
#     List videos #32-#39, stayed % (engagedViews/views): home OBJECT lists (kitchen, garden, heating) median 53.4% / 1,088 views;
#     ADMIN lists (internet contracts 38.9%, moving rules 39.7%, mail 53.3%) median 39.7% / 569 views; holidays 49.0% / 1,260 views.
#     Titles: curiosity titles 52.5% / 1,145 views vs "X vs Y: 6 differences" 49.5% / 955 (weak, n=4 vs 4).
#     Slots: every measured video went out at 18:30 (one at 20:30); 14:30/23:30 never ran -> no slot evidence.
#   CHANGES FOR 2026-12-27 .. 2027-01-02 (3 at most; the OPENING TEST in lab3d/GUIDE.md and every hard rule stay untouched):
#   W1 TOPIC = A THING YOU CAN SEE THAT HIDES OR DOES SOMETHING UNEXPECTED (hydrant family: street furniture, house parts, appliances).
#      No paperwork, contracts, fees, registration, tax or customer-service topics (admin lists stayed 39.7% vs 53.4%).
#   W2 ONE SEQUEL PER HIT: a video at >= 5x the channel median at 48 h gets ONE follow-up story about the same kind of object within 7 days
#      (#47 "The Fire Hydrant That Says No", 12-27, is the first). Never two in a row; the variety rule stays.
#   W3 TITLE = OBJECT + IMPOSSIBLE CLAIM, max 6 words before " | US vs EU #NN", no "vs", no "differences" (weak evidence, re-measure).
#   JUDGE ON 2027-01-02 (one vidiq_channel_analytics call, dimension video): #44-#50 at >= 48 h: views, stayed %, avg % viewed.
#      W1 works if the median 3D story has >= 55% stayed and >= 2,000 views. W2 works if #47 gets >= 3x the median of the other 3D stories.
#      W3 is kept unless titled videos fall below 50% stayed. Goal-window target (until 2027-02-13): median stayed >= 60%.
# VALID SINCE 2026-12-24: BOTH CHANNELS MAKE ONE 3D STORY A DAY, POSTED AUTOMATICALLY AFTER ALL CHECKS. Rules: CLAUDE.md, lab3d/GUIDE.md (US vs EU), lab3d/GUIDE_10KF.md (10,000 Futures).
#   US vs EU: YouTube through vidIQ, Instagram + Facebook through Metricool (brand 7740729). 10,000 Futures: YouTube, Instagram, Facebook, TikTok through Metricool (brand 7610598). Metricool is paid until 2027-01-24.
#   Voice: ElevenLabs Theo again since 2026-12-26 (Starter plan until 2027-01-25), only in a chat with Ajiv. Everything below about daily or weekly approvals, three uploads a day, lists, Kokoro as the only voice and "Metricool is not paid" is history.
# S37 FREE OPEN-SOURCE VOICE (Ajiv 2026-12-18: ElevenLabs cancelled, "replace the fall back to open source for voice"). OVERRIDES the
#   voice rules of S1/S3/S33 and every "ElevenLabs refuses -> draft nothing" line.
#   From 2026-12-23 19:00 Berlin: ONLY Kokoro. Never call ElevenLabs speech after that (free-plan audio has no commercial licence).
#   Before that: Theo as usual; if ElevenLabs fails, is out of credits or asks for payment, use Kokoro in the same run.
#   HOW: write script.txt, then pass "kokoro" where the voice URL goes: `bash ~/kit/usvseu_job.sh <NN> "<REASON>" "kokoro"`. No take, URL or
#   credits needed. Voice bm_george (Kokoro-82M, Apache 2.0); "kokoro:<voice>" picks another. voice_source.txt records which one was used.
#   New wording: delete raw.mp3, voice.mp3, words.json and voice_source.txt in the episode folder, then run a new job id.
#   [tags] do nothing. Scripts stay 45-60 words (about 25-27 s). Caption disclosure: "Voice AI-generated (Kokoro, open source).
#   Music AI-generated (ElevenLabs)." The music track stays: it was made while the plan was paid.
#   Tested 2026-12-18 on scripts #37 and #38: QA_ALL PASS on both.
# S35 THREE US vs EU VIDEOS A DAY (Ajiv 2026-12-12 "plan 3 uploads a day on this channel"). OVERRIDES S34's one-per-day + Thursday.
#   From 2026-12-19: slots 14:30 / 18:30 / 23:30 Berlin (US morning / EU evening + US lunch / US evening) = vidIQ free plan's 3 YouTube
#   uploads a day. Builder runs 09:47, 11:47, 13:47, 20:47 (one video per run, earliest free slot up to today+7, claims it with a BUILDING
#   queue line first). Captions: "Next at HH:MM (Berlin): <next slot's list>"; follow band = next slot. Weekly yes: Wednesday 19:13 run lists
#   Thu..Wed drafts; after the yes it publishes each date's 3 drafts at 09:05 that date (send_later). Variety: never two videos in a row on
#   the same room/theme. Performance check once a day (09:47). Cost: ~3 ElevenLabs takes a day (~200 credits each).
# S34 WEEKLY APPROVAL - US vs EU (Ajiv 2026-12-12: no daily "post it" -> chose "One yes per week"). OVERRIDES the daily-approval parts of S30.
#   vidIQ publishes only after Ajiv approves the shown drafts; YouTube locks uploads from an unaudited own API project as private, so a yes
#   is needed - but one per week is enough. Daily builder (09:47) makes ONE video for the next free date (tomorrow .. today+7) and leaves a
#   vidIQ draft for that date 18:30 (queue line "DRAFTED vidIQ <postId> for <date> 18:30 (awaiting weekly yes)"); it never publishes.
#   Thursday 12:13 approval run lists all waiting drafts, one yes -> publishes them (vidIQ free plan: max 3 YouTube uploads/day, resets 09:00
#   Berlin; the rest via send_later 09:05 next days). Captions' "Tomorrow at 18:30" = the next date's queued topic. Backlog #32-#38 approved
#   2026-12-12 for 12-12..12-18; #39 parcels is 12-19.
# S33 GITHUB PIPELINE - BOTH CHANNELS (Ajiv 2026-12-12 "as planned lets put everthing on github to reduce cost"). OVERRIDES every
#   Higgsfield-sandbox instruction below (sandbox_exec, ~/kit restore from cloudfront, media_upload/cloudfront URLs).
#   Home of the kit = public GitHub repo ajivsah98091-dotcom/shorts-pipeline (kit/ = ~/kit, hf/ = ~/hf). Renders run FREE on GitHub Actions
#   (public repo = unlimited minutes); nothing runs in the paid Higgsfield sandbox any more. Never use Higgsfield for this pipeline.
#   Session: add_repo (push) -> git clone --depth 1 -> edit text files (script.txt, story.md, build.py EDIT block, ledgers, queue) and run the
#   pure-Python gates locally (qa_script.py, qa_topic.py) -> write jobs/<id>.sh -> commit + push -> `bash ci/wait.sh <id>` (~5-7 min) ->
#   read jobs/<id>.log + look at kit/<ep>/snap.jpg and frames.jpg with the Read tool -> the public mp4 URL is in jobs/<id>.urls.
#   One-line jobs:  US vs EU  `bash ~/kit/usvseu_job.sh <NN> "<S23 REASON>" "<ElevenLabs full_res_url>"`
#                   10KF      `bash ~/kit/tenkf_job.sh <topic>_<MMDD> "<S23 REASON>" "<ElevenLabs full_res_url>" [T|auto]`
#   Each does: voice_in.sh (raw.mp3 untouched, voice.mp3 = leading-silence trim only, words.json) -> build -> end card/band -> lint ->
#   6 snapshots (snap.jpg) -> render (~2 min) -> mix_std -> every QA gate -> cover.jpg + frames.jpg -> final.mp4 + cover.jpg as GitHub
#   Release assets. Exit/rc 0 + "RENDER_QA: PASS" = postable. Re-run after a fix: new job id with -r2/-r3 and "" as the URL (the take
#   is already in git; NEVER a second ElevenLabs take for a re-run). vidIQ takes the Release URL directly (tested 2026-12-12, #38).
#   Runner = ubuntu-24.04 (ffmpeg 6.1), faster-whisper 1.2.1 / av 18.1.0 pinned like the sandbox; parity test #38: same frames, QA_ALL PASS.
# S32 PAPERCRAFT LOOK - BOTH CHANNELS (Ajiv 2026-12-01 "Can we use papercraft? ... Use this from tomorrow's automation").
#   Look: construction-paper world in the brand colours - navy paper background with torn paper hills, cream paper strips for titles and the
#   hook, blue paper (#8FA6FF) = USA / gold paper (#FFD166) = Germany, green (#5EF0B0) and red (#FF5C6C) paper chips, every object cut out like a
#   sticker (white edge + soft shadow), stop-motion "boil" jitter 8 steps/s. Drawn in code: NO AI images/clips, no credits, facts/timing stay exact.
#   Kit: ~/kit/paper/paper.css (CSS variables --grain/--grainw/--cut + rules) and ~/kit/paper/boil.js (call boil(t) in render()).
#   US vs EU: already built into ~/hf/usvseu_list (tpl.txt + build.py wrap titles/hook in <span class="ps">) - just use the template.
#   10KF: the motion world copied from the latest 10KF project must ALSO get the paper look: paste paper.css into its <style> (background, pill,
#   strips), give every world object/card filter:var(--cut) and a paper fill (background:var(--grain),<brand colour>), wrap big titles in
#   <span class="ps">, add boil.js before render() and call boil(t) inside it (extend the BOIL selector with the world's object classes). Keep the
#   number wheel, captions and brand colours. Check snapshots: text must stay readable (dark ink on light paper, white captions on navy).
#   The S31 opening test is unaffected: every video from #28 on is paper, so A vs B stays a clean comparison.
# S31 RETENTION FIXES - US vs EU (Ajiv 2026-12-01 "Apply fixes"). OVERRIDES the S25 script shape, V4 and the S23 end-card MODE for US vs EU.
#   Evidence (YT analytics 10-20..11-30, 23 Shorts): 20 of 23 stalled at ~1.0-1.8K views whatever the avg % viewed (42-96%, median 70%).
#   The gate is the SWIPE: stayed = engagedViews/views was 69% on the #21 hit vs median 48% (34-58%). #24/#26 lost 51-71% of the remaining
#   viewers in the last 2-3 s at the end card; #26/#27 lost 15-20% at 5-8 s while item 1 built up; #24-#27 kept 32-46% to the 90% mark vs 64% on #21.
#   1 OPENING A/B TEST (one variable): template ~/hf/usvseu_list OPEN='A' (title card over room 1, like #21) or 'B' (cold open: frame 0 = the
#     weirdest room already showing both sides + a 2-line surprising fact/question, small 3rd line "US vs GERMAN X · 6 DIFFERENCES").
#     S31 VERDICT (weekly run 2026-12-26, #32-#39 = 4 B vs 4 A): B median stayed 52.5% vs A 49.5% (+3.0 pts < 5); avg % viewed B 65.7 vs A 65.8 -> A STAYS the default. Moot: the list format was replaced by 3D stories on 12-24.
#     Schedule: #28 B, #29 A, #30 B, #31 A, #32 B, #33 A. Decision rule (set BEFORE the test): B becomes default only if its median stayed %
#     at 48 h is >= 5 points above A's AND its average % viewed is not more than 5 points lower; otherwise A stays. Log "open=A/B stayed=xx%"
#     in video_log.csv notes for every video. Everything else stays the same between A and B (topic family, length, ending).
#   2 FIRST ITEM FAST: open line <= 9 words, item 1 starts by ~2.6 s (build.py warns), the German side is on screen within ~1.2 s of each item.
#   3 NO SEPARATE END CARD: no spoken question, no spoken "Tomorrow" teaser; the script ends on the landing line. The follow reason (S23, still
#     required) is a band at the top: `python3 ~/kit/endcard.py <dir> usvseu <BAND_T> "<REASON>" --band` (BAND_T printed by build.py); it hides
#     0.45 s before the end and the last frame returns to frame 0 = seamless loop. Tomorrow's topic goes in the caption ("Tomorrow at 18:30: ...").
#   4 HOME FAMILY FIRST: rooms, appliances, household rules (home, bathroom, kitchen, bedroom, laundry, windows). Road/driving and money-shock
#     topics are parked until the test is measured (#16 rest-stop toilets 34% stayed, #13 driving licence 28 views). Autobahn is PARKED.
#   METRIC: judge every video by stayed % (engagedViews/views from vidiq_channel_analytics, video dimension) at 24-48 h; target >= 60%.
#     Exact "stayed to watch vs swiped away" needs the vidIQ browser extension (vidiq_channel_analytics_extended shorts_stayed_to_watch).
#   10KF unchanged (no YouTube retention data until its channel is connected in vidIQ).
#   #28 (built 2026-12-01): 47 question-style words read in 17.7 s (estimate said 23.9) -> qa_script now x0.74 for >=3 "Thing?" openers and needs est 21.5-29.5 s: story-question scripts ~58-64 words.
# S30 POSTING VIA vidIQ (Ajiv 2026-12-01 "no metricool abbo yet ... Use vidiq"). Metricool is not paid: never call it.
#   Autopilot runs end at a ready vidIQ draft for 18:30 + report "Reply post it"; publish only after Ajiv's reply in that run.
#   Account gate BEFORE the voice take (no connected account = no voice credits spent). Ids + standing choices: ~/kit/POSTING.md.
# S29 STORY FIRST - BOTH CHANNELS (Ajiv 2026-11-22 "all that matters is storytelling ... use /find-skills to fix this"). OVERRIDES the STRUCTURE/SCRIPT-SHAPE lines in the autopilot prompts where they conflict.
#   Sources adapted: social-media-skills/skills storytelling-and-narrative (BEATS), jtydhr88/screenwriting-skills sw-story-structure (premise questions, value turn per beat, setup-develop-turn-land),
#   wshobson/agents data-storytelling (numbers need meaning, rule of three). Diagnosis: our scripts narrate calculations/catalogues: no person, same answer every time (10KF), no why (lists),
#   8 numbers in 28 s, the winner never pays a price, the last spoken line is an ad. Only real share event so far = the one story video (driving licence, Jake & Lukas: 16 shares).
#   BEFORE THE VOICE TAKE write <kit dir>/story.md with: 1 WHO (10KF: "you" = the viewer; US vs EU: Jake, an American, meets Germany - Lukas only as the guide; label "illustrative characters" in the caption)
#   2 WANTS  3 COST / OBSTACLE (the winning path must cost something visible)  4 TURN (the moment the expectation flips; must surprise someone who has seen our last 5 videos)
#   5 FEELING (one: relief, pride, envy, laughter, "wait, what?")  6 LANDING LINE (the last spoken line before "Tomorrow" = punchline/meaning, never a number dump).
#   If any field is weak, change the topic or angle - not the wording. Every beat must change something (+/-); a beat that only adds information gets cut.
#   10KF "TWO FUTURES": stake first ("Inherit $100K at 30, or $500K at 60?"), then YOU live both futures at 2-3 checkpoints in life images ("at 52 you stop working; the other you is still commuting").
#     Max 3 spoken numbers, each translated once into a life image. The answer must be genuinely uncertain: rotate winners, show when the obvious path loses (fees, dying early, bad timing, rent cities).
#   US vs EU "THE NEWCOMER": the 6-item list is Jake's first week/day in Germany in time order; each item = expectation -> German reality -> why (one clause) -> Jake's reaction (ITEMS react='<Noto code>' face);
#     item 6 = the turn that flips his judgment (e.g. "...and now he does it at home"). Keep ~50 words (qa_script length gate). Visible objects only (S27).
#   ENDING: the landing line is the last real line; the spoken teaser stays <= 4 words ("Tomorrow: Germany's silent Sunday..."), the reason lives on the end card + caption.
#   Report: paste the 6 story.md lines into the morning report.
# S28 LIST SCRIPT LENGTH + END TEST (2026-11-21, US vs EU #26 supermarket): list scripts ran 31-35 s because Theo pauses at every period.
#   qa_script.py now estimates voice length for usvseu scripts (0.417 s/word + 0.31 s/stop + 0.30 s/comma; fitted on real takes) and FAILS above 29.5 s
#   -> US vs EU list scripts = ~48-54 words: item lines like "Carts? Free in America, a coin in Germany." (one stop + one comma each). 10KF scripts keep the 60-85 word rule.
#   #26 tests "no spoken question line" (question only in caption + first comment) to cut the end; compare its end drop and comments with #21/#23.
# S27 LIST RETENTION FIXES (Ajiv 2026-11-21 "only one video crossed 13K, why? analyze the retention"). Data (Metricool YT avg view duration / length):
#   #21 home 19 s / 30.7 s = 62% -> 13.2K views | #19 laundry 54% -> 1.76K | #22 window 42%, #23 writing 38%, #18 blankets 42% -> all stuck at 1.1-1.5K (YouTube's test pool).
#   IG 3-s hold: #21 72.6% | #22 68.6% | #23 60.6% | #24 home PART 2 55.8% (493 plays) -> the new list videos held WORSE than #21 and even the single-question videos.
#   Causes found in frames: (1) the S25 template showed the SAME emoji on both sides (train/train, kid/kid, pencil/pencil) -> no visible difference;
#   (2) items drifted to statistics (65.5% vs 53%, 83% vs 47%, 34.5M riders) = reading homework; #21's items were objects you see in 1 second (window, outlet, door knob, pillow, shutters, kitchen);
#   (3) weaker hooks (writing formats, "6 MORE" needs part 1); (4) 31-32 s long vs 26-29 s.
#   RULES from 2026-11-22 (build.py now enforces 1+2):
#   - every item = two DIFFERENT visible objects/habits (US door KNOB vs German LEVER); never the same icon both sides; draw html_us/html_eu when no emoji fits.
#   - no percentage / statistic / ridership items; max ONE number item and it must be simple and big (230 V, 10 PM). Values 1-2 words.
#   - list topic = a PLACE or MOMENT everyone has (home room by room, kitchen, bathroom, supermarket, school, car, office, kid's birthday, doctor visit). No abstract topics (formats, laws).
#   - sequels only use the ORIGINAL hook words (no "6 MORE" on frame 0; PART 2 chip only), and only the objects-type items.
#   - voice 26-29 s (58-64 words); item 6 = most visual + shareable.
# S25 LIST FORMAT FOR EVERY US vs EU VIDEO (Ajiv 2026-11-18 "can't we make every video in the same format, even better by analyzing its drawbacks"):
#   Why: #21 "American home vs German home: 6 differences" = 10.9K YT views in 2 days (7.3x usual, shared more), avg view 0:26 = 84.1%, curve starts >100% (rewatches)
#   and stays ~75-80% to the end; IG 3,119 plays, 17.8 s avg watch. Drawbacks seen: (a) ~20% lost in the first quarter, (b) big drop only in the last ~2 s at the end card,
#   (c) only +4 subs per 10.9K views, (d) IG shares 1.
#   TEMPLATE ~/hf/usvseu_list (build.py EDIT block = HOOK, ITEMS x6, QK, TEASE, PART; README in its docstring). Copy to ~/hf/usvseu<NN>L. Fixes built in:
#   (a) frame 0 says "6 DIFFERENCES" + 6 progress dots (one per item, all 4 brand colours from frame 0) and item 1 starts by ~2.6 s; each item ~3.6 s, one fact, one object per side;
#   (b) item 6 = the WEIRDEST / most shareable one, red "THE WEIRDEST" stamp + flash; question "How many match yours?" with 0-6 bubbles <= 1.8 s; teaser <= 2 s;
#   (c) S23 end card reason names the NEXT list ("6 MORE HOME DIFFERENCES"); sequels of hits get PART='PART 2'; (d) caption "Send this to someone who ..." + "Comment your number 0-6".
#   Script 62-74 words, 26-30 s: "<A> versus <B>: six differences." / "One: <thing>. America <x>, Germany <y>." x5 / "And the weirdest: <thing>. ..." / "How many match yours?" / "Tomorrow: <max 5 words>...".
#   qa_topic type = list6 (no item may repeat a ledger topic as its main point). qa_script must PASS. S20 single-question motion (usvseu_motion) = fallback only.
#   Plan 2026-11-19..24 is in topic_queue.md (S25 LIST lines): 19 written differently (date first, promised), 20 home PART 2, 21 train, 22 supermarket, 23 Sunday, 24 Autobahn.
# S23 REASON TO FOLLOW ON EVERY VIDEO (Ajiv 2026-11-16 "on each video put a reason at the end to follow"; both channels, from 2026-11-19):
#   endcard.py now REQUIRES a 4th argument: `python3 ~/kit/endcard.py <project_dir> <usvseu|10kf> <T> "<REASON>"`.
#   REASON = what the viewer gets by following = the payoff of TOMORROW's queued video, as a curiosity gap, answer NOT given, <= 28 characters,
#   e.g. 10KF "IF 55 BEATS 65", "HOW MUCH LUNCH REALLY COSTS"; US vs EU "WHO WRITES THE DATE RIGHT", "WHY GERMANS HATE CARPET".
#   The bottom band then reads "FOLLOW TO SEE" (white) + REASON (gold) above the handle and FOLLOW button. On screen only: still NO spoken follow line (V3).
#   Caption + first comment keep "Tomorrow: <question>. Follow so you don't miss it." Look at one teaser frame with the end card before the full render.
# S21 BRAND END CARD (Ajiv 2026-11-14 "use Canva and our brand colours to generate the outro slide"; chose: OVER the teaser, both channels):
#   after build.py run `python3 ~/kit/endcard.py <project_dir> <usvseu|10kf> <T>` with T = whip to the tomorrow object (~0.2 s before the spoken "Tomorrow").
#   Canva bands (top 0-235, bottom 1230-1920) slide in, pill + captions hide. NO extra seconds, loop kept. Teaser title/object must sit between y=260 and y=1130.
#   Canva designs: US vs EU DAHa5GD5X34, 10KF DAHa5FNcrkw; PNG crops in ~/kit/endcards/.
# S20 US vs EU MOTION (Ajiv 2026-11-14 "the usvseu videos still use old video formatting, fix it"): US vs EU leaves ~/hf/usvseu_std too (overrides T2 look freeze).
#   Template ~/hf/usvseu_motion (reference: #19 laundry, ~/kit/usvseu_19m/final.mp4): one continuous motion world, US object left x=290 / EU object right x=790,
#   camera: hook board -> US close-up + number wheel -> EU close-up + number wheel/chips -> SURPRISE card + new object -> WHY -> TOMORROW object at x=1560.
#   Edit build.py (EDIT block, WORLD, TL, SFX). Snapshot + look before full render. Fallback ~/hf/usvseu_std if it fails QA twice or is not ready by 17:45.
#   Brand colours gold/green/red/blue/white visible throughout (Ajiv 2026-11-14: "all colours visible gives brand trust" - also every carousel slide).
# S19 10KF MOTION + SPOKEN TEASER (Ajiv 2026-11-12 "Great go on"): 10,000 Futures leaves the split-flap look. Every video = one continuous motion world
#   (reference ~/hf/motion_mortgage: camera travel, numbers as objects, registry number-wheel, no double-pop captions). Last script line =
#   "Tomorrow: <max 5 words>..." and the camera ends on ONE object for tomorrow's topic. No WebGPU/3D blocks (no GPU). Fallback ~/hf/mortgage.
#   US vs EU keeps ~/hf/usvseu_std until its own review. Backup 2026-11-13: f8b312ea-19af-4266-ae47-5b38af7a8ba1.gz
# S18 NO DOUBLE POP (Ajiv 2026-11-12): captions stay 60 px; a caption chunk is HIDDEN while big on-screen text shows the same words
#   (>= 50% of its words, or its highlighted key word / number). Built into ~/hf/usvseu_std and ~/hf/mortgage tpl.txt; for any other
#   template run `python3 ~/kit/dedupe_caps.py <tpl.txt>` once. Do not write the same words as big text AND rely on the caption.
# S17 RETENTION FIXES (Ajiv approved 2026-11-11 23:05 "apply all the fixes"; from the YT retention curves + IG watch data) - READ FIRST, BOTH channels, overrides older rules below where they conflict
# Evidence: YT stay rate (engaged views / views) only 46% (36-56%); views were ~1.1-1.7k whether stayers watched 42% or 96% -> the first seconds and shares are the gate, not the middle.
#   Filler right after the hook ("On paper, ...") lost 31-32% of stayers in 3 s (min wage, layoff); bottle #14 answered at 4.3 s and lost 17%, avg view 85%, most replays.
#   Spoken share line lost 18% each time. IG pushes a reel only with 3-s rate >= ~57% and avg watch >= ~13.5 s. The one reel with real shares (driving, 16) got 2x reach.
V1 STAKE FIRST (test until 2026-11-18, baseline YT stay 46% / IG 3-s 65% usvseu, 58% 10kf): the FIRST words are the question or the surprising fact, never names or setup.
   Bad: "Jake and Lukas both buy eggs. Why does..."  Good: "Why are American eggs in the fridge, and German eggs on a shelf?"  Names (Jake/Lukas) come after, inside the answer.
   Frame 0 shows the same question/stake as big text. qa_script.py FAILS a script that opens "<Name> and <Name> ...".
V2 ANSWER STARTS IN THE SENTENCE RIGHT AFTER THE HOOK (by ~4.5 s). BANNED: "On paper", "Here's why", "You might think", wrong-guess blocks ("Printer broken? No."), any recap of the hook.
   Structure: hook (<= 3.5 s) -> side A fact -> side B fact -> the surprise/result (last third) -> end line. One surprise is held for the last third; the explanation itself is not delayed.
V3 NO SPOKEN SHARE/FOLLOW LINE (unchanged, confirmed). Caption + first comment only.
V4 END LINE: US vs EU = spoken teaser of TOMORROW'S REAL TOPIC, last line, <= 6 words incl. "Tomorrow" (about 2 s), ending "..." e.g. "Tomorrow: two blankets, one bed..."
   On screen: the trailer title card (scT in ~/hf/usvseu_std) for those ~2.5 s only. The full teaser question goes in the caption and first comment (T4). Nothing else after the answer.
   10KF = unchanged loop line (<= 3 s) + caption teaser only (control group for the follow test).
V5 SHARE TEST when picking a topic: "Would a viewer send this to one specific person, or argue about it in the comments?" If no, pick another. Log IG shares in video_log notes; shares per 1,000 views is the hit signal.
V6 MEASURE FIRST, ALWAYS: the performance step runs BEFORE the slot check, also on days when a video is already scheduled. Log per video: YT views + stay rate (engagedViews/views) + avg view %, IG views/3-s rate/avg watch/shares.
V7 US vs EU YouTube: do NOT send videoThumbnailUrl (channel rejects custom thumbnails -> Metricool shows ERROR although the video is live).
V8 RESTORE RULE: if the kit had to be restored from backup, the ledgers are only as fresh as the backup (2026-11-11). Then: done topics = also every title published in Metricool in the last 60 days; TODAY'S TOPIC = the "Tomorrow:" line in yesterday's caption (never break that promise).
# S16 GROWTH FIXES (Ajiv approved 2026-11-10 21:38; from 48h analytics review) - READ FIRST, applies to BOTH channels
# Evidence: topic/hook TYPE predicts reach on every platform; the visual look does not. YT is hit-or-dead (~1k or <30). Subs ~0.3 per 1k views.
T1 TOPIC GATE (mandatory before scripting): run `python3 ~/kit/qa_topic.py <10kf|usvseu> "<topic>" --type <type>`.
   usvseu allowed type: everyday_q = curiosity question about an everyday object/situation both audiences know (driving, bottle, eggs, min wage) with a surprise answer.
   usvseu BANNED: shock_numbers ("$X vs EUR0" daycare/baby/ambulance/electricity), sad_story (layoff), abstract_stats.
   10kf allowed type: dilemma_ab = A-or-B scenario with a big dramatic number/age/time (penny, retire $500K at $4K, 62 vs 70, $600K vs $1M).
   10kf BANNED: trap_advice (min payment, subscriptions, raise, car loan, fees).
T2 LOOK FREEZE until 2026-11-24: do NOT change visual style/template; change only the topic (one variable at a time).
T3 EARLY WATCH: any YT Short <100 views at 6 h = log as LOSER with its topic type (video_log.csv) and do not repeat that type.
T4 FOLLOW REASON (both channels, Ajiv 2026-11-10: "it should mention the topic for tomorrow, if people find it interesting they can follow"): every video's caption AND (US vs EU) last-1.5 s on-screen pill name TOMORROW'S REAL TOPIC as a curiosity question, e.g. "Tomorrow: why is US paper a different size? Follow if you want the answer." Needs a topic queue: ~/kit/topic_queue.md (lines "channel | date | type | topic"). Each daily run: (1) today's topic = the queued line for today if it passes T1 (else pick a new one and fix the queue); (2) pick the NEXT day's topic (T1-valid, not in the ledger), append it to the queue; (3) teaser = that next topic, worded as a question that does NOT give away its answer. Never promise a topic you won't post. Measure subs per 1k views vs the 0.28 baseline.
T5 TRACKING: every video gets a row in ~/kit/video_log.csv (topic type, 24h views YT/IG/TT, YT avg view %). Hit = YT>=1000 or IG>=1500.
# >>> S15 GROWTH PLAN (Ajiv 2026-11-07 "you know the problem, why no solution") — READ FIRST, OVERRIDES ANY OLDER RULE BELOW <<<
Data (22 Oct–6 Nov): ~44,800 views, ~35 followers (1 per ~1,300 views). Every video stops at its first test round
(US vs EU YT ~1.1-1.3k, 10KF TikTok ~250, IG ~170 stuck / ~1,500 pushed). Causes: ~50% swipe away in first seconds,
31-61% watched, ~0 shares, no reason to follow. Fixes, mandatory for BOTH channels from 2026-11-08:
G1 ENGINE: build every Short with the HyperFrames motion template ~/hf/ssa3 (S11 layout + S13 core-5 motion + SFX + S12 loop).
   Copy the folder, rewrite tpl.txt scenes/beats for the new script, keep core-5 + levels. If it fails QA twice -> old engine fallback, log why.
G2 FRAME 0 = THE CONFLICT: both sides/numbers or the question visible and the camera already moving on frame 0. No intro, no earth zoom,
   no logo. First new visual by 1.0 s. (US vs EU lost 25-50% of viewers at 5-8 s after intros.)
G3 FORMATS THAT GET PUSHED ONLY (10KF evidence 11-02..11-06): two paths of the same money / would-you-rather / how-long-does-it-last.
   NEVER cost/warning/"trap" frames (stuck at ~170). US vs EU: same person two countries, answer held to the last third.
G4 NO REPEATS: before choosing a topic, check both ledgers; never repeat a topic/number on the same channel within 60 days
   (10KF YT gave 2 and 10 views to repeats of October topics).
G5 SERIES = REASON TO FOLLOW: YouTube/TikTok titles get a series tag: 10KF "… | 10,000 Futures #<n>", US vs EU "… | US vs EU #<n>"
   (n = running count in the ledger). Same visual signature on frame 0 every day (title bar style + palette).
G6 SHARES: first comment = A/B question (already); caption keeps "Send this to someone who…" (never spoken, never an end card).
G7 LOOP: last line = lead-in completed by the first line (S12). Video ends 0.2-0.3 s after the last word.
G8 MEASURE: evening check logs per video, at 48 h: YT viewed-vs-swiped + avg % viewed when available (YT Studio / vidIQ),
   IG watch %, 3-s rate, shares, follows. A format that wins 2 of 3 days stays; one that loses 3 days in a row is dropped.
G9 LONG-FORM: once the pilot "I Simulated 10,000 Futures of Investing $500 a Month" is live, every 10KF Short on the same theme
   links it as the YouTube related video, and the pinned comment points to it (watch hours for YPP; deadline 31 Jan 2027).
G10 CHECKPOINT AT EVERY STEP (Ajiv 2026-11-07 "put regular checking in every step, the channel should grow — that's the end goal").
   A step that FAILS is fixed and re-checked before the next step starts. Log every gate result in the channel ledger.
   1 TOPIC    python3 ~/kit/qa_topic.py 10kf|usvseu "<topic + key numbers>"  PASS (no repeat in 60 days) + format on the G3 whitelist
   2 SCRIPT   python3 ~/kit/qa_script.py script.txt  PASS (60-85 words, hook <= 14 words, no spoken CTA, loop lead-in "...") + fact-check  — BEFORE voice credits
   3 VOICE    one take; whisper words; voice length vs script sanity (S8)
   4 RENDER   snapshot frames 0 / each scene / last and LOOK at them (no overlaps, numbers readable, last frame == frame 0)
   5 FINAL    bash ~/kit/qa_all.sh final.mp4 voice.mp3 raw.mp3 script.txt  -> QA_ALL: PASS (frame-0 hook, voice, MOTION, -15 LUFS, 44.1 kHz, 20-32 s)
   6 SCHEDULE getScheduledPosts: video + cover + caption + first comment + AI flags + 18:30 Berlin on every network (+ Threads post)
   7 PUBLISH  +1 h after 18:30: every network published (Threads retry with cloudfront URL if failed)
   8 48 H     scorecard appends ~/kit/growth.csv (per video: platform views, IG watch %, 3-s rate, shares, follows; YT views/vph)
   9 WEEKLY   Sunday review vs targets below; keep/drop formats (G8); report to Ajiv
   GROWTH TARGETS (the end goal = a channel that grows): views week-over-week +20 %; followers per 1,000 views >= 2 (now ~0.8);
   IG watch % >= 50 %, 3-s rate >= 60 %, shares >= 0.5 per 100 views; YT viewed-vs-swiped >= 70 % (when visible);
   10KF TikTok > 300 views (ceiling broken). YPP progress: subscribers to 1,000 and long-form watch hours to 4,000 by 31 Jan 2027.
G11 HERO-EFFECT PLACEMENT MAP (Ajiv 2026-11-08 "each format used at a specific place where needed"; effects built in ~/hf/fx/<name>, ideas from the
   Ultra Skills 30-effect set, rebuilt in our engine + palette). Rule: an effect appears ONLY on the beat whose words match its trigger; max 3 hero
   effects per Short, never two in a row without a normal beat between; the ANSWER beat gets the strongest one. If no trigger matches, use the core-5 scene.
   TRIGGER (what the voice says)                         -> EFFECT                     -> BEAT
   a yes/no or A/B question, destinations, "next stop"     -> split-flap board (25)      -> HOOK, frame 0 shows the final text (+ the loop's last frame)
   years / months / days passing, "X years later"          -> day counter (24)           -> middle (time passes)
   the final money result, "you end up with", winner gap   -> money stack 3D (12)        -> ANSWER (last third)
   growth over time, compounding, "it keeps growing"       -> stat chart breakout (22)   -> middle or answer for growth stories
   "but", "here's the twist", a reversal                   -> type slam (28)             -> TWIST
   prices, bills, fees, "it costs", a total                -> receipt 3D (13)            -> middle (cost reveal)
   subscriptions, recurring payments, "every month"        -> lock-screen pile-up (27)   -> middle
   hidden cost, "what you don't see"                       -> iceberg 3D (14)            -> twist/answer
   US vs Europe: two places, flights, "in Germany"         -> globe arcs (4) / map route (1) -> hook / middle
   before vs after, old vs new, US vs EU side by side       -> before/after slider (26)   -> answer for comparisons
   housing, rent vs buy                                     -> blueprint draw (17)        -> middle
   one final word / loop word                               -> particle word (29)         -> last frame (optional)
   Built + tested: day counter, money stack, split-flap, type slam, stat chart (10KF #22 ~/hf/lotto), receipt printer + two-stack money (US vs EU #14 ~/hf/usvseu14). Next: lock screen, globe, iceberg.
   Script length: number-heavy scripts <= 78 words (Theo ~2.6 w/s) so the untouched take stays under 32 s.
# >>> end S15 <<<

# STANDARD VIDEO FORMAT (Ajiv, 2026-10-30) — all channels (10,000 Futures, US vs Europe), Shorts AND long videos
Reference video: car trade-in v4 (~/kit/car_1031/config.json, video f08c9364).

F1 SCREEN = captions + big visuals only. No extra on-screen text: no headlines, labels, badges, share lines, source footers.
F2 ONE BIG ANIMATED EMOJI PER BEAT ("anim" item, render_story v6): hero 560–680 px (Shorts) / 520–700 px (long 16:9),
   swaps every time the voice moves to a new idea (every ~2–4 s; use "until"); optional 1–2 side reaction emoji 260–340 px.
   Pick the emoji that literally shows what the voice says (car breaking down = 🚗 + 💨 + 😫).
   Source: Google Noto animated emoji (free, CC BY 4.0) — fonts.gstatic.com/s/e/notoemoji/latest/<code>/512.webp, cached in ~/kit/anim;
   if one isn't animated the renderer falls back to the static Noto image automatically.
F3 KEY NUMBERS stay on screen, ANIMATED: count up/down to the value ("count" item), change colour when it gets worse (red),
   counters morph when a number changes ($7,107 -> $8,997). Max 1–2 numbers on screen at once, 150–200 px.
F4 AI IMAGES: 1–2 per Short (ElevenLabs gpt-image, ~190 credits each) for the most cinematic beats; one becomes the cover.
F5 MOTION: money flies (fly/anim with x0→x1), gentle bob, pop-in; sound minimal ("sfx_mode":"minimal", pop only on key reveals).
F6 SOURCES + CREDITS go in the post caption, never on screen. Caption always ends with:
   "Animated emoji: Google Noto (CC BY 4.0)." + the voice/AI-image disclosure for that channel.
F7 QA: no visual may touch the captions (check script: overlap_px 0), qa_firstframe PASS, look at preview frames.
LONG VIDEOS (8–10 min, 16:9): cfg "size":[1920,1080]; captions bottom (H-150); hero emoji left or right third,
   animated number on the other side; same F1–F7. Change the hero at least every 5–8 s.
US vs EUROPE CONTENT RULE (Ajiv 2026-11-08, after rejecting the tipping episode, approving bottle deposit with "Great content"): simple, easy to understand, fact-based, must not hurt anyone's feelings; max 4 numbers; one question -> one answer; no side-twist. Reference: US vs EU #14 bottle deposit (~/hf/usvseu14b).
US vs EUROPE CURRENCY RULE (Ajiv 2026-11-08): all on-screen money in US$ (convert € at latest ECB reference rate); spoken euros -> caption "€X ($Y)"; rate in post caption.
US vs EUROPE channel: same F1–F7 PLUS its existing extras (Earth zoom / card flips via fx_post.py, flags 🇺🇸🇪🇺 as hero emoji,
   US number left / EU number right, both animated). Voice: Jake (AI) for EP03–EP04, then test the female voice.
F8 SOUND DESIGN (Ajiv 2026-10-30): situational sound effects, not generic pops. Library ~/kit/sfx/*.wav (ElevenLabs SFX, made once):
   cash (ka-ching: money gained/added/"becomes"), coins, bills (money flying), car_fail, alarm (urgency/"now"), ding (yes/good/paid),
   buzzer (bad number/"you owe"), tick (time/years), splash (underwater/sinking), chain (debt trap), pen (sign), handshake (deal), riser (number climbing / build-up).
   Use: item "snd":"cash","snd_g":0.3–0.55 (replaces the pop) or cfg "sounds":[{"t","n","g"}]. 1 sound per beat max, voice stays ~14 dB louder on average.
   Missing sound? generate it once with ElevenLabs creative_generate_in_flow (node sfx, eleven_text_to_sound_v2, ~17 credits/take), loudnorm -18 LUFS, save to ~/kit/sfx.
F9 TYPEWRITER (Ajiv 2026-10-30): important STATIC info (a stat like "3 IN 10", a rate "8.1%", a term "6 YEARS", a fixed amount "$7,000")
   is TYPED on screen letter by letter with a blinking cursor + typewriter key sound + carriage-return bell at the end:
   item {"type":"typed","t","s","x","y","size":150-190,"col","cps":14,"until"} (sounds ~/kit/sfx/typewriter.wav + typewriter_bell.wav, automatic;
   "bell":false to skip the bell, "mute":true for silent). Numbers that CHANGE (grow, shrink, morph) keep the "count" animation.

# V VIRALITY RULES (Ajiv 2026-10-30, after analysing our numbers: most videos stall at the first test batch, IG ~120 / TikTok ~250 views;
#   winners $1M@$5k 2,650 views (3-s 60%, 16 s avg) and EUR5 habit 1,200 (56%, 12 s) showed the result in frame 1; shares ~0 everywhere)
V1 Goal of every video = pass the first test batch. Benchmarks: 3-s rate >= 60%, avg watch >= 50% of length, >= 1 share per 100 views.
V2 HOOK FRAME (only exception to F1): frame 1 shows the surprise/conflict as ONE bold hook line (<= 5 words, "text" item, size 110-130,
   y ~260, visible from t=0, "until" <= 2.0 s) + the hero emoji. First spoken line <= 8 words and already contains the surprise.
V3 LENGTH 20-28 s (~60-80 words), hard cap 32 s. One idea, one twist, done.
V4 SHARE TRIGGER spoken in the first half or at the twist: "Send this to <specific person>" (+ caption).
V5 LOOP: the last line hands back to the first line so a replay feels natural.
V6 ONE VARIABLE per video: keep the series format fixed, change one thing vs the previous video, log "test: <variable>" in the ledger, judge after 48 h.
V7 FIRST COMMENT: Metricool firstCommentText = the debate question; reply to comments in the first hour.
V8 FOCUS for the next 3 weeks: max 2 series per channel (10,000 Futures: BIG TECH X-RAY until 7/7 + MONEY TRAPS (everyday traps like the car trade-in); US vs Europe: one pillar question per episode, same skeleton).

# VOICE + AI LABEL (Ajiv 2026-10-30)
10,000 Futures voice: FIXED = Jake/Theo (hxPRa8HUuKYsm1kiWDEi, same voice as US vs Europe), eleven_v4, prompt "[confident, intriguing, clear]" (Ajiv, 2026-11-03). Bella CANCELLED, Brian not used, voice test ended. Ajiv's clone is retired.
US vs Europe = Theo/Jake (hxPRa8HUuKYsm1kiWDEi) so the channels sound different.
Mark AI EVERYWHERE: IG isAiGenerated true, TikTok isAigc true, YouTube isAiGeneratedContent true, Facebook AI label set manually after posting,
caption line "🤖 AI-generated video: Voice AI-generated (ElevenLabs). Illustrations AI-generated. Animated emoji: Google Noto (CC BY 4.0)."; Threads "🤖 AI-generated video (AI voice & illustrations)."

## Series status (2026-10-31)
- Finance channel: MONEY TRAPS active (viewer's own money, 24–28 s, hook → "You…" moment → one real number → spoken share line → typed protection trick → loop). BIG TECH X-RAY paused after 2/7, resume only per data rule X0 in the morning workflow.
- Voice: Theo (hxPRa8HUuKYsm1kiWDEi) is the ONLY finance voice from 2026-11-03 (Bella cancelled).

# H HOOK SYSTEM v1 (Ajiv 2026-11-01: "hook is most important, research it and fix it"). Applies to BOTH channels from today. Overrides V2 where stricter.
# Evidence: (1) our IG reels 22.10-31.10: 3-s view rate 37-61%; only "$1M at $5k/mo - how long does it last?" (60.6%, 2,655 views) and
#   "EUR5 a day destroys wealth" (56.4%, 1,201) broke the ~120-view test batch; worst = "You and a friend save the same amount..." (37.4%) and
#   "$6,000 on a credit card..." (38.4%) -> both open with SETUP, the stake comes later / excludes most viewers.
# (2) Paddy Galloway, 5,400 Shorts / 3.3B views: viewed-vs-swiped < 60% rarely performs, best performers 70-90%.
# (3) Oct-2026 finance outliers: walletpsychology (771 followers, 2.9M + 1.3M): frame 1 = split screen + "SAME $400 FOR SHOES. 4 YEARS." + beat;
#   ajonfinance 1.5M "5 Steps To Become Wealthy (With Your Salary)"; everydollar 1.7M "15 habits that cut $1000 a month";
#   mrakopys 741K "$1 TRILLION RIGHT NOW" vs one coin; "I'm 78. Here's what I wish I'd known about money at 25" 954K.
H1 STAKE FIRST: by 1.0 s the viewer SEES and HEARS the stake = a specific number + who it happens to. No setup sentence first
   ("Same job. Same raise." / "You and a friend..." are setup -> move the number in front). Test: delete the first sentence; if nothing is lost, it was setup.
H2 THREE CHANNELS ON FRAME 0: visual = the most striking frame of the video (the contrast/result, e.g. $0 vs $51,316 side by side);
   text hook <= 7 words incl. a number (must make sense muted); audio = first word <= 0.3 s + a beat/impact on frame 0 (ducked under voice).
H3 OPEN LOOP: show the stake, hide the resolution. The hook asks/implies a question ("How long does it last?", "Which one is cheaper?",
   "Who's richer in 10 years?") answered in the last 30% -> retention. Shock-number hooks must add a "why/how" loop.
H4 UNIVERSAL: the hook must fit >= 80% of viewers (paycheck, raise, rent, groceries, subscriptions, car, retirement, kids).
   Never open with a condition that filters people out ("$6,000 on a credit card" -> "Your credit card's minimum payment is a trap: 21 years").
H5 FORMULAS (write 5 hooks per video from these, then score with H6):
   F1 Same X, different choice: "Same raise. One has $51,316. One has a car payment."
   F2 Number + question: "Retire with $1M, spend $5K a month. How long does it last?"
   F3 Tiny habit, huge number: "EUR5 a day = EUR77,000."
   F4 Contrarian: "Your raise is making you poorer."
   F5 Which is cheaper/better: "$50 shoes vs $200 shoes. Which is actually cheaper?"
   F6 Future regret: "At 65 you'll wish you'd kept this $300."
   F7 Stake list: "3 bills that quietly cost you $1,000 a year."
   F8 Would you rather: "$1M today or 1 cent doubled for 30 days?"
   US vs Europe default = F5/F2 money gap: "Having a baby: $20,416 vs EUR0?"
H6 SCORE each hook 0-2 on: stake visible <= 1 s | specific number | universal (80%) | open loop | short (text <= 7 words, spoken line <= 12 words).
   Need >= 8/10. Write the 5 hooks + scores into config.json as "hooks": [{"text","spoken","score"}] and use the top one.
H7 NO DEAD FRAMES: no intro, logo, fade from black, greeting or slow zoom on a still. Something moves within 0.3 s.
H8 FRAME 0 = COVER: Reels/TikTok often use it as the thumbnail, so frame 0 must read like a thumbnail (hook text + contrast visual).
H9 MEASURE per video in the ledger: IG reel view rate (3-s), YouTube viewed-vs-swiped, TikTok 2-s/5-s retention if available.
   Targets: IG 3-s >= 60%, YT VVSA >= 70%. If 3 videos in a row miss, change ONLY the hook formula (not topic, voice or format).
H10 QA: `python3 ~/kit/qa_hook.py words.json config.json main.mp4` must print RESULT: PASS before upload (it also runs qa_firstframe.py).

# AUDIO RULE (2026-11-04, corrected same day). EP10 audio "corrupted" = MY voice post-processing (silenceremove + atempo 1.04 garbled words;
# raw ElevenLabs takes transcribe perfectly). Same as README v6 "Voice never sped up".
# NEVER silenceremove/atempo the voice. Use the raw take; to shorten, shorten the script. Verify by transcribing the FINAL file with words.py.
# 96 kHz AAC (loudnorm upsampling) is NOT proven harmful: 10,000 Futures finals (start_1102..minpay_1106) are 96 kHz and performed fine.
# Do not re-encode working/scheduled videos. For NEW US vs Europe mixes, ~/kit/mix_music.sh (44.1 kHz) + ~/kit/qa_audio.sh are optional extras.

VOICE INTEGRITY (Ajiv 2026-11-05, after EP11 voices got cut): NEVER run silenceremove, atempo or any pause-cutting/speed change on a voiceover. Only trim leading silence (silenceremove start_periods=1, start_threshold=-60dB). Control speed with SCRIPT LENGTH (~70-78 words for <=30 s). cfg end = voice duration + 0.5 s. Before every upload run: python3 ~/kit/qa_voice.py <final.mp4> <voice used> <raw take> <script.txt> -> must print RESULT: PASS, otherwise do not upload or schedule.

# ===== SOUND + VOICE STANDARD v2 — BOTH CHANNELS, IDENTICAL (Ajiv 2026-11-05 "same rules for other channel"). Supersedes any older line above where they differ. =====
S1 VOICE: ElevenLabs eleven_v4, voice_id hxPRa8HUuKYsm1kiWDEi (Jake Grant = "Theo Alston"), prompt starts "[confident, intriguing, clear]", numbers written as words, no voice_settings. Never Bella, Brian or Ajiv's clone.
S2 VOICE INTEGRITY: raw.mp3 = untouched take; voice.mp3 = raw with ONLY leading silence trimmed. NO silenceremove (stop), atempo, rubberband, pause cutting, tail trimming. (EP09 tax Short was pause-trimmed 29.1->27.4 s = its 175 wpm; same method cut words in EP10+EP11 -> retired.)
S3 PACE: comes from the SCRIPT only. Natural Theo pace ~155-160 wpm -> 65-72 words = 25-28 s (hard cap 32 s). Too long -> cut words and regenerate.
S4 MUSIC: ~/kit/music_std.mp3 (ElevenLabs "intense cinematic underscore", flow PTlRZSWXAkN1yfCbGwHP take 2; permanent https://d2ol7oe51mr4n9.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/4daf17aa-14d8-4503-80d1-99551a9228b5.mp3), from 0 s, no ducking, 1.5 s fade-out. ALWAYS mix with `bash ~/kit/mix_std.sh main_fx.mp4 final.mp4` (backup: https://d2ol7oe51mr4n9.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/0501cc3d-7f94-447a-bad7-214e3db807cf.txt). Verified result = tax Short: music -3.6 dB vs track (tax -3.7), voice ~2 dB above music in pauses, -15.0 LUFS, 44.1 kHz AAC 192k.
S5 SFX: max one per beat, voice >= 10 dB above sfx. Video end = voice end + 0.4-0.5 s.
S6 GATES before ANY upload/schedule (same command, before the PUT): qa_firstframe.py PASS + `python3 ~/kit/qa_voice.py final.mp4 voice.mp3 raw.mp3 script.txt` PASS (+ qa_hook.py for US vs Europe). FAIL = no upload.
S7 VISUALS: comparisons = vertical side-by-side bars ("vbars"), never horizontal.
NOT shared (by design): hook structure. US vs Europe = curiosity hook test (no answer in hook, false answer ~8 s, real answer ~22 s; first test EP11 6 Nov). 10,000 Futures keeps V2 until the EP11 test result is in.
S8 ONE VOICE TAKE (Ajiv 2026-11-05, credit saving): creative_generate_speech with generations_count = 1 on BOTH channels. Only if that take is broken (qa_voice FAIL / wrong words) generate ONE more. Never 2 takes by default.
S6 note: qa_voice.py v3 compares drops against the aligned raw take (backup https://d2ol7oe51mr4n9.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/4f86f7de-5696-438c-acdf-c0f188b991a4.py).
S9 BARS (Ajiv 2026-11-06 "bars filling like US vs EU" on BOTH channels): vbars v14 — every row gets "to"+"fmt" (value counts up while the bar fills), an "icon" (or "flag") riding on top, "dur" 1.0–1.6 s, row "t" = the word where that number is spoken (never the scene start). Keep hmax <= 450 when a title sits at y 340 so the icon never touches it. Template: ~/kit/minpay_1107/gen_config.py.
S10 RETENTION RULES (Ajiv 2026-11-06 "fix now", from the retention deep-dive; BOTH channels; overrides V4 / any older share-line rule):
  R1 NO spoken "Send this to…" (it caused −13 to −34 pt cliffs, 0 shares) → caption + first comment only.
  R2 Never reveal the answer in the hook; final answer in the last third (4–8 s cliff −29 to −46 pts when the opening answers).
  R3 After the answer only ONE loop line ≤ 3 s; no extra facts, scores, cards, outros.
  R4 24–30 s, hard cap 32 s.
  10,000 Futures topic frame: two paths of the viewer's money + one big end number + question answered at the end (4/8 such videos pushed on IG vs 0/7 cost/warning videos).

S11 HYPERFRAMES VISUAL RULE (Ajiv, 2026-11-07 — "too much numbers on screen; keep numbers as old engine format; animations needed, not numbers and graphs; only where required"):
 - Layout = old engine: dark #0E1420, uppercase title at top (y~300), ONE animated Noto emoji center (y~600), ONE big number below it (y~880) only when the voice says it, small muted sub-line, word-by-word captions (y~1180).
 - Max ONE big number on screen at a time (count-up when spoken). No axis labels, no tick values, no line charts, no value labels riding bars.
 - Comparison = old-style two vertical bars (no numbers on them); the single key number goes above as a badge. Use bars only for the comparison/answer beats.
 - Motion carries the story: emoji sprite animation (assets/e_<code>.png from kit/anim webp, 25 fps grid), pops (back.out), title slide-ins, coins/objects dropping into bars, flash + shake on the twist, drifting glow + particles in the background, loop back to the hook frame.
 - Template: ~/hf/ssa2 (tpl.txt + build.py -> index.html; job.sh = render + mix_std + QA). Render ~150 s on xl.
S12 SEAMLESS LOOP (Ajiv, 2026-11-07 "everything except loop idea"; BOTH channels; sharpens S10 loop line):
 - The last spoken line is an unfinished lead-in that is completed by the FIRST line of the video, so the replay reads as one sentence. Example: end "So... would you claim..." -> start "Social Security at sixty-two, or wait until seventy?". Never repeat the hook question at the end ("So: 62 or 70?" = wrong).
 - Write the script so hook + loop line form one sentence: plan the hook first, then the loop line = its natural opening words ("So... would you...", "...which is why...", "And that's exactly why...").
 - Visual: last frame == frame 0 (same title, emoji, number, scale). Video ends 0.2-0.3 s after the last word (qa_voice rule 2), no outro.
 - If an already-recorded take ends with a repeated question, record ONLY the short loop line as one extra take and splice it in a natural pause (>=0.3 s) after the answer; match loudness; qa_voice on the spliced take.
S13 MOTION CORE 5 + SFX (Ajiv, 2026-11-07 "feels still, not like animated video"; template ~/hf/ssa3 = tpl.txt + build.py + job.sh):
 1 camera: #cam pushes in / tilts / drifts every scene (never a still frame); loop scene pulls back to the frame-0 camera.
 2 whip-pan-cut between scenes: both scenes on one strip, power3.inOut 0.56 s, directional blur capped 16px peaking on the seam (registry whip-pan-cut).
 3 headline-slam titles: 1.6x -> 1 expo.out + 3-frame shake on #shk; titles leave with a whip-up (power4.in).
 4 rolling digits for every money number (registry number-wheel), with a 1.07 scale punch on landing.
 5 answer number = apple-money-count: green flash + 44 bills/coins burst from the number (registry block, our CSS copy; NOT its sfx wav, licence unknown).
 SFX: whoosh on every whip (peak on seam), coins on number rolls, tick for years, riser into a reveal, impact on the twist only, handshake on a tie, cash on the answer burst.
   Levels: every sfx 10-13 dB under the voice (measure: main.mp4 minus voice, best 0.5 s window). Peak-align: whoosh start = seam-0.15 s, cash start = burst-0.18 s, riser start = reveal-0.62 s.
   New kit sounds: ~/kit/sfx/whoosh.wav, impact.wav (ElevenLabs SFX 2026-11-07, -18 LUFS). WARNING: kit coins/tick/handshake.wav are ~-47 LUFS (very quiet) -> peak-normalize copies to -3 dBFS (loudnorm fails on clips <3 s). Tested vols: whoosh .32, coins .85, tick .5, riser .24, impact .075, handshake .5, cash .30.
S14 LONG-FORM (16:9) PIPELINE (2026-11-07, Ajiv "complete this week's task and test it"): see ~/long/README.md. Tested on the pilot
 "I Simulated 10,000 Futures of Investing $500 a Month" (chapters c0 cold open + c1 the experiment rendered, joined, mixed, QA PASS).
 Same voice/QA standards as Shorts; mix with ~/kit/mix_long.sh (music -5.1 dB, crossfade-looped). qa_firstframe.py now auto-detects 16:9.

# S16 GROWTH FIXES (Ajiv approved 2026-11-10 21:38; from 48h analytics review) - READ FIRST, applies to BOTH channels
# Evidence: topic/hook TYPE predicts reach on every platform; the visual look does not. YT is hit-or-dead (~1k or <30). Subs ~0.3 per 1k views.
T1 TOPIC GATE (mandatory before scripting): run `python3 ~/kit/qa_topic.py <10kf|usvseu> "<topic>" --type <type>`.
   usvseu allowed type: everyday_q = curiosity question about an everyday object/situation both audiences know (driving, bottle, eggs, min wage) with a surprise answer.
   usvseu BANNED: shock_numbers ("$X vs EUR0" daycare/baby/ambulance/electricity), sad_story (layoff), abstract_stats.
   10kf allowed type: dilemma_ab = A-or-B scenario with a big dramatic number/age/time (penny, retire $500K at $4K, 62 vs 70, $600K vs $1M).
   10kf BANNED: trap_advice (min payment, subscriptions, raise, car loan, fees).
T2 LOOK FREEZE until 2026-11-24: do NOT change visual style/template; change only the topic (one variable at a time).
T3 EARLY WATCH: any YT Short <100 views at 6 h = log as LOSER with its topic type (video_log.csv) and do not repeat that type.
