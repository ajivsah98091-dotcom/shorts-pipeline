# HOOK AND STORY: the one rule for EVERY video of EVERY channel, in a chat or in a scheduled task
Ajiv, 2026-12-30: "I want to fix the storytelling and the hook ... whenever we make a new video, either in chat or scheduled, it should use that skills or the rule ... This is the most important part, because some videos got almost 500,000 views, but some are 1,000 only."
This file wins over every older hook, opening and script rule. It never widens posting rights, never allows a re-voice, never changes facts or respect rules. No card = no render: `python3 kit/hook_gate.py <episode folder>` is called by `state.py set .. RENDERING` and by the GitHub render.

## What our own numbers say (42 Instagram Reels with 100+ views, all channels, read 2026-12-30)
Skip rate = share of people who swipe away within 3 seconds. The lower it is, the more a Reel is pushed (rank correlation -0.81 with views; +0.78 for seconds watched).
| skip rate | Reels | middle views | best |
|---|---|---|---|
| under 21 % | 4 | 170,783 | 407,652 / 322,982 / 18,584 / 457 (one day old) |
| 21 to 30 % | 8 | about 2,300 | 31,262 / 27,591 |
| 30 to 45 % | 21 | about 1,350 | 3,510 |
| over 45 % | 9 | 143 | 461 |
So a skip rate under 21 % is the ticket, not the win. After it, people must stay (hits: 24 to 29 seconds watched) and send it on (hydrant: 1,217 shares; its follow-up with the same skip rate: 3 shares, 18,584 views).
Honest limits: one account mix, few hits, the look changed to 3D on 24 December too, and the scores below were given knowing the results. It is our best evidence, not proof. The log below keeps testing it.

## Why the winners won (compare the first 3 pictures in lab3d/jobs: 3d-07-r3, mm-10-r1, mm-11-r2 against 3d-12-r1, 3d-01-r1, mm-02-r1)
- WON: ONE object that the viewer has seen with own eyes (hydrant, temple statue, squirrel) fills the middle. It does something impossible by second 1. The same object stays in the picture until about 3 s.
- LOST: two things side by side with labels (240 volts, 29 %), furniture of a whole room (box springs, 30 %), a small object in a big set (tulsi leaf, 34 %), many objects and a cut at 2 s (Ram's stone, 35 %), an idea instead of a thing (a border, 28 %), prices and "who pays more" (43 to 60 %), "6 differences" lists (28 to 40 %), "Jake and Lukas ..." (33 to 45 %), calculations (40 to 61 %).
- Next loss: a wide shot with place and year right after the hook (sindoor video, 3 to 7 s), and a jump to a new place without the object of the hook (13 to 18 s).

## The hook: 5 points, 0 to 2 each
| | 2 points | 0 points |
|---|---|---|
| KNOWN | the viewer of this channel has seen or touched it | must be explained first |
| IMPOSSIBLE | true, and against what everybody believes | only interesting |
| SEEN | the impossible thing happens in the picture by 1 s, clear without sound | is only said |
| ONE | one object, about half of the picture, one shot until 3 s | two things, a crowd, a room, labels |
| PULL | the viewer wants to check it at home or send it to one certain person | "nice to know" |
Marks to compare with: invisible hydrant 10, sindoor shell 10, squirrel stripes 9, house that is no house 8, box springs 5, 240 volts 5, tulsi leaf 5, "6 differences" 3, "who pays more" 2.
NEW story: at least 8, IMPOSSIBLE and SEEN both 2, else another angle or another topic. Story whose voice already exists: at least 6, else STOPPED and the next story. Points and first pictures of all waiting stories: `kit/hook_openings.md`.
Write 5 hooks in different shapes, score all 5, take the best. Be strict: a stranger, no sound, thumb on the screen.
First sentence: the object, then the impossible claim, at most 12 words, present tense, a statement. No question, year, place, price, person's name, "did you know", "imagine", comparison or list. The headline says the same claim in two short lines.
YouTube shows no skip rate; the same opening is used there.

## The story: every answer opens the next question
1. HOOK (0 to 3 s). 2. FIRST TURN BY 5 s: "On purpose.", "But ...", "So ..." or the viewer's "Why?" directly after the hook (five watched winners with 5M to 23M views: 3 to 7 s). Our hydrant came later, at 12 s; do not copy that part. Place and year only as a small label.
3. A chain of 4 to 6 links: question, surprising answer, that answer makes a new question. One link every 6 to 10 s. The object of the hook is in the first picture of every new place, and it moves.
4. Somebody wants something and something stands in the way. "But" and "so", never "and then".
5. One turn that nobody guessed. 6. LAST LINE goes back to the first picture and turns it round. Stop on the last word.
ENGINE, one per story, chosen before writing: CONSEQUENCE, DUEL, BUILD, ESCALATION or RIDDLE. Meaning, five watched winners and before/after of our own hooks: `kit/hook_examples.md` (read it before every new script).
Every sentence is one visible action. Cut each fact that neither answers nor opens a question; it can go into the caption. 40 to 55 s (long videos: the same chain for every part). Spoken, short, simple; read it aloud once.
SHARE LINE before writing: "<who> sends this to <whom> because <why>". No answer = no video.
Method behind it (facts first, story card, open loops): `.claude/skills/shorts-storytelling/SKILL.md`.

## The card: `hook.json` in the episode folder (copy lab3d/ep/07_invisible_hydrant/hook.json)
voiced (true = the recording existed before, so only picture and headline can change), object, claim, belief, first_picture, by_1s, until_3s, headline, scores {known, impossible, seen, one, pull: [points, reason]}, hooks (5 with total; for voiced stories the spoken one is enough), engine, loops ([question, answer] x 4 to 6), turn, last_line, share.
Order of work: research, facts, card, script, gate, voice, scene, gate, render. In a chat Ajiv sees the 5 hooks and the script before the voice is recorded.
After the render look at the pictures of 0, 1, 2 and 3 s: do they show what the card promises? If not, repair before posting.

## Learning (once a run, only if the newest "read" date in kit/hook_log.csv is 3 days old or older)
Metricool getAnalyticsDataByMetrics for the brand of the channel, last 30 days, metrics IGRE02 IGRE03 IGRE06 IGRE23 IGRE30 IGRE24 IGRE21 IGRE12, saved to a file; then `python3 kit/hook_learn.py <channel> <file>`. It updates the log and prints what works. If Metricool is not there: skip it, never stop a video for it. Reels younger than 2 days are not judged. This file changes only when three videos say the same; Ajiv is told in the report.
