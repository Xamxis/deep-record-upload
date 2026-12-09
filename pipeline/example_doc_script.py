# "GTA 6 - The Real Consequences of a Virtual World"
# Since 2026-12-06: real photos/clips on beats via img="<name>" / vid="<name>" (files from pipeline/images.py in <job>/img/),
# and the doc kind dict(k="photo", cap=..., img=/vid=...). Since 2026-12-09: chart beats k="bars"/"line"/"pie"/"compare"
# (syntax in RUNBOOK S12, as many as the numbers need) - items/labels appear when their keyword is spoken. Do NOT copy this example's intro beats 3-4 (agenda list, note) - RUNBOOK B3.
TITLE = "GTA 6: REAL CONSEQUENCES"
CHAPTERS = [
    "Intro", "The Phenomenon", "The Hype Machine", "Delays & Dominoes", "The Workers",
    "The $80 Question", "Launch Day", "The Economy", "Satire & Culture War", "The Violence Debate",
    "What It Means", "Fact Check",
]
PINK, TEAL = (244, 114, 182), (45, 212, 191)

B = []
def beat(ch, v, t):
    B.append(dict(ch=ch, v=v, t=t))

# ---------------- INTRO ----------------
beat(0, dict(k="cover", title="GTA 6", sub="The real consequences of a virtual world"),
     "At midnight on the nineteenth of November, twenty twenty-six, starting in New Zealand and rolling around the planet time zone by time zone, "
     "millions of people pressed play on the same video game. Grand Theft Auto Six had finally arrived, thirteen years after its predecessor.")
beat(0, dict(k="big", big="$3.79 billion", cap="day-one retail sales · Take-Two, Nov 20, 2026"),
     "Within a day, according to its publisher Take-Two Interactive, the game had generated three point seven nine billion dollars in retail sales. "
     "Take-Two called it the largest entertainment launch of all time, in any medium: bigger than any film, any album, any book.")
beat(0, dict(k="facts", h="In this documentary",
             items=["How one game became a global phenomenon",
                    "The leak, the trailers and the delays",
                    "The workers behind the game, and a courtroom battle",
                    "Prices, profits, sick days and console sales",
                    "Satire, culture wars and the violence debate"]),
     "But this documentary is not a review. It is about the real-world consequences of a virtual world: for the people who made it, for the industry around it, "
     "for the economy, for politics and for culture. We will look at the records and the hype, but also at fired workers, rising prices, "
     "angry fans and an old debate about violence. And we will stick to what has been reported and documented.")
beat(0, dict(k="facts", h="A note on what you will see", warn=True,
             items=["No official Rockstar artwork, logos or footage is used",
                    "All graphics in this film are our own",
                    "Facts as of November 22, 2026"]),
     "One note before we start. You will not see any footage or artwork from the game in this film. Those belong to Rockstar Games. "
     "Everything you see here is our own graphics, built from the reported facts. All figures are as of the twenty-second of November, twenty twenty-six, "
     "just three days after launch.")

# ---------------- CH1 PHENOMENON ----------------
beat(1, dict(k="chapter", n="01", title="The Phenomenon"),
     "Chapter one. The phenomenon. To understand why one game could shake the world, you have to understand the series behind it.")
beat(1, dict(k="timeline", h="A series that grew up with its players",
             pts=[("1997", "First Grand Theft Auto"), ("2001", "GTA III goes 3D"), ("2008", "GTA IV"),
                  ("2013", "GTA V"), ("2026", "GTA VI")]),
     "The first Grand Theft Auto appeared in nineteen ninety-seven as a top-down crime game made in Scotland. With the third game in two thousand and one, the series moved into 3D, "
     "and the formula of a living, open city that players could explore freely became one of the most influential ideas in gaming. "
     "Grand Theft Auto Four followed in two thousand and eight, and Grand Theft Auto Five in twenty thirteen.")
beat(1, dict(k="facts", h="The companies behind it",
             items=["Rockstar Games: founded in 1998 in New York",
                    "Rockstar North in Edinburgh leads development",
                    "Studios in the UK, US, Canada, India and more",
                    "Owned by Take-Two Interactive"]),
     "The company behind the series is Rockstar Games, founded in New York in nineteen ninety-eight, and owned by the publisher Take-Two Interactive. "
     "Its development is led by Rockstar North in Edinburgh, the Scottish studio that created the very first game under its earlier name, DMA Design. "
     "Today, Rockstar is a network of studios in several countries, and the new game was built by thousands of people across them.")
beat(1, dict(k="big", big="230 million", cap="copies of GTA V sold · Take-Two, 2026"),
     "Grand Theft Auto Five became one of the best-selling products in entertainment history. According to Take-Two, it has sold more than two hundred thirty million copies "
     "across three console generations, and the whole franchise has sold nearly four hundred seventy-five million units. "
     "Even in its thirteenth year, the game was still selling around five million copies every quarter.")
beat(1, dict(k="three", cols=[("GTA V · DAY 1", (45, 212, 191), "~$800 million in its first 24 hours (2013)"),
                              ("GTA V · DAY 3", (250, 204, 21), "$1 billion in three days, a record at the time"),
                              ("GTA 6 · DAY 1", (244, 114, 182), "$3.79 billion in retail sales (2026)")]),
     "Grand Theft Auto Five had already broken records in twenty thirteen. It earned roughly eight hundred million dollars in its first twenty-four hours, "
     "and passed one billion dollars in just three days, faster than any entertainment product before it. Those numbers set the benchmark that Grand Theft Auto Six would be measured against, "
     "thirteen years later. As we will see, it did not just beat that benchmark. It multiplied it.")
beat(1, dict(k="facts", h="Why GTA V never went away",
             items=["Released on three console generations",
                    "GTA Online: a constantly updated multiplayer world",
                    "GTA+ subscriptions and in-game purchases",
                    "Best-selling title of the decade, says Take-Two"]),
     "Part of the reason is its online mode. Grand Theft Auto Online turned the game into a living service, with constant updates, in-game purchases and later a subscription called GTA plus. "
     "That model kept money flowing for more than a decade, and it also helps explain the long wait: as long as Five kept earning, there was less pressure to rush its successor. "
     "By the time Six arrived, a whole generation of players had grown up with Five.")

# ---------------- CH2 HYPE ----------------
beat(1, dict(k="big", big="13 years", cap="between GTA V (Sept 2013) and GTA 6 (Nov 2026)"),
     "Thirteen years passed between Grand Theft Auto Five and Grand Theft Auto Six. That is longer than the gap between almost any two major entries in a blockbuster game series. "
     "A child who was ten years old when Five came out was twenty-three when Six arrived. In that time, two new generations of consoles were released, "
     "smartphones and streaming changed how people spend their free time, and a huge online community spent years analyzing every leaked frame and rumor.")
beat(2, dict(k="chapter", n="02", title="The Hype Machine"),
     "Chapter two. The hype machine. For most of its development, Rockstar said almost nothing about the game. The world found out anyway.")
beat(2, dict(k="facts", h="September 2022: the leak",
             items=["~90 clips of early, unfinished gameplay leaked",
                    "Hacker linked to the Lapsus$ group, aged 17",
                    "Rockstar said the hack cost it about $5 million",
                    "A UK court later ordered him held in a secure hospital"]),
     "In September twenty twenty-two, around ninety clips of early, unfinished gameplay appeared online. They had been stolen by a seventeen-year-old hacker from Oxfordshire, "
     "linked to the Lapsus group, which had also attacked companies like Uber and Nvidia. Rockstar said the hack cost it about five million dollars. "
     "In twenty twenty-three, a UK court ordered the hacker to be held in a secure hospital indefinitely, after judging him a continuing risk to the public. "
     "It was one of the biggest leaks in gaming history, and it revealed the setting and the two main characters more than a year before any official announcement.")
beat(2, dict(k="facts", h="A culture of secrecy",
             items=["Rockstar rarely gives interviews or release dates early",
                    "After the 2022 leak, security was tightened",
                    "Staff were brought back to the office, reportedly for security",
                    "Even Trailer 1 leaked hours before its premiere"]),
     "The leak changed the studio. Rockstar has always been famously secretive, rarely giving interviews or showing anything before it is ready. After twenty twenty-two, "
     "it became even stricter. According to reports, staff were brought back to the office after the pandemic, partly for security reasons. "
     "Even so, the first official trailer leaked online a few hours before its planned premiere in December twenty twenty-three, and Rockstar released it early.")
beat(2, dict(k="big", big="90+ million", cap="YouTube views in 24 hours · Trailer 1, December 2023"),
     "Rockstar released its first official trailer in December twenty twenty-three. On YouTube alone, it reached more than ninety million views within twenty-four hours, "
     "earning a Guinness World Record as the most-viewed video game reveal in a single day, and the most-watched non-music video in YouTube's history over that period.")
beat(2, dict(k="big", big="475 million", cap="views across all platforms in 24 hours · Trailer 2, May 2025"),
     "The second trailer, in May twenty twenty-five, went even further. Rockstar told The Hollywood Reporter it was viewed four hundred seventy-five million times across all platforms in its first day, "
     "more than the biggest Hollywood trailers, including Deadpool and Wolverine. Even the song in the trailer, Hot Together by the Pointer Sisters, "
     "saw a reported increase in Spotify streams of one hundred eighty-two thousand percent.")
beat(2, dict(k="facts", h="August 27, 2026: Netflix",
             items=["'An Extended Look' premieres on Netflix",
                    "A six-hour exclusive before YouTube",
                    "Called a 'first-of-its-kind partnership'",
                    "Pre-orders reportedly jump after the reveal"]),
     "Then, in August twenty twenty-six, Rockstar did something no game company had done before. A special called An Extended Look premiered on Netflix, "
     "six hours before it appeared on YouTube, in what both companies called a first-of-its-kind partnership. Some fans mocked it as a trailer for a trailer. "
     "But according to Sensor Tower data reported at the time, pre-orders surged in the days after.")

# ---------------- CH3 DELAYS ----------------
beat(3, dict(k="chapter", n="03", title="Delays & Dominoes"),
     "Chapter three. Delays and dominoes. When the biggest game in the world moves, everything around it has to move too.")
beat(3, dict(k="timeline", h="Three release dates",
             pts=[("Dec 2023", "Announced for 2025"), ("May 2025", "Delayed to May 26, 2026"),
                  ("Nov 2025", "Delayed to Nov 19, 2026"), ("Nov 19, 2026", "Launch")]),
     "When Rockstar first announced the game, it promised a release in twenty twenty-five. In May twenty twenty-five, the game was delayed to the twenty-sixth of May, twenty twenty-six. "
     "Then, in November twenty twenty-five, it was delayed again, to the nineteenth of November. Rockstar apologized and said the extra months would allow it to finish the game "
     "with the level of polish players expect.")
beat(3, dict(k="facts", h="The cost of waiting",
             items=["Take-Two shares fell nearly 10% after the second delay",
                    "CEO Strauss Zelnick: rushing games means 'bad things happen'",
                    "Take-Two: the delay was unrelated to the firings",
                    "The new date still fell in the same fiscal year"]),
     "The delays had a price on Wall Street. After the second one, Take-Two's share price fell by nearly ten percent. Chief executive Strauss Zelnick defended the decision, "
     "arguing that when competitors release games before they are ready, bad things happen. Take-Two also stressed that the delay had nothing to do with the firing of dozens of Rockstar workers "
     "a week earlier, a story we will come back to.")
beat(3, dict(k="facts", h="'The most extraordinary title'",
             items=["Zelnick: Rockstar is 'seeking perfection'",
                    "Goal: the biggest entertainment release in history",
                    "Every delay raises the cost of development",
                    "Investors watched every statement"]),
     "Take-Two's chief executive made no secret of the ambition. He told Variety that Rockstar was trying to release the most extraordinary title anyone had ever seen in the history of entertainment, "
     "and that this was a tall order. He thanked Rockstar for constantly seeking perfection. But every extra month also meant higher development costs, "
     "and investors watched every word for signs of yet another delay.")
beat(3, dict(k="facts", h="The domino effect",
             items=["Publishers moved big releases to avoid GTA 6",
                    "May 2026 was almost empty of major launches",
                    "Then the new November date forced another shuffle",
                    "One indie publisher joked it would launch the same day"]),
     "For the rest of the industry, every delay caused chaos. Bloomberg reported that publishers had quietly moved their own big releases to avoid launching anywhere near Grand Theft Auto. "
     "PC Gamer noted that May twenty twenty-six had become almost empty of major games, because everyone had fled Rockstar's orbit. When the date moved again, "
     "the whole holiday season had to be reorganized. The indie publisher Devolver Digital turned it into a running joke, repeatedly promising to release a game on the very same day.")
beat(3, dict(k="facts", h="Winners of the delay",
             items=["Big 2025 releases got a clearer field",
                    "Bloomberg named titles like Battlefield and Ghost of Yotei",
                    "Some studios hoped for a delay to buy more time",
                    "Others were trapped near the new date"]),
     "Some games actually benefited. Bloomberg's Jason Schreier reported that the first delay was good news for several big releases in twenty twenty-five, including the new Battlefield and Ghost of Yotei, "
     "which no longer had to compete with Rockstar that year. Some developers even hoped for further delays, so that they could push their own unfinished games into twenty twenty-seven. "
     "Others, who had already moved away from the old date, suddenly found themselves close to the new one.")
beat(3, dict(k="quote", q="Expect to see many games … swerve to avoid the 2027 awards season.",
             who="Palworld's community manager", where="November 6, 2025"),
     "There was even a side effect on awards. A launch on the nineteenth of November meant the game would fall outside the nomination window of many twenty twenty-six awards. "
     "A community manager of the game Palworld predicted that other big games would now try to avoid competing with it in twenty twenty-seven instead.")

# ---------------- CH4 WORKERS ----------------
beat(4, dict(k="chapter", n="04", title="The Workers"),
     "Chapter four. The workers. Behind every record-breaking game are thousands of people. In the final year before launch, some of them ended up in a courtroom.")
beat(4, dict(k="big", big="34", cap="Rockstar employees fired on October 30, 2025 · 31 in the UK, 3 in Canada"),
     "On the thirtieth of October, twenty twenty-five, Rockstar fired thirty-four employees, thirty-one in the United Kingdom and three in Canada. "
     "Most worked at Rockstar North in Edinburgh, the studio that leads development of the series. According to their union, office staff were escorted out of the building, "
     "and remote workers lost access to company systems within hours.")
beat(4, dict(k="split", left=("The union says", ["Workers fired for union activity", "Messages were in a private union chat", "'Union busting'"]),
              right=("Rockstar says", ["Fired for 'gross misconduct'", "Leaked confidential information", "Rejects the claims"])),
     "The Independent Workers' Union of Great Britain called it the most ruthless act of union busting in the history of the UK games industry. "
     "It says the workers only discussed company policies in a private, legally protected union chat on Discord. Rockstar and Take-Two say the opposite: "
     "that the employees were fired for gross misconduct, because they shared and discussed confidential information in a public forum. "
     "Both sides have stuck firmly to their versions.")
beat(4, dict(k="facts", h="Inside the tribunal",
             items=["Hearing in Glasgow from September 10, 2026",
                    "23 of the fired workers take part",
                    "A worker says staff were put on a 'watch list'",
                    "Rockstar: 'We reject the claims'"]),
     "At the tribunal, twenty-three of the fired workers took part, represented by the union. One former employee told the tribunal that staff had been placed on a watch list "
     "after signing a petition about remote working. The union also claimed that one worker had to return to Australia after his work visa was withdrawn. "
     "Rockstar told the tribunal it rejected the claims and would defend itself vigorously.")
beat(4, dict(k="timeline", h="The legal battle",
             pts=[("Jan 2026", "Interim relief denied"), ("May 2026", "Workers launch public union"),
                  ("Jun 2026", "Blacklisting claims allowed"), ("Sep 10, 2026", "Glasgow tribunal begins"),
                  ("Nov 18, 2026", "Closing arguments")]),
     "The case went to an employment tribunal in Scotland. In January twenty twenty-six, a judge refused the workers' request for interim pay, saying the tribunal could not yet conclude "
     "that union membership was likely the main reason for their dismissal. In June, however, another ruling allowed the workers to bring blacklisting claims to the full trial. "
     "The trial began in Glasgow in September, and closing arguments were heard on the eighteenth of November, just one day before the game's release. The judge is still to rule.")
beat(4, dict(k="facts", h="A union goes public",
             items=["May 28, 2026: the Rockstar Game Workers Union goes public",
                    "Affiliated with the IWGB",
                    "Union says it passed the 10% membership threshold",
                    "Protests outside Rockstar offices in the UK"]),
     "The firings did not stop the organizing. On the twenty-eighth of May, twenty twenty-six, the Rockstar Game Workers Union went public, affiliated with the IWGB. "
     "The union says it had already passed the ten percent membership threshold that matters under UK law for seeking recognition. "
     "Former employees and supporters repeatedly protested outside Rockstar's offices, including on the day the second delay was announced.")
beat(4, dict(k="facts", h="A longer story about working conditions",
             items=["Reports of extreme crunch during Red Dead Redemption 2",
                    "Rockstar said in later years it had changed its culture",
                    "More than 200 Rockstar staff signed letters of support",
                    "A UK MP and unions like SAG-AFTRA spoke out"]),
     "The case revived an older debate. During the development of Red Dead Redemption 2, there were widely reported accounts of extreme overtime, known in the industry as crunch, "
     "and in later years reports suggested Rockstar had become less demanding. In this case, more than two hundred Rockstar employees signed letters supporting their fired colleagues, "
     "and the actors' union SAG-AFTRA publicly backed them. For many in the industry, the question was simple: can the most profitable game ever made also be a fair place to work?")

# ---------------- CH5 $80 ----------------
beat(5, dict(k="chapter", n="05", title="The $80 Question"),
     "Chapter five. The eighty dollar question. Long before launch, the game was already changing what players pay for games.")
beat(5, dict(k="three", cols=[("GTA V · 2013", TEAL, "$60 standard price at launch"),
                              ("GTA 6 · 2026", PINK, "$79.99 standard edition"),
                              ("ULTIMATE", (250, 204, 21), "$99.99 edition")]),
     "Grand Theft Auto Five cost sixty dollars when it launched in twenty thirteen. Grand Theft Auto Six costs seventy-nine dollars ninety-nine for the standard edition in the United States, "
     "and ninety-nine dollars ninety-nine for the Ultimate edition. According to Take-Two's chief executive, more pre-order customers were choosing the more expensive version than the standard one.")
beat(5, dict(k="facts", h="Why it matters beyond one game",
             items=["Analysts: a new price benchmark for big games",
                    "Bank of America argued $80 could help others raise prices",
                    "Each extra $10 means hundreds of millions in revenue",
                    "Console prices have also risen"]),
     "Analysts saw the price as a signal for the whole industry. Bank of America's analyst argued that eighty dollars would help convince other companies to raise their prices too. "
     "With tens of millions of copies expected to sell in the first year, every additional ten dollars means hundreds of millions in extra revenue. "
     "At the same time, consoles themselves have become more expensive in recent years, and an analyst at Circana warned that many returning players would be shocked by what it now costs to get started.")
beat(5, dict(k="facts", h="Wall Street's bet",
             items=["Take-Two forecast: $8.0-8.2 billion net bookings this fiscal year",
                    "Up from $6.72 billion the year before",
                    "Still below the $9.13 billion analysts expected at first",
                    "Shares rebounded from $183 to $227 in November"]),
     "For Take-Two, the stakes could hardly be higher. The company forecast net bookings of eight to eight point two billion dollars for its current financial year, up from six point seven two billion the year before, "
     "almost entirely because of one game. Even that forecast initially came in below what analysts had hoped for. In the weeks before launch, Take-Two's share price swung sharply, "
     "falling to around one hundred eighty-three dollars before rebounding to about two hundred twenty-seven in November, as analysts raised their price targets.")
beat(5, dict(k="split", left=("Supporters argue", ["Costs of big games have exploded", "Prices lagged inflation for years", "Hundreds of hours of content"]),
              right=("Critics argue", ["Gaming gets less affordable", "Pressure on players with less money", "Other publishers will follow"])),
     "Supporters of higher prices argue that big games now cost far more to make than a decade ago, while prices barely moved for years, and that a game with hundreds of hours of content "
     "is still cheap entertainment per hour. Critics answer that gaming is becoming a more expensive hobby, especially for young players and families, "
     "and that once the most popular game sets a higher price, others will follow.")

# ---------------- CH6 LAUNCH ----------------
beat(6, dict(k="chapter", n="06", title="Launch Day"),
     "Chapter six. Launch day. After more than a decade of waiting, the moment finally came.")
beat(6, dict(k="big", big="99", cap="Metacritic score · tied with the all-time record"),
     "Reviews went live on the eighteenth of November. The game received a Metacritic score of ninety-nine, tying the all-time record held since nineteen ninety-eight by The Legend of Zelda: Ocarina of Time. "
     "Many major outlets gave it a perfect score, and critics widely called it Rockstar's best game yet. It also led the nominations for The Game Awards with a record eight.")
beat(6, dict(k="facts", h="The launch in numbers",
             items=["$3.79 billion in day-one retail sales (Take-Two)",
                    "32.5 million copies sold before release, a record",
                    "About 3 in 4 copies on PS5 (Sensor Tower)",
                    "More than half of PS5 and Xbox players played it on day one (Circana)"]),
     "The commercial numbers were just as extreme. Take-Two said the game sold thirty-two and a half million copies before release, a record across all platforms, "
     "and generated three point seven nine billion dollars in retail sales on launch day. According to Sensor Tower, about three out of every four copies were sold on PlayStation 5. "
     "And according to Circana, more than half of all PlayStation 5 and Xbox players engaged with the game on release day.")
beat(6, dict(k="facts", h="A global event",
             items=["Launch rolled out at midnight local time, New Zealand first",
                    "Times Square in New York taken over by the game",
                    "Pre-order revenue alone passed $2 billion (Sensor Tower)",
                    "PS5 players averaged 513 minutes on day one (Circana)"]),
     "The launch itself felt more like a global holiday than a product release. The game unlocked at midnight local time, starting in New Zealand. In New York, it took over Times Square. "
     "According to Sensor Tower, pre-order revenue alone had already passed two billion dollars. And according to Circana, PlayStation 5 players who started the game on launch day "
     "played for an average of five hundred thirteen minutes. That is more than eight and a half hours, in a single day.")
beat(6, dict(k="three", cols=[("BIGGEST FILM OPENING", (45, 212, 191), "Avengers: Endgame, 2019: about $1.2 billion worldwide in its first 5 days"),
                               ("GTA V · 2013", (250, 204, 21), "$1 billion in 3 days"),
                               ("GTA 6 · 2026", (244, 114, 182), "$3.79 billion in 1 day (retail sales)")]),
     "To put that in perspective: the biggest film opening in history, Avengers Endgame in twenty nineteen, took about one point two billion dollars worldwide in its first five days. "
     "Grand Theft Auto Five needed three days to reach one billion. Grand Theft Auto Six reported three times that amount in a single day. "
     "The comparison is not perfect, because a game costs far more than a cinema ticket. But it shows how far video games have moved to the center of global entertainment.")
beat(6, dict(k="facts", h="Not everyone is happy", warn=True,
             items=["Launch-day clips of bugs and glitches",
                    "Complaints about 30 frames per second on consoles",
                    "Metacritic user score far below critics",
                    "Signs of coordinated 'review bombing'"]),
     "But the launch was not flawless. Players shared clips of characters falling through the map and vehicles behaving strangely, and some compared it to the troubled launch of Cyberpunk 2077. "
     "Many complained that the game runs at thirty frames per second on consoles, even on the more powerful PlayStation 5 Pro. On Metacritic, user scores dropped far below the critics' score, "
     "although the site had already removed fake ratings submitted before launch, a sign of coordinated review bombing.")
beat(6, dict(k="facts", h="The scale of the game",
             items=["Main story: around 80 hours, according to early reports",
                    "Available on PS5 and Xbox Series X|S only",
                    "No PC version announced",
                    "Download-only content even in the box"]),
     "The game itself is enormous. Early reports suggested it takes around eighty hours to finish the story. It launched only on PlayStation 5 and Xbox Series X and S, "
     "with no PC version announced, following Rockstar's tradition of releasing on consoles first. Even the boxed version in stores contains only a download code.")
beat(6, dict(k="facts", h="Important: what $3.79 billion means",
             items=["It is retail sales, not profit",
                    "It is not Take-Two's reported 'net bookings'",
                    "Development and marketing costs are not public",
                    "Official earnings come later"]),
     "One important detail about that headline number. Three point seven nine billion dollars is a figure for retail sales, what customers paid. It is not profit, "
     "and it is not the same as the revenue Take-Two will report to investors, after platform fees, retailers and costs. The game's development and marketing budget has never been officially disclosed. "
     "The full financial picture will only become clear in the company's next earnings reports.")

# ---------------- CH7 ECONOMY ----------------
beat(7, dict(k="chapter", n="07", title="The Economy"),
     "Chapter seven. The economy. A video game is supposed to be an escape from the real world. This one also moved it.")
beat(7, dict(k="big", big="$62.8 billion", cap="projected US video game spending in 2026 · a new record (Circana)"),
     "Circana projected that spending on video games in the United States would rise to a record sixty-two point eight billion dollars in twenty twenty-six, and named Grand Theft Auto Six as a key driver. "
     "Before launch, its surveys found that twenty-nine percent of American console and PC gamers planned to buy it, the highest purchase intent the firm had ever recorded for any game.")
beat(7, dict(k="facts", h="Consoles and accessories",
             items=["UK retailer Currys: PS5 unit sales up 149% (May-Nov)",
                    "US: PS5 sales up 22% in September (Circana)",
                    "But analysts: Wolverine drove most of that jump",
                    "Xbox: 'no noticeable positive impact'"]),
     "The effect spread to hardware. The British retailer Currys reported a one hundred forty-nine percent jump in PlayStation 5 sales over the months before launch. "
     "In the United States, PlayStation 5 sales rose twenty-two percent in September. But the picture is more complicated than the headlines: Circana's analyst estimated "
     "that most of that jump was driven by another game, Marvel's Wolverine, and said the reveal had no noticeable positive impact on Xbox sales at all.")
beat(7, dict(k="facts", h="Sony's quiet win",
             items=["Sony told investors GTA 6 could drive PS5 purchases",
                    "Nearly 100 million PS5 consoles already in use",
                    "Marketing: 'plays best on PS5'",
                    "About 3 in 4 launch copies sold on PS5"]),
     "One company had particular reason to celebrate: Sony. The game was marketed as playing best on PlayStation 5, and Sony told investors it could encourage people "
     "to buy a PlayStation 5 or upgrade their console, with nearly one hundred million already in use. The early figures suggest it worked: about three quarters of launch sales were on PlayStation.")
beat(7, dict(k="facts", h="The 'GTA flu'",
             items=["BambooHR: ~18% of surveyed salaried workers planned the day off",
                    "Logitech gave all 7,000 employees the day off",
                    "Estimate: up to $1 billion in lost US productivity",
                    "HR data: the spike was real, but often oversold"], warn=True),
     "Then there was the so-called GTA flu. A survey by the HR company BambooHR found that just under one in five salaried workers planned to take launch day off. "
     "The accessories maker Logitech simply gave all seven thousand of its employees the day off. One widely shared estimate claimed the launch could cost American businesses a billion dollars in lost productivity. "
     "But other data told a calmer story. In Australia, launch-day leave bookings among men aged eighteen to forty-four rose eighty-one percent, yet just under one percent of that group actually had the day off. "
     "As one HR publication put it, the leave spike was real, but the GTA flu was oversold.")

# ---------------- CH8 SATIRE ----------------
beat(7, dict(k="facts", h="Britain's numbers",
             items=["One estimate: 2.56 million UK workers off on launch day",
                    "Another survey: only 2% planned to call in sick",
                    "75% planned no changes at all",
                    "BrightHR: GTA named in 4.6% of launch-day leave requests"]),
     "In Britain, the numbers varied wildly depending on who you asked. One survey for a comparison website projected that more than two and a half million UK workers could take the day off. "
     "Another survey, carried out through YouGov, found that only two percent planned to call in sick, and three quarters planned no changes at all. "
     "And the HR firm BrightHR found that the game was mentioned in about four point six percent of leave requests for launch day in its UK data. "
     "The lesson: the GTA flu made great headlines, but the real effect was much smaller.")
beat(8, dict(k="chapter", n="08", title="Satire & Culture War"),
     "Chapter eight. Satire and culture war. Grand Theft Auto has always held up a distorted mirror to America. This time, many people did not like what they saw.")
beat(8, dict(k="usmap", hl={"Florida": PINK}, cap="The fictional state of Leonida · based on Florida"),
     "The game is set in Leonida, a fictional version of Florida, and in Vice City, a parody of Miami. Like earlier games in the series, it satirizes American culture: "
     "social media, consumerism, crime, politics and the media. According to HuffPost, much of that satire this time targets conservative politics and culture.")
beat(8, dict(k="facts", h="A tradition of satire",
             items=["2002: Vice City parodied 1980s Miami",
                    "2013: GTA V mocked Los Angeles, tech and celebrity culture",
                    "2026: Leonida targets social media and modern Florida",
                    "Fictional brands, radio shows and politicians"]),
     "Satire is nothing new for the series. Grand Theft Auto Vice City in two thousand two was a parody of nineteen eighties Miami, inspired by crime films and television. "
     "Grand Theft Auto Five mocked Los Angeles, the tech industry and celebrity culture. Each game is filled with fictional brands, radio shows, adverts and politicians that exaggerate the real thing. "
     "The new game brings this approach to the age of social media, viral videos and the internet's endless fascination with Florida.")
beat(8, dict(k="facts", h="New directions",
             items=["Two protagonists: Lucia Caminos and Jason Duval",
                    "Lucia: the first female lead of the modern series",
                    "Rockstar: 'a story of two lovers on the run'",
                    "Some classic features removed or changed"]),
     "The game also changes some old traditions. It follows two protagonists, Lucia Caminos and Jason Duval, and Lucia is the first female lead character in the modern series. "
     "Rockstar describes the story as one of two lovers on the run. Reports also say some of the series' notorious features, such as the ability to pay for sexual services, were removed, "
     "and that new mechanics reward empathy and consequences for some actions.")
beat(8, dict(k="facts", h="The review bomb in numbers",
             items=["Fake user ratings appeared before launch",
                    "User score dropped as low as 3.7 out of 10",
                    "Later recovered to around 5",
                    "Critics: 99 out of 100"], warn=True),
     "The gap between critics and players was dramatic. Before the game was even released, users noticed suspicious ratings on Metacritic, which the site removed. "
     "After launch, the user score reportedly fell as low as three point seven out of ten, before recovering to around five, while the critics' score stayed at ninety-nine. "
     "It is hard to separate genuine disappointment, about performance or design, from coordinated campaigns against the game's content.")
beat(8, dict(k="split", left=("Some players say", ["'GTA is betraying its roots'", "Too many everyday tasks: 'Grand Theft Errands'", "Accuse Rockstar of going 'woke'"]),
              right=("Others say", ["Satire has always been GTA's core", "Better portrayal of women in games", "A sign the medium is growing up"])),
     "These changes triggered a culture war online. Some players accused Rockstar of going woke and betraying the series' roots, and mocked the many everyday tasks as Grand Theft Errands. "
     "Part of the Metacritic review bombing appears linked to this backlash. Others argued that sharp satire has always been at the heart of the series, "
     "and welcomed what they see as a more mature approach, including a better portrayal of women in games.")

# ---------------- CH9 VIOLENCE ----------------
beat(9, dict(k="chapter", n="09", title="The Violence Debate"),
     "Chapter nine. The violence debate. No discussion of Grand Theft Auto is complete without the oldest question of all: what does a violent game do to the people who play it?")
beat(9, dict(k="facts", h="The criticism returns",
             items=["Critics have targeted GTA for decades",
                    "2026: US Congressman Tim Burchett calls it a 'how-to guide' for crime",
                    "Concerns: children playing an adult-rated game",
                    "The series has always carried adult age ratings"]),
     "For decades, politicians and campaigners have blamed the series for encouraging crime. With the new game, the criticism returned. "
     "Tennessee Congressman Tim Burchett described it as a virtual how-to guide for committing crimes, and argued that violent games desensitize children. "
     "The series has always carried adult age ratings, but many critics worry that children will play it anyway.")
beat(9, dict(k="facts", h="Decades of controversy",
             items=["2005: the 'Hot Coffee' scandal over hidden sexual content",
                    "GTA San Andreas briefly re-rated 'Adults Only'",
                    "Lawsuits and campaigns by activist Jack Thompson",
                    "Repeated calls for bans after real-world crimes"]),
     "The series has a long history of controversy. In two thousand five, players discovered hidden sexual content in Grand Theft Auto San Andreas, known as the Hot Coffee scandal. "
     "The game was briefly re-rated Adults Only in the United States and pulled from many shops. For years, the American lawyer and activist Jack Thompson campaigned against the series and filed lawsuits, "
     "which ultimately failed. And after real-world crimes, politicians in several countries have repeatedly called for violent games to be restricted or banned.")
beat(9, dict(k="timeline", h="What the research says",
             pts=[("2015", "APA: link to aggression, not to criminal violence"), ("2018", "German study: 2 months of GTA V, no rise in aggression"),
                  ("2020", "APA: insufficient evidence of a causal link to violence"), ("2020", "Meta-analysis: link to aggression 'dubious'"),
                  ("Today", "Debate continues")]),
     "So what does the science say? In twenty fifteen, the American Psychological Association found a link between violent games and aggressive thoughts and behavior, "
     "but insufficient evidence linking them to criminal violence. In twenty twenty, it went further, stating that there is insufficient scientific evidence to support a causal link between violent games and violent behavior. "
     "A German study in twenty eighteen had people play Grand Theft Auto Five for two months, and found no significant increase in aggression.")
beat(9, dict(k="quote", q="The research has not demonstrated that there is cause for concern.",
             who="Andrew Przybylski", where="Oxford researcher, quoted by The Debrief"),
     "Some researchers are even more direct. The Oxford researcher Andrew Przybylski has argued that, despite all the interest from parents and policymakers, "
     "the research has not demonstrated that there is cause for concern. Others continue to argue that the effects on aggression are real, even if small, "
     "and that the debate should focus less on crime and more on how much and what young people play.")
beat(9, dict(k="split", left=("Researchers broadly agree", ["No proven link to real-world violence", "Violence has complex causes", "Age ratings and parents matter"]),
              right=("Still debated", ["Short-term effects on aggression", "Effects on young children", "Desensitization over time"])),
     "Researchers broadly agree that there is no proven link between violent games and real-world violent crime, and that violence has complex causes. "
     "But there is still debate about smaller, short-term effects on aggressive thoughts and feelings, and about the effects on young children. "
     "Most experts agree on one practical point: age ratings and parents matter.")

# ---------------- CH10 WHAT IT MEANS ----------------
beat(10, dict(k="chapter", n="10", title="What It Means"),
     "Chapter ten. What it all means. So, what are the real consequences of this virtual world?")
beat(10, dict(k="three", cols=[("CULTURE", PINK, "Games are now the biggest entertainment launches on Earth"),
                               ("BUSINESS", TEAL, "One title can move prices, stock markets and release calendars"),
                               ("PEOPLE", (250, 204, 21), "Workers, players and parents all feel the impact")]),
     "First, culture. A video game has now launched bigger than any film or album in history, and was promoted through Netflix like a television event. "
     "Second, business. One single title moved stock prices, release calendars across the industry, and the price of games for everyone. "
     "And third, people: the developers who built it, the players who waited thirteen years, and the parents and politicians still arguing about what it means.")
beat(10, dict(k="facts", h="The attention economy",
             items=["8.5 hours average play time on day one (PS5, Circana)",
                    "Every hour played is an hour not spent elsewhere",
                    "Streaming, films and other games compete for the same time",
                    "Online modes are designed to keep players for years"]),
     "There is also a quieter consequence. Entertainment today is a competition for time. When millions of people spend eight and a half hours in one game on a single day, "
     "those are hours not spent on streaming, films, social media or other games. That is why the whole industry reorganized its calendar around this launch. "
     "And if a new online mode follows, as it did for Five, this one game could compete for people's free time for many years.")
beat(10, dict(k="split", left=("Who gained", ["Take-Two and its shareholders", "Sony and retailers", "Millions of players"]),
              right=("Who paid a price", ["Fired workers, awaiting a ruling", "Players facing higher prices", "Smaller games pushed aside"])),
     "There were clear winners: Take-Two and its shareholders, Sony and retailers, and the millions of players who finally got the game they had waited for. "
     "But there were also people who paid a price. The fired workers, still waiting for a ruling. Players facing higher prices for games and consoles. "
     "And smaller games that had to move out of the way, simply because one giant was arriving.")
beat(10, dict(k="timeline", h="What to watch next",
             pts=[("Soon", "Tribunal ruling on the fired workers"), ("Dec 10", "The Game Awards"),
                  ("2027", "Take-Two earnings reports"), ("Unknown", "PC version"), ("Unknown", "New online mode")]),
     "Several questions remain open. The tribunal in Glasgow still has to decide whether the fired workers were treated unlawfully. The Game Awards take place on the tenth of December. "
     "Take-Two's next earnings reports will reveal how much the game really earns. And Rockstar has not yet announced a PC version, or details of a new online mode, "
     "which could keep this virtual world running, and earning, for another decade.")

# ---------------- CH11 FACT CHECK ----------------
beat(11, dict(k="table", h="Fact check: where things stand", rows=[
        ("Launch date", "Nov 19, 2026 · PS5 & Xbox Series X|S", "ok"),
        ("Day-one sales", "$3.79B retail (Take-Two estimate)", "ok"),
        ("Pre-release copies", "32.5 million (Take-Two)", "ok"),
        ("Metacritic", "99 critics · users far lower", "ok"),
        ("Fired workers", "Tribunal ruling pending", "warn"),
        ("Profit & net bookings", "Not yet reported", "warn"),
        ("PC version", "Not announced", "warn")]),
     "Here is where things stand. The game launched on the nineteenth of November on PlayStation 5 and Xbox Series. Take-Two reports three point seven nine billion dollars in day-one retail sales "
     "and thirty-two and a half million copies sold before release. Critics gave it ninety-nine on Metacritic, while user scores are far lower. "
     "The tribunal ruling on the fired workers is still pending, profits have not been reported, and a PC version has not been announced.")
beat(11, dict(k="cover", title="A VIRTUAL WORLD", sub="with very real consequences"),
     "Grand Theft Auto has always been a fake world built to comment on the real one. Thirteen years after the last game, the real world has started commenting back: "
     "in courtrooms, on stock markets, in HR departments and in parliaments. Whatever you think of it, one thing is clear. This was never just a game.")
beat(11, dict(k="sources"),
     "This documentary is based on reporting from Take-Two Interactive, Rockstar Games, Bloomberg, Forbes, Deadline, Variety, IGN, PC Gamer, GamesRadar, Game Developer, Sky News, "
     "Circana, Sensor Tower, HuffPost, the American Psychological Association and others. No footage or artwork from the game was used. Thanks for watching.")

SOURCES = [
    "Take-Two Interactive · press release on GTA VI launch sales (Nov 20, 2026); quarterly reports",
    "Forbes, Deadline, Vice · GTA VI day-one sales coverage (Nov 2026)",
    "Metacritic coverage: Dexerto, Beebom, MacObserver, Fextralife (Nov 2026)",
    "TechRadar, VGC, Tweaktown · trailer view records (2023, 2025)",
    "BBC/TechRadar, PC Gamer · 2022 leak and court ruling",
    "Variety, VGC, PC Gamer, Kotaku · delays and industry impact (2025)",
    "Bloomberg, PC Gamer, Game Developer, Sky News, Edinburgh News · Rockstar firings & tribunal",
    "GameSpot, XTB, Investing.com · $80 pricing and Take-Two outlook",
    "Circana (Mat Piscatella), Anadolu, Beebom · console and spending data",
    "BambooHR/Money, SlashGear, HCAMag, IBTimes · time-off data",
    "HuffPost, Gazeta Express, Just the News, GamingHQ · culture-war reactions",
    "APA (2015, 2020), APS, The Debrief · violent games research",
    "Map data: US Census via us-atlas (public domain)",
]

TTS_FIX = {
    "Lapsus": "Lap-sus", "Leonida": "Lee-oh-nee-da", "Lucia": "Loo-see-ah", "Caminos": "Ka-mee-nos", "Duval": "Doo-vahl",
    "Zelnick": "Zel-nick", "Take-Two": "Take Two", "Devolver": "Dee-volver", "Burchett": "Bur-chet", "Currys": "Curries",
    "Circana": "Sir-kah-na", "BambooHR": "Bamboo H R", "Metacritic": "Meta-critic", "Ocarina": "Oca-reena", "SAG-AFTRA": "sag aftra",
    "Glasgow": "Glaz-go", "Edinburgh": "Edin-burra", "Palworld": "Pal-world", "Logitech": "Lodge-ee-tech", "Rockstar": "Rock-star",
}
