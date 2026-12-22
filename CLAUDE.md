# Hystori Mistory: production runbook

Hystori Mistory is Matt's history-mysteries short-video channel. One unsolved historical case per episode,
2 to 3 minutes, vertical 1080x1920, AI narration over a quiet music bed, typographic motion graphics.
Handle on every platform: **hystorimistory**. Schedule: one episode every weekday, early evening US Central.

## Layout
- `engine.py`: the episode engine. An episode is data; the engine aligns it to the voice track and renders it.
- `episodes/epNN_slug.py`: one file per episode. `ep02_roanoke.py` is the template to copy.
- `queue.csv`: the 30-topic queue (no, post date, mystery, year, status, look, hook). Update `status` as episodes move
  Queued -> Ready -> Posted. Mirror of the Sheet at https://claude.ai/artifact/5tQchSMDmUCxFgSVDCubRp.
- `audio/bed_cello.mp3`: the approved music bed (Matt: "perfect"). Use it for every episode unless he says otherwise.
- `audio/epNN_voice.mp3`: narration takes. Commit each one, since regenerating costs credits.
- `fonts/`: all typefaces the engine uses (open licences, files alongside).
- `brand/`: logo, video watermark, banners and the banner generator.
- `legacy/ep01/`: the hand-built renderer for episode 1 (absolute paths; kept for reference only).
- `out/`: rendered videos. Not committed.

## Making an episode
1. **Pick** the next `Queued` row in `queue.csv`. Use its `look` as the theme (atlantic, timber, ember, frost, sepia).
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
8. **Posting copy** (Chrome uploads are capped at 3.8 MB per file):
   two-pass x264 at 720x1280, about 170k video + 48k AAC 44.1 kHz, to roughly 3.4 MB.

## Posting
- Use **Claude in Chrome** for all five accounts. Not Safari, not the built-in browser. Never type passwords.
- YouTube (Studio channel UCfSOikLy1ZUhpCLF0ST2O3g): public Short, not made for kids, no paid promotion, title
  "The <Case>: <hook> (<year>)", description with hook, "New mysteries every weekday", AI disclosure line, hashtags.
- Instagram: reel, 9:16, upload a cover JPG (dragging the cover selector gives blank frames), AI label on.
- Facebook Page: switch to the Hystori Mistory Page profile, post as a reel, AI label on.
- X: post with caption. No AI label exists there.
- TikTok: public, AI-generated label on, caption under 150 characters. Either in Chrome, or through the Higgsfield
  connector, whose publish form Matt must submit himself.
- A new public post needs Matt's go-ahead unless the task he scheduled says to post.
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
- Master 1080x1920; posting copy 720x1280 because Chrome uploads are capped at 3.8 MB.
- Topics: in `queue.csv` order.
- Active experiments: none yet.
