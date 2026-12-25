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
