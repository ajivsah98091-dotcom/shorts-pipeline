# 43 elementary school: verified sources (2026-12-23), reuse in the next run
1 Bag: US "Backpack" on 1st-grade list (Wilkes County Schools NC, 2026-27) | DE boxy Schulranzen "massive, structured square" (The German Way, 24 Jun 2013); DIN 58124 satchel standard (KANBrief 1/2019)
2 Shoes: US "athletic shoes", no extra pair if worn to school (Metcalf School IL, 2026-27) | DE "Alle tragen Hausschuhe" (Obere Luisenschule, Hausordnung 1 Aug 2025); slippers on lists: Kreis Paderborn 2022-23, GS Oberneuland Bremen 2026. = many schools, NOT a rule everywhere
3 Writing: US #2 pencils grades 1-3 (Little Bennett ES MD, 2026-27) | DE fountain pen diploma mostly in 2nd grade (Tagesspiegel, 30 Apr 2018); Pelikan writing guide 2017
4 Swimming: US only a few districts require it, no statewide law (Education Week, 4 May 2023) | DE all pupils take beginner swimming (KMK/DVS/BFS recommendations 4 May 2017, via Bundestag WD 8-092/21)
5 Best grade: US letter grades, A is the top (TIMSS 2015 Encyclopedia; no national system) | DE 1 best, 6 worst (how-to-germany.com, 12 Nov 2026); marks from about the end of grade 2 (Eurydice, 30 Mar 2026)
6 First day: US supplies "to be brought to school on the first day" (Stedwick ES MD, FY27) | DE Schultuete, not opened until the day is over (army.mil, 12 Aug 2021); about 70 cm west / 85 cm east (wissen.de, 22 Aug 2025)

## Why r1-r3 failed (only gate 4 of qa_voice: just under 95%, need 95%)
No audio is missing (voice length, drops and tail checks PASS). In r3 whisper hears "Bag" as "Back" and "American" as "Americans" once the music is mixed in.
A voice + music check without sfx passed at 97%, the full render did not. Next try (new take, job id usvseu-43-r4): avoid the one-word opener "Bag?"
(e.g. "School bag?") and "a one" (heard as "are one"). Drawings, build.py and follow band are ready; update k/k2 in ITEMS if the words change.

FIXED in r4/r5 (20:51 run): "School bag?" and "An A in America, number one in Germany" passed the voice gate; whisper hears "An A" as "and" -> MAP in build.py corrects the caption.
