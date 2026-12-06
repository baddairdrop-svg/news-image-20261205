"""Locked story selection for Saturday 5 December 2026.

46 stories selected from a locked database of 58 verified
stories across 13 regions (190 candidates checked, 69 held
in DATE CHECK). Every figure below comes from the primary
or wire source named on the card, verified in research on
2026-12-06. Cumulative tolls keep cumulative wording.
"""

REGION_COUNTS = [
    ("E. EUROPE", 2), ("W. EUROPE", 2), ("N. EUROPE", 1),
    ("MID-EAST", 5), ("AFRICA", 4), ("N. AMERICA", 3),
    ("S. AMERICA", 1), ("S. ASIA", 2), ("E. ASIA", 1),
    ("SE ASIA", 2), ("OCEANIA", 1), ("GLOBAL", 2),
    ("SPACE", 2),
]

# Heroes 1-3, grid 4-15, ALSO 16-36.
STORIES = [
    dict(n=1, region="AFRICA", cat="ELECTION", loc="BANJUL, GAMBIA",
         head="Gambia votes; Barrow seeks 3rd term",
         body="About 1.15M voters drop marbles into drums to pick "
              "among 7 candidates. Polls 08:00-17:00 GMT, result "
              "expected Sunday night.",
         why="The result decides whether Barrow governs a third "
             "term or Gambia gets a new president after nine years.",
         src="AP - Reuters", status="CONFIRMED", scene="vote",
         lon=-16.6, lat=13.5),
    dict(n=2, region="E. EUROPE", cat="WAR & ENERGY", loc="KYIV, UKRAINE",
         head="Strikes kill 12; Kaniv dam targeted",
         body="Russian attacks overnight into Saturday killed at "
              "least 12. Kyiv says 25 cruise missiles were shot "
              "down and 123 drones mostly neutralised.",
         why="Strikes on dams and power sites raise the risk of "
             "winter blackouts far beyond the front line.",
         src="Reuters", status="REPORTED", scene="dam",
         lon=31.5, lat=49.8),
    dict(n=3, region="N. AMERICA", cat="JUSTICE", loc="FORT HOOD, USA",
         head="Fort Hood shooter executed",
         body="Nidal Hasan was pronounced dead 1:17 p.m. CST "
              "(19:17 UTC) before 55 victims and family members.",
         why="It ends a 65-year pause in US military executions "
             "and revives debate over the death penalty in uniform.",
         src="U.S. Army", status="OFFICIAL", scene="court",
         lon=-97.8, lat=31.1),
    dict(n=4, region="S. ASIA", cat="SECURITY", loc="REKO DIQ, PAKISTAN",
         head="Mine seized; 8 killed, hostages held",
         body="Militants stormed Barrick's camp overnight. Later "
              "toll: 8 killed, incl. 1 Australian.",
         why="The attack puts worker safety at one of Pakistan's "
             "largest mining projects under scrutiny.",
         src="Reuters - CNN", status="REPORTED", scene="mine",
         lon=62.1, lat=29.1),
    dict(n=5, region="MID-EAST", cat="DIPLOMACY", loc="DOHA, QATAR",
         head="Guterres: Israel seeks instability",
         body="At Doha Forum, the UN chief said Israel wants "
              "instability to avoid a Palestinian state.",
         why="His remarks frame the Doha talks on Gaza and "
             "regional de-escalation as his term nears its end.",
         src="Clash Report - AP", status="REPORTED", scene="forum",
         lon=51.5, lat=25.3),
    dict(n=6, region="MID-EAST", cat="DEFENCE", loc="FARASAN, SAUDI ARABIA",
         head="Houthi missile hits Farasan port pier",
         body="Saudi command: missile hit floating pier Saturday, "
              "limited damage, no casualties.",
         why="Strikes on Red Sea ports threaten shipping and "
             "energy infrastructure along Saudi Arabia's coast.",
         src="ISW - NewsCentral", status="CONFIRMED", scene="port",
         lon=41.9, lat=16.7),
    dict(n=7, region="MID-EAST", cat="POLITICS", loc="BEIRUT, LEBANON",
         head="Hezbollah chief vows more protests",
         body="Naim Qassem launched a campaign Saturday as Beirut "
              "roads were blocked a fifth day.",
         why="Five days of roadblocks signal a deepening "
             "standoff with the Lebanese state.",
         src="Reuters", status="CONFIRMED", scene="protest",
         lon=35.5, lat=33.9),
    dict(n=8, region="AFRICA", cat="SECURITY", loc="PLATEAU, NIGERIA",
         head="Plateau toll rises to 62 on Saturday",
         body="Barkin Ladi attacks began Thursday, spread Friday. "
              "Update: 58 residents, 4 security killed.",
         why="The rising toll underlines the recurring communal "
             "violence that has plagued Plateau State.",
         src="Reuters - ThisDay", status="REPORTED", scene="village",
         lon=8.9, lat=9.2),
    dict(n=9, region="SE ASIA", cat="MARITIME", loc="SOUTH CHINA SEA",
         head="China water-cannons Philippine vessel",
         body="Beijing said it used water cannon Saturday; Manila "
              "said its ship was closed to 80 yards.",
         why="Another escalation in the disputed South China "
             "Sea, claimed by both sides.",
         src="Reuters", status="REPORTED", scene="ship",
         lon=118.0, lat=20.5),
    dict(n=10, region="OCEANIA", cat="WEATHER", loc="SYDNEY, AUSTRALIA",
         head="Heatwave keeps bushfire risk high",
         body="Inland 40-42C Saturday, coast eased to 27-28C. "
              "Sydney's 40C peak was Friday.",
         why="Extreme heat raises health and bushfire risks "
             "across the southeast.",
         src="Reuters - BoM", status="OFFICIAL", scene="heat",
         lon=151.2, lat=-33.9),
    dict(n=11, region="S. ASIA", cat="ENVIRONMENT", loc="DELHI, INDIA",
         head="Delhi air 'very poor' for third day",
         body="AQI 314 Saturday 03:30 UTC. DTU read 407 'severe'; "
              "36 of 56 stations very poor.",
         why="Vehicles 22.9% of PM2.5 on Friday.",
         src="CPCB - BusinessLine", status="OFFICIAL", scene="smog",
         lon=77.2, lat=28.6),
    dict(n=12, region="GLOBAL", cat="ECONOMY", loc="TASHKENT",
         head="World Bank targets $100bn IDA22",
         body="IDA22 targets $100bn for 78 poorest nations, "
              "2028-2031, matching IDA21 record.",
         why="Donors gave $23.7bn to reach $100bn last time.",
         src="Reuters", status="OFFICIAL", scene="bank",
         lon=69.2, lat=41.3),
    dict(n=13, region="SPACE", cat="SPACE", loc="VANDENBERG, USA",
         head="SpaceX launches NROL-132 satellites",
         body="Falcon 9 lifted off 21:00 UTC Saturday, 21st flight, "
              "81st Vandenberg launch of 2026.",
         why="Booster aimed for drone-ship landing.",
         src="Spaceflight Now", status="CONFIRMED", scene="rocket",
         lon=-120.6, lat=34.6),
    dict(n=14, region="W. EUROPE", cat="SECURITY", loc="DOHA, QATAR",
         head="MI6 chief warns of AI peril",
         body="Metreweli warned in Doha of 'potentially "
              "catastrophic' AI risks, urged hotlines.",
         why="Her Russia toll figures are her claim.",
         src="Reuters", status="OFFICIAL", scene="chip",
         lon=53.5, lat=23.5),
    dict(n=15, region="W. EUROPE", cat="MIGRATION", loc="DOVER, UK",
         head="Two men die in Channel crossing",
         body="Kent Police: two men dead Saturday after a crossing. "
              "A girl, 11, died Friday.",
         why="303 arrived Friday in four boats.",
         src="Kent Police - Sky", status="OFFICIAL", scene="boat",
         lon=1.3, lat=51.1),
    dict(n=16, region="E. EUROPE", cat="AVIATION", loc="POLAND",
         head="Poland closes 2 airports in strike",
         body="Lublin and Rzeszow closed overnight 5 Dec to free "
              "airspace for military aviation as air defences "
              "deployed.",
         why="Preventive, officials said.",
         src="Polish Air Navigation", status="OFFICIAL", scene="plane"),
    dict(n=17, region="W. EUROPE", cat="POLITICS", loc="BRUSSELS, BELGIUM",
         head="Belgium PM calls coalition Monday",
         body="Bart De Wever set Monday 13:00 GMT talks to avert "
              "collapse, with 10bn euros of savings needed by "
              "31 December.",
         why="Deficit forecast 5.2% this year.",
         src="Reuters", status="OFFICIAL", scene="flag"),
    dict(n=18, region="W. EUROPE", cat="DIPLOMACY", loc="NARVA, ESTONIA",
         head="France halves Russian tourist visas",
         body="Paris will halve tourist visas in 2027 versus 2025 "
              "and tighten monitoring of Russian diplomats in "
              "Schengen.",
         why="Announced Saturday by FM Barrot.",
         src="AFP", status="OFFICIAL", scene="flag"),
    dict(n=19, region="W. EUROPE", cat="FOOTBALL", loc="WEMBLEY, UK",
         head="England, Ireland, Netherlands in",
         body="England beat Ukraine 3-0 (7-0 agg), Ireland beat "
              "Poland 2-0, Netherlands beat Slovenia 3-0 to "
              "reach the 2027 Women's World Cup.",
         why="England's seventh World Cup.",
         src="Reuters", status="CONFIRMED", scene="ball"),
    dict(n=20, region="N. EUROPE", cat="FOOTBALL", loc="REYKJAVIK, ICELAND",
         head="Iceland reach first World Cup",
         body="Iceland beat Portugal 3-1 (5-2 agg). Norway beat "
              "Wales 7-0 and Sweden advanced despite losing "
              "0-1 to Scotland.",
         why="Sweden at every edition so far.",
         src="Reuters", status="CONFIRMED", scene="ball"),
    dict(n=21, region="N. EUROPE", cat="WINTER SPORT", loc="TRONDHEIM, NORWAY",
         head="Hagen wins again in Trondheim",
         body="Ida Marie Hagen took her 30th World Cup victory "
              "in the Mass Start. Sprint wins for Svahn and "
              "Heggen, who beat Klaebo by 0.2s.",
         why="Yellow bib retained.",
         src="FIS", status="CONFIRMED", scene="ski"),
    dict(n=22, region="E. EUROPE", cat="ENERGY", loc="ST PETERSBURG, RUSSIA",
         head="Putin launches Leningrad icebreaker",
         body="Sixth Project 22220 nuclear icebreaker launched "
              "Saturday, delivery scheduled December 2028. "
              "Arctic cargo topped 41M tonnes by 30 Nov.",
         why="Not operational yet.",
         src="Kremlin - TASS", status="REPORTED", scene="ship"),
    dict(n=23, region="MID-EAST", cat="DIPLOMACY", loc="DOHA, QATAR",
         head="Al-Sharaa: Israel walked away late",
         body="Syria's president told Doha Israel repeatedly "
              "backed out late, and unveiled $11bn power and "
              "2M-home plans.",
         why="Amir met al-Sharaa Saturday, QNA said.",
         src="MEE - QNA", status="REPORTED", scene="forum"),
    dict(n=24, region="MID-EAST", cat="POLITICS", loc="JERUSALEM, ISRAEL",
         head="Eisenkot races Sunday deadline",
         body="Saturday reports: Eisenkot will tell President "
              "Herzog he has formed a government without an "
              "extension. 61 of 120 seats needed.",
         why="Blocs stand 53, 48 and 19.",
         src="Finwire - TBS", status="REPORTED", scene="court"),
    dict(n=25, region="AFRICA", cat="SECURITY", loc="LOWER SHABELLE, SOMALIA",
         head="Somalia: strike killed commander",
         body="The Defence Ministry said an airstrike killed "
              "senior Al-Shabaab explosives commander Arabey "
              "Mahad and two others.",
         why="Ministry claim, not independently verified.",
         src="Somali MoD - Dawan", status="CLAIM", scene="target"),
    dict(n=26, region="AFRICA", cat="ELECTIONS", loc="ABUJA, NIGERIA",
         head="NDI warns on Nigeria 2027 elections",
         body="Observers presented findings Saturday: shrinking "
              "space, rising violence and credibility fears "
              "42 days before the vote.",
         why="Register due 15 December, about 100M.",
         src="NDI", status="OFFICIAL", scene="vote"),
    dict(n=27, region="AFRICA", cat="DIPLOMACY", loc="UVIRA, DR CONGO",
         head="Contact Group demands halt at Uvira",
         body="Eleven partners called Saturday for FRN to stop "
              "its advance and for Rwanda to withdraw forces "
              "from DR Congo.",
         why="Luvungi fell 30 Nov, not Saturday.",
         src="US State Dept", status="OFFICIAL", scene="flag"),
    dict(n=28, region="N. AMERICA", cat="POLITICS", loc="WASHINGTON, USA",
         head="Trump names Waltz press secretary",
         body="UN Ambassador Mike Waltz starts 1 January 2027. "
              "Announced Friday night US time, early Saturday "
              "UTC.",
         why="Post vacant since October.",
         src="AP", status="OFFICIAL", scene="mic"),
    dict(n=29, region="N. AMERICA", cat="WEATHER", loc="TEXAS, USA",
         head="Enhanced tornado risk, Level 3 of 5",
         body="NOAA outlook Saturday 16:37 UTC: severe storms, "
              "possible strong tornadoes and large hail across "
              "TX, OK and AR into the night.",
         why="Outlook only, no outcome confirmed.",
         src="NOAA SPC", status="OFFICIAL", scene="storm"),
    dict(n=30, region="N. AMERICA", cat="COURTS", loc="NEW YORK, USA",
         head="Mangione asks for max 25 years",
         body="Defence filed Saturday seeking 25 years at most. "
              "Prosecutors will seek life; sentencing is set "
              "for 18 December.",
         why="'I am certainly not a hero,' he wrote.",
         src="Reuters", status="CONFIRMED", scene="court"),
    dict(n=31, region="N. AMERICA", cat="DEFENCE", loc="SIMI VALLEY, USA",
         head="Hegseth: '$1.5T requirement'",
         body="$1.15T base plus $350bn reconciliation for Golden "
              "Dome, drones and munitions, he told the Reagan "
              "forum Saturday.",
         why="Funding resolution expires 11 Dec.",
         src="Breaking Defense", status="CONFIRMED", scene="shield"),
    dict(n=32, region="N. AMERICA", cat="CYBER", loc="OTTAWA, CANADA",
         head="Hack exposes 18,000 workers' data",
         body="IRCC access-card data - names, photos, birth "
              "dates - was compromised. The breach was found "
              "5 November, reported Saturday.",
         why="Separate from 30 Nov portal attack.",
         src="CBC - IRCC", status="REPORTED", scene="chip"),
    dict(n=33, region="S. AMERICA", cat="POLITICS", loc="PORTUGUESA, VENEZUELA",
         head="Machado convoy pelted with stones",
         body="Stones and bottles hit the opposition convoy "
              "Saturday en route to Guanare. No injuries were "
              "reported and the convoy continued.",
         why="First threat since October return.",
         src="Reuters", status="CONFIRMED", scene="protest"),
    dict(n=34, region="S. AMERICA", cat="TRANSPORT", loc="JUIZ DE FORA, BRAZIL",
         head="Coach overturns: 4 dead, 23 injured",
         body="A long-distance coach left BR-040 early Saturday "
              "and fell down an embankment. 27 victims in all, "
              "fire service said.",
         why="Hospitals restricted routine care.",
         src="Bombeiros - SAMU", status="REPORTED", scene="bus"),
    dict(n=35, region="E. ASIA", cat="TRADE", loc="SEOUL, SOUTH KOREA",
         head="Korea-Mercosur FTA talks to resume",
         body="Talks stalled since 2021 will restart after "
              "Mercosur leaders agreed at this week's Uruguay "
              "summit, Seoul said Saturday.",
         why="Bloc GDP about $3,600bn, 270M people.",
         src="Yonhap - MOTIR", status="OFFICIAL", scene="trade"),
    dict(n=36, region="SE ASIA", cat="ECONOMY", loc="IPOH, MALAYSIA",
         head="Johor-Singapore SEZ RM88.83bn",
         body="Leaders pushed the next SEZ phase Saturday. "
              "RM88.83bn approved since Jan 2025, RM40.3bn "
              "implemented, 28,755 potential jobs.",
         why="Blueprint due early 2027.",
         src="Joint statement", status="OFFICIAL", scene="trade"),
    dict(n=37, region="E. EUROPE", cat="WAR", loc="ZAPORIZHZHIA, UKRAINE",
         head="Tree-square strike injures five",
         body="Two Molniya drones hit Artists' Square around noon "
              "Saturday, injuring five incl. a toddler and baby.",
         why="Separate from the overnight toll.",
         src="National Police", status="REPORTED", scene="target"),
    dict(n=38, region="W. EUROPE", cat="DIPLOMACY", loc="BRUSSELS, EU",
         head="EU: attacks could be war crimes",
         body="Kaja Kallas spoke for the 27 on Saturday; Ukraine "
              "has opened over 200,000 investigations.",
         why="18 EU members also investigating.",
         src="AFP", status="OFFICIAL", scene="flag"),
    dict(n=39, region="W. EUROPE", cat="SKIING", loc="BEAVER CREEK, USA",
         head="Haaser wins first World Cup race",
         body="Austria's Raphael Haaser won the super-G in "
              "1:09.76, Odermatt +0.17, Kriechmayr +0.24.",
         why="Maiden World Cup victory.",
         src="Reuters", status="CONFIRMED", scene="ski"),
    dict(n=40, region="MID-EAST", cat="DIPLOMACY", loc="DOHA, QATAR",
         head="Qatar PM: mediation challenged",
         body="Opening the Doha Forum Saturday, he said US-Iran "
              "mediation faces many challenges, no exit strategy.",
         why="Forum runs 5-6 December.",
         src="AP", status="REPORTED", scene="forum"),
    dict(n=41, region="S. ASIA", cat="ANIMALS", loc="CHENNAI, INDIA",
         head="Tiger T37 escapes zoo; drone search",
         body="The 12-year-old male was found missing Saturday "
              "morning; 25 teams and 10+ drones searched all day.",
         why="Not recaptured by late Saturday.",
         src="PTI", status="REPORTED", scene="paw"),
    dict(n=42, region="E. ASIA", cat="DIPLOMACY", loc="NUKU'ALOFA, TONGA",
         head="Japan FM makes first visit to Tonga",
         body="Motegi met the King and PM; meetings 5 Dec local "
              "(4 Dec UTC), first reported by MOFA on 5 Dec.",
         why="Seawall project signed.",
         src="Japan MOFA", status="OFFICIAL", scene="plane"),
    dict(n=43, region="OCEANIA", cat="BASKETBALL", loc="AUCKLAND, NZ",
         head="Australia sweeps NZ in U15 finals",
         body="Men 97-75, women 85-65 - fourth straight Oceania "
              "titles; top two reach the U16 Asia Cup 2027.",
         why="20th straight men's win.",
         src="FIBA", status="CONFIRMED", scene="ball"),
    dict(n=44, region="GLOBAL", cat="UNITED NATIONS", loc="DOHA, QATAR",
         head="Council stalls UN chief vote",
         body="Guterres said Saturday the election is stalled; "
              "8 candidates, his term ends 31 December.",
         why="Two P5 members at war, he noted.",
         src="UN News", status="OFFICIAL", scene="forum"),
    dict(n=45, region="SPACE", cat="SPACE", loc="ISS",
         head="Astronaut to run ISS marathon",
         body="Anil Menon was set to run 42 km on the station "
              "treadmill Saturday - a preview, not a result.",
         why="Third St. Jude space race.",
         src="AP", status="REPORTED", scene="protest"),
    dict(n=46, region="GLOBAL", cat="EARTHQUAKE", loc="EAST PACIFIC RISE",
         head="M6.1 quake, East Pacific Rise",
         body="USGS recorded M6.1 at 05:49 UTC Saturday, depth "
              "10 km, Green alert, no tsunami flag.",
         why="No population exposed to shaking.",
         src="USGS", status="OFFICIAL", scene="storm"),
]

STATS = [
    ("1.15M", "GAMBIA VOTERS", "marble vote, 7 candidates"),
    ("12", "KILLED IN UKRAINE", "overnight into Saturday"),
    ("65 YRS", "SINCE LAST EXECUTION", "US military, 1961 to 2026"),
    ("8", "KILLED AT REKO DIQ", "hostages held Saturday"),
    ("$100BN", "WORLD BANK TARGET", "IDA22 for 78 nations"),
    ("314", "DELHI AQI", "very poor, third day"),
]

TIMELINE = [
    ("03:30", "Delhi AQI"),
    ("05:49", "M6.1 quake"),
    ("08:51", "MI6 in Doha"),
    ("10:43", "Reko Diq toll"),
    ("14:52", "Hezbollah vows"),
    ("17:25", "Water cannon"),
    ("19:17", "Fort Hood"),
    ("21:00", "SpaceX launch"),
]

DATE_CHECK = [
    "Fujian tunnel fire, 26 dead - event 4 Dec 15:50 UTC",
    "US jobs -6,000 - released 4 Dec, November data",
    "F-16 crash near Hormuz - event 4 Dec",
    "Papua toll 62 - cumulative as of 4 Dec",
    "Bitcoin $42k - fall began 3-4 Dec, Saturday is follow-on",
    "Houthi Riyadh intercepts - 4 Dec, Farasan hit was 5 Dec",
]
