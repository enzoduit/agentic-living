# Agentic Living: what exists, and in which order we roll it out
Started 2026-10-28. Owner: Ed. Maintained by Eddie. Update this file after every change. Status words: LIVE (public), PREVIEW (reachable by link, not public), DRAFT (file only), PLANNED (idea only).

## 1. Inventory
### Public today (agentic-living.com, Cloudflare Pages project agentic-living-v3, rollback deployment 27660938)
| Item | Status | Note |
|---|---|---|
| Old home (essay download, Sprint, testimonial) | LIVE | mixes three audiences; wording "Sovereign", "Level 0/1" |
| Essay PDF /downloads/AGENTIC_LIVING_QR.pdf, Transition Paradox PDF | LIVE | the only calls to action people use (66 and 44 requests in 27 days, bots included) |
| /apply (Sprint), /setup, /not-an-influencer, /office-hours | LIVE | /apply 55 visits in 28 days |
| About 45 partner and /for/ pages | LIVE | evenly spread hits, likely crawlers; keep |
| Workshop pages /mvp, /press-release (more in workshop/) | LIVE | candidates for the Lab |
| /admin, /brand/ | LIVE | /admin protection not checked; /brand/ still shows the contour circles |
| vip-tracker worker + KV | LIVE | 539 events since 14 Aug, export in agentic-living/data/ |
### Built, not public
| Item | Where | Status |
|---|---|---|
| Home v1 (film, essay block, follow and principle placeholders) | projects/agentic-living-v3/home-v1/ | PREVIEW |
| Essay web reader /essay/ (from _combined.md, matches the live PDF) + EPUB | home-v1/essay/, home-v1/downloads/ | PREVIEW, EPUB not opened on a real e-reader |
| Teaser page (film + phone form) | projects/agentic-living-v3/teaser-site/ | superseded by home v1 |
| Hands film 16:9 and 9:16, 10 s cuts (old 04:12 burned in) | assets/, teaser10/ | DRAFT |
| Day 1 video v6 (34.8 s) + captions | content/day1/ | DRAFT, not posted |
| Fast-read rules, lint, value test, post ledger | content/ | in use |
| Story videos: split-time (posted by Ed before), fear-v2 (look approved, IMC to be informed first), uni-impact, week | stories/ | DRAFT |
| First 10 spec, Place your dot, dot card v0 | practice/ | DRAFT, untested |
| Ladder map (4 ladders x 4 rungs) | ladders/ | DRAFT |
| Brand kit, brand page, design language (no contours) | projects/agentic-living-v3/brand/, DESIGN_LANGUAGE.md | brand page not deployed |
| Movement page v17 | projects/agentic-living-v3/canvas-site/public/movement/ | DRAFT |
| Hub, canvas v2 (confirmed) and v3 (draft) | bmc.agentic-living.com (Google Access) | internal |
### Missing
Instagram and LinkedIn page accounts; owned list (channel and tool undecided); privacy page and consent text; form backend; visitor analytics with referrers; end page in the PDF; Lab tools (none built; law pages mark them "planned"); glossary page; 5-person test of v6; 7-day First 10 test.

## 2. Order (each step has a gate)
1. Decide: page accounts exist; owned list starts as a WhatsApp Channel (Ed 28 Oct; no replies, no subscriber list), email later. Gate: handles and channel named.
2. Home swap: home-v1 becomes `/`, old home moves to `/essay-old` or stays reachable, `/essay/` = web reader, PDF paths unchanged, proper 404. Tracking on (TRACK=true), privacy line, noindex decision. Gate: Ed OK, staging deploy per DEPLOY_MAP rule, live screenshot, rollback ready.
3. Accounts live, Day posts start (ledger). Follow buttons get real links. Gate: first post out.
4. 7-day First 10 test with 20 people through the owned list. Gate: half do 5 of 7 days (my proposal).
5. Movement page, First 10 page, glossary on the same domain (`/movement`, `/first-10`). Gate: test result.
6. Lab tool 1: First 10 page with timer and a brief card for your agent, no login, nothing stored. Maps to Attention, Friction, Direction. One tool per rung later.
7. Cohort: Sprint moves there and gets its new framing. Gate: demand seen in step 4 and 5.

## 3. Open decisions
Owned list channel (email allows replies; WhatsApp Channel check needed); where the old home goes; essay closing claim "100% of the people who have walked through this in three days have made it across" needs a source or a rewrite before the essay gets more reach.

## 4. Proof data (added 28 Oct)
On home-v1 now: day counter (since 4 Mar 2026), Garmin totals (pulled 28 Oct). NOT on the page until reconciled: the autonomy numbers (essay says July = 57% in one chapter, 96% in another, and 728 vs 1,171 autonomous sessions; sources/metrics-by-day.json only covers 4 Mar to 16 Apr), "four countries" (essay) vs "10 countries" (old home), "100% success rate" (workshop, no source), Perplexity #1 in 6 days (no screenshot found).

### Update 28 Oct 07:20
Ed: July = 96% is correct. Essay source `_combined.md` and `home-v1/essay/index.html` now say 96% / 1,171 autonomous sessions (backup `_combined.md.bak-before-autonomy-fix`). The live PDF `AGENTIC_LIVING_QR.pdf` still has the old 57%/728/542 text and must be regenerated before go-live. July interactive count not stated (unknown). Proof strip now has 3 tiles (days, distance, autonomy 27% to 96%, "lower since, not yet measured"). Data since July not recoverable: logs for May to Sept mostly deleted/reset; cron history only Sept to Oct. Ed message counts in surviving session files: Mar 951, Apr 892, May 84, Jun 255, Jul 1,230, Aug 251 (incomplete, not for publication).

### Update 29 Oct
- PDF: `AGENTIC_LIVING_QR.pdf` patched in place (5 passages, 63 pages, text diff = only the autonomy fix). Original kept as `AGENTIC_LIVING_QR.pdf.bak-before-96fix`; patched copy also `AGENTIC_LIVING_QR-96fix.pdf` and in `home-v1/downloads/`. EPUB patched the same way. NOT deployed: live site still serves the old PDF.
- LinkedIn banner v1 (1584x396, tab-icon mark only, safe zone lower-left): `agentic-living/brand/linkedin/`. Profile picture 800x800 = mark only.
- Go-live plan (Ed 29 Oct): launch the new home WITHOUT Instagram/LinkedIn/WhatsApp, to test tracking. Follow section to be hidden at launch. Open before go-live: TRACK=true + test event, og:image absolute, canonical, noindex off (Ed OK), privacy line, 404 page, where old home lives, staging deploy per DEPLOY_MAP, live screenshot, rollback target.

### LIVE 29 Oct ~08:12 UTC (Ed: "do all of this")
- New home deployed to agentic-living.com (Pages deploy c3547998, built from staging /root/stage/site via /root/stage/survey.py + build.py: live-identical files carried, 10 for/partner/podcast pages taken from live because they differed locally). Rollback target: deployment 27660938-9c16-4fba-a126-4adeb7a101ad (Pages dashboard, Rollback).
- Live: / new home (follow section hidden, text kept in home-v1/follow-section.html.txt), /essay/, /previous/ (old home, noindex), proper 404 page, patched PDF + EPUB (96% and "ten countries"), canonical + og:image, noindex removed, TRACK=true, privacy line in footer. Sitemap: /transition-paradox removed (it never existed), /essay/ added.
- Tracker stores: event, anonymous random ID, country, timestamp. No IP, no cookie. Test event "golive-test" posted.
- Open: check first real tracker events tomorrow, EPUB on a real e-reader, WhatsApp/IG/LI links later (restore follow section), Seneca wording, /admin protection.

### Follow section v2 (Ed 29 Oct, PREVIEW only, live site unchanged)
"Choose your angle": Work = LinkedIn, Life = Instagram, Activity = Strava, Overview = WhatsApp. 2x2 cards, all "soon". In home-v1/index.html (live copy at /root/stage/site still has the section hidden). Tracking attrs: follow_linkedin, follow_instagram, follow_strava, follow_whatsapp. Open: angle-tagging per post, Strava = personal profile or club?, WhatsApp "automatic" = manual paste (unverified), launch rule: each button goes live only when its channel has >=3 posts.

### WhatsApp channel linked (Ed 29 Oct, PREVIEW only)
Channel: https://whatsapp.com/channel/0029Vb934mTDjiOY5zBYOD0x . Preview home-v1 now has the launch version: single "Follow along" block with one active WhatsApp button (follow_whatsapp) + essay line (essay_to_follow) restored with the link. The 4-angle section is saved in home-v1/follow-angles-section.html.txt for when LinkedIn/Instagram/Strava exist. Live site (deploy c3547998) still has no follow section. Needs Ed OK + staging deploy (/root/stage/build.py pattern).

### 29 Oct 11:30: video smoothness + content plan
Hero films had moov atom at file END (not faststart) and preload="metadata". Remuxed both mp4 with faststart (content bit-identical, checked by frame md5) and set preload="auto" in home-v1 (preview) and in /root/stage/site (live copy, NOT deployed). Decode benchmark 10 s clip = 0.26 s, live download 0.23 s, so not bandwidth or decode. Content plan draft: agentic-living/CONTENT_PLAN_M1.md.

### 29 Oct 11:40 LIVE: hero video fix (Pages deploy ecaabadc, rollback = c3547998)
Ed: smooth on phone, notebook slow in general. Live now: faststart mp4s, preload=auto, 540p files (hands-16x9-540.mp4 0.67 MB, hands-9x16-540.mp4 0.84 MB). Page picks 540p when hardwareConcurrency<=4, deviceMemory<=4 or saveData, and switches to 540p while playing if >12% frames drop. Tested in headless Chromium (no drops, low tier picked at 4 cores); NOT tested on Ed's notebook. Follow block with WhatsApp link still only in preview (home-v1), not live.
- Ed 29 Oct 11:58: hero video confirmed smooth on notebook after faststart + 540p tier.

### 30 Oct 08:25 LIVE: favicon + basic site setup (Pages deploy f8c70d18, rollback = ecaabadc)
Ed: no favicon in Google. Added to staging root and live: favicon.ico (16/32/48), favicon.svg (first stroke only), favicon-48.png, apple-touch-icon.png, icon-192/512, site.webmanifest, og-image.png (1200x630, real share image). Icon link tags in head of all 67 html pages that lacked one. Home + essay: og-image, twitter:image, og:site_name, JSON-LD Organization + WebSite. Google needs days to weeks to re-crawl; Search Console "request indexing" for https://agentic-living.com/ speeds it up (Ed). Same edits are in home-v1 (preview source).

### 31 Oct 01:40 PREVIEW: essay block redesign (home-v1, not live)
Ed: block looked messy, wants visual hierarchy. New: left column title, byline, one-line lede, one big primary button "Read on the web" (About 70 minutes, no sign-up), PDF + EPUB as small secondary buttons under "Or take it with you", WhatsApp line below a divider. Right column: proof tiles in a shaded card "The record behind it" with source line. Mobile: action first, proof card below. Backup: home-v1/index.html.bak-before-essay-redesign. Live site unchanged; live version has no WhatsApp line (follow block hidden), so the live patch must drop the .es-small line.

### 31 Oct 01:50 LIVE: essay block redesign (Pages deploy 2762d0c1, rollback = f8c70d18). Live version has no WhatsApp line (follow block still hidden).
### 31 Oct 01:55 DRAFT: WhatsApp pinned "Start here" post: agentic-living/whatsapp/PINNED_START_HERE.txt + start-here-1080x1350.png (replaces Post 1 welcome). Sent to WhatsApp topic for Ed to pin. Pinning in channels unverified.

### 31 Oct 01:45 DRAFT (replaces the six-steps picture): WhatsApp pinned "Start here" = 15.5 s 9:16 animation of the three first principles (Attention, Friction, Direction; wording from canvas brand-core) + caption. Files: agentic-living/whatsapp/first-principles-v1.mp4, principles/build.py (source), PINNED_START_HERE.txt. Ed: start with the first principles and use video, not a picture. No sound, no music yet.

### 31 Oct 02:05 LIVE: WhatsApp link on the page (Pages deploy 96a064a4, rollback = 2762d0c1)
Ed: put the WhatsApp link live. Live now: home essay block line "Not ready for 70 minutes? ... Follow on WhatsApp" (essay_to_follow), "Follow along" block with one button "Join the WhatsApp channel" (follow_whatsapp), essay end line (essay_end_follow). Channel URL answers 200. Channel content not checked by me (pinned post and Day 1 are Ed's to post). Content plan v2 (value-led, three principles) in CONTENT_PLAN_M1.md.

### 31 Oct 02:20 DRAFT: batch 1 of the month-1 plan sent to the WhatsApp topic (Telegram, Ed posts by hand)
Day 1 (Bastani, PNAS 2025), Day 4 (own Garmin week 19 to 25 Oct, re-pulled: yoga Mon/Tue/Wed/Thu/Fri/Sun, 5 of 6 before 06:00, avg sleep 7 h 06), Day 8 (Budzyn et al., Lancet Gastro Hepatol 2025, PubMed abstract: ADR 28.4% to 22.4%, -6.0 pp, 4 centres in Poland, 1,443 patients). Videos 15.5 s 9:16 in agentic-living/whatsapp/batch1/ (day01/04/08.mp4, CAPTION_*.txt, source day0X.py + common.py). Plan correction: Day 8 source is four centres in Poland, not "one region". Not yet seen on a phone.

### 31 Oct 05:40 LIVE (Ed OK "Ja"): Strava worker paused; context card + 3 sample cards drafted
Worker strava-activity-updater redeployed (version 3d3db7a2): no longer overwrites Strava title/description, only sends a Telegram note. Backup strava-worker/worker.js.bak-before-pause-31oct. Old text problems: fixed "Phone off. Agent on.", unverified "three companies operate without me", "Not a metaphor" pattern, #sovereignoperator. DRAFT in agentic-living/strava/: CONTEXT.md (map principle/story, voice, flow) and card.py with 3 sample day-timeline cards from Garmin 28/30/31 Oct. Not yet applied to Strava. Rollback: redeploy worker.js.bak-before-pause-31oct.

### 31 Oct 06:00 DRAFT: batch 1 re-rendered after lint FAIL; Strava run animation
Batch 1 v1 (sent 02:20) FAILED content/lint_fastread.py (words/s, text size 32 to 40 px, blocks at once). I had not run the lint; FAST_READ_RULES.md says PASS is required before a post goes to Ed. v1 kept in whatsapp/batch1/v1-failed-lint/. v2 PASS: day01 21.6 s, day04 19.6 s, day08 19.6 s, sent to topic 275. common.py now supports data-pre/data-unit, meta charset utf-8. RULE: run lint, then view one settled frame per scene, then send.
Strava: agentic-living/strava/run31.mp4 (21.8 s, PASS), Bang Phli run 31 Oct 10:18 local, Garmin: 8.51 km, 52 min, avg HR 161, max 174, pace 6:06/km, D+20; Garmin weather 31 C, feels like 40 C, humidity 75%; comparison 26 Oct 34.9 km, 5:56/km, avg HR 138. Story from Ed: just landed, shakeout at airport track (location from Ed, Garmin shows Bang Phli). Not applied to Strava yet.

RULE 31 Oct (Ed): all Strava work goes to topic 340, WhatsApp to topic 275. Briefing and run31.mp4 sent to 340.

### 31 Oct 06:05 DRAFT: LinkedIn chat (topic 325) started
Own stream, Work angle only: days 1, 8, 15, 18, 22, 25. Batch 1 = day01 and day08 (same lint-PASS videos as WhatsApp, LinkedIn captions with work hook) in agentic-living/linkedin/batch1/. Profile and company texts: brand/linkedin/LINKEDIN_TEXTS.md. Briefing sent to topic 325.

### 8 Nov 02:40 LIVE (Ed "Bitte stell die Seiten live"): Sprint pages, Pages deploy 8d64ced7 (rollback = 96a064a4)
New: /sprint/ (hub: owners + companies cards, no prices), /sprint/owners/ (4,500 EUR), /sprint/companies/ (6,000 EUR per person, up to 3, 18,000 for three), /sprint/boards/ (12,000 EUR, not on hub). All noindex, not in sitemap. Guarantee line on all three ("No working agent by day 3? I keep building ..."), 100% stat (100+ students, Austria and Australia), UNHCR line, after-30-days options "Terms on request". /apply unchanged. Staging: /root/stage/site-new (copy of last deploy + admin.html from live + sprint/). Deploy via /root/stage/cfrun.py (reads token from file, no shell variable). Source: home-v1/sprint/_build.py.

### 9 Dec 04:28 UTC LIVE (Ed OK 04:24): book update
90-minute rhythm, day-rhythm picture, "Three Ground Truths" section, law tags on AGENT steps. Live: /essay/, PDF (64 pages with QR cards), EPUB. Pages deployment 954c7c02, rollback files /root/stage/backup-book-2026-12-09/. Git: commit on main, tag `book-2026-12-09`; details and rebuild recipe in `release/2026-12-09/RELEASE.md`. Next version continues from `_combined.md` in this repo.
