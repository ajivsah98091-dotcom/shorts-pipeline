# 10,000 Futures daily kit (v1)
Everything runs in the Higgsfield sandbox (internet + ffmpeg + ~/venv with matplotlib/faster-whisper).
In the sandbox: `export PYTHONPATH=` before using ~/venv/bin/python (else pip/import errors).
Files: render_lasts.py (main template: "How long does $X last", safe-zone layout, 💀 counter, loud pops),
finish.sh v2 (outro voice over frozen last frame, THEN the follow slide; v1 = finish_v1.sh), outro_final.mp4 (permanent: https://d2ol7oe51mr4n9.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/27f1176b-df8b-4fa5-bff4-8c756e0c2e72.mp4),
outro_anim.py/outro_icons.py (to rebuild the outro), example_s2.json (Short #2 config).
Steps: voice first -> word timestamps with faster-whisper base.en (word_timestamps=True) -> set timing keys to the
moments the voice says them -> render -> finish.sh -> QA frames -> upload (media_upload, PUT with headers
Content-Type + If-None-Match: *, then media_confirm) -> Metricool.
Safe zone (1080x1920), v2 = union of Meta Reels (top 14%, sides 6%), TikTok (~130px top, ~140px right, ~480px+ bottom)
and YouTube Shorts (~15% top/bottom, ~140px right): keep clear top 14% (269px), bottom 25% (480px), left 6% (65px),
right 13% (140px). Content zone = x 65-940, y 269-1440; centre x=0.465. FILL that zone: big chart, big text, no dead space.
For other question types, copy render_lasts.py and adapt the chart/labels but keep layout, palette, fonts, pop SFX.

## v3 (2026-10-25) - retention fixes (data: IG avg watch 33-50%, 3-s view rate 47-60%; blank first frame on 2 of 4 Shorts)
- render_lasts.py / render_compare.py: text at t0=0 is fully visible on frame 1 (old versions faded in from the background colour -> blank first frame/thumbnail). Old copies: render_lasts_old.py, render_compare_old.py.
- render_lasts.py adds a frame-1 hook overlay ("<final broke>% GO BROKE" until hook_until=2.0 s; optional cfg keys hook, hook_sub, hook_size, hook_until).
- NEW qa_firstframe.py: `python3 qa_firstframe.py main.mp4 45` -> must print RESULT: PASS (hook text visible on frame 1 and 0.1 s; main video <= 45 s warning). Run it BEFORE finish.sh; new renderers must pass it too.
- Rules: hook (scary number/result) on screen from frame 1 and first visual pops by 0.5 s; lead with the result, explain after; main video 30-40 s (75-100 words); comment CTA = binary A or B; never reuse mechanism/template on consecutive days.

- render_table.py (2026-10-25): ANSWER-FIRST TABLE lane. Full table visible on frame 1, rows emphasised as the voice reaches them, A/B badges + binary question at the end. Config example: ~/kit/today_1025b/config.json. Alternate with the animated simulation lane (render_lasts.py) and compare retention.

## v4 (2026-10-25): burned-in captions are MANDATORY in every video
- python3 words.py voice.mp3 words.json  -> word timestamps (faster-whisper base.en, system python3, PYTHONPATH unset)
- render_table.py: add "captions": {"words": "words.json", "y": 1170, "size": 62} to config -> drawn in a free band (rows end y~1110, question 1255, footer 1388).
- compare/lasts templates have no free band: run `python3 burn_captions.py main.mp4 words.json main_cap.mp4 <y> <size>` with a y that does not overlap content (safe zone: y 269-1440, x 65-940), then QA frames.
- Captions: UPPERCASE Inter ExtraBold, white, current word gold, dark stroke, <=3 words per chunk.

## v5 (2026-10-25): TABLE LANE HAS ITS OWN OUTRO
The 10,000-futures outro ("one money question through 10,000 futures") does not fit calculation/table videos.
Table lane: `bash ~/kit/make_table_video.sh <dir>` (dir = config.json + voice.mp3 + words.json) -> final_full.mp4.
 - outro voice (Ajiv clone, kept ending): "Every day, I run the numbers on one money question. Follow along, and soon, you'll know more about your money than most people ever will." (env OUTRO_TABLE_VOICE_URL = cloud mp3 if ~/kit/outro2/outro_table_voice.mp3 is missing)
 - plays over the table's last frame WITH captions, then slide "One question. Real numbers. Every day." (outro_anim_table.py)
Animated lane (render_lasts / render_compare) keeps finish.sh v2 + the original outro.

## v6 (2026-10-25): table-lane outro is 5 s (replaces the 14 s v5 outro)
make_table_video.sh v2: main.mp4 (captions built in) + 5 s outro (slide plays together with the voice line "Follow along, and soon, you'll know more about your money than most people ever will.", captions y=1215). outro_anim_table5.py renders the compact slide. Voice never sped up.

## v8 (2026-10-28): FIX 1 - NO OUTRO IN THE VIDEO (Ajiv). Outro (5-10 s) was 15-30% of every Short = guaranteed drop-off.
Publish main.mp4 (captions built in, ends on the answer/last line). Follow prompt goes in the caption + pinned comment. finish_cap.sh / finish_table5.sh are kept but NOT used until Ajiv decides otherwise.

## v9 (2026-10-29): FIX 2 - QUESTION FIRST, ANSWER AT ~70%, LOOP ENDING (Ajiv). Frame 1 = the question + what's at stake, never the number.
Clues/evidence build the tension; the answer lands at ~65-75% of the voice; the last line loops back to the opening question.
NEW render_race.py (question -> clues -> bar race, A stops first, B continues -> gap -> blocks -> loop card), example ~/kit/usvseu_02/config.json.
US vs Europe channel: ledger ~/kit/usvseu_ledger.md, episodes in ~/kit/usvseu_NN/.

## v10 (2026-10-29): US vs Europe SHARE OUTRO (Ajiv). render_share.py appends a 2.6 s silent share card (freeze+blur last frame, card with paper-plane icon, "SEND THIS TO" + gold topic line + emoji, SHARE pill, whoosh+chime). Usage: python3 render_share.py main.mp4 out.mp4 "SOMEONE WHO NEEDS A VACATION" "🏖️" 2.6. Line must be topic-specific.

## v11 (2026-10-30): FIX 2 no simulations + FIX 3 PSYCHOLOGY FIRST (Ajiv). NEW render_story.py: scene list of items (text/emoji/warn/faces/phone/jar), captions built in (cap_y 1170), hook opaque on frame 1, cover from cfg "cover". Example ~/kit/today_1030/config.json.

## Backup v15 (2026-11-07 22:08): kit scripts+rules+sfx+music, HyperFrames Short template (~/hf/ssa3), long-form pipeline (~/long) -> https://d2ol7oe51mr4n9.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/806d4b18-02b5-4c4e-9b45-a00f6f0895f9.gz (tar.gz, restore: curl -o b.tgz URL && tar xzf b.tgz -C ~)
