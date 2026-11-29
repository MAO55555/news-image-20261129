"""
stories.py - All content as structured data for Sunday 29 November 2026.
Derived strictly from /tmp/n29-facts/facts.txt.
"""

from collections import OrderedDict

MASTHEAD = {
    "kicker_left": "THE WORLD IN ONE DAY",
    "kicker_right": "39 STORIES · 10 REGIONS · ALL DATED SUN 29 NOV",
    "date": "Sunday 29 November 2026",
    "deck": "Spain votes in a snap election · Taiwan votes nuclear power back · Mined tanker burns off Hormuz",
}

REGION_COUNTS = OrderedDict([
    ("EUROPE", 12),
    ("EAST ASIA", 7),
    ("MIDDLE EAST", 7),
    ("SOUTH ASIA", 4),
    ("LATIN AMERICA", 3),
    ("GLOBAL", 2),
    ("NORTH AMERICA", 1),
    ("AFRICA", 1),
    ("SOUTHEAST ASIA", 1),
    ("OCEANIA", 1),
])

NUMBER_CHIPS = [
    {"val": "38.7m", "label": "Spanish voters today"},
    {"val": "61.99%", "label": "Taiwan nuclear yes vote"},
    {"val": "162", "label": "Russian drones overnight"},
    {"val": "60+", "label": "killed in Myanmar strikes"},
    {"val": "M5.0", "label": "quake off Manhattan Beach"},
    {"val": "12,021", "label": "DRC Ebola outbreak cases"},
    {"val": "¥56.3tn", "label": "Japan 5-yr defence plan"},
    {"val": "2–2", "label": "World Chess match tied"},
]

TIMELINE_ITEMS = [
    {"time": "16:10*", "label": "Taiwan count ends (00:10 Sun)"},
    {"time": "08:00", "label": "Spain polls open (09:00 CET)"},
    {"time": "08:00", "label": "Netanyahu–Eisenkot Herzliya talks"},
    {"time": "14:00", "label": "Chess Game 5, Geneva (15:00 CET)"},
    {"time": "16:00", "label": "Pope Advent Mass, Rome (17:00)"},
    {"time": "16:40", "label": "Rugby: SA v FRA (Twickenham)"},
    {"time": "19:00", "label": "Spain polls close (20:00 CET)"},
    {"time": "~20:00", "label": "Spain first provisional results"},
]

LEFT_OUT_ITEMS = [
    "Thu 26 Nov: Two Italians killed by drone shrapnel in Kuwait",
    "Thu 26 Nov: Thanksgiving / Macy's parade",
    "Fri 27 Nov: Shakahola cult verdict (Mackenzie convicted)",
    "Fri 27 Nov: US bank failure United Fidelity",
    "Prior: Myanmar genocide ruling (week earlier)",
    "Prior: Shenzhen China-US-Russia summit (earlier in Nov)",
]

HOW_SURE_LEGEND = [
    ("TODAY", "scheduled / under way Sunday"),
    ("OFFICIAL", "on the record / agency / authority"),
    ("REPORTED", "named outlets dated 29 Nov"),
    ("CLAIM", "one side's account, unverified"),
]

DATE_CHECK_NOTE = "Spain's result is not yet known at press time."
CLAIMS_NOTE = "CLAIMS ON THIS PAGE: Stories 3, 8, 9, 23, 33, 39 are single-source or unverified accounts."
TIMING_NOTE = "All times UTC unless marked; Taiwan count closed 00:10 Sun Taipei (16:10 UTC Sat)."

COLOPHON = "Sources: Reuters, AP, BBC, Al Jazeera, The Guardian, AFP, The Independent, la Repubblica, Taipei Times, CNA, UDN, Straits Times, The Hindu, USGS, WHO, swissinfo, CNE, FIDE, Vatican News. Scenes are drawn illustrations, not photos."

# 39 STORIES (Exact mapping from facts.txt):
STORIES = [
    # 1. Lead: Spain
    {
        "n": 1,
        "region": "EUROPE",
        "place": "Madrid",
        "kicker": "SNAP ELECTION",
        "headline": "Spain votes today; PP and Vox seek majority",
        "deck": "38.7m voters choose 350 Congress seats (176 needed for majority). Final polls put PP ~31%, PSOE ~30%, Vox ~18%; turnout and coalition math key.",
        "label": "TODAY",
        "sources": "La Moncloa · Reuters · BBC",
        "lon": -3.70,
        "lat": 40.42,
        "scene": "spain_election",
    },
    # 2. Lead: Taiwan nuclear
    {
        "n": 2,
        "region": "EAST ASIA",
        "place": "Taipei",
        "kicker": "ENERGY VOTE",
        "headline": "Taiwan votes 61.99% yes to revive nuclear power",
        "deck": "7,434,677 vote to end 'nuclear-free homeland' on record 62.79% turnout. Cabinet pledges to respect referendum result and review energy plans.",
        "label": "OFFICIAL",
        "sources": "Taipei Times · CNA · CEC",
        "lon": 121.56,
        "lat": 25.04,
        "scene": "taiwan_nuclear",
    },
    # 3. Lead: Hormuz tanker (CLAIM - Attributed headline <= 9 words)
    {
        "n": 3,
        "region": "MIDDLE EAST",
        "place": "Strait of Hormuz",
        "kicker": "SHIPPING ATTACK",
        "headline": "Iran says mined tanker burns in Strait of Hormuz",
        "deck": "Navy says tanker hit mine east of strait; army reports downing enemy drone over waterway. Unnamed vessel blazes off Oman coastline.",
        "label": "CLAIM",
        "sources": "Al Jazeera · Iranian Navy",
        "lon": 56.32,
        "lat": 26.56,
        "scene": "hormuz_tanker",
    },
    # 4. Taiwan local elections
    {
        "n": 4,
        "region": "EAST ASIA",
        "place": "Taipei",
        "kicker": "LOCAL ELECTIONS",
        "headline": "Chiang keeps Taipei; DPP flips Taichung",
        "deck": "Chiang wins Taipei (53.7%); DPP secures 10 of 22 cities and counties.",
        "label": "OFFICIAL",
        "sources": "CNA · UDN · ABC",
        "lon": 121.30,
        "lat": 24.85,
        "scene": "taiwan_local",
    },
    # 5. Herzliya Netanyahu/Eisenkot
    {
        "n": 5,
        "region": "MIDDLE EAST",
        "place": "Herzliya",
        "kicker": "COALITION TALKS",
        "headline": "Netanyahu offers Eisenkot first turn as PM",
        "deck": "Rivals meet at 10:00 for unity talks offering rotating premiership.",
        "label": "TODAY",
        "sources": "Likud · Straits Times",
        "lon": 34.84,
        "lat": 32.16,
        "scene": "herzliya_talks",
    },
    # 6. Ukraine 162 drones
    {
        "n": 6,
        "region": "EUROPE",
        "place": "Kyiv",
        "kicker": "NIGHT ATTACK",
        "headline": "Russia fires 162 drones; 10 killed in Ukraine",
        "deck": "Seven dead at Nizhyn; Kyiv critical site hit with power cut warning.",
        "label": "REPORTED",
        "sources": "Air Force · AP · Indep.",
        "lon": 30.52,
        "lat": 50.45,
        "scene": "ukraine_drones",
    },
    # 7. Myanmar airstrikes
    {
        "n": 7,
        "region": "SOUTHEAST ASIA",
        "place": "Moe Bye",
        "kicker": "MILITARY STRIKES",
        "headline": "Myanmar airstrikes kill 60+ in three days",
        "deck": "Junta airstrikes kill 60+ in Moe Bye, Rakhine and Magway; wedding hit.",
        "label": "REPORTED",
        "sources": "AFP · NUG · Straits",
        "lon": 97.02,
        "lat": 19.68,
        "scene": "myanmar_air",
    },
    # 8. Yemen-Saudi
    {
        "n": 8,
        "region": "MIDDLE EAST",
        "place": "Saada / Riyadh",
        "kicker": "CROSS-BORDER WAR",
        "headline": "Houthis claim attacks; Saudis hit launcher",
        "deck": "Houthis claim five strikes; Saudi coalition destroys Saada launcher.",
        "label": "CLAIM",
        "sources": "Al Jazeera · Saudi MoD",
        "lon": 43.76,
        "lat": 16.94,
        "scene": "saudi_intercept",
    },
    # 9. Berdiansk base strike
    {
        "n": 9,
        "region": "EUROPE",
        "place": "Berdiansk",
        "kicker": "DRONE UNIT HIT",
        "headline": "Ukraine hits elite Russian Rubikon base",
        "deck": "Berdiansk strike kills 30+; Kyiv also hits Nurlino oil pump station.",
        "label": "CLAIM",
        "sources": "ArmyInform · Repubblica",
        "lon": 36.79,
        "lat": 46.76,
        "scene": "berdiansk_strike",
    },
    # 10. Los Angeles quake
    {
        "n": 10,
        "region": "NORTH AMERICA",
        "place": "Los Angeles",
        "kicker": "OFFSHORE QUAKE",
        "headline": "M5.0 quake off Manhattan Beach shakes LA",
        "deck": "12-yr strongest shaker strikes at 12.8km depth; 27k felt reports.",
        "label": "OFFICIAL",
        "sources": "USGS · Caltech · AP",
        "lon": -118.41,
        "lat": 33.88,
        "scene": "la_quake",
    },
    # 11. Victoria election
    {
        "n": 11,
        "region": "OCEANIA",
        "place": "Melbourne",
        "kicker": "STATE ELECTION",
        "headline": "Landslide: Wilson wins Victoria election",
        "deck": "Labor's Carroll concedes; Jess Wilson becomes Victoria's premier.",
        "label": "REPORTED",
        "sources": "ABC · The Age · Guard.",
        "lon": 144.96,
        "lat": -37.81,
        "scene": "victoria_election",
    },
    # 12. Uganda Ebola trial
    {
        "n": 12,
        "region": "AFRICA",
        "place": "Bundibugyo",
        "kicker": "VACCINE TRIAL",
        "headline": "Uganda begins Africa's 1st mRNA Ebola trial",
        "deck": "Moderna trial enrols 224 as DRC outbreak hits 12,021 cases.",
        "label": "REPORTED",
        "sources": "Uganda MoH · WHO · AP",
        "lon": 30.06,
        "lat": 0.71,
        "scene": "uganda_ebola",
    },
    # 13. OPEC+ meeting
    {
        "n": 13,
        "region": "GLOBAL",
        "place": "Vienna / Online",
        "kicker": "OIL OUTPUT",
        "headline": "OPEC+ agrees unchanged Q1 2027 output",
        "deck": "Ministers freeze quotas through March 2027 after member disputes.",
        "label": "TODAY",
        "sources": "OPEC · Reuters · Bloom.",
        "lon": 16.37,
        "lat": 48.21,
        "scene": "opec_meeting",
    },
    # 14. Swiss referendums
    {
        "n": 14,
        "region": "EUROPE",
        "place": "Bern",
        "kicker": "NATIONAL VOTES",
        "headline": "Swiss vote on VAT pension rise & fireworks",
        "deck": "Four national ballots: 0.4% VAT hike for 13th pension, fireworks ban.",
        "label": "TODAY",
        "sources": "swissinfo · FSO · SRF",
        "lon": 7.45,
        "lat": 46.95,
        "scene": "swiss_vote",
    },
    # 15. Davis Cup final
    {
        "n": 15,
        "region": "EUROPE",
        "place": "Bologna",
        "kicker": "TENNIS FINAL",
        "headline": "Spain faces Italy in Davis Cup tennis final",
        "deck": "Alcaraz leads Spain past Britain 2-0 to face defending champion Italy.",
        "label": "TODAY",
        "sources": "ITF · Marca · BBC",
        "lon": 11.34,
        "lat": 44.49,
        "scene": "davis_cup",
    },
    # 16. Ecuador Sectional Vote
    {
        "n": 16,
        "region": "LATIN AMERICA",
        "place": "Quito",
        "brief": "Sectional vote chooses CPCCS council; Pres. Noboa rules out referendum.",
        "label": "TODAY",
        "sources": "CNE",
        "lon": -78.47,
        "lat": -0.18,
    },
    # 17. Nations Championship rugby final
    {
        "n": 17,
        "region": "EUROPE",
        "place": "Twickenham",
        "brief": "South Africa faces France in Nations Championship final (16:40 GMT).",
        "label": "TODAY",
        "sources": "AP",
        "lon": -0.34,
        "lat": 51.45,
    },
    # 18. World Chess Championship Game 5
    {
        "n": 18,
        "region": "EUROPE",
        "place": "Geneva",
        "brief": "World Chess Game 5 level 2–2 at 15:00 CET: Sindarov (W) v Gukesh D.",
        "label": "TODAY",
        "sources": "FIDE",
        "lon": 6.14,
        "lat": 46.20,
    },
    # 19. Pope Advent Mass
    {
        "n": 19,
        "region": "EUROPE",
        "place": "Rome",
        "brief": "Pope Leo XIV marks Advent, visits Acilia parish for 17:00 Mass.",
        "label": "TODAY",
        "sources": "Vatican",
        "lon": 12.49,
        "lat": 41.90,
    },
    # 20. India southern CMs meeting
    {
        "n": 20,
        "region": "SOUTH ASIA",
        "place": "New Delhi",
        "brief": "Karnataka CM meets Kerala & Telangana CMs over delimitation plan.",
        "label": "TODAY",
        "sources": "Hindu",
        "lon": 77.21,
        "lat": 28.61,
    },
    # 21. Starlink in Iran strikes
    {
        "n": 21,
        "region": "MIDDLE EAST",
        "place": "Tehran",
        "brief": "Post: Iran used Starlink in attacks on US; Musk probes unauthorized links.",
        "label": "REPORTED",
        "sources": "WaPo",
        "lon": 51.39,
        "lat": 35.69,
    },
    # 22. Kunar blast toll
    {
        "n": 22,
        "region": "SOUTH ASIA",
        "place": "Asadabad",
        "brief": "Kunar school mining blast toll confirmed at 10 students killed, 110 hurt.",
        "label": "REPORTED",
        "sources": "TOLO",
        "lon": 71.15,
        "lat": 34.87,
    },
    # 23. Kim Jong Un Beijing visit
    {
        "n": 23,
        "region": "EAST ASIA",
        "place": "Pyongyang",
        "brief": "Diplomats: Kim Jong Un may visit China in early Dec. to meet Xi Jinping.",
        "label": "CLAIM",
        "sources": "Kyodo",
        "lon": 125.76,
        "lat": 39.03,
    },
    # 24. Japan defence budget
    {
        "n": 24,
        "region": "EAST ASIA",
        "place": "Tokyo",
        "brief": "Japan adjusts 5-yr defence budget to record ¥56.3tn (~$353bn) for FY27–31.",
        "label": "REPORTED",
        "sources": "Asahi",
        "lon": 139.69,
        "lat": 35.69,
    },
    # 25. Japan food price increases
    {
        "n": 25,
        "region": "EAST ASIA",
        "place": "Tokyo",
        "brief": "Food makers plan 10%+ price rises in Q1, offsetting planned tax cut.",
        "label": "REPORTED",
        "sources": "Kyodo",
        "lon": 139.75,
        "lat": 35.65,
    },
    # 26. Tokyo-Beijing dialogue
    {
        "n": 26,
        "region": "EAST ASIA",
        "place": "Shanghai",
        "brief": "Genron dialogue concludes in Shanghai, step toward restarting talks.",
        "label": "REPORTED",
        "sources": "Kyodo",
        "lon": 121.47,
        "lat": 31.23,
    },
    # 27. UK DWP service disruption
    {
        "n": 27,
        "region": "EUROPE",
        "place": "London",
        "brief": "UK DWP confirms outage was deliberate attempt to gain unauthorized access.",
        "label": "OFFICIAL",
        "sources": "Reuters",
        "lon": -0.12,
        "lat": 51.50,
    },
    # 28. Trump World Liberty Financial token
    {
        "n": 28,
        "region": "LATIN AMERICA",
        "place": "New York",
        "brief": "Trump venture WLFI token plunges >50% below 2¢ (down 94% from peak).",
        "label": "REPORTED",
        "sources": "CoinGecko",
        "lon": -74.00,
        "lat": 40.71,
    },
    # 29. Manchester United 0-4 Brentford
    {
        "n": 29,
        "region": "EUROPE",
        "place": "Manchester",
        "brief": "Brentford win at Old Trafford for 1st time in 89 yrs; Man Utd lose 4-0.",
        "label": "REPORTED",
        "sources": "Straits",
        "lon": -2.24,
        "lat": 53.48,
    },
    # 30. Bangladesh border crossing
    {
        "n": 30,
        "region": "SOUTH ASIA",
        "place": "Dhaka",
        "brief": "Ousted former PM Sheikh Hasina eyes return via land-border crossing.",
        "label": "REPORTED",
        "sources": "IE",
        "lon": 90.41,
        "lat": 23.81,
    },
    # 31. India census boycott
    {
        "n": 31,
        "region": "SOUTH ASIA",
        "place": "New Delhi",
        "brief": "OBC groups resolve to boycott Census 2027 over lack of caste column.",
        "label": "REPORTED",
        "sources": "Hindu",
        "lon": 77.23,
        "lat": 28.58,
    },
    # 32. Albania protests
    {
        "n": 32,
        "region": "EUROPE",
        "place": "Tirana",
        "brief": "Protesters clash with police demanding PM Rama resign; tear gas, 30 hurt.",
        "label": "REPORTED",
        "sources": "AFP",
        "lon": 19.82,
        "lat": 41.33,
    },
    # 33. Gaza MSF clinic drone strike
    {
        "n": 33,
        "region": "MIDDLE EAST",
        "place": "Gaza City",
        "brief": "MSF says Israeli drone killed two clinic guards; Israel claims Hamas.",
        "label": "CLAIM",
        "sources": "MSF",
        "lon": 34.46,
        "lat": 31.50,
    },
    # 34. West Bank settler violence
    {
        "n": 34,
        "region": "MIDDLE EAST",
        "place": "Ramallah",
        "brief": "Masked settlers wound six Palestinians and seize three homes near Ramallah.",
        "label": "REPORTED",
        "sources": "Anadolu",
        "lon": 35.20,
        "lat": 31.90,
    },
    # 35. Gulf of Aden hijacked vessel
    {
        "n": 35,
        "region": "MIDDLE EAST",
        "place": "Balhaf",
        "brief": "Somali gunmen among refugees hijack Panama-flagged Marsa Virgo off Yemen.",
        "label": "REPORTED",
        "sources": "ArabNews",
        "lon": 48.18,
        "lat": 13.98,
    },
    # 36. Argentina Falklands ITLOS ruling
    {
        "n": 36,
        "region": "EUROPE",
        "place": "Hamburg",
        "brief": "ITLOS tribunal rejects Argentina bid to halt Falklands Sea Lion project.",
        "label": "OFFICIAL",
        "sources": "AFP",
        "lon": 9.99,
        "lat": 53.55,
    },
    # 37. Honduras bus crash
    {
        "n": 37,
        "region": "LATIN AMERICA",
        "place": "Siguatepeque",
        "brief": "Nine killed in Honduras bus collision into ravine near Siguatepeque.",
        "label": "REPORTED",
        "sources": "LaPrensa",
        "lon": -87.83,
        "lat": 14.60,
    },
    # 38. NHK Trophy figure skating
    {
        "n": 38,
        "region": "EAST ASIA",
        "place": "Tokyo",
        "brief": "NHK Trophy: South Korea's Shin Ji A wins first Grand Prix title; Chiba 2nd.",
        "label": "REPORTED",
        "sources": "Kyodo",
        "lon": 139.80,
        "lat": 35.70,
    },
    # 39. Makiyivka hospital drone strike
    {
        "n": 39,
        "region": "EUROPE",
        "place": "Zaporizhzhia",
        "brief": "Moscow says Ukrainian drone hit clinic car; four dead in Makiyivka.",
        "label": "CLAIM",
        "sources": "Indep.",
        "lon": 35.14,
        "lat": 47.84,
    },
]
