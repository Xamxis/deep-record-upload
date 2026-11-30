# Retention rules (RUNBOOK "Short style" 6-11): first sentence <= 12 words with the surprise, 30-45 s,
# no spoken "follow" line, the cta narration is the LOOP sentence (or "" for a silent card).
# Photos (RUNBOOK section S rule 6): download with pipeline/images.py into <job>/img/<name>.jpg,
# then add img="<name>" to a beat visual, e.g. dict(k="big", big="1,000,000", cap="...", img="starlink"),
# and use one dict(k="photo", cap="Short label (archive)", img="<name>") beat per Short.
CTA_KICKER = 'DEEP RECORD'
GLYPHS = ['1,000,000', '600 km', '2038', '2040', '●', '■', '17,000', '+']
CTA_TITLE = 'ONE STORY.\nEVERY DAY.'
CTA_SUB = 'A new story every day'
TTS_FIX = {"SpaceX": "Space X", "FCC": "F C C", "Starmind": "Star-mind", "Starlink": "Star-link"}
CAPFIX = [("one million", "1 million"), ("One million", "1 million"), ("November twenty-fifth", "November 25"),
          ("seventeen thousand", "17,000"), ("twenty thirty-eight", "2038"), ("twenty forty", "2040"),
          ("six hundred kilometers", "600 km"), ("one thousand kilometers", "1,000 km")]
SHORTS = [
 dict(slug="2026-11-27_spacex_million_satellites", tag="1 MILLION SATELLITES · APPROVED", beats=[
  (dict(k="big", big="1,000,000", cap="satellites approved · Nov 25, 2026"),
   "One million satellites. US regulators just said yes to SpaceX. On November twenty-fifth, they approved up to one million of them, as data centers in space."),
  (dict(k="facts", h="Why space?", items=["Almost constant sunlight for power", "No fight over land, grids or cooling water", "Linked back to Earth via Starlink"]),
   "The project is called Starmind. In orbit, solar power is almost constant, and there is no fight over land, power grids or cooling water."),
  (dict(k="big", big="~17,000", cap="satellites in orbit today, in total (ESA estimate, early 2026)"),
   "Right now, only about seventeen thousand satellites circle Earth in total."),
  (dict(k="facts", h="The catch", warn=True, items=["Half must fly by 2038, all by 2040", "Nothing above 600 km without a final debris plan", "Astronomers and Amazon had asked to block it"]),
   "But there is a catch. Half must fly by twenty thirty-eight, all by twenty forty. Astronomers and Amazon wanted it blocked."),
  (dict(k="cta"),
   "So how many satellites did SpaceX just get?"),   # LOOP sentence -> leads back to "One million satellites."
 ]),
]
