# Charts (since 2026-12-09, RUNBOOK S12): max ONE beat per Short of k="bars"/"line"/"pie"/"compare" with note= and src=, e.g.
#   (dict(k="bars", h="Lost in one day", items=[("Jensen Huang", 11.2, "$11.2B", "huang"), ("Elon Musk", 4.1, "$4.1B")], hl=0,
#         note="Huang lost more than the next two together.", src="Forbes"), "Huang lost eleven billion. Musk lost four.")
# Labels/items appear when their keyword is spoken - write labels with words/numbers the narration really says.
# Short rules: RUNBOOK section S (updated 2026-12-05). In short: famous name + one huge number on a photo in beat 1,
# first sentence <= 10 words with the surprise, beat 2 = re-hook (never starts with a date/history), 4 content beats,
# 25-35 s (~60-85 words), last sentence of beat 4 = clear conclusion (what it means, with the number again).
# EVERY Short (daily + doc Shorts) ends with (dict(k="cta"), "Follow Deep Record for one story every day.") - spoken outro card
# (decision Timon 2026-12-09). Doc Shorts: same spoken line, the card promotes the doc (CTA_KICKER="FULL DOCUMENTARY").
# Photos (section S rule 8): download with pipeline/images.py into <job>/img/<name>.jpg,
# then add img="<name>" to a beat visual, e.g. dict(k="big", big="1,000,000", cap="...", img="starlink"),
# and use one dict(k="photo", cap="Short label (archive)", img="<name>") beat per Short.
# Video clips (section S rule 8, since 2026-12-06): images.py search "<subject>" nasa-video / commons-video, then
# images.py get "<id>" <job>/img/<name>.mp4 [start_s] [len_s]  ->  use vid="<name>" instead of img= (at least one clip per Short).
CTA_KICKER = 'DEEP RECORD'
GLYPHS = ['1,000,000', '600 km', '2038', '2040', '●', '■', '17,000', '+']
CTA_TITLE = 'ONE STORY.\nEVERY DAY.'
CTA_SUB = 'Follow for more'
TTS_FIX = {"SpaceX": "Space X", "FCC": "F C C", "Starmind": "Star-mind", "Starlink": "Star-link"}
CAPFIX = [("one million", "1 million"), ("One million", "1 million"), ("November twenty-fifth", "November 25"),
          ("seventeen thousand", "17,000"), ("twenty thirty-eight", "2038"), ("twenty forty", "2040"),
          ("six hundred kilometers", "600 km"), ("one thousand kilometers", "1,000 km")]
SHORTS = [
 dict(slug="2026-11-27_spacex_million_satellites", tag="1 MILLION SATELLITES · APPROVED", beats=[
  (dict(k="big", big="1,000,000", cap="satellites approved · Nov 25, 2026"),
   "SpaceX just got approval for one million satellites."),
  (dict(k="big", big="~17,000", cap="satellites in orbit today, in total (ESA estimate, early 2026)"),
   "That is about sixty times everything in orbit today. And they are meant to be data centers in space."),
  (dict(k="facts", h="Why space?", items=["Almost constant sunlight for power", "No fight over land or cooling water", "Approved by the FCC on Nov 25"]),
   "In orbit, solar power is almost constant, and there is no fight over land or cooling water."),
  (dict(k="facts", h="The catch", warn=True, items=["Half must fly by 2038, all by 2040", "Nothing above 600 km without a debris plan", "Astronomers and Amazon wanted it blocked"]),
   "But half must fly by twenty thirty-eight. Astronomers and Amazon wanted it blocked. That makes it the biggest satellite approval ever."),
   # last content sentence = clear conclusion (RUNBOOK S5). Every Short ends with the spoken outro card:
  (dict(k="cta"), "Follow Deep Record for one story every day."),
 ]),
]
