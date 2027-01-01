# Growth log

One dated section per weekly review: numbers per platform, findings, changes made, experiments running.

## 2026-12-22: visuals change (Matt's decision, not an experiment)
- What changed: episodes use full-frame image scenes behind the type, from episode 3 on. Real public-domain images
  first; AI illustrations (ElevenLabs, 2K, max 3 per episode) fill the gaps. Rules are in CLAUDE.md step 3a.
- Why: Matt compared the Roanoke image sample with the graphics-only version: "this is a better direction for sure.
  The more real images we use the better."
- State: archive hosts (Wikimedia, Library of Congress) are blocked from the workspace until Matt allows them, so
  episodes use illustrations only for now.
- To watch: completion rate and average watch time for episode 3 onward against episodes 1 and 2.
- images/ep03/lighthouse.jpg prompt: late-Victorian steel engraving, cold blue-grey ink, lighthouse on a treeless
  rock island seen from the sea, storm swell, subject in lower two thirds, upper third plain dark sky, no text.
- 2026-12-22 18:23: episode 2's three scheduled Metricool posts (TikTok, YouTube, Instagram+Facebook, 2026-12-23 18:00) were updated to the image version and a new cover, at Matt's request. Disclosure line now names illustrations; YouTube AI flag on.

## 2026-12-22: follow card (Matt's decision)
- What changed: a follow line and animated button under the closing question, on the closing scene itself, from episode 3 on (two earlier card designs were rejected the same evening). No like/share asks.
- Note for analysis: this starts on the same episode as image scenes, so the two effects cannot be separated by
  comparing episode 2 with episode 3. Follow rate per view (episode 3 onward against 1 and 2) is the number to watch;
  to isolate the card later, turn it off (`follow=False`) for a defined run of episodes.
- 2026-12-22 20:02: episode 2's scheduled posts updated again to the final render with the approved ending (question, 3.8 s pause, follow prompt). 2:10, 67.9 MB.

## 2026-12-22: research, what makes a short video get more views (asked by Matt)
Rule he set: use what helps, as long as it does not compromise the quality of the post, the hook or the mystery.

Findings and sources
- Watch time and completion are the strongest signals on TikTok; the first seconds matter most. TikTok's own
  page says its system scores videos on predicted interaction (https://www.tiktok.com/transparency/recommendation-system/);
  Hootsuite's 2026 guide ranks watch time, completion, replays and shares above likes (https://blog.hootsuite.com/tiktok-algorithm/).
- YouTube Shorts: the first test is whether a viewer watches or swipes away; engaged views (past the first seconds)
  are what count (https://blog.youtube/inside-youtube/engaged-views-youtube-explained/, https://buffer.com/resources/youtube-shorts-algorithm/).
- Instagram Reels: Mosseri named watch time, likes per reach and sends per reach; sends matter most for reaching
  non-followers; Meta's transparency page lists "watch less than three seconds" as a prediction
  (https://transparency.meta.com/features/explaining-ranking/ig-reels-chaining/, https://blog.hootsuite.com/instagram-algorithm/).
- Facebook Reels (Emplifi data, March 2026): speech starting in the first three seconds lifted 3-second retention
  about 12% and 10-second retention about 25% against music-only openings (https://emplifi.io/resources/facebook-reels-data/).
- TikTok search reads the caption, on-screen text and spoken audio; a keyword that appears in all three early in the
  video ranks better (https://blog.hootsuite.com/tiktok-seo/, https://metricool.com/tiktok-seo/).
- Third-party thresholds (for example "70% viewed rate") are estimates, not platform rules; not adopted.

Adopted from episode 3 (runbook step 3-open and Posting)
- First sentence states the mystery and names the case; narration starts at 0:00; case name on the first frame.
- A mid-video line that re-opens the question before the theories.
- Captions and titles start with the case name; 3 to 5 specific hashtags.
- Engine: opening text of scene 1 is visible on the first frame instead of fading in.

Not adopted
- Shorter videos: completion favours them, but Matt set 2 to 3 minutes. Left as a possible later experiment.
- Asking for shares, likes or comments: against the engagement-bait rules already in the runbook.
- Trending sounds, a face on camera, loop tricks: do not fit the format or would cheapen it.
- Episode 2 was not re-narrated for the new opening (its first line is a date); it posts as approved.

## 2026-12-22 (night): format change to animated photographs, 4K master

Decision (Matt, after watching the 30-second animated-stills test beside the AI-video test): "I think we may have
found our sweet spot." Make every 2 to 3 minute episode this way from now on.

- What changed: scenes sit on real photographs moved in software (camera push and drift, rippling water on sea
  shots) instead of AI illustrations; the master is 2160x3840 with a 1080x1920 copy. Photographs cost no credits, so
  an episode's only credit cost is its narration. Sources in order: archive images of the real thing, Unsplash
  (Unsplash License), then at most 3 AI illustrations. Runbook steps 3a, 6, 7, 8 and the posting sections rewritten.
- Engine: `back4` / `frame4` draw photo scenes at full size; `render` writes the master and the 1080 copy. New scene
  keys `win`, `sat`, `gain`, `cold`, `sea`. A full episode renders in 15 to 25 minutes.
- Episode 1 (The Mary Celeste) rebuilt with the original narration (`episodes/ep01_mary_celeste.py`, 11 photo scenes,
  2 graphic) and posted again on 2026-12-22 at 22:25 Central on TikTok, YouTube (4K), Instagram and Facebook. The
  graphics-only post from earlier that day was left up. This gives a like-for-like pair: same script and voice,
  different visuals. Compare completion rate and average watch time once both have a few days of data, bearing in
  mind the second post went out late at night.
- Episode 2 (Roanoke) rebuilt the same way (`episodes/ep02_roanoke_photos.py`, 8 photo scenes, 3 graphic) for its
  scheduled 2026-12-23 18:00 slot.
- Every description now says the photographs are illustrative. Platform AI labels stay on (AI narration).
- Open: Metricool's free plan allows 20 posts a month and the episode 1 re-post used 3 more. The count reaches the
  limit around 2026-12-28 or 29; the Starter plan is Matt's decision.
- Open: the Unsplash connector was added to the account after the daily task was created, and a task's connectors
  are fixed when it is created.
- Result of the episode 1 re-post (22:25): TikTok, Instagram and Facebook published. YouTube failed with Metricool's
  error "Quota exceeded for quota metric 'Video Uploads' ... per day" (the quota belongs to Metricool's connection
  to YouTube, not to the channel). The post was moved once to 2026-12-23 09:00 Central. Watch whether the 18:00
  YouTube posts hit the same error; if they do, an earlier YouTube time is the fix to propose to Matt.
- The daily task was replaced by "Hystori Mistory daily episode (photo format)" (same weekday 1:17 PM start), which
  has the Unsplash connector. The old task is switched off, not deleted.
- Matt asked whether to render at 1080 only. Recommended yes for the daily episodes (only YouTube shows more than
  1080, render drops from about 20 minutes to about 5); waiting for his answer. Until then the engine renders both.
- Rule added 2026-12-22 (Matt): no picture twice within 120 days. Episodes 1 and 2 had both used the same wave
  photo (I copied the file across). Episode 2's storm scene now uses a different photo and the episode was rendered
  again before its 18:00 slot. `images/registry.csv` and `tools/check_images.py` enforce the rule from here on.

## 2026-12-22 (late): craft rules and 1080

Matt: "I just want a very professionally done 2-3 minute video ... Getting them right is better than just getting
them done." Researched what professional editing of still-image documentaries and of short-form video looks like,
and wrote ten craft rules at the top of the runbook. What the sources said:
- Stills in long documentaries are held long: one timing of Ken Burns' The Civil War found an average of 11.9 s per
  still, shortest 6 s, longest 19 s (charlienelsonmedia.blogspot.com/2020/02/how-long-should-picture-be-held-in.html).
  Burns treats a photograph as a master shot holding a long, a medium and a close shot, a pan and a tilt
  (masterclass.com, Ken Burns, "Visual Storytelling: Cinematic Techniques"; poynter.org, "Meaning in Motion").
- Short-form guidance is much faster: a visual change every 2 to 4 seconds is the common advice (opus.pro,
  strategia-x, impactplus.com); one guide puts a new element every 8 to 12 seconds (gofaceless.ai). These are
  marketing blogs, not studies, and their retention numbers are unverified. The rule adopted sits between the two
  traditions: a new picture every 4 to 8 s, and something on screen changing every 2 to 3 s.
- Safe zones for lettering: TikTok 108 px top, 320 bottom, 60 left, 120 right
  (ignitesocialmedia.com); a cross-platform box of 900x1400 centred in 1080x1920 (blitzcutai.com).
- Sound: music roughly 18 to 24 dB under narration (overseeros.com, pixflow.net); YouTube levels to about -14 LUFS
  (sweetwater.com). The engine's mix is already inside those ranges; nothing changed.
- Engine: scenes now cross-dissolve (0.4 s) instead of dipping to the background; photo scenes draw natively at
  1080; `render` writes one 1080x1920 file in about 7 minutes (was about 20 for 4K); the preview prints `CRAFT:`
  warnings. Not done: ambient sound (no approved source), a 4K path with the new transitions.
- 1080 instead of 4K is Matt's decision of this date. It saves render time, not money: nothing in the pipeline is
  billed by resolution.
- Applies from episode 3. Episode 2 goes out on 2026-12-23 as already rendered (11 shots, 4K to YouTube).

## 2026-12-23: episode 2 recut to the craft rules before posting
Matt: "Yes recut episode 2. I don't love the first image of just a beach and ocean. Again, either professional grade or not at all".
Same narration (0 credits). 24 shots instead of 11 (19 on pictures, 5 graphic), longest hold 8.1 s, no CRAFT warnings,
0 images reused. Opens on sails and rigging with the case name on the first frame. One return (the candle).
One archive image (the Met's Raleigh engraving). Unsplash: 10 searches. No Jamestown photo existed on Unsplash, so that
beat uses a lone hut in a meadow. Short shots: 4 (2.8 s) and 7 (3.1 s) are under the 4 s aim because the sentences are short.
Episode 2 is therefore the first episode cut this way; compare it with episode 1 (13 shots) when numbers are in.

## 2026-12-23: format left open by Matt
"I'm not opposed to going back to the first format of all animation and no real images. Just whatever works best ...
Just make it successful." Photo stays the default. Format test added to the playbook: one graphics-only episode a week
from the week of 2026-12-28 (Wednesdays), decided after four. Existing comparison to read first: episode 1 graphics-only
(posted 2026-12-22 afternoon) against its photo re-post the same night.

## 2026-12-24: beta test, pictures drawn in code (Matt asked)
"Can we try one video where you make all of the images as hi res as you can." beta/drawn_ep01/render.py: the same 28 s
Mary Celeste cut as the two earlier tests, every picture vector-drawn and animated at 2160x3840 (cairo): a lit moving
sea, the ship in silhouette, the hold, the log, the wheel. 0 credits, about 7 minutes to render. One fresh-eyes review
of 22 frames led to a second pass (ship relit as a silhouette, rig corrected, davits removed because her boat was stowed
on the main hatch, lantern removed, handwriting redrawn, cross-dissolves). Not in production; waiting on Matt's verdict.

## 2026-12-24: episode 4 held for a drawn-style build (Matt asked)
"do the fourth video of the series full length in this style and let's see how it turns out." Row 4 is set to `Held` so
the daily task skips it and builds episode 5 (2026-12-28). The chat session builds episode 4 drawn in code; Matt reviews
it before it is scheduled. If it does not pass, the same session cuts a photo version from the same narration for the
2026-12-25 18:00 slot. Daily task: do not build, schedule or change a `Held` row.

## 2026-12-24: episode 5 built without Unsplash (daily task)
The Unsplash connector did not connect (HTTP 503 on every attempt), Wikimedia Commons refused three requests (429) and
the Library of Congress item pages could not be read. Episode 5 (Franklin Expedition, 2026-12-28) therefore uses ten
public-domain images from the Met's open-access collection (Bradford and Turner paintings, a Currier & Ives print,
photographs by Talbot (1845), Hayes (about 1859 to 1861) and Peary (1890s)) and three AI illustrations (413 credits),
all graded to the frost look. 20 shots, 14 on pictures, 6 graphic (one more graphic than the 3 to 5 aimed for, because
no honest picture existed for the note's wording or the wreck finds). Narration 938 credits. First episode cut mostly
from period artworks and archive photographs: compare its retention with episodes 2 and 3.

## 2026-12-24: episode 4, drawn version not passed; photo version built (Matt)
Matt on the drawn cut: "I didn't love this one, I think the idea is fine but this one might require the higher end pics.
Go ahead and get it ready with the photo version". Photo version built in the chat session from the same narration
(no new credits): 21 shots, 16 on pictures, 5 graphic. Unsplash did not connect (503), so every picture is a
public-domain work from the Met's open-access collection: prints by Duerer (1514, 1518), Beham (1543 to 1546), Holbein,
Hollar's views of Strasbourg, a 1617 engraving of the cathedral nave, a 1607 Brueghel road and a 14th-century
stained-glass saint. First episode cut almost wholly from period prints. Three shots run under 4 seconds (3.0, 3.4, 3.9)
because the narration was written for the drawn cut. Row 4 stays `Held` until Matt says to schedule it; the drawn
script is kept as episodes/ep04_dancing_plague_drawn.py. The 2026-12-23 YouTube post of episode 2 failed on the upload
quota again and was moved to 2026-12-25 09:00.
Matt, 16:04: "Yep this version is much better. Schedule it". Photo version scheduled for 2026-12-25 18:00 Central: TikTok
484863604, YouTube 484863634, Instagram+Facebook 484863658 (media repo commit 803e43c). Row 4 set to Scheduled.

## 2026-12-25: episode 6 built without Unsplash (daily task)
The Unsplash connector did not connect again (HTTP 503). Episode 6 (The Princes in the Tower, 2026-12-29, sepia) uses
fifteen public-domain works from the Met's open-access collection (Hollar's etchings of the Tower, Westminster and London,
a gold coin and a genealogical roll from Edward IV's reign, a Tudor stained-glass badge, an 1845 photograph of the Abbey
and others) and three AI illustrations (825 credits: the launch discount on images has run out, so 275 each). 23 shots,
19 on pictures, 4 graphic. Narration 959 credits, 128.8 s; the voice read faster than in episode 5 (about 17 characters
a second against 14), so two shots run under 4 seconds (17 at 3.4 s and 20 at 3.6 s, cut to cut). New this episode:
every picture is toned to one sepia in tools/prep_ep06.py before the engine grades it, and the narration was checked
word for word against the script with ElevenLabs transcription (0 credits). Housekeeping: episodes 2 and 3 confirmed
published on every platform and set to Posted; the Mary Celeste YouTube post of 2026-12-23 09:00 is still a draft in
Metricool and was left alone.
Episode 6 scheduled for 2026-12-29 18:00 Central: TikTok 485959173, YouTube 485959195, Instagram+Facebook 485959303
(media repo commit 4e6ad11). Metricool now holds 18 posts dated December 2026; the free plan allows 20 a month, so
the episodes for 2026-12-30 and 2026-12-31 (three posts each) will not all fit unless Matt changes the plan or the
count resets differently than expected.

## 2026-12-27: weekly growth review (first one; this is the baseline)

Numbers, from Metricool only, read 2026-12-27 about 16:50 Central. Five days of posting, 4 episodes out (episode 1 twice).
Post times in Metricool's analytics are UTC.

| Video (posted, Central) | TikTok views / likes / comments / shares | Instagram views / reach / likes / saves / avg watch s / view rate / skip rate | Facebook views / likes / avg watch s | YouTube |
|---|---|---|---|---|
| Ep 1 Mary Celeste, graphics only (12-22 afternoon) | 242 / 13 / 1 / 0 | not posted | 205 / 4 / 22 | listed, no per-video numbers |
| Ep 1 Mary Celeste, photo re-post (12-22 22:25) | 68 / 2 / 0 / 0 | 44 / 39 / 0 / 0 / 23.2 / 47.4% / 52.6% | 196 / 1 / 14 | listed ("The Mary Celeste   Episode 1", 12-23 08:16), no numbers |
| Ep 2 Roanoke (12-23 18:00) | 98 / 1 / 1 / 0 | 135 / 107 / 6 / 2 / 268.6 (not believable, see below) / 57.0% / 43.0% | 192 / 1 / 13 | published 12-25 09:00 per the planner; not in the analytics list |
| Ep 3 Flannan Isles (12-24 18:00) | 200 / 14 / 1 / 0 | 5 / 2 / 0 / 0 / 1.6 / 0% / 100% | 69 / 1 / 13 | listed, no numbers |
| Ep 4 Dancing Plague (12-25 18:00) | 325 / 23 / 0 / 1 | 146 / 124 / 4 / 0 / 28.2 / 44.4% / 55.6% | 99 / 1 / 3 | published per the planner; not in the analytics list |
| Total | 933 views, 53 likes | 330 views | 761 views | 202 channel views recorded (25, 10, 167 on 12-22 to 12-24; nothing later yet) |

Followers: TikTok 11 (4 on 12-22), YouTube 5 subscribers (0 on 12-24), Instagram 4 (3 on 12-23), Facebook 3 (2 on 12-23).
Change since the previous run: none to compare; this is the first weekly section.

What Metricool did not return: TikTok completion rate, watch time, reach and traffic source (all empty; the account is a
personal one, which Creator Rewards requires, so this stays empty); YouTube per-video views, watch time and likes (empty
for every video, and two published Shorts are missing from the list); Facebook reel reach (0 for all). YouTube's
"viewed vs swiped away" is only in YouTube Studio. Instagram's average watch time for episode 2 (268.6 s on a 130 s
video) cannot be right as an average per view; treated as unreliable.

Findings (sample: 5 posts, 1 to 5 days old, tens to hundreds of views each; none of this is conclusive)
1. Viewers leave in the first seconds. Facebook average watch time is 13 to 22 s of about 128 s on the four reels with
   more than a day of data; Instagram reels are skipped by 43 to 56% of viewers and watched 23 to 28 s on average. The
   ending, the follow prompt and the middle of the script are seen by very few people. The first 15 seconds are the lever.
2. On TikTok the two episodes with the step 3-open opening (3 and 4: 200 and 325 views, 14 and 23 likes) beat episode 2
   (98 views, 1 like), and episode 4 is the best video on TikTok and Instagram. Two data points; consistent with the
   opening rules helping, not proof.
3. Episode 1 graphics-only against its photo re-post: TikTok 242 against 68 views, Facebook 22 s against 14 s average
   watch. The re-post was a duplicate of the account's first video, went out at 22:25, and platforms may hold back
   duplicates, so this does not show graphics beat photos. It is reason enough to run the format test as planned.
4. Instagram gave episode 3 almost no distribution (5 views, reach 2) between two reels with 135 and 146. Nothing in
   the post's settings differs except the caption line naming AI illustrations. One case; watch whether episode 5
   (also three AI illustrations, same line) repeats it before reading anything into it.
5. Topics, posting time, hashtags, voice, covers, length: no basis to say anything yet. Every episode posted at 18:00
   with the same voice and the same hashtag pattern, so there is no variation to read.
6. growth/comments.md holds no viewer requests yet (6 comments in total across platforms; their text is not available
   through Metricool).

Research this week (what is working for history and mystery short-form)
- Mostly vendor blogs with no data behind them; listed so the next review does not re-read them. Shortsfast's hook
  article is an editing example and says no version was tested with viewers
  (https://shortsfast.com/blog/faceless-shorts-hooks-retention-2026/). Fluxnote's history Shorts guide recommends a new
  image every 3 to 5 s and Shorts under 60 s, unsourced, and contradicts itself on revenue
  (https://fluxnote.io/guides/history-facts-shorts-guide). OverseerOS rates historical mysteries "medium-high" with a
  "risk of sensationalism" and advises 20 to 30 test videos before judging a format, opinion
  (https://www.overseeros.com/blog/faceless-ai-history-channels).
- Metricool's newsletter cites its own 2025 study for an average TikTok watch time of 3.75 s
  (https://newsletter.metricool.com/p/8-ideas-for-your-short-videos-and-a-100-meter-world-record). Vendor data, but it
  puts this channel's 13 to 28 s on Meta in context: early exits are the norm, and the opening is where to work.
- Nothing found that justifies changing titles, hashtags, cadence or length this week. The one consistent point across
  sources and our own numbers is the opening, which is what the new experiment tests.
- YouTube's policy matters more than any tip: see Monetization below on "inauthentic content".

Changes made to the process (this commit)
- Growth playbook, active experiment 2: evidence-first opening on Tuesday and Thursday episodes from episode 8
  (2026-12-31); Monday and Friday keep the standard opening as the comparison; Wednesday stays the graphics-only format
  test with the standard opening. Expectation: higher Instagram view rate (now 44 to 57%) and Facebook average watch
  time (now about 13 s) on the Tuesday and Thursday episodes. Decide after four weeks.
- Growth playbook: experiment 1 (format test) now names its episodes (7, 12, 17, 22) and its comparison episodes.
- Growth playbook: a list of what Metricool actually returns, and what the daily task does when Metricool's monthly
  post limit refuses a post (TikTok, then YouTube, then Instagram + Facebook; hand the rest to Matt; no workaround).
- Not changed, on purpose: queue order (no topic signal yet), voice, length, posting time, hashtags, engine.py, covers.
  One variable at a time, and two experiments now cover the two questions the data raises.

Experiments running
1. Format test: graphics-only on Wednesdays, first one episode 7 (D. B. Cooper, 2026-12-30). No result yet.
2. Evidence-first opening: Tuesday and Thursday from episode 8 (The Voynich Manuscript, 2026-12-31). No result yet.
Earlier comparisons still to read when numbers exist: craft rules (episode 2 onward against episode 1), period artworks
(episodes 4 to 6) against stock photographs (episodes 2 and 3).

Holding the channel back (recommendations; nothing bought or changed)
- Metricool's free plan: 18 of 20 December posts are used. Episode 7 (12-30) needs three and episode 8 (12-31) three
  more. January has 21 weekdays, 63 posts at three per episode. A daily schedule on four platforms does not fit the free
  plan in any month. Matt's decision: a paid plan, or fewer platforms, or posting some by hand.
- The Unsplash connector has failed to connect (HTTP 503) in every session since 2026-12-24, including this one.
  Episodes 4 to 6 were cut from the Met's open-access collection instead. Matt may need to reconnect it.
- A stale draft sits in Metricool (YouTube, The Mary Celeste, dated 2026-12-23 09:00, id 482467875). It may count
  against the monthly limit. Left alone; Matt can delete it.

Recommended edits to published posts (Matt's to make; Metricool cannot edit published posts)
- YouTube, "The Mary Celeste   Episode 1" (published 2026-12-23): new title
  "The Mary Celeste: Found Adrift With No One Aboard (1872)". Check its description carries: "Narration and music are
  AI-generated. Photographs are illustrative and do not show the actual events."
- TikTok, first Mary Celeste post (2026-12-22), if TikTok still offers "Edit post" on it: new caption
  "The Mary Celeste: a ship found sailing in 1872 with no one aboard. Narration and music are AI-generated.
  #maryceleste #history #unsolvedmysteries"
- Facebook, first Mary Celeste reel (2026-12-22): new caption "The Mary Celeste: in 1872 a ship was found sailing the
  Atlantic with no one aboard. The cargo was there. The food was there. Ten people were not. What do you think
  happened? Narration and music are AI-generated. #maryceleste #history #unsolvedmysteries"
- YouTube Studio: confirm the Roanoke Short (2026-12-25 09:00) and the Dancing Plague Short (2026-12-25 18:00) are
  public; Metricool's planner says published but its analytics does not list them yet.

## Monetization
Kept current by the weekly review. Official requirements last checked 2026-12-27; re-check monthly (next: late January
2027). Channel numbers are from the 2026-12-27 table. No program's requirements are met.

| Platform, program | Official requirements (source, date read) | AI-narrated content | Channel now |
|---|---|---|---|
| YouTube Partner Program, expanded tier (fan funding, Shopping) | 500 subscribers, 3 public uploads in the last 90 days, and 3,000 watch hours in 12 months or 3 million Shorts views in 90 days; 2-Step Verification; an AdSense for YouTube account; available country; follow the monetization policies (https://support.google.com/youtube/answer/13429240, read 2026-12-27) | See below | 5 subscribers; 5 uploads; about 200 views recorded |
| YouTube Partner Program, ad revenue | 1,000 subscribers and 4,000 watch hours in 12 months or 10 million Shorts views in 90 days; 18 or older (same page and https://support.google.com/youtube/answer/72857) | See below | 5 subscribers |
| TikTok Creator Rewards Program | 18 or older, 10,000 followers, 100,000 views in the last 30 days, a personal account in good standing, original videos over one minute (https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program, dated 2024-03-18, read 2026-12-27). TikTok's current help page and program terms refuse automated reading, so today's wording is unverified: Matt can read it in the app under Creator tools. | Nothing on the page read | 11 followers; 933 views in 30 days; videos are 2 minutes; personal account (keep it personal: a Business account is not eligible) |
| Facebook Content Monetization | Invite-only, no thresholds published; pays on reels, photos, text posts and stories; interest can be registered in the Page's Professional dashboard, Monetization tab, "Content Monetization" (https://creators.facebook.com/tools/facebook-content-monetization, read 2026-12-27) | Nothing on the page read | 3 followers; 761 reel views; no invitation |
| Facebook Creator Fast Track | 20,000 or more followers on Instagram, TikTok or YouTube, 18 or older, US, Canada, UK or Australia, original content, and the Page must not have posted 6 reels in the past 180 days (https://creators.facebook.com/creator-fast-track, read 2026-12-27) | Nothing on the page read | Not eligible (followers; and the Page passes 6 reels this week) |
| Instagram (Subscriptions, Gifts, bonuses) | Could not be verified: Instagram's help pages returned only stubs or refused automated reading (help.instagram.com/427415519366046, help.instagram.com/738469380549477, tried 2026-12-27). Requirements unknown from official text. | Unknown | 4 followers |

How YouTube treats AI-assisted content (https://support.google.com/youtube/answer/1311392, read 2026-12-27): the
"inauthentic content" policy excludes "AI-generated content made with generic or unoriginal templates giving the
impression of mass production", and the reused-content policy excludes readings of material the channel did not
create. Using AI for parts of an original video is allowed. The page has no rule against AI narration as such. What
this means here: a daily series made to one template is the kind of channel that policy is aimed at unless each
episode is plainly original work, so the things that protect a future application are the ones already in the
runbook (researched original scripts, sources per episode, a different look each day, real archive images). Worth
keeping in mind before any change that makes episodes more alike. YouTube also says updated Partner Program terms
apply from 2027-02-01 (https://support.google.com/youtube/answer/72857); re-read at the next monthly check.

## 2026-12-28: Matt posts by hand from episode 7
Matt, replying to the weekly review's note that the free Metricool plan cannot hold a daily schedule: "Okay, I can post
to all channels. Just create the videos and post text here and I'll post them". Read as: all four platforms, every
episode from 7 on. The daily task now delivers the video, cover and a posting sheet (captions, YouTube title and
description, AI-label reminder) in its session and sets the row to `Delivered`; it no longer schedules in Metricool.
Episodes 5 and 6 stay scheduled in Metricool (12-28 and 12-29, 18:00). Analytics still come from Metricool.
For the weekly review: posting time now varies with when Matt posts, so read each video's real post time from
Metricool before comparing episodes, and the AI labels depend on him switching them on at upload.

## 2026-12-28: episode 7 built, first graphics-only episode of the format test (daily task)
D. B. Cooper, for 2026-12-30 18:00 Central. Graphics-only (active experiment 1), standard opening. 24 shots, none on
photographs; every picture is drawn by the engine (ten new motifs: jet, ticket, glass, note, case, chutes, route, storm,
tie, river; `center=True` centres each stack). Narration 965 credits, 130.6 s, checked word for word against the script
with ElevenLabs transcription (0 credits); video 137.9 s, 53 MB. Longest hold 8.4 s; three shots run under 4 s (10 at
3.7 s, 14 at 3.0 s, 19 at 3.8 s) because their sentences are short. No CRAFT warnings. Scene 1 is a drawn scene, not an
image scene, because the format has no images; the case name and the mystery are still on the first frame.
Delivered to Matt to post by hand (media repo commit dc0c376); row 7 is `Delivered`. Compare with episode 5 (Monday,
photo) and episode 9 (Friday, photo). Housekeeping: episode 4 confirmed published on all four platforms, set to Posted;
episode 5 is still pending in Metricool for 18:00 today.

## 2026-12-29: episode 8 built, first evidence-first opening (daily task)
The Voynich Manuscript, for 2026-12-31 18:00 Central. Photo format, **evidence-first opening** (active experiment 2,
Thursday): sentence 1 names the case, sentences 2 and 3 are two physical details (a script found nowhere else; the
letter and its 600 ducats), each its own shot of 3.0 to 3.7 s on three pictures (wide, object, detail); scene-setting
starts at sentence 4. 23 shots, 18 on pictures, 5 graphic. Narration 904 credits, 122.0 s, checked word for word with
ElevenLabs transcription (0 credits); video 129.3 s, 56 MB. No CRAFT warnings. Two shots run under 3 s (7 at 2.4 s,
8 at 2.3 s: one short sentence each, a quick run through the book's sections).
Pictures: **none shows the manuscript itself.** Wikimedia Commons refused the workspace three times (HTTP 429) and
Yale's own host is not on the allowlist (403 from the proxy); Unsplash did not connect (503, every run since 12-24).
All seventeen pictures are from the Met's open-access collection, period- and place-correct (a 1485 herbal, a jar of
1400 to 1450, an astrolabe of 1462, the Villa Mondragone, Prague, Rudolf II). No AI illustrations. If Matt allows
`collections.library.yale.edu` or Commons answers on a later day, scenes 2, 5, 6, 7, 8, 13 and 17 can be recut on the
real pages with the same narration.
Delivered to Matt to post by hand (media repo commit 67d3760); row 8 is `Delivered`. Compare with the Monday and
Friday standard-opening episodes on IGRE28, IGRE30, IGRE24, FBRE13 and TikTok views.
Housekeeping: episode 5 (2026-12-28) published on TikTok, Instagram and Facebook; its **YouTube Short failed** in
Metricool with Google's "Video Uploads per day" quota error. The runbook's fix (move it to 09:00 the next morning) was
already past when this run started, and the planner is not to be edited since 12-28, so nothing was changed: Matt can
upload episode 5 to YouTube by hand. Row 5 stays `Scheduled`. Episode 6 is pending for 18:00 today. Episode 7 is not
in Metricool's analytics yet (its date is 12-30); row 7 stays `Delivered`.

## 2026-12-30: episode 9 built, standard opening (daily task)
Amelia Earhart, for 2027-01-01 18:00 Central. Photo format, **standard opening** (Friday; the comparison for the
Thursday evidence-first episode 8 and the Wednesday graphics-only episode 7). 23 shots, 17 on pictures, 6 graphic.
Narration 966 credits, 125.4 s, checked word for word with ElevenLabs transcription (0 credits); video 132.7 s, 53 MB,
mean volume -17.8 dB. No CRAFT warnings. Longest hold 8.2 s; one shot runs 2.1 s (shot 2, one short sentence) and
three run 3.4 to 3.8 s.
Pictures: **none shows Earhart, her aeroplane, the Itasca, Howland or Nikumaroro.** Wikimedia Commons refused the
workspace three times (HTTP 429, "search too busy", HTTP 429); the Library of Congress item pages could not be opened
to read their rights statements (the fetch asked for an approval nobody was there to give), so nothing from loc.gov
was used; Unsplash did not connect (503, every run since 12-24). Thirteen pictures are from the Met's open-access
collection, used as atmosphere (Le Gray's seas and skies, Homer, Sargent and La Farge watercolours, a globe of 1828),
graded to one cold blue-grey; three are AI illustrations in an etching style (aeroplane, cutter, radio room), 275
credits each (no discounted image slots were left). 17 photo scenes is the format's 14 or more, but this is the second
episode in a row with no picture of the real thing: if Matt can allow loc.gov item pages, or Unsplash is reconnected,
later episodes can use real photographs again.
Delivered to Matt to post by hand (media repo commit d3ea0a8); row 9 is `Delivered`.
Housekeeping: episode 6 (2026-12-29) published on TikTok, Instagram and Facebook; its **YouTube Short failed** with
the same Google "Video Uploads per day" quota error as episode 5. Both YouTube posts still show ERROR in Metricool;
the planner is not to be edited, so nothing was changed and rows 5 and 6 stay `Scheduled`: Matt can upload both to
YouTube by hand. Metricool's analytics returned no rows for TikTok, Instagram or Facebook for 12-27 to 12-30, so rows 7
and 8 stay `Delivered` (episode 7 is due at 18:00 today).

## 2026-12-30 (evening): TikTok only, automated through Metricool, from episode 10 (Matt)
Matt had no Metricool posts left for December and does not want to pay yet. He chose one channel, free and
automated, over posting four by hand: the daily task now schedules TikTok only through Metricool (20 posts a month on
the free plan) and hands him the file when the plan refuses. YouTube, Instagram and Facebook are paused. Episode 9 was
uploaded to Higgsfield and staged for TikTok; publishing there needs Matt to submit Higgsfield's form, so it is not
confirmed posted. Runbook: Growth playbook, "TikTok only".
Later that night: Metricool's planner shows episodes 1 to 6 published on TikTok; 7, 8 and 9 had never gone through it.
Scheduled 7, 8 and 9 to TikTok for 2027-01-01, 01-02 and 01-03 at 18:00 (planner accepted all three). Building resumes
with episode 10 for Monday 2027-01-04.

## 2026-12-31: episode 10 built and scheduled to TikTok, standard opening (daily task)
The Dyatlov Pass, for Monday 2027-01-04 18:00 Central. Photo format, **standard opening** (Monday; the comparison for
the Tuesday and Thursday evidence-first episodes and the Wednesday graphics-only one). 24 shots, 18 on pictures,
6 graphic. Narration 1,014 credits, 142.8 s (the longest take so far: 355 words, about 25 more than usual), checked word
for word with ElevenLabs transcription (0 credits); video 150.0 s, 56 MB, mean volume -18.0 dB. That is 10 s over the
playbook's 2:05 to 2:20 target and inside the 2 to 3 minute rule: keep the next scripts to 330 words. Longest hold
8.4 s (shot 16); the preview's estimate printed a CRAFT warning of "about 9 s" for it, which the real narration timing
does not reach, so it stands. Two shots run 3.8 s (9 and 23, one short sentence each).
Pictures: **none shows the hikers, their tent or the pass.** The group's own photographs carry no clear public-domain
statement; Unsplash did not connect (502); Commons was not tried again. Fourteen pictures are from the Met's
open-access collection (Bourne's Manirung Pass, Bisson's Mont Blanc ascent, Sargent snow studies, a moonlit snowfield,
pines in snow, a Pyrenean gorge), graded to one cold blue-grey; three are AI illustrations in an etching style (the
tent, the footprints, the cedar and the dead fire), 275 credits each. The Met's old `/v1/search` endpoint now answers
410; `/v1.1/search` works and is slow (about 3 s an object), so the picture search took most of the run.
TikTok only, as the playbook says: one Metricool post, id 496783404, pending for 2027-01-04 18:00 (media repo commit
e78310f). January's count before it: 3 TikTok posts (episodes 7, 8, 9, pending for 01-01 to 01-03); this is the 4th.
Housekeeping: episodes 5 and 6 show PUBLISHED on TikTok (and on Instagram and Facebook); rows 5 and 6 set to Posted.
Their YouTube Shorts still show the Google "Video Uploads per day" error from 12-28 and 12-29; YouTube is paused, so
nothing was changed.

## 2027-01-01: episode 11 built and scheduled to TikTok, evidence-first opening (daily task)
The Green Children of Woolpit, for Tuesday 2027-01-05 18:00 Central. Photo format, **evidence-first opening** (active
experiment 2, Tuesday): sentence 1 names the case, sentences 2 and 3 are two physical details (the unknown cloth; no
food for days, then only raw beans), each its own shot of 4.0 to 5.4 s on three pictures (wide, object, medium);
scene-setting starts at sentence 4. 24 shots, 21 on pictures, 3 graphic. Narration 121.9 s, 324 words, checked word for
word with ElevenLabs transcription (0 credits); video 129.2 s, 56.5 MB, mean volume -17.9 dB. No CRAFT warnings.
Longest hold 8.8 s (shot 19); two shots run under 4 s (7 at 3.9 s, 10 at 3.4 s, short sentences).
**Narration cost 1,854 credits, not the 870 to 1,000 of earlier episodes** (the tool priced this take at one credit a
character; episode 10's 355 words cost 1,014). With the three illustrations (275 each) the episode used 2,679. Left on
2027-01-01: 19,994 credits until the reset on 2027-01-24. At this price the 15 weekday episodes still to build before
the reset need about 27,800 for narration alone, so the credits run out around the tenth of them (about 2027-01-15)
even with no illustrations. Matt's decision: the runbook forbids buying credits or changing the plan. Until he says
otherwise, the daily task should generate no illustrations (the credit guard's 900 a day no longer covers a narration).
Pictures: two show a real place in the story (1850s photographs of the abbey gate and the ruined abbey church at Bury
St Edmunds, Met 265803 and 270827). None shows Woolpit or the children: Woolpit photographs on Commons are all
CC BY-SA (Commons answered one search, then HTTP 429; not tried again). Unsplash did not connect (502, two tries).
Fifteen more Met open-access pictures (five of them objects of the 1100s and 1200s) and three AI illustrations in a
woodcut style; every picture printed in one dark green ink (tools/prep_ep11.py).
TikTok only: one Metricool post, id 498284295, pending for 2027-01-05 18:00 (media repo commit a27bd53). January's
count before it: 4 TikTok posts pending (episodes 7 to 10, 01-01 to 01-04); this is the 5th.
Housekeeping: no Scheduled row's date had passed when this ran (episode 7 goes out at 18:00 today).
