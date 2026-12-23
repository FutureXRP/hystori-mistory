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
