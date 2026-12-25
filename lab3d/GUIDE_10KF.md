# 10,000 Futures in 3D (since 2026-12-24, twice a week)

The channel answers one question about ordinary money with one 3D story. Everything about building, rendering, saving and recovery is in `lab3d/GUIDE.md` (work order steps 2 to 6, saving and recovery, look rules, kit cheat sheet). This file has what is different. S = `CH=10kf python3 lab3d/state.py`.

## TRUE MONEY STORIES (stories 11 and up; they come first; Ajiv, 2026-12-25: "This niche is good")
Why: 37 YouTube videos with calculations brought 11 subscribers and 4 shares. People share true, strange stories about people, not sums. For stories 11 and up this section wins over everything else here and over the caption and check wording in the task:
- Story craft: read `.claude/skills/shorts-storytelling/SKILL.md` in this project; it is newer than the account skill of the same name.
- SIX STEPS, in this order (Ajiv, 2026-12-25: "Implement the story telling skill"; formula from claude-animated-shorts, MIT): 1 HOOK: an absurd true fact in one or two sentences, no introduction. 2 PLACE: where and when. 3 WORSE: three or four moments, each bigger, always a person doing something. 4 QUESTION: what the viewer is thinking. 5 CLICK: one simple explanation from daily life. 6 LAST LINE: goes back to the hook with a twist; stop on it.
- Present tense, short spoken sentences, 125 to 155 words, 40 to 56 s. Only true jokes. No "A or B", no 7% line, no growth calculation, no "follow". The steps of each story are listed at the end of its facts.md: build at least one shot for every step, and give step 6 the first picture again, seen differently. QA type: skip qa_topic.py.
- Gate before the scene: does the first line make a stranger say "wait, what?"; is every moment a person doing something you can see; is it clear with the sound off; would you tell the last line to a friend? One "no" = fix the story first.
- Script, voice, words and sources are ready in `kit/v3d/10k_<NN>_<slug>/` like the others: copy them, do not write or voice again. Read every remark in facts.md; what it says about the caption and the picture must be done.
- First picture = the strangest picture of the story, already moving, understandable without sound (see stories_10kf.md). Fill it with people: groups, a crowd, hands, animals, weather. Not an empty room with one object.
- The time and the place must look right: clothes, tools, buildings, light. Simple, friendly figures, no real person's likeness, no flags or party symbols, no weapons. Make them move (walk, carry, turn, throw); a crowd = copies of three or four figures with different colours, sizes and timing.
- The look may leave the navy night: each story has its own light and weather. Gold #FFD166 stays the colour of the money, so that the channel is recognisable.
- Headline (`head`): the strange fact in plain words, for example "KIDS PLAYED WITH / REAL MONEY". Labels: place and year in the first seconds ("Germany, 1923").
- Title: the strange fact, then "| 10,000 Futures #<EP>". Caption: the fact in one line with one emoji; the story in two or three short lines; what facts.md asks to add; one easy question ("Would you have accepted it?"); "Send this to someone who loves strange history 📤"; "Not financial advice." is not needed; "Sources: ..."; the AI line; 5 hashtags including #10000futures and #history. Ledger type: true_story.
- The test: after story 15 has been online for three days, compare shares and new followers per 1,000 views of 11 to 15 with the earlier videos and tell Ajiv plainly: go on, or stop this channel and put everything into one. In every report give shares and new followers next to the views.

## Story (calculation stories 01 to 10)
- One question, two paths of the viewer's own money, one surprise, one landing. The final number comes in the last third. Tell it as a small story with a person and an object, not as a list of numbers.
- 60 to 85 words, 24 to 40 seconds. The first sentence (at most 9 words) is the choice or the surprise. No "Here's why", no "On paper", no recap, no spoken "follow", "share" or "tomorrow".
- At most four spoken numbers, written as words for the voice ("one hundred and seventy-eight thousand dollars"). On screen they may be digits, one at a time.
- Kind and neutral: no guilt, no fear, no "trap", no promise of returns, no advice to buy or sell anything. Say "at seven percent a year" or show "illustrative, 7% a year". Never the words simulation or simulated.
- Facts only from primary or strong sources (Fed, BLS, Census, IRS, NRF, AAA ...), newest release, with the date. Write facts.md: every claim, the source, the link, the date, and the Python lines that compute the numbers. A number that can't be sourced isn't used.
- `mkdir -p /home/user && ln -sfn $PWD/kit /home/user/kit; python3 kit/qa_topic.py 10kf "<topic + numbers>" --type dilemma_ab` must pass (see the story list for the one exception).

## Scripts and voices are READY for all 10 stories (2026-12-24, Ajiv: "Generate audio voices in mass", "Use the kokoro")
`kit/v3d/10k_<NN>_<slug>/` holds script.txt (spoken), screen.txt (the same with digits), voice.mp3, words.json and facts.md. So steps 3 and 4 of the task are done: do NOT write a new script and do NOT make a new voice. Make `lab3d/ep/10k_<NN>_<slug>/` (the same name) and copy voice.mp3, words.json and facts.md into it, and screen.txt as script.txt. Follow every remark in facts.md (assumptions to show, things to say in the caption).
Only if a source has a newer number that would make a spoken sentence wrong: change script.txt and screen.txt, update facts.md and make that one voice again as below.

## Voice (free, Kokoro; ElevenLabs is never used)
Write `kit/v3d/<folder>/script.txt`, then the job `jobs/10k-voice-<NN>-r1.sh` with the single line `bash ~/kit/voice3d.sh <folder>`; save both with S save, push, `bash ci/wait.sh 10k-voice-<NN>-r1 9`. It writes voice.mp3 and words.json. Copy voice.mp3 and words.json to `lab3d/ep/<folder>/`. The script.txt there is the caption version: the same sentences word for word, but numbers as digits ("$890", "7%", "65"), because the captions show it and the word check compares it with what was heard (below 0.70 the render fails). The WORDS line of the log shows what was heard: a wrong or unclear word means another wording and a new job id (free). Never cut, stretch or speed up the voice.

## Episode
- Folder `lab3d/ep/10k_<NN>_<slug>/`, render job `lab3d/jobs/10k-<NN>-r1.txt`.
- The look must be clearly this channel, not US vs Europe: deep navy night world with warm gold light, brand colours gold #FFD166, green #5EF0B0, red #FF5C6C and white all visible during the video. No flags, no US-versus-Germany rooms.
- Money becomes things: bills, coins, crates, piles, a house, a road. Bills are neutral (green or gold paper with a plain "$"), never a copy of a real banknote. At most one or two `text3d` numbers.
- REQUIRED: the paper headline of `lab3d/GUIDE.md` (`head`, `head_end` in spec.json: the question or the stake). No `where`: there are no countries here. Labels become paper strips by themselves (last value 1 = gold).
- The two paths always keep the same side and colour (A = gold, left; B = green, right), so that nobody gets lost.

## Posting (Metricool brand 7610598 "Aadi"; never brand 7740729)
YouTube 10,000 Futures, Instagram, Facebook, TikTok (all 10000futuressimulated) in ONE post, and Threads (futures10000) in a second one with a shorter text (at most 480 characters). Both ids go into the queue line: post=<id> th=<id>. Look first (getScheduledPosts for that day), create once, write the id down at once.
AI label ON everywhere (Ajiv's rule of 2026-10-30): youtubeData isAiGeneratedContent true, instagramData isAiGenerated true, tiktokData isAigc true, threadsData isAiGenerated true, and the "🤖 AI-generated video" line in the text. Metricool has no AI switch for Facebook: only Ajiv can set it there by hand, so never report the Facebook label as done.
