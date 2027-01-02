# VALID SINCE 2026-12-24: BOTH CHANNELS MAKE ONE 3D STORY A DAY, POSTED AUTOMATICALLY AFTER ALL CHECKS. Rules: CLAUDE.md, lab3d/GUIDE.md (US vs EU), lab3d/GUIDE_10KF.md (10,000 Futures).
#   US vs EU: YouTube through vidIQ, Instagram + Facebook through Metricool (brand 7740729). 10,000 Futures: YouTube, Instagram, Facebook, TikTok through Metricool (brand 7610598). Metricool posts until 2027-01-23.
#   Voice: ElevenLabs Theo again since 2026-12-26, only in a chat with the owner. Everything below about daily or weekly approvals, three uploads a day, lists, Kokoro as the only voice and "never call Metricool" is history.
# POSTING (S30, since 2026-12-01) - vidIQ, one approval per post. Never call Metricool.
Flow: autopilot builds + QA on GitHub Actions (S33) -> vidiq_video_upload (GitHub Release URL from jobs/<id>.urls) -> ONE vidiq_social_post_draft_create for 18:30 Europe/Berlin
-> report + "Reply post it" -> the owner replies in that run -> vidiq_social_post_publish {postId, revision} -> vidiq_social_post_status.

## Accounts (vidIQ platformAccountId; check live with vidiq_social_account_list, canPublish true only)
10kf   : YOUTUBE UCiqwQJDjz8FD1004QviSJjA | FACEBOOK_PAGES 1386564847868558 (MANDATORY when connected) | INSTAGRAM / TIKTOK username containing "10000futures" (never Threads, 2026-12-25)
usvseu : YOUTUBE UChxVTXK3LqhlAtsX_dwUm_g (connected, canPublish) | INSTAGRAM usvseurope.numbers | TIKTOK usvseu7 | FACEBOOK_PAGES 1520151517841151
Any other connected account is NOT for these channels: never post 10KF/US vs EU there.
vidIQ plan limit (2026-12-01): 1 Instagram account (slot already used); other platforms may also be limited per platform.

## Standing creator choices (vidIQ: creator decides; never fill in yourself)
youtube_privacy: public   (2026-12-01, both channels)
tiktok_privacy: PUBLIC_TO_EVERYONE   (2026-12-01)
tiktok_allow_comments: true   (2026-12-01)
tiktok_music_usage_confirmed: true   (2026-12-01, TikTok's Music Usage Confirmation)
If a choice is NOT GIVEN: leave that destination out of the draft and ask for it in the report.
Note (2026-12-01): vidiq_social_post_draft_update with new media CLEARS the planned time - always send publishAt again right after a media swap.
