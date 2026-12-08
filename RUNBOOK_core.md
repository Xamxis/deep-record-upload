# Deep Record – Runbook core (hard rules, setup, Short style)

Channel: **Deep Record** (YouTube, English, serious tone, mixed topics).
All times are Europe/Vienna. Every run is a fresh session: follow this file step by step. The task steps are in one file per task under `runbook/` (index: `RUNBOOK.md`).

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
