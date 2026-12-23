# Hystori Mistory: production runbook

Hystori Mistory is Matt's history-mysteries short-video channel. One unsolved historical case per episode,
2 to 3 minutes, vertical 1080x1920, AI narration over a quiet music bed, full-frame images behind typographic motion graphics.
Handle on every platform: **hystorimistory**. Schedule: one episode every weekday, early evening US Central.

## Layout
- `engine.py`: the episode engine. An episode is data; the engine aligns it to the voice track and renders it.
- `episodes/epNN_slug.py`: one file per episode. `ep02_roanoke.py` is the template to copy.
- `queue.csv`: the 100-topic queue (through 2027-05-10) (no, post date, mystery, year, status, look, hook). Update `status` as episodes move
  Queued -> Ready -> Scheduled -> Posted. Mirror of the Sheet at https://claude.ai/artifact/5tQchSMDmUCxFgSVDCubRp.
- `audio/bed_cello.mp3`: the approved music bed (Matt: "perfect"). Use it for every episode unless he says otherwise.
- `audio/epNN_voice.mp3`: narration takes. Commit each one, since regenerating costs credits.
- `images/epNN/`: the images an episode uses (real public-domain images and AI illustrations). Commit them.
- `episodes/epNN_sources.md`: sources for every fact, and for every image its origin and licence.
- `episodes/samples/ep02_roanoke_images.py`: worked example of image scenes (the sample Matt approved).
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
3-open. **The opening** (from the 2026-12-22 research in `growth/log.md`: every platform decides in the first seconds
   whether to keep showing a video, and TikTok search reads spoken words, on-screen text and the caption).
   - The first sentence states the mystery and names the case, in 14 words or fewer, and it is true as written:
     "In 1900, three keepers vanished from the Flannan Isles lighthouse." Not a date alone, not scene-setting, not
     a tease that hides what the video is about. The scene-setting comes second.
   - The narration starts at 0:00. No title card, logo or music-only lead-in before the first word.
   - Scene 1 is an image scene. Its first elements (`s=0`, `at=0.0`) are the case name as a `big` element of size
     100 or more and one short line of the mystery; the engine shows them on the very first frame.
   - Around the middle, one sentence re-opens the question ("But one detail does not fit.") before the theories.
   - None of this may cost accuracy or the mystery: no exaggeration, no invented stakes, no "you won't believe".
     If a strong opening needs a claim the sources do not support, write a plainer opening.
3a. **Images** (Matt, 2026-12-22, after the Roanoke sample: "this is a better direction for sure. The more real
   images we use the better."). Put 5 to 7 of the scenes on a full-frame image; leave the rest in the graphic style
   (counts, dots, lists, maps) so the episode alternates. Never two episodes with no images unless the credit guard
   below forces it. Scene keys: `img` (path from the repo root), `img_move=(zoom0, zoom1, dx, dy)` for the slow
   pan and zoom, `img_dim` (0.30 to 0.45 normally; higher when the picture itself is the point), `img_bottom`.
   Text sits in the upper part of the frame, so the subject of an image belongs in the lower two thirds.
   One image may back two scenes with different moves.
   While only illustrations are available (3 per episode), that means 3 images over 4 to 6 scenes.
   Already made for episode 3 (Flannan Isles): `images/ep03/lighthouse.jpg`, an AI illustration at 2K; it counts
   as one of that episode's three.
   - **Real images first.** Use an image only when its own file page states it is public domain or CC0, and it
     comes from the holding institution or Wikimedia Commons (hosts: `upload.wikimedia.org`,
     `commons.wikimedia.org`, `www.loc.gov`, `tile.loc.gov`), or the Met's open-access collection
     (search `collectionapi.metmuseum.org/public/collection/v1.1/search?q=...&hasImages=true&limit=10`, then
     `/v1/objects/<id>`; search and records tested 2026-12-22). The image files redirect from
     `images.metmuseum.org` to `images2.metmuseum.org` (follow redirects); a 2546x3599 public-domain file
     downloaded fine on 2026-12-22 once Matt allowed that host. The search's public-domain filter
     lets non-public-domain objects through: use an object only when its own record says `isPublicDomain: true`
     (the Met releases those as CC0). Pause two seconds between requests; an empty answer means slow down. No "all rights reserved", no CC BY or BY-SA (credit
     on video is not set up), no press, agency or stock photos, no film or TV stills, no photos of living people,
     nothing taken from another creator's video. If the licence is unclear, do not use it. At least 1400 px on the
     long side. Crop, never stretch. Save as `images/epNN/<name>.jpg` and record in `episodes/epNN_sources.md`:
     title, creator, date, institution, file page URL, licence as stated.
     State on 2026-12-22 (evening): Matt allowed the Wikimedia and loc.gov hosts. Wikimedia answers but rate-limits
     this workspace's shared address (HTTP 429 "too many requests"): send a descriptive User-Agent
     (`HystoriMistoryBot/1.0 (hystorimistory@gmail.com)`), one request at a time, wait out `Retry-After`, and give
     up after three refusals. `www.loc.gov` shows a human-verification page to the shell: do not try to pass it;
     find the item with WebSearch/WebFetch and download the file from `tile.loc.gov` only if that host is allowed.
     If a download is refused, throttled or challenged, do not route around it: use illustrations and say so in
     the report, naming the host and the response.
   - **AI illustrations fill the gaps:** at most 3 new ones per episode. ElevenLabs `creative_generate_image`,
     model `gpt-image-2.5-sunburst`, `model_parameters` `{"aspect_ratio": "9:16", "resolution": "2K"}`, one
     generation each (2K costs about 138 credits while the launch discount lasts, 275 after). Style: a period
     engraving or etching that suits the case's era, in one ink colour that suits the episode theme, subject in the
     lower two thirds, upper third plain and dark, "no text, no lettering, no border, no signature". They must read
     as illustrations: never photo-realistic, never imitating a real photograph, document, map or named artwork,
     no recognisable faces of real people. Never label or caption one as an archival record. Look at each result;
     if it is wrong (garbled lettering, wrong era, anatomy errors), drop that scene back to the graphic style
     instead of generating again.
   - **Credit guard: narration comes first.** Before generating images call `account_get_usage`. Remaining =
     `character_limit` - `character_count`. Reserve 900 credits for each weekday episode from today to the reset
     date (today's included). Generate only the images the rest pays for, possibly none. Never buy credits or
     change the plan; say in the report when the guard cut images.
   - Captions and descriptions: when an episode uses AI illustrations the disclosure line reads "Narration, music
     and illustrations are AI-generated." Platform AI labels stay on as before, and YouTube
     `isAiGeneratedContent` is set true for these episodes (over-disclosing is the safe side).
3b. **The ending: the question, then a follow prompt under it** (Matt, 2026-12-22: "Don't sacrifice that question
   to jump to like and follow"; he rejected a separate end card and a card that repeated the question). The closing
   scene stays on screen to the end. In it, make "What do you think happened?" its own element that appears as
   the last word lands, in the `ink` colour and at least size 72, never `dim`:
   `dict(k="italic", t="What do you think happened?", s=<last sentence>, at=1.04, c="ink", size=72)`.
   The engine then adds, 3.8 seconds after the last word (Matt asked for a few seconds between the two; do not
   shorten it) and directly under that question, the line "A new mystery
   every weekday" and a follow button that pops in and is pressed, over a soft dark band so it reads on an image.
   The scene holds 7.3 seconds after the last word in all (about 5 seconds longer than without the prompt).
   Keep the last scene's text ending above y=1400 so the prompt fits (the stills command warns when it does not).
   `follow=False` in `EP` turns the prompt off. Do not replace the closing scene with a card, and do not move the
   prompt ahead of the question.
   Keep the prompt's wording as it is: a reason to follow, nothing else. Do not add requests for likes, shares, tags
   or comments, on screen, in narration or in captions (Meta's engagement-bait guideline covers explicit requests
   for those, and TikTok makes content ineligible for the For You feed if it tries to trick or manipulate people
   into following or liking).
4. **Preview** before spending narration credits: `python3 engine.py stills episodes/epNN_slug.py work/stills` and look at
   the contact sheets for overlaps, clipped text and empty scenes, and on image scenes that the header and every
   line of text stay readable over the picture (raise `img_dim` or move the text if not).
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
  When a file is replaced, give Metricool the commit-pinned URL (`.../hystori-mistory-media/<commit sha>/epNN/<file>`):
  the `main` URL is cached for a few minutes and can serve the old file. Image episodes run about 60 MB; GitHub
  refuses files over 100 MB, so re-encode at a higher crf if a master passes 90 MB.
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
- Every caption and title starts with the case name as people would search it ("The Lost Colony of Roanoke"),
  then the hook. The same name is spoken in the first sentence and shown on screen in the first scene.
  Three to five specific hashtags (the case, the place, #history, #unsolvedmysteries); no long hashtag strings.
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
- Images: only what the Images step allows. Using someone else's photo or artwork without a clear public-domain
  or CC0 statement is a rule break, the same as reposting footage.
- Disclose AI narration, music and illustrations wherever a platform offers a label, and in descriptions.
- Do not delete posts, change bios, banners or links, reply to comments, boost posts or spend money unless asked.
- Workspace network access is limited to an allowlist. If a download is refused, say so; do not route around it.

## Growth playbook
The weekly growth review owns this section and `growth/log.md`. The daily production task must read this section
first and follow it; where it conflicts with the defaults above, this section wins (except the standing rules).
Change one variable at a time so its effect can be measured, and record each experiment in `growth/log.md` with the
date, what changed, which episodes it applies to, and what happened.

Current settings (the starting point, 2026-12-22):
- Voice: Michael - Deep Documentary Narrator (`ZuYe1w4DF55rHtH80pN1`).
- Length: 2:05 to 2:20 including the 7-second ending. Hook: a one-sentence statement of the mystery.
- Master 1080x1920, posted at full size through Metricool where it accepts it.
- Visuals: image scenes (5 to 7 per episode), real public-domain images first, up to 3 AI illustrations at 2K.
  Adopted 2026-12-22. Episode 1 is graphics only. Episode 2 was posted as the image version
  (`episodes/samples/ep02_roanoke_images.py`); Matt approved the swap.
- Topics: in `queue.csv` order.
- Ending: follow prompt under the closing question from episode 2 on (episode 1 has none).
- Opening: case name and mystery in the first sentence and on the first frame, from episode 3 (step 3-open).
- What to watch each week, by platform (what each one says it ranks on): TikTok completion rate and average watch
  time; YouTube Shorts "viewed vs swiped away" and average percentage viewed (Matt can read these in YouTube
  Studio if Metricool does not return them); Instagram and Facebook average watch time and sends per reach.
- Length stays 2 to 3 minutes (Matt). A shorter cut is an experiment only the weekly review may propose to him.
- Active experiments: none yet.
