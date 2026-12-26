# VALID SINCE 2026-12-24: BOTH CHANNELS MAKE ONE 3D STORY A DAY, POSTED AUTOMATICALLY AFTER ALL CHECKS. Rules: CLAUDE.md, lab3d/GUIDE.md (US vs EU), lab3d/GUIDE_10KF.md (10,000 Futures).
#   US vs EU: YouTube through vidIQ, Instagram + Facebook through Metricool (brand 7740729). 10,000 Futures: YouTube, Instagram, Facebook, TikTok through Metricool (brand 7610598). Metricool is paid until 2027-01-24.
#   Voice: ElevenLabs Theo again since 2026-12-26 (Starter plan until 2027-01-25), only in a chat with Ajiv. Everything below about daily or weekly approvals, three uploads a day, lists, Kokoro as the only voice and "Metricool is not paid" is history.
# POSTING (S30, since 2026-12-01) - vidIQ, one approval per post. Metricool is NOT paid: never call it.
Flow: autopilot builds + QA on GitHub Actions (S33) -> vidiq_video_upload (GitHub Release URL from jobs/<id>.urls) -> ONE vidiq_social_post_draft_create for 18:30 Europe/Berlin
-> report + "Reply post it" -> Ajiv replies in that run -> vidiq_social_post_publish {postId, revision} -> vidiq_social_post_status.

## Accounts (vidIQ platformAccountId; check live with vidiq_social_account_list, canPublish true only)
10kf   : YOUTUBE UCiqwQJDjz8FD1004QviSJjA | FACEBOOK_PAGES 1386564847868558 (MANDATORY when connected) | INSTAGRAM / TIKTOK username containing "10000futures" (never Threads, Ajiv 2026-12-25)
usvseu : YOUTUBE UChxVTXK3LqhlAtsX_dwUm_g (connected, canPublish) | INSTAGRAM usvseurope.numbers | TIKTOK usvseu7 | FACEBOOK_PAGES 1520151517841151
NOT ours for these channels: INSTAGRAM lena.history.teller.ai (History with Lena) - never post 10KF/US vs EU there.
vidIQ plan limit (2026-12-01): 1 Instagram account (slot held by lena.history.teller.ai, inactive); other platforms may also be limited per platform.

## Ajiv's standing creator choices (vidIQ: creator decides; never fill in yourself)
youtube_privacy: public   (Ajiv 2026-12-01, both channels)
tiktok_privacy: PUBLIC_TO_EVERYONE   (Ajiv 2026-12-01)
tiktok_allow_comments: true   (Ajiv 2026-12-01)
tiktok_music_usage_confirmed: true   (Ajiv 2026-12-01: "Yes, I accept" TikTok's Music Usage Confirmation)
If a choice is NOT GIVEN: leave that destination out of the draft and ask for it in the report.
Note (2026-12-01): vidiq_social_post_draft_update with new media CLEARS the planned time - always send publishAt again right after a media swap.
