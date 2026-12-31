# Hystori Mistory: production runbook

Hystori Mistory is Matt's history-mysteries short-video channel. One unsolved historical case per episode,
2 to 3 minutes, vertical, AI narration over a quiet music bed, real photographs moved in software (slow camera, rippling water)
behind typographic motion graphics, cut to the craft rules below. One 1080x1920 file goes to every platform.
Format adopted by Matt on 2026-12-22 after the animated-photo test ("I think we may have found our sweet spot").
Handle on every platform: **hystorimistory**. Schedule: one episode every weekday, early evening US Central.

## Layout
- `engine.py`: the episode engine. An episode is data; the engine aligns it to the voice track and renders it.
- `episodes/epNN_slug.py`: one file per episode. `ep01_mary_celeste.py` is the template to copy
  (photo scenes, a sea scene, two graphic scenes, the ending). `ep02_roanoke_photos.py` is episode 2 as posted.
- `queue.csv`: the 100-topic queue (through 2027-05-10) (no, post date, mystery, year, status, look, hook). Update `status` as episodes move
  Queued -> Ready -> Delivered (handed to Matt to post; Scheduled for episodes 1 to 6) -> Posted. Mirror of the Sheet at https://claude.ai/artifact/5tQchSMDmUCxFgSVDCubRp.
- `audio/bed_cello.mp3`: the approved music bed (Matt: "perfect"). Use it for every episode unless he says otherwise.
- `audio/epNN_voice.mp3`: narration takes. Commit each one, since regenerating costs credits.
- `images/epNN/`: the images an episode uses (photographs, public-domain archive images, AI illustrations). Commit them.
- `episodes/epNN_sources.md`: sources for every fact, and for every image its origin and licence.
- `episodes/samples/ep02_roanoke_images.py`: the earlier illustrated version of episode 2 (superseded; kept for reference).
- `beta/`: the two 30-second tests of 2026-12-22 (AI video, animated photos). Reference only; nothing in production uses it.
- `images/registry.csv` and `tools/check_images.py`: the record of every image used and the check that none repeats
  within 120 days.
- `fonts/`: all typefaces the engine uses (open licences, files alongside).
- `brand/`: logo, video watermark, banners and the banner generator.
- `legacy/ep01/`: the hand-built renderer for episode 1 (absolute paths; kept for reference only).
- `out/`: rendered videos. Not committed.

## Craft rules: what a professionally made episode looks like
Matt, 2026-12-22: "I just want a very professionally done 2-3 minute video. One that looks like a real professional
made it, edited it, and published it ... Getting them right is better than just getting them done." These rules come
from that night's research (sources in `growth/log.md`) and they outrank speed: if an episode cannot meet them in
time for its slot, report it and let the slot slip rather than post a weak one.
1. **Pacing.** 18 to 24 shots in an episode. A shot is one scene: one picture (or one graphic) with one to three
   sentences. Hold a picture 4 to 8 seconds; never more than 9 (the closing scene's hold for the follow prompt
   does not count). Documentary stills are traditionally held longer, but short-form viewers leave when the frame
   stops changing, so something on screen changes every 2 to 3 seconds: a new line of lettering arriving, or the cut.
2. **Every shot earns its place.** The picture shows what the sentence is about, at the moment it is said. No
   filler pictures, no picture that only matches a single word. If no honest picture exists for a beat, make it a
   graphic scene (a number, a list, a map) instead of reaching for a loose match.
3. **Shot variety.** Alternate wide, medium and close: an establishing view, then an object, then a detail. Never
   three similar frames in a row (three seascapes, three close-ups of wood). Vary the camera too: push in, pull
   back, drift left, drift right; never the same move on consecutive shots. Moves are slow and end on the subject.
4. **No repeats.** One picture per scene, one deliberate return per episode at most, no picture shared with another
   episode within 120 days, no near-twin of a recent picture (rules and the checker are in step 3a).
5. **One look per episode.** Grade every picture in an episode toward the same palette (similar `sat`, the theme's
   warmth or `cold`), so twenty pictures from twenty photographers read as one film. A single colourful picture in
   a muted episode looks like a mistake.
6. **Lettering is sparse and safe.** On a photo scene, at most 4 lines of lettering, each short enough to read in
   the time it is up; the narration carries the detail, the lettering carries the one fact to remember. Keep all
   lettering inside x 90 to 960 and y 260 to 1500 of the 1080x1920 frame: TikTok covers the right 120 px and the
   bottom 320 px with its own buttons and caption, and Reels and Shorts cover more of the bottom.
7. **Cuts.** Scenes cross-dissolve over 0.4 seconds (the engine does this). Cut on the narration: a new picture
   arrives with the sentence it belongs to, not in the middle of one.
8. **Sound.** Voice clear and forward, music well under it (the engine mixes the bed about 17 dB below the voice and
   levels the whole to about -15 LUFS). No sound effects until Matt approves a source for them.
9. **Accuracy is part of the craft.** Period-correct and place-correct pictures beat prettier ones. A modern object in
   a period story (a plastic buoy, a steel rail, an electric lamp) is cropped out or the picture is not used.
10. **Look before you publish.** The preview prints `CRAFT:` warnings for long holds, crowded lettering and repeated
    pictures; clear every one, or say in the report which one stands and why. Then watch the contact sheets as a
    viewer would: would you believe an editor made this?

## Making an episode
1. **Pick** the first row in `queue.csv` whose status is `Queued` or `Ready`. Use its `look` as the theme (atlantic, timber, ember, frost, sepia).
   Consecutive episodes must not share a theme: Matt wants graphics and colours to vary.
2. **Research** the case from reputable sources (museums, national archives, park services, established history
   outlets). Verify every date, number and name in at least two sources. Where sources disagree, say so in the script
   or avoid the detail. State what is known, the main theories, and stop where the record stops. No invented facts.
3. **Write** the script as `episodes/epNN_slug.py`: about 300 to 330 words, 36 to 42 short sentences, grouped into
   18 to 24 scenes of one to three sentences each (craft rule 1). First sentence is the hook. Last scene asks the viewer what they think happened.
   `EP = dict(number=N, theme="...", title="...", header="HYSTORI MISTORY", scenes=[dict(say=[...], els=[...]), ...])`.
   Element kinds: label, big, italic, rule, gap, item, count, dots, motif. Motifs: ship, pines, palisade, tree,
   houses, cross, paths, and (from episode 7) jet, storm, chutes, ticket, glass, note, case, tie, river, route.
   Add a new motif function to `MOTIFS` in `engine.py` when a case needs its own picture. A graphics-only episode sets
   `center=True` in `EP` so each scene's stack sits in the middle of the safe area (`ep07_db_cooper.py` is the example).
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
3a. **Photographs** (Matt, 2026-12-22: "The more real images we use the better", then, after the animated-photo
   test, "This is great actually ... update our plan/schedule/workflow"). Put 14 or more of the 18 to 24 scenes on a
   full-frame photograph; keep the graphic style (counts, dots, lists, maps) for the three to five scenes where numbers
   or a list carry the point, so the episode still alternates. One picture per scene (see the rules on repeats below). Text sits in the upper part of the frame, so the subject belongs in the lower two thirds.
   - **Scene keys.** `img` (path from the repo root). The camera: either `img_move=(zoom0, zoom1, dx, dy)` for a slow
     push and drift over the whole picture, or `win=((cx, cy, width), (cx, cy, width))`, the camera window in the
     photo's own pixels at the start and end of the scene, when the framing must be exact. Grade: `sat` (0 to 1,
     toward black and white; 0.3 to 0.7 suits most), `gain` (darker below 1, brighter above), `cold=True` (blue cast,
     for sea and winter). `img_dim` (0.28 to 0.45; higher when the text stack is tall or the picture is the point)
     and `img_bottom`. Water: `sea=dict(horizon=<y of the horizon in the photo's pixels>, amp=3.4, par=40,
     depth=1500, hull=(left, right, bottom))` makes the water below the horizon ripple and slide; `hull` (optional)
     keeps a boat on the water still. Use `sea` only where the lower part of the photo really is open water.
   - **Where photographs come from, in this order.**
     1. *Archive images of the real thing* (the actual place, object, document or person, public domain or CC0).
        These are the most accurate and always come first when one exists and is 1400 px or more on the long side.
        Hosts and method are below under "Archive hosts".
     2. *Unsplash photographs*, through the Unsplash connector: `search_photos` (orientation portrait, `plus` "none",
        `per_page` 4: each result is long, so search narrowly, at most 14 times an episode, and take up to two
        different-looking photos from one search when both fit), then `download_asset`
        with the photo's id (this records the download, which Unsplash asks for), then fetch the URL it returns with
        `&w=3000` added, from `images.unsplash.com` (allowed since 2026-12-22). To choose between candidates, fetch
        `https://images.unsplash.com/photo-<id part of the url>?w=400&q=70&fm=jpg` and look at them on one sheet.
        The Unsplash License (unsplash.com/license, read 2026-12-22) allows free commercial use without attribution;
        it does not allow building a competing image service, and it gives no releases for people, brands or artworks
        that appear in a photo. So: free photos only (never Unsplash+); no identifiable people; no readable brand
        names, logos, signs or licence plates; no photos of artworks; nothing plainly modern in a pre-modern story
        (cars, power lines, plastic, wind turbines) unless a crop removes it. Prefer the real place when the story
        names one (the Azores, Gibraltar) over a look-alike.
     3. *AI illustrations* fill what is left: at most 3 new ones per episode, rules below.
     If the Unsplash connector is not available in the session, do not fetch Unsplash any other way: use archive
     images and AI illustrations, and say so in the report.
   - **No picture twice within 120 days** (Matt, 2026-12-22, after episodes 1 and 2 both used the same wave photo:
     "we cannot reuse images from previous posts unless they are months apart"). `images/registry.csv` lists every
     image ever used (source, id, episode, post date, file, what it shows). Before `download_asset`, run
     `python3 tools/check_images.py find <id>`; if the id was used by another episode in the last 120 days, pick a
     different photo. Never copy a file from another episode's folder. Also avoid a look-alike of a recent picture:
     read the `what` column for the last two weeks of episodes and do not use a near-twin (another lone wave on a
     dark sea the day after one) even when it is a different photo. Add a row for every image, then run
     `python3 tools/check_images.py N`; it must report 0 reused before you render.
   - **Inside an episode, every scene gets its own picture**, as an editor would cut it (Matt, 2026-12-22: "One that
     looks like a real professional made it"). The one exception is a deliberate return: the closing scene may come
     back to the opening picture, or a scene may come back to an object the story returns to (the fence in episode
     2). At most one such return per episode, with a clearly different framing.
   - **Honesty about what a photograph is.** A stock photograph stands in as atmosphere. Never caption, label or
     describe one as a photograph of the event, the ship, the people or the original document; on-screen text states
     facts from the script, not what the picture is. Lettering laid over a photo (the letters on the tree in episode
     2) must be in the episode's own typeface so it reads as a reconstruction. Every description and caption carries
     the line "Photographs are illustrative and do not show the actual events." (shorten to "Photos are illustrative."
     on TikTok). Where a scene uses a real archive image of the thing itself, the description may say so.
   - **Record every image** in `episodes/epNN_sources.md`: file, source (Unsplash id and photographer, or title,
     creator, date, institution and file page URL), licence as stated, which scenes use it, and anything cropped
     out or graded away. Save as `images/epNN/<name>.jpg` and commit.
   - **Archive hosts.** Use an image only when its own file page states it is public domain or CC0, and it
     comes from the holding institution or Wikimedia Commons (hosts: `upload.wikimedia.org`,
     `commons.wikimedia.org`, `www.loc.gov`, `tile.loc.gov`), or the Met's open-access collection
     (search `collectionapi.metmuseum.org/public/collection/v1.1/search?q=...&hasImages=true&limit=10`, then
     `/v1/objects/<id>`). The Met's image files redirect from `images.metmuseum.org` to `images2.metmuseum.org`
     (follow redirects). The search's public-domain filter lets non-public-domain objects through: use an object only
     when its own record says `isPublicDomain: true`. Pause two seconds between requests; an empty answer means slow
     down. No "all rights reserved", no CC BY or BY-SA (credit on video is not set up), no press or agency photos,
     no film or TV stills, no photos of living people, nothing taken from another creator's video. If the licence is
     unclear, do not use it. Crop, never stretch. Wikimedia rate-limits this workspace's shared address (HTTP 429):
     send a descriptive User-Agent (`HystoriMistoryBot/1.0 (hystorimistory@gmail.com)`), one request at a time, wait
     out `Retry-After`, and give up after three refusals. `www.loc.gov` shows a human-verification page to the
     shell: do not try to pass it; find the item with WebSearch/WebFetch and download the file from `tile.loc.gov`.
     If a download is refused, throttled or challenged, do not route around it: use another source and say so in
     the report, naming the host and the response.
   - **AI illustrations:** at most 3 new ones per episode. ElevenLabs `creative_generate_image`,
     model `gpt-image-2.5-sunburst`, `model_parameters` `{"aspect_ratio": "9:16", "resolution": "2K"}`, one
     generation each (2K costs about 138 credits while the launch discount lasts, 275 after). Style: a period
     engraving or etching that suits the case's era, in one ink colour that suits the episode theme, subject in the
     lower two thirds, upper third plain and dark, "no text, no lettering, no border, no signature". They must read
     as illustrations: never photo-realistic, never imitating a real photograph, document, map or named artwork,
     no recognisable faces of real people. Never label or caption one as an archival record. Look at each result;
     if it is wrong (garbled lettering, wrong era, anatomy errors), drop that scene back to the graphic style
     instead of generating again. `images/ep03/lighthouse.jpg` (Flannan Isles) is already made and may be used.
   - **Credit guard: narration comes first.** Photographs cost no credits. Before generating any illustration call
     `account_get_usage`. Remaining = `character_limit` - `character_count`. Reserve 900 credits for each weekday
     episode from today to the reset date (today's included). Generate only the illustrations the rest pays for,
     possibly none. Never buy credits or change the plan; say in the report when the guard cut images.
   - **Disclosure.** Every description carries "Narration and music are AI-generated." (add "and illustrations" when
     the episode has any) and the photographs line above. Platform AI labels stay on for every episode because the
     narration is AI: TikTok `isAigc`, Instagram `isAiGenerated`, YouTube `isAiGeneratedContent` all true.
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
   line of text stay readable over the picture (lower `gain`, or move the text) and that the picture is not lost in the
   dark (raise `gain` or `img_dim`). Look at each photo at full size once for brand names, people and modern objects.
5. **Narrate** with ElevenLabs: voice "Michael - Deep Documentary Narrator", voice_id `ZuYe1w4DF55rHtH80pN1`,
   model `eleven_v4`, one take (generations_count 1). The text is every `say` sentence joined in order. About 870
   credits per episode. Never repeat a generation call to retry. Save as `audio/epNN_voice.mp3`.
   The narration must run 120 to 180 seconds. Matt rejected Suno narration as choppy; do not use it.
6. **Render**: `python3 engine.py render episodes/epNN_slug.py audio/epNN_voice.mp3 audio/bed_cello.mp3 "out/Title - Episode N.mp4"`.
   Output: 1080x1920, H.264, 30 fps, AAC 192k at **44.1 kHz** (a 48 kHz upload once played silent on TikTok), about
   55 MB. Takes about 7 minutes on this workspace: run it in the background and wait for "done"; do not start a
   second render beside it. Matt chose 1080 over 4K on 2026-12-22 (only YouTube shows more than 1080, and 4K tripled
   the render time). Adding `4k` as a sixth argument also writes `... Episode N.4k.mp4`; that path still uses the older
   dip-to-dark scene changes, so bring it up to date before using it, and only if Matt asks for 4K again.
7. **Check**: duration between 2:00 and 3:00; `ffmpeg -i OUT -af volumedetect -f null -` mean near -18 dB; pull
   two dozen frames across the video (one from every shot) and look at them against the craft rules.
8. **One file goes everywhere**: the same 1080x1920 file is used for TikTok, YouTube, Instagram and Facebook.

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
  `epNN/hystori-mistory-epNN-slug.mp4` and `epNN/hystori-mistory-epNN-cover.jpg`, pushed to `main`. The public URL
  is `https://raw.githubusercontent.com/FutureXRP/hystori-mistory-media/main/epNN/<file>`; check it returns 200
  before scheduling. Only finished episodes and covers go there, nothing else.
  When a file is replaced, give Metricool the commit-pinned URL (`.../hystori-mistory-media/<commit sha>/epNN/<file>`):
  the `main` URL is cached for a few minutes and can serve the old file. Image episodes run about 60 MB; GitHub
  refuses files over 100 MB, so re-encode at a higher crf if a master passes 90 MB.
- **Scheduling pattern** (worked for episodes 2 to 6; not in use from episode 7, when Matt began posting by hand:
  see the Growth playbook, "Matt posts by hand"): three `createScheduledPost` calls for the row's post date at
  18:00 America/Chicago: (1) tiktok, with `tiktokData.title` set (required) and `isAigc` true; (2) youtube;
  (3) instagram + facebook together as REELs, with `videoThumbnailUrl` set to the cover and Instagram
  `isAiGenerated` true. Metricool has no AI label field for Facebook: the caption carries the disclosure line.
  After scheduling, set the row to `Scheduled`; the next day's run sets rows whose date has passed to `Posted`
  after confirming with `getScheduledPosts` that nothing is still pending or failed.
- If a post fails with a quota or rate-limit error from the platform side (seen 2026-12-22: YouTube "Video Uploads per
  day" on Metricool's connection), do not retry it the same day: move that one post to 09:00 Central the next morning
  with `updateScheduledPost`, once, and report it.
- **X is skipped for now** (Matt, 2026-12-22). Do not post to X or read X analytics.
- Metricool's free plan allows 20 posts a month; a paid plan is Matt's decision. Never upgrade or buy anything.
- Comment replies: draft them for Matt; do not post them.

## Posting
- Platforms: TikTok, YouTube, Instagram, Facebook, all from the same 1080x1920 file.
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
- Images: only what the Photographs step allows (public domain, CC0, the Unsplash License, or our own illustrations).
  Using someone else's photo or artwork outside those is a rule break, the same as reposting footage.
- Disclose AI narration and music (and illustrations, when used) wherever a platform offers a label, and in
  descriptions. Say in every description that the photographs are illustrative.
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
- One 1080x1920 file for every platform (episodes 1 and 2 went to YouTube in 4K; from episode 3 on, 1080).
- Editing: the craft rules at the top of this file, from episode 3 on: 18 to 24 shots, 4 to 8 seconds each, at most 4
  lines of lettering over a photo, cross-dissolves, one picture per scene. Episodes 1 and 2 predate them (11 to 13
  shots, holds up to 18 seconds), which makes episode 3 against episodes 1 and 2 the first comparison to read.
- Visuals: animated photographs (14 or more photo scenes per episode; archive images of the real thing first, then
  Unsplash, then up to 3 AI illustrations), adopted 2026-12-22 from episode 1's re-post and episode 2 onward.
  Episode 1 was first posted on 2026-12-22 as graphics only and re-posted that night in this format; the first
  post was left up. Compare the two when their numbers are in.
- Topics: in `queue.csv` order.
- Ending: follow prompt under the closing question from episode 2 on (episode 1 has none).
- Opening: case name and mystery in the first sentence and on the first frame, from episode 3 (step 3-open).
  Tuesday and Thursday episodes from episode 8 use the evidence-first opening (active experiment 2).
- What to watch each week, by platform (what each one says it ranks on): TikTok completion rate and average watch
  time; YouTube Shorts "viewed vs swiped away" and average percentage viewed (Matt can read these in YouTube
  Studio if Metricool does not return them); Instagram and Facebook average watch time and sends per reach.
- Length stays 2 to 3 minutes (Matt). A shorter cut is an experiment only the weekly review may propose to him.
- Format is open (Matt, 2026-12-23: "I'm not opposed to going back to the first format of all animation and no real
  images. Just whatever works best. If you want to try some with hi res images and some with just animation, go for
  it."). The photo format stays the default; the weekly review may schedule graphics-only episodes as a test and may
  change the default on the numbers, without asking him. The craft rules apply to both formats.
- Active experiments:
  1. Format test, from the week of 2026-12-28: one graphics-only episode a week (the Wednesday episode: 7, 12, 17,
     22), the rest photo. A graphics-only episode still has 18 to 24 shots and follows every other rule; it skips
     step 3a and keeps the standard opening (step 3-open). Compare it with the Monday and Friday photo episodes of
     the same week on the numbers Metricool actually returns (see "What Metricool returns" below). Decide after four
     test episodes. Record each one in `growth/log.md`.
  2. Evidence-first opening, from episode 8 (2026-12-31), added by the weekly review of 2026-12-27. Why: on Facebook
     the average reel watch time for episodes 1 to 4 was 3 to 22 seconds of about 128, and on Instagram about half
     of viewers skipped at the start, so the first 15 seconds are where viewers are lost.
     - Applies to the **Tuesday and Thursday** episodes only. Monday and Friday episodes keep the standard opening
       and are the comparison; the Wednesday graphics episode keeps the standard opening too, so no episode differs
       from the standard in more than one way.
     - What changes: sentence 1 is unchanged (states the mystery, names the case, 14 words or fewer). Sentences 2
       and 3 are the two strangest verified physical details of the case, what was found rather than background,
       each 12 words or fewer ("The clock had stopped. One man's coat still hung inside."). Scene-setting (date,
       place, who they were) starts at sentence 4. Sentences 1, 2 and 3 are each their own shot, 3 to 5 seconds, on
       three different pictures (wide, object, detail).
     - What does not change: every detail is in two sources and true as written; no exaggeration; the mid-video
       line that re-opens the question stays and uses a different detail; length, voice, ending, captions.
     - Read: Instagram reel view rate and skip rate (IGRE28, IGRE30) and average watch time (IGRE24), Facebook reel
       average watch time (FBRE13), TikTok views. Decide after four weeks (eight episodes each way).
     - In each episode's report and in `growth/log.md`, write which opening the episode used.
- What Metricool returns (checked 2026-12-27), so the daily and weekly runs ask for the right things: TikTok per video
  gives views, likes, comments, shares (TKPO07 to TKPO10) but nothing for completion rate, watch time or reach on this
  personal account; YouTube gives daily channel views and subscribers (YTEV02, YTEV01) but no per-video numbers yet;
  Instagram reels give views, reach, average watch time, view rate and skip rate (IGRE23, IGRE11, IGRE24, IGRE28,
  IGRE30); Facebook reels give views and average watch time (FBRE10, FBRE13) and no reach.
- **TikTok only, scheduled through Metricool, from episode 10 (Matt, 2026-12-30: "let's switch to just tiktok for now and
  wait until metricool resets then post 20 per month"; "I'd rather be successful free and automated right now on one
  channel than tie up my time posting on the others manually").** This replaces "Matt posts by hand" (episodes 7 to 9)
  and the three-post scheduling pattern in "Platform access". YouTube, Instagram and Facebook are paused: do not
  schedule them, do not write their captions, and do not ask Matt to post them. The daily task builds the episode as
  before and then:
  1. Pushes the video and cover to the media repo and checks both public URLs return 200 (the archive is kept so the
     other platforms can be filled in later).
  2. Calls `getScheduledPosts` for the row's post date; if a TikTok post for this episode is already there, it does not
     create another.
  3. Makes ONE `createScheduledPost` call: provider tiktok, the public video URL, the row's post date at 18:00
     America/Chicago, `tiktokData.title` set, `isAigc` true, privacy public. Caption as in "Posting" (case name first,
     under 150 characters, "Photos are illustrative.", 3 to 5 hashtags).
  4. Sets the row to `Scheduled`, commits, and reports the planner link. It notifies Matt only if something needs him.
  5. The next run sets a `Scheduled` row whose date has passed to `Posted` when `getScheduledPosts` shows the TikTok
     post published, and reports a failed one with its error.
  **The free plan publishes 20 posts a calendar month and a month has 21 to 23 weekdays.** Metricool's help page
  (read 2026-12-30): the count resets on the 1st, it counts posts when they are published (not when scheduled), one
  post to several networks counts once per network, and "You can schedule more than 20 posts, but only 20 will be
  published during that month". So Metricool does NOT refuse the 21st post when it is scheduled: it would simply not go
  out. Before scheduling, count the TikTok posts in `getScheduledPosts` for the post date's calendar month (published
  and pending). If there are already 20, do not schedule: send Matt the video and the TikTok caption in the session
  (SendUserFile, plus the public URL), set the row to `Delivered`, and notify him that this one is his to post. Do the
  same if Metricool refuses a post outright. Never retry, upgrade or buy anything, and never post any other way.
  Catch-up (Matt, 2026-12-30: "get the ones not posted on the schedule"): episodes 7, 8 and 9 were never posted
  through Metricool, so they were scheduled to TikTok that night for 2027-01-01, 01-02 and 01-03 at 18:00 (a weekend
  is used once, so episode 10 keeps its Monday 01-04 slot). Their rows are `Scheduled` with those dates. Metricool
  accepted January-dated posts on 12-30 because the count follows the publication date. January then needs 23 posts
  against 20: episodes due 2027-01-27, 01-28 and 01-29 are over the limit and go to Matt by hand.
  TikTok status on 2026-12-30: episodes 1 to 6 published (planner shows PUBLISHED with video links). Metricool's TikTok
  analytics lags by more than two days, and TikTok's own pages cannot be read from here, so the planner is the record.
  Other routes checked 2026-12-30, for the record: Higgsfield's TikTok connection is free and official but every post
  needs Matt to submit a form and it cannot schedule, so it cannot run unattended; Buffer's three free channels are in
  use by other pages; browser control stays prohibited ("Platform access").
  While only TikTok is live, read both experiments on TikTok numbers alone (views, likes, comments, shares: TKPO07 to
  TKPO10); the Instagram and Facebook metrics named in experiment 2 stop at episode 6.
  If Matt asks for the other platforms again, restore the scheduling pattern for them and edit this item.
- **TikTok growth and monetization research** (Matt, 2026-12-30) lives in `growth/tiktok_playbook.md`: what TikTok says
  decides reach, our numbers, the Creator Rewards thresholds, the plan by stage (10k, 100k, 1M) and a research backlog.
  The daily numbers check (a separate reminder in Matt's chat; its prompt is kept in `growth/daily_check_prompt.txt`)
  answers one backlog question a day. The weekly review reads that file, copies in the daily findings, and decides
  which suggestions become rules here.
