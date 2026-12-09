# Deep Record – Runbook for scheduled runs

Channel: **Deep Record** (YouTube, English, serious tone, mixed topics).
All times are Europe/Vienna. Every run is a fresh session: follow this file step by step.

## Hard rules (never break)
1. **Never mention AI, artificial voices, generators, Claude, "automated" or similar in any title, description, tag or on-screen text.** (Topics *about* AI are fine as news, e.g. "AI chip export rules" – just never say how the video was made.)
2. **War, armed conflict, terror, disasters, crime and other tragedies only when they are REALLY important** (decision Timon 2026-11-30, for docs AND Shorts): a top world story that major outlets on several continents lead with, that the whole world talks about and that has lasting global consequences. Everyday crime, single accidents, local disasters or "shocking" stories stay forbidden. When covered: strictly factual and neutral (all sides, no opinion, no speculation on casualty numbers – use official/agency figures with source), respectful, no sensational wording, no graphic images of victims, injured or dead people. Normal mix otherwise: science, space, tech, economy, health research, environment/climate policy, culture, sports business, politics covered neutrally (both sides, no opinion).
3. Facts only: every number/claim must be confirmed by at least two independent, reputable sources found today with WebSearch/WebFetch. Write "about"/"~" when sources differ. Put a short "Sources:" line (outlet names) at the end of every description.
4. All uploads **public**. English only.
5. Do not repeat a topic that is already in `log/topics.md` unless there is major new news on it.

## Growth rules (from channel stats, 2026-11-27)
- **Titles:** famous name/keyword first, then the surprise as a question where it fits (best performer so far: "Tesla + SpaceX Merger: A $3.5 Trillion Company? #shorts", 864 views in its first day). Keep it factual, no clickbait.
- **Comments:** every description gets one concrete question for viewers right before the hashtags, as its own line: `💬 <question>? Tell us in the comments.`
- **Tags:** always 5–10 tags (topic, names, field, `shorts` for Shorts).
- **Metadata on every upload:** category **Education** (`category_id` "27"), `default_language` "en", `default_audio_language` "en".
- **Documentary intros:** the first 15 seconds must show the strongest moment or question of the story; the intro chapter ends by ~0:40 at the latest.
- **Shorts → documentary:** links in Shorts descriptions are not clickable. The doc hint is shown ON SCREEN only (CTA card at the end of doc Shorts); it is NOT spoken – the narration ends with the loop sentence (section S rule 5). The user sets the documentary as "Related video" on each Sunday Short by hand in YouTube Studio (section D reminds them).

## Short rules
All rules for Shorts (topic, hook, arc, length, loop, metadata, photos) are in **section S** below. Read it in every Shorts run.

## 0. Setup (every run)
```sh
# repo: if /home/claude/deep-record-upload is missing, attach it with the add_repo tool
# (owner Xamxis, repo deep-record-upload, access push) and clone it to that path.
cd /home/claude/deep-record-upload && git pull -q
sh pipeline/setup.sh        # pip deps + voice model (~350 MB, ~1 min)
# Voice settings live in pipeline/voice.py (VOICE, STUDIO). Do not change them in a run.
# If fonts from pipeline/render.py are missing (CrimsonText-Italic.ttf, DejaVuMathTeXGyre.ttf),
# symlink them at those exact paths to LiberationSerif-Italic.ttf / DejaVuSans.ttf before rendering.
```
Git commits: `git -c user.name="Deep Record Bot" -c user.email="noreply@anthropic.com" commit ...`, push with `git -c push.negotiate=true push`.

## S. Short rules for EVERY Deep Record Short (daily, Sunday and extra doc) – updated 2026-12-06
These rules override anything else in this file that conflicts. They come from the channel's own data (27 Shorts, 2026-11-22 to 12-06, see `log/shorts_performance.md`) plus a web review of Shorts studies (Virlo 10.8k Shorts Oct 2026, quso 108k Shorts, vidIQ, 1of10, YouTube Shorts lead Todd Sherman).

**Update 2026-12-06 – the first Short built exactly on these rules is the channel's best by far:**
- **Tesla + SpaceX merger: 864 views and 13 likes in its first day** (27 s) – 2.5× the old record. Its structure is the template for every Short:
  - frame 1: Elon Musk's face (photo) + "$3.5 TRILLION" + pill "TESLA + SPACEX = ONE COMPANY?" – two world-famous names colliding, one money number;
  - beat 2: the famous counter-voice with a quote on a photo (Tesla chair: "No agreement yet") – drama, no history;
  - beat 3: heading "The catch" + 3 short facts on a photo (who owns what, who must vote);
  - beat 4: "Status now" on a photo, ending on the loop question "So how big would this…";
  - every beat had a real photo; title = both names first, then the money number as a question.
- **The name brings the views, retention multiplies them:** Bad Bunny got 348 views with only 43 % viewed (its beat 2 opened with "Spotify Wrapped dropped on December 2." – a date), Buffett got the same views with 93 % viewed. A famous name without good structure still gets tested; a famous name WITH the structure gets pushed.
- **Bitcoin crash = the counter-example (13 views, 37 s) despite a famous name:** beat 2 opened with "On December 2, agencies said AI companies found…" (date + a cause chain that needs explaining: NSA statement → encryption → crypto), and the last two beats had no photo (plain "Status" card, then an empty end card). Never again: cause chains of more than one step, date openers, photo-less endings.
- The top 4 hook numbers were all instantly felt without context: money (**$3.5 trillion**, **$150 billion** / 99 %), a record count (**5th time No. 1**), a time span (**167 years**, two proofs in **one day**). Technical numbers (2.05 °C, 23 black holes, 2.9 bn km) did much worse.
- 3,302 billionaires (41 s, produced before the 25–35 s rule) got 123 views; today's three doc Shorts (26–28 s) are on track. Keep 25–35 s.

**What the data showed earlier (2026-12-05, still valid):**
- ~85 % of all views come from the Shorts feed. The feed shows a new Short to a small test group first and only pushes it further if those people stay ("viewed vs swiped away", average % viewed). Loops count as new views.
- Winners: Bad Bunny 348 views (32 s), Warren Buffett 341 (35 s, 95 % viewed, still 72 % watching at the very end), "Two Riemann Proofs in One Day?" 244 (88 %). All three = a world-famous name recognised in the first second + one clear, surprising number.
- Losers: niche space/science without a famous name (Gaia 33, BepiColombo 28, Pakistan astronaut 43) and explainers that need background (Strait of Hormuz 38 % viewed, Trump/Putin/Xi 33 %).
- **The swipe point is 5–10 s in**, exactly where beat 2 started with background: "It left on a Falcon Heavy in October 2024…" (Europa Clipper 103 % → 74 %), "NASA's DART probe rammed it on September 26, 2022…" (Hera 100 % → 46 %), "Copernicus data show it began around November 19…" (Earth 2 °C 97 % → 53 %). Buffett's beat 2 added drama instead of history and lost almost nobody.
- **The ending loses another 10–25 %**: the static "ONE STORY. EVERY DAY." card plus 1 s music fade-out tells people "it's over" and they swipe instead of looping (Riemann 83 % → 58 % in the last 10 %).
- Studies: for small channels, Shorts under ~30 s get the most views relative to similar Shorts; the 31–45 s band does clearly worse than 15–30 s. The decision to keep watching falls in the first ~2 s, and about half of viewers start with the sound off.

**Rules:**
1. **Topic – famous beats niche.** Strongly prefer stories built around a name everyone recognises in one second: a world-famous person, company, brand, artist, athlete, country leader, or a famous thing (Bitcoin, Mars, Spotify, the Riemann hypothesis). It must be a story with tension: a record, a surprise, a reversal, a "first ever", a huge loss/gain. Niche science/space only if the hook number is understandable without any background – then name the famous anchor (NASA, Mars, Jupiter, the Sun) in the first sentence. Skip stories that need history to make sense, and stories whose point is a cause chain ("A said X, so B happened to C") – one cause, one effect at most.
   - **Strongest pattern (Tesla + SpaceX, Buffett, Bad Bunny):** famous name(s) + a number everyone feels without context: money ($ billion/trillion, %), a record count ("5th time", "No. 1"), a time span ("167 years", "in one day"). Two famous names meeting/colliding ("A + B = ?", "A vs B") is the best hook of all. Prefer these over technical units (°C, km, light years, data sizes) – if the story only has a technical number, translate it into money, a record or a time span where facts allow. Hard rule 2 still applies (war/tragedy only if REALLY important, then strictly neutral).
2. **Hook (0–2 s), must also work with the sound off.**
   - Beat 1 is a `big` visual: ONE huge number + `img=` with a real photo of the famous subject (face, object, building). Never a plain background in beat 1.
   - `tag` pill = short curiosity question or contrast, max ~32 chars ("5 TIMES THE WORLD'S NO. 1?", "$150 BILLION. 99% GIVEN AWAY.").
   - First spoken sentence ≤ 10 words, contains the name AND the surprise. No intro, greeting, channel name or setup sentence ("Warren Buffett died at 96, giving away 99%.").
3. **Arc: 4 content beats of ~5–8 s each, NO background in beat 2.**
   - Beat 1 (0–6 s): number + name + surprise.
   - Beat 2 (~6–13 s) = **re-hook**: the most surprising consequence or detail, opening with a new number or "And…"/"But…". Beat 2's spoken text must NEVER start with a date, "On <date>…", a launch/history fact or an old year. Dates and sources go into the on-screen `facts` lines; say them later in a sentence if at all.
     Best re-hook (Tesla, Buffett): a famous second person/organisation reacting, as a `quote` beat on their photo (≤ 8-word quote, e.g. Tesla chair: "No agreement yet").
   - Beat 3: the twist, as a `facts` beat headed **"The catch"** (or "The twist" / "But…") with max 3 items on a photo: who wins/loses, who must agree, what is still open. Background, if needed at all: one short clause here.
   - Beat 4: **"Status now"** (`warn=True`) on a photo and, as its LAST spoken sentence, the loop line (rule 5).
4. **Length 25–35 s** (about 60–85 spoken words), never over 38 s. Short sentences (max ~12 words). Every sentence adds a new fact; cut anything that only explains. `facts` beats: short heading + max 3 items of max ~6 words. Captions show digits (CAPFIX).
5. **Loop ending, no outro.**
   - The last spoken sentence is a short question (≤ 8 words) that the opening number answers, so the replay feels like the answer: "So how many billionaires are there now?" → loops to "3,302…".
   - **Daily Shorts (section A): NO `cta` beat.** The loop line is the last sentence of beat 4 and the video ends ~0.25 s after it (`shorts.py` `END_TAIL`, short music fade). No "ONE STORY. EVERY DAY." card, no spoken "follow".
   - **Doc Shorts (Sunday B6, extra doc E4):** the `cta` card stays (it promotes the doc), but its narration IS the loop line – never `""` (no silent card) and never a spoken doc/follow line.
6. **Pacing: something visibly changes every 2–4 s.** The caption chunks already change; additionally every beat gets a different photo or layout, never two plain-background beats in a row, at most one `facts` beat without a photo.
7. **Metadata:**
   - Title: name/keyword FIRST (within the first ~30 chars), then the surprise as a question or fact, max ~60 chars, ending with "#shorts". Pattern of the top 3: `<Famous Name(s)> <what happened>: <the number as a question>?` (good: "Tesla + SpaceX Merger: A $3.5 Trillion Company?", "Warren Buffett Dies at 96: Where Do 99% of His Billions Go?", "Bad Bunny Is Spotify's No. 1 for a Record 5th Time?"; weak: "Why Did Bitcoin Just Crash to $50,000?" – starts with "Why", "Earth Passed 2°C…" – technical unit). The hook number of the title must be the same number shown in frame 1.
   - Description: 2–3 sentences, the `Images:` line, "Sources: …", the 💬 comment question line, 3–5 hashtags incl. the main search keyword. (Doc Shorts additionally keep the documentary link lines from section C.)
   - Tags: the exact names people search for (person, project, place, organisation) + `shorts`.
   - Never mention AI, artificial voices or automation (hard rule 1).
8. **Real photos AND real video clips (mandatory; photos since 2026-11-30, clips since 2026-12-06, decision Timon):**
   - **All 4 content beats get a real photo or video clip** (the winners had one on every beat; Bitcoin's photo-less status beats lost everyone): add `img="<name>"` (photo) or `vid="<name>"` (video clip) to the beat visual (works on `big`, `facts`, `quote`, `photo`). It is shown behind the text, darkened (photos slowly pan, clips play), with a small credit line at the bottom. Beat 1 ALWAYS has one (rule 2), and beat 4 (status + loop question) must have one too. Only if nothing licensed exists at all may ONE middle beat use the graphic background.
   - **At least one beat per Short is a real video clip** whenever a fitting licensed clip exists (moving pictures hold viewers better than stills): best as the `photo` beat (`dict(k="photo", cap="<max ~8 words>", vid="<name>")`, bright with a short label) or behind beat 2/3. Beat 1 may be a clip too if the famous subject is clearly recognisable in its first frame; otherwise keep the face photo in beat 1.
   - Use the beat kind `photo` (`dict(k="photo", cap="<max ~8 words>", img="<name>")` or with `vid=`) once per Short for the strongest picture: bright, only a short label box is shown.
   - Get photos and clips ONLY with `pipeline/images.py` (it filters licenses: public domain, CC0, CC BY, CC BY-SA). Never use images or videos from news sites, Google, YouTube, TV broadcasts, social media or stock sites. No AI-generated images or videos.
     ```sh
     python3 pipeline/images.py search "<subject>" [commons|nasa]                 # photos: id, size, license, author
     python3 pipeline/images.py get "<id>" <job>/img/<name>.jpg                   # download photo + credit json
     python3 pipeline/images.py search "<subject>" [commons-video|nasa-video]     # clips: id, size, duration, license, author
     python3 pipeline/images.py get "<id>" <job>/img/<name>.mp4 [start_s] [len_s] # cut a silent clip (default 0 s, max 20 s)
     python3 pipeline/images.py credits <job>/img                                 # "Images: ..." line (photos + clips)
     ```
     Wikimedia's API and file server are heavily rate-limited (the script waits automatically; a clip download can take 1–2 min or fail with 429 – then try another clip or NASA, or use a photo). Plan ~4–6 photo searches + 1–3 clip searches per Short, search in English with the concrete subject. NASA (`nasa`, `nasa-video`) is best for space, Earth and science; Commons video has public-domain US-government footage (NASA, NOAA, military, White House), CC events, sports, cities, nature. Pick a `start_s` where the action is (look at 2–3 frames: `ffmpeg -ss <t> -i <job>/img/<name>.mp4 -frames:v 1 f.png`). Clip length should be ≥ the beat length (~5–8 s); shorter clips loop.
   - The photo/clip must show the real subject (the person, object, place or organisation of the story). If it is older or similar footage (e.g. an earlier launch of the same rocket), the on-screen text must not claim it is the new event; in a `photo` beat add "(archive)" to the label.
   - Clips are always silent (the script removes the audio). No clips with burned-in text from another channel/broadcaster, watermarks or logos as the main content; no clips of private persons, children, accidents or victims (no injured or dead people, no graphic destruction).
   - The description MUST contain the `Images: ...` line (output of `images.py credits`, it covers photos AND clips) directly before the `Sources:` line – this credit is required by the CC BY / CC BY-SA licenses.
   - If no fitting licensed photo/clip exists for a beat, leave that beat without `img`/`vid` (the old graphic background is used). Never skip the license check.
9. **Self-check before hand-off** (fix and re-render if any fails): `ffprobe` length 25–35 s (max 38); `chk_0_*.png` first frame shows the number on a photo/clip of the famous subject; every content beat has a photo or clip, at least one beat is a clip if a licensed one exists; beat 2's first spoken words are not a date or history; the last spoken words are the loop question; daily Short has no `cta` beat; title starts with the name/keyword and uses the frame-1 number.

## A. Daily news Shorts (Mon–Sat, two per day, production task)
Mon–Sat there are **two Shorts per day**: slot 1 goes online at ~14:00, slot 2 at ~18:00 (Europe/Vienna). Each slot has its own production run (slot 1 ~10:00, slot 2 ~15:30) and its own upload run.
- Slot 1 uses hand-off order `1`, slot 2 uses order `2` (file names `<DATE>_<order>_<slug>.*`, job dir `/home/claude/jobs/<DATE>-short<slot>/`).
- Slot 2 must pick a **different story** than slot 1: `git pull` first and read today's line(s) in `log/topics.md`; never repeat today's topic or a close variant.
- **Slot 2 skip rule (extra doc day, section E):** before anything else, `git pull` and read `log/extra_docs.md`. If it has a line for today with status `PLANNED` or `DONE`, do NOT make a slot-2 Short: stop quietly (no message). Only if there is no line for today, or today's line says `FAILED`, make slot 2 as usual.
1. Research: WebSearch for the most important world news of the last ~24 h (several searches: "news today", science, tech, economy, space, health…). Pick ONE story following the hard rules and the style rules in section S (twist/tension, actively searched today, easy to explain with 2–4 numbers).
2. Create `/home/claude/jobs/<DATE>-short/shorts_spec.py` modeled on `pipeline/example_shorts_spec.py`:
   - `SHORTS = [dict(slug="<DATE>_<topic>", tag="CURIOSITY QUESTION · MAX ~32 CHARS", beats=[...])]`
   - beat visuals: `big` (big, cap) · `facts` (h, items[≤3 short lines], warn=True for red accent) · `quote` (q, who, where) · `photo` (cap, img). **No `cta` beat in daily Shorts** (section S rule 5).
   - Exactly 4 content beats following the arc in section S (beat 1 = `big` number on a photo, beat 2 = re-hook without background, beat 4 = status with `warn=True` ending with the loop question), total narration ~60–85 words → 25–35 s.
   - `CTA_KICKER='DEEP RECORD'`, `CTA_TITLE='ONE STORY.\nEVERY DAY.'`, `CTA_SUB='A new story every day'` (must still be defined in the spec file, but the card is not used because there is no `cta` beat)
   - `GLYPHS` = 6–8 short numbers/words from the story (background decoration).
   - `TTS_FIX` for names/abbreviations the voice may mispronounce; `CAPFIX` = (spoken words, caption digits) pairs so captions show digits.
3. Photos and clips: pick and download them with `pipeline/images.py` into `<job>/img/` (section S, rule 8), then add `img=` / `vid=` to the beats.
   Render: `WORK=<job> python3 pipeline/music.py && WORK=<job> python3 pipeline/shorts.py`
   Output: `<job>/shorts/Deep_Record_<slug>.mp4`. Look at the `chk_0_*.png` frames (Read tool) – fix overflow/typos and re-render if needed. Run the self-check (section S rule 9).
4. Hand off to the upload task: see section C (type `short`, order = slot number).
5. Append to `log/topics.md`: `- <DATE> short<slot>: <one-line topic> (<main numbers>)`. Commit + push.

## B. Sunday documentary + 3 Shorts (production task, ~8:00; upload at 14:00 by a separate run)
1. Read `log/topics.md` (this week's lines) and research the week's news. Choose the topic by these criteria (decision Timon 2026-11-30), ALL of them should hold:
   - **long debated:** a topic that has been discussed for a long time and will keep being discussed (not a one-day story),
   - **talked about right now:** it is in the news and in conversations this week (big coverage, trending searches, many comments/discussions online),
   - **world interest:** it matters to people in many countries, not only one local audience.
   Hard rules apply (war/tragedy allowed only if really important, see hard rule 2). It may be one of the week's Shorts topics if it is the best one. If this week's extra doc (section E) already covered a topic, pick a different one unless there is major new news.
2. Research deeply (20–30 searches/fetches). Collect exact figures, dates, quotes (<15 words) and both sides of any debate.
3. Write `/home/claude/jobs/<DATE>-doc/script.py` modeled on `pipeline/example_doc_script.py` (shows every layout: cover, chapter, big, quote, facts, timeline, split, table, map, three, usmap, sources).
   - Length **10–30 minutes, chosen by the topic**: as long as the story has real, sourced substance, never padded (rough guide: 10 min ≈ 1,500 words / ~7 chapters / ~50 beats; 15 min ≈ 2,200 words / ~9–11 chapters / ~70 beats; 30 min ≈ 4,300 words / ~16 chapters / ~130 beats). Last chapter: "Fact Check"/sources beat. Research deep enough (step 2: 20–30 searches/fetches) to fill this length with facts, not padding.
   - **Doc structure from the channel's data (2026-12-06, see `log/shorts_performance.md`, section Docs).** All 4 docs so far are weak (1–43 views, only 11–18 % watched). Half of the viewers are gone by ~0:30 and ~75 % by ~1:00 (Mathocalypse, New World Order). In the 2°C doc the first minute was: number → title card → "In this documentary" list → chapter card "01" → "Who measured it" (methodology). That is exactly the part people leave in. The doc with the best watch time (New World Order, 5:35 average) was built around world-famous names (Trump, Putin, Xi). Doc views come from **YouTube search** and subscribers, almost none from our Shorts. So, like the Shorts:
     - **First 60 seconds = Short structure:** beat 1 = `big` hook number (money, record or time span – section S rule 1) and a first spoken sentence ≤ 12 words with the famous name AND the surprise; beat 2 = re-hook (biggest consequence or a famous voice's `quote`); beat 3 = the central question of the film in one sentence + what the viewer will know at the end. Only THEN the `cover` title card (max ~5 s).
     - **Never in the first 60 s:** an "In this documentary" agenda list, a "note on what you will see"/disclaimer beat, methodology ("who measured it", data sources, baselines), dates as the first words, history. (The example script's intro beats 3–4 are an old pattern: do NOT copy them.) Sources and methods go into the chapters later and into the Fact Check.
     - **Chapter 1 starts with the most dramatic part** of the story (the conflict, the record, the famous people), not with background. Background comes in short doses later, each time answering a question the film has just asked.
     - **Chapters open with a question, not a label:** the chapter card stays ≤ 3 s, and its narration is a question ("So why did it come eight years early?"), not "Chapter one. The record."
     - **Famous names on screen:** build the story around the world-famous people/organisations involved; name them early and come back to them (quote beats with their exact words).
     - **Real photos and video clips in the doc (mandatory since 2026-12-06, decision Timon).** Docs used to be text cards only – now they look like the Shorts. Same tools and license rules as section S rule 8 (files in `<job>/img/`, `img="<name>"` photo / `vid="<name>"` clip on the beat visual). Works on `big`, `quote`, `facts`, `cover`, `chapter` and the doc `photo` kind (`dict(k="photo", cap="<short label>", img=/vid=...)`: the picture fills the screen, small label box bottom-left). Keep `map`, `usmap`, `timeline`, `table`, `split`, `three` and `sources` graphic (no img/vid).
       - Beat 1 (hook number) ALWAYS on a photo or clip of the famous subject; the first 60 s have a picture on every beat.
       - After that: at least every second beat has a photo or clip, and every chapter has at least one video clip where a licensed one exists, plus 1–2 `photo` beats per chapter for the strongest pictures. Never three graphic-only beats in a row.
       - Budget: ~15–25 photo searches + ~5–10 clip searches per Sunday doc (extra doc: about half). Reuse a good clip with different `start_s` cuts rather than show the same seconds twice.
       - Doc description: add the `Images: ...` line (`images.py credits <job>/img`, covers photos + clips of the doc) directly before the `Sources:` line.
       - Rendering: `make_doc.sh` renders 4 beat ranges in parallel; clip beats are slower (~1.5× real time per range). Look at frames of 3–4 photo/clip beats (`ffmpeg -ss <t> -i out.mp4 -frames:v 1 f.png`) for readability.
     - **Title for search:** the exact phrase people type into YouTube (famous name/topic keyword) in the first ~40 chars, then the question (good: "Riemann Hypothesis Proved After 167 Years? …"). The same keyword in the first description sentence and in the first 3 tags.
   - Open with a cold open: the strongest moment/question in the first 15 s; keep the `Intro` chapter under ~40 s.
   - The first 30 seconds show the most surprising fact and the central question of the film, before any background or history.
   - Every 60–90 seconds a new open question or reveal, so viewers keep watching.
   - Set `TITLE`, `CHAPTERS`, `GLYPHS`, `TTS_FIX`, `SOURCES`. No on-screen or spoken mention of how it was made.
   - Map beats: `hl` keys must be country names as in `pipeline/mapdata/countries.geojson` (`properties.name`).
4. Build: `WORK=<job> sh pipeline/make_doc.sh` → `<job>/out.mp4` (prints duration). If < 10:00 or > 30:00 min, add/trim beats and rebuild.
   Check frames: `ffmpeg -ss <t> -i out.mp4 -frames:v 1 f.png` at 5–6 points, look at them.
5. Thumbnail: `WORK=<job> python3 pipeline/thumb.py "BIG WORD" "AMBER LINE 1" "AMBER LINE 2" "subtitle" <job>/thumb.png ["map:Country1,Country2" | "us:State"]` – check it visually.
6. Three Shorts about the documentary (same spec format and the style rules in section S, `CTA_KICKER='FULL DOCUMENTARY'`, `CTA_TITLE=<doc short title>`, `CTA_SUB='now on the Deep Record channel'`, the cta beat is mandatory ON SCREEN; its narration is the loop question – not `""` and never a spoken doc/follow line (decision 2026-11-30, loop update 2026-12-05)). Real photos as in section S rule 8 (in `<job>/img/`). Render with `WORK=<job> python3 pipeline/shorts.py` (put `shorts_spec.py` in the same job dir).
7. Hand off (section C): doc = order 1 (with thumbnail), Shorts = order 2,3,4 with `{DOC_LINK}` in their descriptions. The doc and Shorts 2–3 go online Sunday ~14:00; Short 4 goes online Monday ~14:00, in addition to Monday's normal slot-1 Short (decision Timon 2026-12-06/08).
8. Append to `log/topics.md`: `- <DATE> DOC: <topic>`. Commit + push.
9. Do NOT upload in the production run. The Sunday upload run at ~14:00 publishes the doc first, then Shorts 2–3 with the doc link (Short 4: Monday ~14:00). Fallback only: if the production finishes after 14:05 and today's doc is not yet in `log/uploads.md`, do section D yourself right away.

## E. Extra documentary for a really big topic (Mon–Sat check at ~12:00, max ONCE per week)
A separate run checks Mon–Sat at ~12:00 whether a REALLY big topic is dominating the world right now. If yes, it makes a short documentary (max 10 min) + 3 Shorts about it, which go online at ~18:00 **instead of** the normal slot-2 Short. The 14:00 Short of that day stays. The Sunday documentary always happens as usual and does not count toward the limit.
1. **Weekly limit:** `git pull`, read `log/extra_docs.md`. If there is already a line with status `PLANNED` or `DONE` dated in the current week (Monday–Sunday, Europe/Vienna), stop quietly. `FAILED` lines do not count.
2. **The check (be strict – most days the answer is NO):** research the last 24–48 h (8–12 searches: world news, "trending now", Google Trends / most searched, BBC, Reuters, AP, Al Jazeera, DW, Guardian, NYT front pages). Say YES only if ALL of these hold:
   - **dominating:** it is the lead or a top story at at least 3 major international outlets on different continents today;
   - **everyone talks about it:** clearly trending (top searches, huge discussion online), not just covered;
   - **long debated & world interest:** a topic that has been discussed for a long time (or will clearly be discussed for weeks/months) and matters to people in many countries;
   - **substance:** enough confirmed, sourced facts for a 5–10 minute documentary (two reputable sources per number, hard rule 3);
   - **new:** not already a DOC or EXTRA-DOC in `log/topics.md` (unless there is major new news), and allowed by the hard rules (war/tragedy only if really important, hard rule 2).
   Normal "interesting news" is NOT enough – that is what the daily Shorts are for. If in doubt: NO. If NO: stop quietly (no message, no commit).
3. **If YES – reserve the slot immediately** (so the 15:30 slot-2 run skips): append `- <DATE> PLANNED: <topic>` to `log/extra_docs.md`, commit + push right away.
4. Produce like section B, with these differences:
   - Job dir `/home/claude/jobs/<DATE>-extra/`. Research 12–20 searches/fetches.
   - Length **5 to 10 minutes, never over 10:00** (rough guide: 10 min ≈ 1,500 words / ~7 chapters / ~50 beats). Same doc structure rules as B3 (first 60 s = Short structure, no agenda/disclaimer/methodology at the start, chapters open with a question, search title). Cold open, intro ≤ 40 s, a new question/reveal every 60–90 s, last chapter "Fact Check"/sources. If `make_doc.sh` reports > 10:00, trim and rebuild.
   - Thumbnail as in B5. Three Shorts about this documentary exactly like B6 (same CTA card style, section S rules, real photos).
   - Hand-off (section C) with orders **2 (doc, with thumbnail), 3, 4, 5 (Shorts with `{DOC_LINK}`)** – order 1 is the 14:00 Short. Doc `"drive_name": "<DATE> Extra-Doku - <Title>"`.
   - Append `- <DATE> EXTRA-DOC: <topic> (<main numbers>)` to `log/topics.md`, change today's line in `log/extra_docs.md` to `- <DATE> DONE: <topic>`. Commit + push, check the raw URLs return 200. Do NOT upload: the 18:00 upload run publishes it.
5. **Deadline / fallback:** the hand-off must be pushed by ~17:40. If the production fails or will clearly not be ready by then, change today's line to `- <DATE> FAILED: <topic> (<reason>)`, remove any partial files from `out/pending/`, and make the normal slot-2 Short yourself (section A, order 2) so 18:00 still has a video. Report the failure in one short German sentence.
6. Finish (only on YES) with a short German message: which topic, why it qualified (the 3 outlets + trend evidence), doc length, the 3 Short titles, "geht um 18 Uhr online".

## C. Hand-off format (production → upload)
Copy files to `out/pending/` in the repo:
- `<DATE>_<order>_<slug>.mp4` (+ optional `<DATE>_<order>_<slug>.png` thumbnail, < 2 MB)
- `<DATE>_<order>_<slug>.json`:
```json
{"type": "short", "title": "... #shorts", "description": "...\n\nImages: ...\nSources: ...\n\n#Tag #Tag",
 "tags": ["...", "..."], "thumbnail": null, "drive_name": "<DATE> Short - <Topic>"}
```
Doc: `"type": "doc"`, `"thumbnail": "<file>.png"`, `"drive_name": "<DATE> Doku - <Title>"`. Titles ≤ 100 chars, Shorts titles end with `#shorts`.
Descriptions: Shorts follow section S (2–3 sentences); docs 2–4 sentences of what the video covers + (doc: chapter timestamps `0:00 Intro` etc. computed from beat durations in `<job>/audio/durations.json` with the same pad rule as mixaudio.py) + `Images:` line (photo/clip credits) + Sources line + `💬 <viewer question>? Tell us in the comments.` line + 3–6 hashtags. Shorts of the doc (Sunday and extra doc, section E): they must be about that same day's documentary. Description starts with these two lines:
`▶ WATCH THE FULL DOCUMENTARY: <doc title>` then `{DOC_LINK}` on its own line, and repeat `▶ Full documentary: {DOC_LINK}` after the summary text.
Upload order is strict: the doc (order 1) first, then replace every `{DOC_LINK}` with `https://www.youtube.com/watch?v=<doc video id>`. If the doc upload fails, do NOT upload its Shorts; keep them in pending and report.
Commit + push. Then verify each raw URL returns 200:
`curl -sI https://raw.githubusercontent.com/Xamxis/deep-record-upload/main/out/pending/<file> | head -1`

## D. Upload task (Mon–Sat ~14:00 and ~18:00; Sunday ~14:00)
- Sunday ~14:00: doc (order 1) + Shorts order 2–3 only. Sunday's Short order 4 stays in `out/pending/` and goes online Monday ~14:00 together with Monday's slot-1 Short ({DOC_LINK} = the Sunday doc's link from `log/uploads.md`).
1. `git pull`. Upload every pending .json for today that is not yet in `log/uploads.md` (the 14:00 run normally finds slot 1, the 18:00 run slot 2 – or, on an extra doc day, the extra doc package order 2–5, section E). If there is none: report "nothing pending" via SendUserMessage only if it is a production day (production failed), else stop.
   - **18:00 run on an extra doc day:** if `log/extra_docs.md` has today's line with `PLANNED` and nothing is pending yet, the extra production is still working: `git pull` every 5 minutes for up to 45 minutes. When the package appears (line becomes `DONE`), upload the doc (order 2) first, then the 3 Shorts with its link (same rules as Sunday). If the line becomes `FAILED`, upload the slot-2 Short instead. If still nothing after 45 minutes, report that the extra doc production failed.
2. Process files sorted by order. For each (Zapier MCP; always `inspect_zapier_actions` first):
   - **YouTube** `youtube_upload_video` (selected_api `YouTubeV4CLIAPI`, action `upload_video`): title, description (replace `{DOC_LINK}` with the doc's `play_url` from this run), `video` = raw URL, `thumbnail` = raw URL of png if any, `privacy_status` "public", tags, `made_for_kids` "false", `default_language` "en", `default_audio_language` "en", `category_id` "27" (Education), `notify_subscribers` "true".
   - **Drive archive** `google_drive_upload_file` (selected_api `GoogleDriveCLIAPI`, action `file`): `file` = raw URL, `folder` = `1PAggLXy-wyepWDWe1ebNPQLkru2xPNzf` (folder "Deep Record Videos"), `new_name` = drive_name **without** ".mp4" (Drive adds the extension).
   - If an upload fails: retry once; on second failure keep the files in pending and report.
3. Append `- <DATE> <type>: <title> → <play_url>` to `log/uploads.md`, `git rm` the uploaded files from `out/pending/`, commit + push.
4. Send the user a short German message (SendUserMessage): what went online + YouTube links + Drive folder link https://drive.google.com/drive/folders/1PAggLXy-wyepWDWe1ebNPQLkru2xPNzf
   - After the Sunday upload and after an extra doc upload (section E), the German message must also remind the user to set the documentary as "Related video" ("Ähnliches Video") on each of the 3 Shorts in YouTube Studio (list the 3 Shorts links + the doc link). This cannot be done through Zapier.
