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
   "One million satellites. On November twenty-fifth, US regulators gave SpaceX permission to launch up to one million of them, to work as data centers for artificial intelligence, in space."),
  (dict(k="facts", h="Why space?", items=["Almost constant sunlight for power", "No fight over land, grids or cooling water", "Linked back to Earth via Starlink"]),
   "The idea behind the project, called Starmind: in orbit, solar power is almost constant, and there is no fight over land, power grids or water for cooling."),
  (dict(k="big", big="~17,000", cap="satellites in orbit today, in total (ESA estimate, early 2026)"),
   "For comparison: right now, there are only around seventeen thousand satellites in orbit in total."),
  (dict(k="facts", h="The catch", warn=True, items=["Half must fly by 2038, all by 2040", "Nothing above 600 km without a final debris plan", "Astronomers and Amazon had asked to block it"]),
   "The approval comes with conditions. Half the satellites must be launched by twenty thirty-eight, the rest by twenty forty, and nothing may fly above six hundred kilometers until SpaceX files a final debris plan. Astronomers and Amazon had asked regulators to block it."),
  (dict(k="cta"),
   "One big story, every day. Follow Deep Record."),
 ]),
]
