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
- **Shorts → documentary:** links in Shorts descriptions are not clickable. The doc hint is shown ON SCREEN only (CTA card at the end of doc Shorts); the spoken outro is the same follow line as in every Short (section S rule 5). The user sets the documentary as "Related video" on each Sunday Short by hand in YouTube Studio (section D reminds them).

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

## S. Short rules for EVERY Deep Record Short (daily, Sunday and extra doc) – updated 2026-12-09
These rules override anything else in this file that conflicts. They come from the channel's own data (27 Shorts, 2026-11-22 to 12-06, see `log/shorts_performance.md`) plus a web review of Shorts studies (Virlo 10.8k Shorts Oct 2026, quso 108k Shorts, vidIQ, 1of10, YouTube Shorts lead Todd Sherman).

**Update 2026-12-09 – full analysis of all 34 videos (views, % viewed, engaged views, retention curves, subscribers, traffic; data in `log/shorts_performance.md`):**
- **The 4 best videos of the channel all follow ONE formula: world-famous name + money number + a loss/conflict, 26–30 s, ~93–97 % viewed:** Jensen Huang "$11 Billion Lost in One Day?" 1,005 views (93 %, curve still 61 % at the very end), Tesla + SpaceX "$3.5 Trillion" 1,001 (97 %), "Tesla + SpaceX Merger Called Off: $170 Billion Loss?" 953 in ~1.5 days, TSMC "$100 Billion" 684 (78 %). Every Short since 12-05 that used a person/company everyone knows + a $ number did 300–1,000 views; everything else stayed under ~300.
- **Losses, fights and reversals beat good news:** "lost $11 billion", "merger called off", "No. 1 for a record 5th time" > "buys an app" (NYT/Letterboxd: 44 views – the buyer is famous, but nobody has a face for it and the price is small) > technical records (2 °C, black holes, world records in niche sports: 70–120).
- **Follow-ups of a winner work:** the Tesla+SpaceX follow-up (called off) got 953 – almost the same as the original. When a story we already covered successfully has major new news, a follow-up Short is allowed (hard rule 5) and is a strong choice.
- **"Viewed vs swiped" (engaged views ÷ views) is the real ranking signal:** top Shorts ~42 % (Tesla 42 %, Huang 43 %, TSMC 39 %); weak ones 18–29 % (2 °C doc Short 18 %, El Niño 23 %, Buffett 29 %). The decision falls in the first 1–2 s = frame 1 + the first spoken words.
- **The 5–10 s cliff is still the main leak:** the 2 °C doc Short held 100 % for 4 s, then fell to 50 % by 7 s (beat 2 = explanation). Huang never fell below 100 % before 37 % of the video (beat 2 = more drama). Beat 2 must raise the stakes, never explain.
- **Subscribers:** 34 videos brought only ~8 subscribers; the Shorts with the most views also brought them (Tesla, Huang, Riemann 1 each). Views from the feed do not turn into subscribers by themselves → rule 10 (series + doc teasers).
- Upload hour made no visible difference (14:00 and 18:00 winners and losers alike) – the topic decides.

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
0. **Topic score (mandatory, one video per day = pick the strongest of 5 candidates).** Give each candidate 0–2 points per line, pick the highest total (ties: the one with the bigger money number):
   - **Face:** a person or brand that almost everyone in the US/Europe recognises in one second (Musk, Huang, Buffett, Swift, Bad Bunny, Apple, Nvidia, Tesla, GTA, Netflix = 2; known in one field only = 1; institutions/missions/data sets = 0).
   - **Money/record number felt without context** ($ billions/trillions, "lost", "record", "Nth time", "in one day" = 2; percentage or count = 1; technical unit °C/km/light years = 0).
   - **Conflict or reversal** (lost, crashed, called off, beat, sued, fired, vs, first ever = 2; big announcement = 1; neutral news/explainer = 0).
   - **Talked about today** (top story or trending today = 2; covered = 1).
   - **No background needed** (understandable in one sentence = 2; needs one clause of context = 1; needs history/cause chain = 0).
   A candidate with less than 7 of 10 points should only be used if nothing better exists that day. Pure science/space stories rarely reach 7 – use them only with a world-famous anchor and a felt number.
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
   - Beat 4: **"Status now"** (`warn=True`) on a photo and, as its LAST spoken sentence, the clear conclusion (rule 5).
4. **Length 25–35 s for the 4 content beats** (about 60–85 spoken words) **+ ~2.5 s spoken outro**, total never over 38 s. Short sentences (max ~12 words). Every sentence adds a new fact; cut anything that only explains. `facts` beats: short heading + max 3 items of max ~6 words. Captions show digits (CAPFIX).
5. **Clear ending + spoken outro (decision Timon 2026-12-09 – replaces the old loop ending):**
   - **Beat 4's last sentence = the conclusion:** one plain sentence that says what it means / why it matters, with the key number again ("That makes it the biggest one-day loss of 2026." / "So the deal is dead – for now."). No question, no cliffhanger, no "we'll see".
   - **Then EVERY Short ends with the `cta` outro beat:** `(dict(k="cta"), "Follow Deep Record for one story every day.")` – spoken AND on the card, ~2 s. Daily Shorts: `CTA_KICKER='DEEP RECORD'`, `CTA_TITLE='ONE STORY.\nEVERY DAY.'`, `CTA_SUB='Follow for more'`. Doc Shorts (Sunday B6, extra doc E4): the card keeps promoting the doc (`CTA_KICKER='FULL DOCUMENTARY'` …), the spoken line is the same follow line.
   - The outro beat gets no photo (the card is the brand frame). Keep it exactly this one sentence – nothing longer.
6. **Say what it is about – no waffle (decision Timon 2026-12-09):** after watching once, a viewer who never heard of the story must be able to say in one sentence WHO did WHAT and WHY it matters. So: the first sentence names who + what happened + the number; every following sentence adds one concrete fact (number, name, consequence); no filler ("this is huge", "let's take a look", "you won't believe", "experts say", vague "many"/"some"); no sentence that only builds suspense. Read the narration aloud before rendering: delete every sentence that carries no new fact.
6b. **Pacing: something visibly changes every 2–4 s.** The caption chunks already change; additionally every beat gets a different photo or layout, never two plain-background beats in a row, at most one `facts` beat without a photo.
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
   - **More pictures, closer to the words (2026-12-09):** search until each beat shows exactly what the narration says at that moment (the person named, the product, the place, the building), not a generic symbol. Try 2–3 different search words per subject (full name, company + "headquarters"/"CEO"/"logo", event + year). **For anything in the past use historical/archive photos** (e.g. the 2008 crash → 2008 Wall Street photos, a founder's early years → old photos, the first launch → archive footage); Wikimedia Commons has large archive categories (Library of Congress, National Archives, Bundesarchiv, NASA history) – search "<subject> <year>" or "<subject> history". Label them "(archive)" / with the year.
9. **Self-check before hand-off** (fix and re-render if any fails): `ffprobe` length 25–35 s (max 38); `chk_0_*.png` first frame shows the number on a photo/clip of the famous subject; every content beat has a photo or clip, at least one beat is a clip if a licensed one exists; beat 2's first spoken words are not a date or history; beat 4 ends with the conclusion sentence; the last beat is the `cta` outro with the spoken follow line; a first-time viewer can say who did what and why it matters (rule 6); every photo/clip shows what is said at that moment; title starts with the name/keyword and uses the frame-1 number.
10. **Build a returning audience (from 2026-12-10):**
   - The `tag` pill and title may name a running theme when it fits ("Musk vs …", "Billion-dollar loss"), so viewers recognise the channel's format.
   - When a story we already covered has major new news, a follow-up Short with the same famous name in title + frame 1 is preferred (see the Tesla+SpaceX follow-up).
11. **Quality gate (one video a day – nothing weak goes online):** before hand-off watch the whole Short frame by frame at ~1 frame/2 s (`ffmpeg -i <mp4> -vf fps=0.5 <job>/q_%02d.png`, look at every image): no overflowing or cut text, no typo, no blurry/low-resolution photo filling the screen (min ~1000 px on the short side for full-screen photos), every beat visibly different from the previous one, captions in sync. Fix and re-render if anything fails.
12. **Charts + labels that match the voice (decision Timon 2026-12-09: "anschaulicher, mehr Bezug zum Video und zum Sprecher"):**
   - **Max ONE chart beat per Short** (`bars`, `line`, `pie` or `compare`, see `pipeline/charts.py` and the syntax below), only when the story has numbers that are clearer as a picture: a ranking/comparison (bars), a rise or crash over time (line), a share of a whole (pie), "X is as big as Y" (compare). Never in beat 1 (beat 1 stays number + photo). Best place: beat 3 ("The catch") or beat 2 if it is the re-hook number. Same colours/style as everything else (amber = the story's number, teal = comparison, coral = warning).
   - Put faces/logos INTO the chart: bars and compare take a photo name per item (round face next to the bar / photo inside the circle), and every chart beat may have `img=`/`vid=` as a dark background.
   - **Every chart gets a `note`**: one short "That means: …" line (max ~8 words in Shorts) that says what the picture shows – the viewer must get it with the sound off – plus `src=` with the outlet names.
   - **Labels follow the speaker:** facts items, bars, legend entries and notes now appear when their keyword is spoken (automatic in `shorts.py`/`render.py`: the first number or meaningful word of the label is looked up in the narration). So write each label with a word or number that the narration really says (narration "Musk lost four billion" → bar label "Elon Musk", value "$4.1B"; CAPFIX turns "four billion" into digits). A label whose keyword is never spoken simply appears on the old timer.
   - Syntax (Shorts 1080×1920 and docs 1920×1080 alike):
     ```python
     dict(k="bars", h="Lost in one day", items=[("Jensen Huang", 11.2, "$11.2B", "huang"), ("Elon Musk", 4.1, "$4.1B", "musk")], hl=0,
          note="Huang lost more than the next two together.", src="Forbes, Bloomberg")      # Short max 4 bars, doc max 6
     dict(k="line", h="Nvidia share price", pts=[("Mon", 175), ("Thu", 175), ("Fri", 161.4, "$161")], mark=[], warn=True,
          note="That means: -7.8% in one day.", src="Nasdaq")                               # 3–12 points, (label, value[, shown text])
     dict(k="pie", h="Where his money goes", parts=[("Foundations", 99, "99%"), ("Family", 1, "1%")], center="99%", note="...")
     dict(k="compare", h="How big is Nvidia?", a=("Nvidia", 4.4, "$4.4T", "huang"), b=("Germany's DAX", 2.3, "$2.3T"),
          cap="Nvidia alone is worth ~2x the DAX", note="...", src="Bloomberg")             # circle AREAS match the values
     ```
     The 4th tuple element (`"huang"`) is a photo name in `<job>/img/` (from `images.py get`); optional. Values must be real, sourced numbers (hard rule 3); same unit inside one chart. Check the chart frame in the quality gate (no overlapping labels, numbers readable).

## A. Daily news Short (Mon–Sat, ONE per day, production task ~10:00, online ~14:00)
**Since 2026-12-10 (decision Timon): only ONE video per day, online at ~14:00 Europe/Vienna. There is no slot 2 and no 18:00 upload any more.** Quality over quantity: this run has the whole morning for one Short, so use the time for a better topic choice, better photos/clips and a stricter self-check, not for speed.
- Hand-off order `1` (file names `<DATE>_1_<slug>.*`), job dir `/home/claude/jobs/<DATE>-short1/`.
- **Wednesday skip rule (extra doc day, section E):** before anything else, `git pull` and read `log/extra_docs.md`. If it has a line for today with status `PLANNED` or `DONE`, the Wednesday extra doc replaces today's Short: stop quietly (no message). Only if there is no line for today, or today's line says `FAILED` AND nothing for today is in `out/pending/` yet, make the Short as usual.
- **Monday:** Sunday's leftover doc Short (order 4) also goes online at 14:00; your Short is still order 1.
1. Research: WebSearch for the most important world news of the last ~24 h (several searches: "news today", business, tech, markets, celebrities/entertainment, sports business, science, space…). **Write down 5 candidate stories, then score each one with section S rule 0 and pick the highest score** (write the scores into the commit message). Follow the hard rules and section S.
2. Create `/home/claude/jobs/<DATE>-short1/shorts_spec.py` modeled on `pipeline/example_shorts_spec.py`:
   - `SHORTS = [dict(slug="<DATE>_<topic>", tag="CURIOSITY QUESTION · MAX ~32 CHARS", beats=[...])]`
   - beat visuals: `big` (big, cap) · `facts` (h, items[≤3 short lines], warn=True for red accent) · `quote` (q, who, where) · `photo` (cap, img) · max ONE chart beat `bars`/`line`/`pie`/`compare` (section S rule 12). **Every Short ends with the spoken `cta` outro beat** (section S rule 5).
   - Exactly 4 content beats following the arc in section S (beat 1 = `big` number on a photo, beat 2 = re-hook without background, beat 4 = status with `warn=True` ending with the conclusion sentence, then the `cta` outro beat), total narration ~60–85 words → 25–35 s.
   - `CTA_KICKER='DEEP RECORD'`, `CTA_TITLE='ONE STORY.\nEVERY DAY.'`, `CTA_SUB='Follow for more'` (used by the outro card)
   - `GLYPHS` = 6–8 short numbers/words from the story (background decoration).
   - `TTS_FIX` for names/abbreviations the voice may mispronounce; `CAPFIX` = (spoken words, caption digits) pairs so captions show digits.
3. Photos and clips: pick and download them with `pipeline/images.py` into `<job>/img/` (section S, rule 8), then add `img=` / `vid=` to the beats.
   Render: `WORK=<job> python3 pipeline/music.py && WORK=<job> python3 pipeline/shorts.py`
   Output: `<job>/shorts/Deep_Record_<slug>.mp4`. Look at the `chk_0_*.png` frames (Read tool) – fix overflow/typos and re-render if needed. Run the self-check (section S rule 9).
4. Hand off to the upload task: see section C (type `short`, order `1`).
5. Append to `log/topics.md`: `- <DATE> short: <one-line topic> (<main numbers>)`. Commit + push.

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
     - **Update 2026-12-09:** the first doc built on these rules (Earth 2 °C, 24:48) kept viewers **47 % of the film on average (11:34 min)** – 3–4× better than all earlier docs (11–18 %). The structure works; the problem is discovery: of its 35 views, 24 came from subscribers, 4 from "related video" and only 1 from YouTube search, and the 3 doc Shorts (~640 views together) sent almost nobody. So: choose doc topics that people actively SEARCH on YouTube (a famous name/brand/event as the keyword, checked with WebSearch for "<keyword> explained"/"what happened" and current trend coverage), put that exact keyword at the start of the title, in the thumbnail's BIG WORD, the first description sentence and the first 3 tags. Prefer the same face+money+conflict topics as the Shorts (rule S0) over abstract science/climate topics.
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
     - **Charts (2026-12-09, decision Timon: "so viele wie nötig"):** every comparison, ranking, time series or share in the doc is shown as a chart beat (`bars`, `line`, `pie`, `compare` – syntax in section S rule 12), not as a text card with numbers. Rough guide: 1–3 charts per chapter wherever the chapter has numbers, each with a `note` ("That means: …") and `src=`. Charts use the same colours as the rest; put faces/logos into bars/compare and a dark photo/clip background where it fits. Keep 2–4 data points per spoken sentence so the labels can follow the voice (they appear when their keyword is spoken).
     - **Explain on screen what the voice says:** facts/table/timeline items and chart labels appear when spoken, so write the narration and the on-screen words together – every on-screen line repeats a key word or number of its sentence.
     - **More and older pictures:** every beat that is not a chart/map/table gets a photo or clip of exactly what is said; history parts use historical/archive photos (section S rule 8). Many `photo` beats (full-screen picture + short label) between text beats.
     - **Title for search:** the exact phrase people type into YouTube (famous name/topic keyword) in the first ~40 chars, then the question (good: "Riemann Hypothesis Proved After 167 Years? …"). The same keyword in the first description sentence and in the first 3 tags.
   - Open with a cold open: the strongest moment/question in the first 15 s; keep the `Intro` chapter under ~40 s.
   - The first 30 seconds show the most surprising fact and the central question of the film, before any background or history.
   - Every 60–90 seconds a new open question or reveal, so viewers keep watching.
   - Set `TITLE`, `CHAPTERS`, `GLYPHS`, `TTS_FIX`, `SOURCES`. No on-screen or spoken mention of how it was made.
   - Map beats: `hl` keys must be country names as in `pipeline/mapdata/countries.geojson` (`properties.name`).
4. Build: `WORK=<job> sh pipeline/make_doc.sh` → `<job>/out.mp4` (prints duration). If < 10:00 or > 30:00 min, add/trim beats and rebuild.
   Check frames: `ffmpeg -ss <t> -i out.mp4 -frames:v 1 f.png` at 5–6 points, look at them.
5. Thumbnail: `WORK=<job> python3 pipeline/thumb.py "BIG WORD" "AMBER LINE 1" "AMBER LINE 2" "subtitle" <job>/thumb.png ["map:Country1,Country2" | "us:State"]` – check it visually.
6. Three Shorts about the documentary (same spec format and the style rules in section S, `CTA_KICKER='FULL DOCUMENTARY'`, `CTA_TITLE=<doc short title>`, `CTA_SUB='now on the Deep Record channel'`, the cta beat is mandatory; its narration is the outro line "Follow Deep Record for one story every day." (section S rule 5, decision 2026-12-09)). Real photos as in section S rule 8 (in `<job>/img/`). Render with `WORK=<job> python3 pipeline/shorts.py` (put `shorts_spec.py` in the same job dir).
7. Hand off (section C): doc = order 1 (with thumbnail), Shorts = order 2,3,4 with `{DOC_LINK}` in their descriptions. The doc and Shorts 2–3 go online Sunday ~14:00; Short 4 goes online Monday ~14:00, in addition to Monday's normal slot-1 Short (decision Timon 2026-12-06/08).
8. Append to `log/topics.md`: `- <DATE> DOC: <topic>`. Commit + push.
9. Do NOT upload in the production run. The Sunday upload run at ~14:00 publishes the doc first, then Shorts 2–3 with the doc link (Short 4: Monday ~14:00). Fallback only: if the production finishes after 14:05 and today's doc is not yet in `log/uploads.md`, do section D yourself right away.

## E. Extra documentary for a really big topic (WEDNESDAY morning check only, decision Timon 2026-12-09)
A separate run checks **only on Wednesday at ~7:30** whether a REALLY big topic is dominating the world right now. If yes, it makes a short documentary (**max 10 min**) + **ONE teaser Short** about it. Both go online at ~14:00 **instead of** Wednesday's normal Short. If no, nothing changes: the normal production run makes Wednesday's Short as usual. The Sunday documentary always happens as usual.
1. `git pull`, read `log/extra_docs.md` and `log/topics.md`. If today already has a line, stop quietly.
2. **The check (be strict – most Wednesdays the answer is NO):** research the last 24–48 h (8–12 searches: world news, "trending now", Google Trends / most searched, BBC, Reuters, AP, Al Jazeera, DW, Guardian, NYT front pages). Say YES only if ALL of these hold:
   - **dominating:** it is the lead or a top story at at least 3 major international outlets on different continents today;
   - **everyone talks about it:** clearly trending (top searches, huge discussion online), not just covered;
   - **long debated & world interest:** a topic that has been discussed for a long time (or will clearly be discussed for weeks/months) and matters to people in many countries;
   - **substance:** enough confirmed, sourced facts for a 5–10 minute documentary (two reputable sources per number, hard rule 3);
   - **new:** not already a DOC or EXTRA-DOC in `log/topics.md` (unless there is major new news), and allowed by the hard rules (war/tragedy only if really important, hard rule 2).
   Normal "interesting news" is NOT enough – that is what the daily Short is for. If in doubt: NO. If NO: stop quietly (no message, no commit).
3. **If YES – reserve the day immediately** (so the ~10:00 Short production skips, section A): append `- <DATE> PLANNED: <topic>` to `log/extra_docs.md`, commit + push right away.
4. Produce like section B, with these differences:
   - Job dir `/home/claude/jobs/<DATE>-extra/`. Research 12–20 searches/fetches.
   - Length **5 to 10 minutes, never over 10:00** (rough guide: 10 min ≈ 1,500 words / ~7 chapters / ~50 beats). Same doc structure rules as B3 (first 60 s = Short structure, no agenda/disclaimer/methodology at the start, chapters open with a question, search title, real photos/clips). If `make_doc.sh` reports > 10:00, trim and rebuild.
   - Thumbnail as in B5. **One** teaser Short about this documentary exactly like B6 (CTA card style, section S rules, real photos/clips).
   - Hand-off (section C) with orders **1 (doc, with thumbnail)** and **2 (teaser Short with `{DOC_LINK}`)**. Doc `"drive_name": "<DATE> Extra-Doku - <Title>"`.
   - Append `- <DATE> EXTRA-DOC: <topic> (<main numbers>)` to `log/topics.md`, change today's line in `log/extra_docs.md` to `- <DATE> DONE: <topic>`. Commit + push, check the raw URLs return 200. Do NOT upload: the 14:00 upload run publishes it.
5. **Deadline / fallback:** the hand-off must be pushed by ~13:40. If the production fails or will clearly not be ready by ~12:30, change today's line to `- <DATE> FAILED: <topic> (<reason>)`, remove any partial files from `out/pending/`, and make the normal daily Short yourself (section A, order 1) so 14:00 still has a video. Report the failure in one short German sentence.
6. Finish (only on YES) with a short German message: which topic, why it qualified (the 3 outlets + trend evidence), doc length, the teaser Short's title, "geht um 14 Uhr online".

## C. Hand-off format (production → upload)
Copy files to `out/pending/` in the repo:
- `<DATE>_<order>_<slug>.mp4` (+ optional `<DATE>_<order>_<slug>.png` thumbnail, < 2 MB)
- `<DATE>_<order>_<slug>.json`:
```json
{"type": "short", "title": "... #shorts", "description": "...\n\nImages: ...\nSources: ...\n\n#Tag #Tag",
 "tags": ["...", "..."], "thumbnail": null, "drive_name": "<DATE> Short - <Topic>"}
```
Doc: `"type": "doc"`, `"thumbnail": "<file>.png"`, `"drive_name": "<DATE> Doku - <Title>"`. Titles ≤ 100 chars, Shorts titles end with `#shorts`.
Descriptions: Shorts follow section S (2–3 sentences); docs 2–4 sentences of what the video covers + (doc: chapter timestamps `0:00 Intro` etc. computed from beat durations in `<job>/audio/durations.json` with the same pad rule as mixaudio.py) + `Images:` line (photo/clip credits) + Sources line + `💬 <viewer question>? Tell us in the comments.` line + 3–6 hashtags. Shorts of the doc (Sunday and the Wednesday extra doc teaser, section E): they must be about that same day's documentary. Description starts with these two lines:
`▶ WATCH THE FULL DOCUMENTARY: <doc title>` then `{DOC_LINK}` on its own line, and repeat `▶ Full documentary: {DOC_LINK}` after the summary text.
Upload order is strict: the doc (order 1) first, then replace every `{DOC_LINK}` with `https://www.youtube.com/watch?v=<doc video id>`. If the doc upload fails, do NOT upload its Shorts; keep them in pending and report.
Commit + push. Then verify each raw URL returns 200:
`curl -sI https://raw.githubusercontent.com/Xamxis/deep-record-upload/main/out/pending/<file> | head -1`

## D. Upload task (Mon–Sat ~14:00; Sunday ~14:00) – one upload run per day since 2026-12-10
- Mon–Sat ~14:00: today's Short (order 1). **Monday** additionally: Sunday's leftover doc Short (order 4, `{DOC_LINK}` = the Sunday doc's link from `log/uploads.md`). **Wednesday extra doc day** (section E): the doc (order 1) first, then the teaser Short (order 2) with the doc link – same rules as Sunday.
- Sunday ~14:00: doc (order 1) + Shorts order 2–3 only. Sunday's Short order 4 stays in `out/pending/` and goes online Monday ~14:00.
1. `git pull`. Upload every pending .json for today (and on Monday the Sunday order-4 Short) that is not yet in `log/uploads.md`. If there is none: report "nothing pending" in a short German message (production failed).
   - **Wednesday with `PLANNED` in `log/extra_docs.md` and nothing pending yet:** the extra production is still working: `git pull` every 5 minutes for up to 45 minutes. When the package appears (line becomes `DONE`), upload the doc (order 1) first, then the teaser with its link. If the line becomes `FAILED`, upload the normal Short the run made instead. If still nothing after 45 minutes, report that the extra doc production failed.
2. Process files sorted by order. For each (Zapier MCP; always `inspect_zapier_actions` first):
   - **YouTube** `youtube_upload_video` (selected_api `YouTubeV4CLIAPI`, action `upload_video`): title, description (replace `{DOC_LINK}` with the doc's `play_url` from this run), `video` = raw URL, `thumbnail` = raw URL of png if any, `privacy_status` "public", tags, `made_for_kids` "false", `default_language` "en", `default_audio_language` "en", `category_id` "27" (Education), `notify_subscribers` "true".
   - **Drive archive** `google_drive_upload_file` (selected_api `GoogleDriveCLIAPI`, action `file`): `file` = raw URL, `folder` = `1PAggLXy-wyepWDWe1ebNPQLkru2xPNzf` (folder "Deep Record Videos"), `new_name` = drive_name **without** ".mp4" (Drive adds the extension).
   - If an upload fails: retry once; on second failure keep the files in pending and report.
3. Append `- <DATE> <type>: <title> → <play_url>` to `log/uploads.md`, `git rm` the uploaded files from `out/pending/`, commit + push.
4. Send the user a short German message (SendUserMessage): what went online + YouTube links + Drive folder link https://drive.google.com/drive/folders/1PAggLXy-wyepWDWe1ebNPQLkru2xPNzf
   - After the Sunday upload, the Monday upload of Short 4 and after an extra doc upload (section E), the German message must also remind the user to set the documentary as "Related video" ("Ähnliches Video") on each doc Short in YouTube Studio (list the Shorts links + the doc link). This cannot be done through Zapier.
