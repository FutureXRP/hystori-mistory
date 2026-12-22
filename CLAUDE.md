# Hystori Mistory: production runbook

Hystori Mistory is Matt's history-mysteries short-video channel. One unsolved historical case per episode,
2 to 3 minutes, vertical 1080x1920, AI narration over a quiet music bed, typographic motion graphics.
Handle on every platform: **hystorimistory**. Schedule: one episode every weekday, early evening US Central.

## Layout
- `engine.py`: the episode engine. An episode is data; the engine aligns it to the voice track and renders it.
- `episodes/epNN_slug.py`: one file per episode. `ep02_roanoke.py` is the template to copy.
- `queue.csv`: the 30-topic queue (no, post date, mystery, year, status, look, hook). Update `status` as episodes move
  Queued -> Ready -> Scheduled -> Posted. Mirror of the Sheet at https://claude.ai/artifact/5tQchSMDmUCxFgSVDCubRp.
- `audio/bed_cello.mp3`: the approved music bed (Matt: "perfect"). Use it for every episode unless he says otherwise.
- `audio/epNN_voice.mp3`: narration takes. Commit each one, since regenerating costs credits.
- `fonts/`: all typefaces the engine uses (open licences, files alongside).
- `brand/`: logo, video watermark, banners and the banner generator.
- `legacy/ep01/`: the hand-built renderer for episode 1 (absolute paths; kept for reference only).
- `out/`: rendered videos. Not committed.

## Making an episode
1. **Pick** the first row in `queue.csv` whose status is `Queued` or `Ready`. Use its `look` as the theme (atlantic, timber, ember, frost, sepia).
   Consecutive episodes must not share a theme: Matt wants graphics and colours to vary.
2. **Research** the case from reputable sources (museums, national archives, park services, established history
   outlets). Verify every date, number and name in at least two sources. Where sources disagree, say so in the script
   or avoid the detail. State what is known, the main theories, and stop where the record stops. No invented facts.
3. **Write** the script as `episodes/epNN_slug.py`: about 300 to 330 words, 36 to 42 short sentences, grouped into
   10 to 12 scenes. First sentence is the hook. Last scene asks the viewer what they think happened.
   `EP = dict(number=N, theme="...", title="...", header="HYSTORI MISTORY", scenes=[dict(say=[...], els=[...]), ...])`.
   Element kinds: label, big, italic, rule, gap, item, count, dots, motif. Motifs: ship, pines, palisade, tree,
   houses, cross, paths. Add a new motif function to `MOTIFS` in `engine.py` when a case needs its own picture.
   `header` is optional; without it the header reads "UNSOLVED".
4. **Preview** before spending credits: `python3 engine.py stills episodes/epNN_slug.py work/stills` and look at
   the contact sheets for overlaps, clipped text and empty scenes.
5. **Narrate** with ElevenLabs: voice "Michael - Deep Documentary Narrator", voice_id `ZuYe1w4DF55rHtH80pN1`,
   model `eleven_v4`, one take (generations_count 1). The text is every `say` sentence joined in order. About 870
   credits per episode. Never repeat a generation call to retry. Save as `audio/epNN_voice.mp3`.
   The narration must run 120 to 180 seconds. Matt rejected Suno narration as choppy; do not use it.
6. **Render**: `python3 engine.py render episodes/epNN_slug.py audio/epNN_voice.mp3 audio/bed_cello.mp3 "out/Title - Episode N.mp4"`.
   Output: H.264, 30 fps, AAC 192k at **44.1 kHz** (a 48 kHz upload once played silent on TikTok).
7. **Check**: duration between 2:00 and 3:00; `ffmpeg -i OUT -af volumedetect -f null -` mean near -18 dB; pull a
   dozen frames across the video and look at them.
8. **Posting copy**: only if the posting route refuses the master. Two-pass x264 at 720x1280.

## Platform access (overrides any task prompt that says otherwise)
Decided 2026-12-22 after checking platform rules (see `growth/comments.md`):
- **Do not operate TikTok, YouTube, Instagram, Facebook or X through browser control** (Claude in Chrome, the built-in
  browser, computer use), not for posting, editing, replying or reading analytics. X and Meta prohibit non-API
  automation, and the others do not clearly allow it. If a task prompt tells you to use Chrome on these sites, this
  section wins: use the route below, or prepare the material for Matt and tell him.
- **Posting and analytics go through Metricool** (official platform connections), using the Metricool connector's
  tools. Metricool has TikTok (personal account), Instagram (professional), YouTube and Facebook connected, brand
  "Hystori Mistory" (may still be named "Empty brand"). If no Metricool tools are available in the session, do not
  fall back to the browser: give Matt the video, cover and captions to post himself, and say the connector is missing.
- Metricool details (connector verified 2026-12-22): brand/blog id `9170809`, timezone `America/Chicago`. Schedule
  with `createScheduledPost`; set `isAigc` (TikTok) and `isAiGenerated` (Instagram) to true; YouTube `type` "short",
  `madeForKids` false, category EDUCATION. Media must be a **public URL** to the video file: Metricool fetches it,
  so a local file cannot be sent directly. Analytics: `getAnalyticsAvailableMetrics` then `getAnalyticsDataByMetrics`
  (TikTok video metrics are TKPO07 views, TKPO08 likes, TKPO09 comments, TKPO10 shares, TKPO13 completion rate).
  A newly connected account returns no rows until Metricool has synced.
- **Public video links:** finished videos go in the public repo `FutureXRP/hystori-mistory-media` as
  `epNN/hystori-mistory-epNN-slug.mp4` plus `epNN/hystori-mistory-epNN-cover.jpg`, pushed to `main`. The public URL
  is `https://raw.githubusercontent.com/FutureXRP/hystori-mistory-media/main/epNN/<file>`; check it returns 200
  before scheduling. Only finished episodes and covers go there, nothing else.
- **Scheduling pattern** (worked for episode 2): three `createScheduledPost` calls for the row's post date at
  18:00 America/Chicago: (1) tiktok, with `tiktokData.title` set (required) and `isAigc` true; (2) youtube;
  (3) instagram + facebook together as REELs with `videoThumbnailUrl` set to the cover and Instagram
  `isAiGenerated` true. Metricool has no AI label field for Facebook: the caption carries the disclosure line.
  After scheduling, set the row to `Scheduled`; the next day's run sets rows whose date has passed to `Posted`
  after confirming with `getScheduledPosts` that nothing is still pending or failed.
- **X is skipped for now** (Matt, 2026-12-22). Do not post to X or read X analytics.
- Metricool's free plan allows 20 posts a month; a paid plan is Matt's decision. Never upgrade or buy anything.
- Comment replies: draft them for Matt; do not post them.

## Posting
- Platforms: TikTok, YouTube, Instagram, Facebook. Upload the full 1080x1920 master if Metricool accepts it; only
  make a smaller copy if it refuses the file.
- YouTube: public Short, not made for kids, title "The <Case>: <hook> (<year>)", description with hook,
  "New mysteries every weekday", AI disclosure line, hashtags.
- Instagram: reel, 9:16, with a cover image. Facebook: reel on the Hystori Mistory Page.
- TikTok: public, caption under 150 characters.
- Turn on the AI-generated label wherever Metricool offers it. If it cannot set one for a platform, tell Matt which.
- Matt's decision (2026-12-22): the scheduled daily task builds and schedules each episode without his approval.
  In any other session, a new public post still needs his go-ahead.
- After posting, set the row to `Posted` in `queue.csv` and commit.

## Standing rules
- **Never break a platform's rules.** Matt's first priority is keeping all five accounts in good standing. Before any
  kind of action that is new for a platform (posting method, replying to comments, editing, labelling), check that
  platform's current official rules. If the rules prohibit it, or you cannot tell, do not do it: report it to Matt.
  No spam, no repeated or templated replies, no engagement bait, no follow/like schemes, no misleading titles or
  thumbnails, no reposting other people's footage, music or images, and no evading a limit or a block. If a
  platform shows a warning, restriction, strike or verification challenge, stop all activity on that platform and
  tell Matt.
- Disclose AI narration and music wherever a platform offers a label, and in descriptions.
- Do not delete posts, change bios, banners or links, reply to comments, boost posts or spend money unless asked.
- Workspace network access is limited to an allowlist. If a download is refused, say so; do not route around it.

## Growth playbook
The weekly growth review owns this section and `growth/log.md`. The daily production task must read this section
first and follow it; where it conflicts with the defaults above, this section wins (except the standing rules).
Change one variable at a time so its effect can be measured, and record each experiment in `growth/log.md` with the
date, what changed, which episodes it applies to, and what happened.

Current settings (the starting point, 2026-12-22):
- Voice: Michael - Deep Documentary Narrator (`ZuYe1w4DF55rHtH80pN1`).
- Length: 2:00 to 2:10. Hook: a one-sentence statement of the mystery.
- Master 1080x1920, posted at full size through Metricool where it accepts it.
- Topics: in `queue.csv` order.
- Active experiments: none yet.
