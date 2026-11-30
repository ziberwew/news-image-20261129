#!/usr/bin/env python3
"""News data for news-image-20261129 — Sunday 29 November 2026.
Transcribed from news-research.md (research only, 50 stories verified
30 Nov 2026 WIB from Reuters/AP/BBC/AFP/Al Jazeera/RFE/RL/ICC/FIA/USGS/
CENTCOM/MSF; no x.com sources). This file selects 46 stories for the
render: 3 leads + 12 grid + 31 index (dropped I8 date-boundary, I22/I34/I35
headline-only). Lead 2 headline follows the research: the Hormuz mine
claim is IRGC's claim, hedged UNVERIFIED; the confirmed core is the
Pakistan troop deployment + CENTCOM sea-drone strike.
"""
EDITION = "Sunday, 29 November 2026"
TITLE = "THE SUNDAY LEDGER"
SUBTITLE = "The world in one day — 46 dated stories, 12 regions"

LEADS = [
    {
        "n": "1",
        "kicker": "SPAIN DECIDES  ·  EUROPE",
        "headline": "Spain's right wins; far right set for power",
        "deck": "The People's Party takes 132 seats and, with Vox's 52, holds 184 of 350 — an absolute majority. Pedro Sánchez concedes after eight years as prime minister.",
        "body": "Vox surged to 52 seats (+19), its best result ever, and is poised to enter national government for the first time since Franco. Turnout was 79.5%, the highest since 1982.",
        "why": "Biggest democratic shift in Europe in years: an 8-year government ends and the far right enters power.",
        "numbers": [("PP", "132"), ("PSOE", "116"), ("VOX", "52"), ("MAJORITY", "176")],
        "source": "AP / Reuters · 29–30 Nov 2026",
        "tag": "CONFIRMED",
        "scene": "spain",
    },
    {
        "n": "2",
        "kicker": "THE GULF  ·  MIDDLE EAST",
        "headline": "Gulf on edge as Iran claims mines hit tankers",
        "deck": "Pakistan sends troops to Saudi Arabia under its defence pact as Houthi attacks on Saudi targets escalate. The US says it destroyed an Iranian sea drone in Hormuz.",
        "body": "Iran's IRGC claims a third tanker hit a naval mine near the Strait of Hormuz — UNVERIFIED: no independent confirmation. The Saudi-led coalition says it intercepted three Houthi missiles and a drone.",
        "why": "Confirmed state-level escalation with energy-market impact: Brent settled $96.19 (+4.4% on the week).",
        "numbers": [("BRENT", "$96.19"), ("HORMUZ TRANSITS", "−65%"), ("HOUTHI TARGETS HIT", "16–19")],
        "source": "AP / Reuters / BBC / Al Jazeera / CENTCOM · 29 Nov 2026",
        "tag": "CONFIRMED*",
        "scene": "gulf",
    },
    {
        "n": "3",
        "kicker": "UKRAINE  ·  EUROPE",
        "headline": "Record drone war as Zelenskyy offers a freeze",
        "deck": "Moscow claims 1,017 Ukrainian drones downed overnight — the second straight night above 1,000. Kyiv says 7 were killed in Nizhyn and 1 in Kyiv.",
        "body": "President Zelenskyy told Al Jazeera Ukraine is ready to halt fighting along the current line and move to diplomacy, calling it a 'very big compromise'. President Trump called that willingness 'progress'.",
        "why": "The war's largest drone nights on the same day as a concrete diplomatic opening.",
        "numbers": [("DRONES CLAIMED DOWNED", "1,017"), ("RUSSIAN DRONES INTERCEPTED", "101/140"), ("KILLED IN NIZHYN", "7")],
        "source": "AP / Reuters / RFE/RL / Al Jazeera · 29 Nov 2026",
        "tag": "CONFIRMED",
        "scene": "ukraine",
    },
]

GRID = [
    ("G1", "MYANMAR", "Myanmar airstrikes kill more than 70",
     "Strikes hit a wedding in Shan/Kayah, wards in Mrauk-U and a school-monastery in Magway. Toll from opposition groups and rescuers; Reuters could not verify it.", "AP / Reuters", "REPORTED"),
    ("G2", "ISRAEL", "Unity government talks collapse in Israel",
     "A two-hour Netanyahu–Eisenkot meeting in Tel Aviv ends with no deal and no further meetings planned. Eisenkot must form a government by 6 Dec.", "AP / Reuters", "CONFIRMED"),
    ("G3", "GAZA", "Strike kills two MSF clinic staff in Gaza",
     "An Israeli drone hit a clearly marked MSF clinic in Gaza City, killing two watchmen. MSF says its Gaza staff death toll is now 17 since Oct 2023.", "MSF / AP", "CONFIRMED"),
    ("G4", "AFGHANISTAN", "Blast beside Afghan school kills 10",
     "A blast at a primary and middle school in Kunar kills 10 — most of them children — and wounds 110. Officials blame a mining explosives depot.", "AP / BBC", "CONFIRMED"),
    ("G5", "TAIWAN", "KMT holds Taipei as DPP doubles its haul",
     "Chiang Wan-an is re-elected Taipei mayor with 53.7%. The DPP wins 10 of 22 mayoral races, up from 5 in 2022, including KMT stronghold Taichung.", "BBC / AP", "CONFIRMED"),
    ("G6", "GEORGIA", "Tens of thousands rally in Tbilisi",
     "Two years after the EU accession freeze, crowds demand the process resume, fresh elections and the release of jailed protesters. 150+ jailed, Amnesty says.", "RFE/RL / AFP", "CONFIRMED"),
    ("G7", "ALBANIA", "Albania protests turn violent again",
     "Student-led protests in Tirana turn violent for a second day on Independence Day. Police use tear gas and water cannon; dozens injured.", "Reuters / AP", "CONFIRMED"),
    ("G8", "GREECE", "About 2,000 migrants reach Crete in 48 hours",
     "Greece's 'most difficult' influx of the year, its migration minister says. Shelters overwhelmed; 40,000+ arrivals in Greece this year.", "BBC / Reuters", "CONFIRMED"),
    ("G9", "SWITZERLAND", "Swiss back easing arms export rules",
     "Voters approve easing arms exports, 54.3% in favour, to 36 Western partners even if at war. Exports to Ukraine remain prohibited.", "Reuters / AP / BBC", "CONFIRMED"),
    ("G10", "LOS ANGELES", "Magnitude 5.0 quake rattles Los Angeles",
     "A quake off Manhattan Beach shakes LA, shatters glass at LAX and flares the Torrance refinery. 100+ aftershocks follow; no serious injuries.", "AP / USGS", "CONFIRMED"),
    ("G11", "PERU & ECUADOR", "El Niño floods swamp Peru and Ecuador",
     "Record rains flood northern Peru and coastal Ecuador; 34 dead in Ecuador, 47,000 affected. Piura records 143 mm in 24 hours.", "AP / AFP", "CONFIRMED"),
    ("G12", "OPEC+", "OPEC+ fails to set 2027 oil quotas",
     "Ministers end the 29 Nov meeting without 2027 quotas after Iraq disputes the capacity review. Existing targets hold through Q1 2027.", "Reuters / AP", "CONFIRMED"),
]

INDEX = [
    ("I1", "PHILIPPINES", "Duterte's ICC trial opens Monday", "Faces three counts over 84 alleged murders; verdict unlikely before 2028.", "ICC / Reuters", "CONFIRMED"),
    ("I2", "OBITUARY", "Beach Boys co-founder Mike Love dies at 85", "Co-wrote 'Good Vibrations' and 'California Girls'; the band's only constant member since 1961.", "AP / AFP / BBC", "CONFIRMED"),
    ("I3", "SPORT", "Italy win fourth straight Davis Cup", "Musetti leads Italy past Spain 2–1 in Bologna; a record 17 straight ties won.", "Reuters / AP", "CONFIRMED"),
    ("I4", "SPORT", "Antonelli wins Qatar Grand Prix", "Wins by 31.5 seconds, his 10th of the season; Verstappen confirms runner-up.", "FIA / Formula1.com", "CONFIRMED"),
    ("I5", "SPORT", "France win first Nations Championship", "Beat South Africa 40–34 at Twickenham with a try after the siren.", "AFP / BBC", "CONFIRMED"),
    ("I6", "IRAN", "Iran's rial crosses 3 million to the dollar", "Record low on the free market amid war, sanctions and a US naval blockade; October inflation 88.7%.", "Reuters / AP", "CONFIRMED"),
    ("I7", "UNITED KINGDOM", "UK benefits department confirms cyberattack", "The DWP says the outage was a deliberate attack; no evidence personal data was compromised.", "AP / BBC", "CONFIRMED"),
    ("I9", "UNITED STATES", "Macy's 100th parade gets its do-over", "The centenary parade marches on Saturday after a storm forced the first-ever postponement.", "AP", "CONFIRMED"),
    ("I10", "HONDURAS", "Honduras bus crash kills 9, injures 28", "A bus plunges into a ravine in Comayagua after colliding with a pickup truck.", "Reuters", "CONFIRMED"),
    ("I11", "PAKISTAN", "Gunmen kill 11 coal miners in Balochistan", "Ambush on vehicles from the Chamalang mines; no group claims responsibility.", "AP / Reuters / AFP", "CONFIRMED"),
    ("I12", "INDONESIA", "Prabowo alleges ex-police chief treason plot", "President says Listyo Sigit Prabowo sought to remove and 'kill' him; no evidence presented.", "Reuters / AP", "CONFIRMED"),
    ("I13", "CHILE", "Chile arrests 14 French athletes at geoglyph", "Shinzo Run Club members held after footage at the protected Atacama Giant; sponsor apologises.", "BBC", "CONFIRMED"),
    ("I14", "SPAIN", "Capsized Ibiza tanker towed to Cartagena", "The Med Emre, carrying ~7,000 tonnes of diesel, is towed at 1–2 knots; tanks reported intact.", "Reuters / AFP", "CONFIRMED"),
    ("I15", "STRAIT OF HORMUZ", "US destroys Iranian sea drone in Hormuz", "CENTCOM: the IRGC vessel was to lay mines; shipping routes remain clear of mines.", "CENTCOM / Al Jazeera", "CONFIRMED"),
    ("I16", "CLIMATE", "COP31 ends without a deal", "Talks in Antalya run two days over; India calls a $50m adaptation pledge far too small.", "The Hindu / PTI · 27 Nov", "CONFIRMED"),
    ("I17", "MARKETS", "Wall Street's best week in over a year", "S&P 500 +5.6% for the week to 7,297.49; Nasdaq +6.68%; Dow +5.46% (Fri 27 Nov close).", "AP / Reuters · 27 Nov", "CONFIRMED"),
    ("I18", "ENERGY", "Brent crude $96.19, ends three-week slide", "Up 4.4% on the week on supply fears after Houthi strikes and claimed Hormuz mine hits.", "Reuters · 27 Nov", "CONFIRMED"),
    ("I19", "LEBANON", "Lebanon proposes UNIFIL stay on", "PM Salam: a proposal would keep peacekeepers' functions after the mandate ends 31 Dec.", "AP · 27 Nov", "CONFIRMED"),
    ("I20", "SPAIN", "Deadly Canary Islands crossings", "Survivors tell of the deadly Atlantic crossing as migrant deaths cloud Spain's election debate.", "BBC", "REPORTED"),
    ("I21", "JAPAN", "Japan's data-centre backlash", "Residents fight data centres built metres from homes as the AI boom meets local opposition.", "Reuters", "REPORTED"),
    ("I23", "AUSTRALIA", "Bondi Beach shooting hero honoured", "The hero of the Bondi Beach shooting is awarded Australia's top bravery honour.", "BBC", "REPORTED"),
    ("I24", "CANADA", "Top court upholds Quebec symbols ban", "Canada's Supreme Court largely upholds the ban on religious symbols for public servants.", "BBC", "REPORTED"),
    ("I25", "CULTURE", "'Hunger Games' tops Thanksgiving box office", "Leads the Thanksgiving box office while Disney's 'Hexed' starts slow.", "AP", "REPORTED"),
    ("I26", "SPORT", "Arsenal held by Manchester City", "Arsenal draw at home in the Premier League's big Sunday fixture; BBC: 'not at their best'.", "BBC Sport", "REPORTED"),
    ("I27", "UNITED STATES", "Flights delayed on busiest travel day", "TSA expects 3m+ screenings on Sunday; Saturday saw nearly 4,300 flight delays.", "AP / BBC", "CONFIRMED"),
    ("I28", "UNITED NATIONS", "UN warns famine risks rising", "The UN warns famine risks are rising as the number of hunger hotspots grows.", "Reuters · 27 Nov", "REPORTED"),
    ("I29", "SOUTH AFRICA", "South Africa fights to save ancient baobabs", "A last-ditch effort to save centuries-old baobab trees dug up for export.", "AP", "REPORTED"),
    ("I30", "KENYA", "Conservancy chief arrested over tusks", "A Kenyan conservancy chief executive is arrested over elephant tusks and lion skin.", "AP", "REPORTED"),
    ("I31", "NORTH KOREA", "North Korea's barbecue boom", "Expensive new barbecue restaurants point to cash from the war in Ukraine and cyber-crime.", "BBC", "REPORTED"),
    ("I32", "KAMCHATKA", "Magnitude 6.7 quake beneath Kamchatka", "Deep quake 62–83 km from Petropavlovsk-Kamchatsky; no damage, no tsunami threat. 13:15 UTC 28 Nov.", "USGS / Reuters", "CONFIRMED"),
    ("I33", "UNITED STATES", "US Air Force cloud platform breached", "Hackers breach the Air Force's flagship cloud platform; the full scope is unclear.", "Reuters · 28 Nov", "REPORTED"),
]

STAT_STRIP = [
    ("79.5%", "Spain election turnout — highest since 1982", "CONFIRMED"),
    ("132", "PP seats in Spain's 350-seat Congress", "CONFIRMED"),
    ("3,000,000", "Rials per US dollar — Iran's record low", "CONFIRMED"),
    ("70+", "Killed in Myanmar airstrikes, groups say", "REPORTED"),
    ("~2,000", "Migrants reach Crete by boat in 48 hours", "CONFIRMED"),
    ("5.0 / 100+", "LA quake magnitude / aftershocks", "CONFIRMED"),
]

REGIONS = ["IBERIA", "W. EUROPE", "E. EUROPE", "LEVANT", "GULF", "S. ASIA",
           "E. ASIA", "SE ASIA", "N. AMERICA", "LATAM", "AFRICA", "OCEANIA"]

TIMELINE = [
    ("06:29 UTC", "Mike Love's death confirmed (AP, 01:29 EST)"),
    ("09:20 UTC", "Dollar crosses 3 million rials in Tehran"),
    ("MORNING", "Netanyahu–Eisenkot unity talks collapse"),
    ("11:00 UTC", "Swiss referendum polls close; 54.3% vote Yes"),
    ("MIDDAY", "Pakistan announces troops for Saudi Arabia"),
    ("AFTERNOON", "CENTCOM destroys Iranian sea drone"),
    ("19:00 UTC", "Spanish polls close; PP wins, Sánchez concedes"),
    ("EVENING", "Trump calls Zelenskyy's ceasefire offer 'progress'"),
    ("NIGHT", "Davis Cup, Qatar GP and Nations Championship finals"),
]

COUNTS = {"stories": 46, "regions": 12, "leads": 3, "grid": 12, "index": 31}
