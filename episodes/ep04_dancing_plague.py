"""Episode 4: The Dancing Plague of Strasbourg (1518). 21 shots, 16 on pictures, 5 graphic.
Facts and image origins: episodes/ep04_sources.md. Same narration as the drawn-style cut (ep04_dancing_plague_drawn.py,
which Matt did not pass); the last two shots of that cut are one scene here. No picture shows the events of 1518.
Fourteen are public-domain prints of the 1500s and 1600s from the Metropolitan Museum of Art's open-access collection
(Duerer, Beham, Holbein, Hollar and others; two are Hollar's views of Strasbourg itself, one the cathedral's nave), one
is a 1607 painting and one a 14th-century stained-glass panel. Six prints have a band of plain paper added above the
plate in software (nothing in the plate is redrawn) so the lettering clears the figures. Scene 21 returns to scene 1's engraving, whole."""
I = "images/ep04/"
P = dict(sat=0.9, gain=0.66, img_dim=0.5)          # one grade for every print: warm, dark enough for the lettering
EP = dict(
    number=4, theme="ember", header="HYSTORI MISTORY", title="The Dancing Plague of Strasbourg",
    scenes=[
        # 1 close: the feet of Duerer's dancing peasants, 1514
        dict(say=["In fifteen eighteen, hundreds of people in Strasbourg danced for days and could not stop."],
             img=I + "couple.jpg", win=((1300, 2860, 1280), (1300, 2750, 1400)), **P,
             els=[dict(k="label", t="STRASBOURG, 1518", s=0, at=0.0, c="ink"),
                  dict(k="big", t="THE DANCING\nPLAGUE", s=0, at=0.0, size=104),
                  dict(k="italic", t="They could not stop.", s=0, at=0.5)]),
        # 2 wide: Strasbourg and its cathedral (Hollar, 1660s)
        dict(say=["It is remembered as the Dancing Plague.",
                  "And no one has ever explained it."],
             img=I + "strasbourg.jpg", win=((2300, 948, 1060), (2660, 948, 1060)), **P,
             els=[dict(k="label", t="FIVE CENTURIES AGO", s=0, at=0.0, c="ink"),
                  dict(k="big", t="NO ONE HAS EVER\nEXPLAINED IT", s=1, at=0.05, size=78)]),
        # 3 medium: a dancing couple (Beham, 1546)
        dict(say=["It began in July, in a narrow street.",
                  "A woman known as Frau Troffea stepped outside and started to dance."],
             img=I + "dance1.jpg", win=((790, 1700, 1500), (790, 1770, 1420)), **P,
             els=[dict(k="label", t="JULY 1518", s=0, at=0.0, c="ink"),
                  dict(k="big", t="FRAU TROFFEA", s=1, at=0.2, size=96),
                  dict(k="italic", t="stepped outside\nand started to dance", s=1, at=0.55)]),
        # 4 close: dancers' legs and feet (Beham)
        dict(say=["There was no music.",
                  "She did not stop to rest."],
             img=I + "dance2.jpg", win=((780, 1310, 900), (820, 1310, 820)), **P,
             els=[dict(k="big", t="NO MUSIC.", s=0, at=0.1, size=130),
                  dict(k="italic", t="She did not stop to rest.", s=1, at=0.1)]),
        # 5 graphic: the days
        dict(say=["She danced until she collapsed, then rose and danced again.",
                  "By most accounts, she kept going for four to six days."],
             els=[dict(k="italic", t="She collapsed, rose,\nand danced again.", s=0, at=0.2),
                  dict(k="gap", h=40),
                  dict(k="label", t="BY MOST ACCOUNTS", s=1, at=0.0),
                  dict(k="dots", n=6, s=1, at=0.3, cols=6, pitch=110),
                  dict(k="big", t="4 TO 6 DAYS", s=1, at=0.5, size=120, c="accent")]),
        # 6 medium: two more couples coming in (Beham)
        dict(say=["Within a week, dozens of others had joined her."],
             img=I + "dance3.jpg", win=((2260, 1720, 1500), (2230, 1780, 1420)), **P,
             els=[dict(k="label", t="WITHIN A WEEK", s=0, at=0.0, c="ink"),
                  dict(k="big", t="DOZENS JOINED", s=0, at=0.35, size=96)]),
        # 7 graphic: the number
        dict(say=["By August, chronicles put the number as high as four hundred."],
             els=[dict(k="label", t="BY AUGUST", s=0, at=0.0),
                  dict(k="count", a=0, b=400, s=0, at=0.1, dur=1.8, size=300),
                  dict(k="italic", t="as high as four hundred,\nthe chronicles say", s=0, at=0.6)]),
        # 8 medium: a couple clinging as they dance (Beham)
        dict(say=["They danced by day and by night.",
                  "Many of them ate nothing."],
             img=I + "dance4.jpg", win=((790, 1650, 1480), (800, 1700, 1400)), **dict(P, gain=0.56),
             els=[dict(k="big", t="DAY AND NIGHT", s=0, at=0.3, size=96),
                  dict(k="italic", t="Many of them ate nothing.", s=1, at=0.1)]),
        # 9 medium: a physician with his flask (Holbein, about 1526)
        dict(say=["The city council turned to its physicians.",
                  "Their diagnosis was hot blood.",
                  "And their cure was more dancing."],
             img=I + "doctor.jpg", win=((1510, 2470, 2500), (1500, 2640, 2300)), **P,
             els=[dict(k="label", t="THE CITY'S PHYSICIANS", s=0, at=0.0, c="ink"),
                  dict(k="big", t="HOT BLOOD", s=1, at=0.45, size=124, c="accent"),
                  dict(k="italic", t="The cure: more dancing.", s=2, at=0.2)]),
        # 10 wide: Strasbourg's covered bridges and towers (Hollar, 1665)
        dict(say=["The city cleared guildhalls and the grain market.",
                  "It even built a stage."],
             img=I + "bridge.jpg", win=((2050, 990, 1100), (2420, 990, 1100)), **P,
             els=[dict(k="label", t="THE CITY'S ANSWER", s=0, at=0.0, c="ink"),
                  dict(k="italic", t="Guildhalls and the grain\nmarket, cleared.", s=0, at=0.3),
                  dict(k="big", t="A STAGE", s=1, at=0.3, size=130)]),
        # 11 medium: a piper and a drummer (Beham, 1543)
        dict(say=["Musicians were hired to play pipes, fiddles and drums."],
             img=I + "band.jpg", win=((1084, 2280, 2100), (1150, 2300, 1960)), **P,
             els=[dict(k="label", t="HIRED BY THE CITY", s=0, at=0.0, c="ink"),
                  dict(k="big", t="PIPES, FIDDLES,\nDRUMS", s=0, at=0.35, size=92)]),
        # 12 wide: a crowd at a peasants' feast (Beham)
        dict(say=["It made everything worse.",
                  "The crowd only grew."],
             img=I + "feast.jpg", win=((1000, 1730, 1560), (1700, 1730, 1560)), **P,
             els=[dict(k="big", t="IT MADE\nEVERYTHING WORSE", s=0, at=0.1, size=76),
                  dict(k="italic", t="The crowd only grew.", s=1, at=0.1)]),
        # 13 graphic: the ban
        dict(say=["So the council reversed itself, and banned music and dancing."],
             els=[dict(k="label", t="THE COUNCIL REVERSES ITSELF", s=0, at=0.0),
                  dict(k="gap", h=30),
                  dict(k="big", t="MUSIC BANNED", s=0, at=0.5, size=104, c="accent"),
                  dict(k="italic", t="and dancing with it", s=0, at=0.8)]),
        # 14 graphic: the deaths
        dict(say=["A later chronicle claims that as many as fifteen people died each day.",
                  "The city's own records do not mention any deaths."],
             els=[dict(k="label", t="A LATER CHRONICLE", s=0, at=0.0),
                  dict(k="big", t="15 A DAY?", s=0, at=0.5, size=150, c="accent"),
                  dict(k="gap", h=50),
                  dict(k="label", t="THE CITY'S OWN RECORDS", s=1, at=0.0),
                  dict(k="big", t="NO DEATHS\nMENTIONED", s=1, at=0.45, size=104)]),
        # 15 wide: wagons and travellers on a country road (Jan Brueghel the Elder, 1607)
        dict(say=["At last the dancers were loaded onto wagons.",
                  "They were taken to a shrine of Saint Vitus, in the hills near Saverne."],
             img=I + "road.jpg", win=((2080, 1150, 1150), (2020, 1170, 1050)), sat=0.5, gain=1.0, img_dim=0.5,
             els=[dict(k="label", t="BY WAGON, INTO THE HILLS", s=0, at=0.0, c="ink"),
                  dict(k="big", t="THE SHRINE OF\nSAINT VITUS", s=1, at=0.2, size=92),
                  dict(k="italic", t="near Saverne", s=1, at=0.8)]),
        # 16 wide: a Gothic nave (Strasbourg Cathedral, engraved 1617)
        dict(say=["There, priests gave them small crosses, and red shoes."],
             img=I + "nave.jpg", win=((1365, 1890, 2120), (1500, 2300, 1600)), **P,
             els=[dict(k="label", t="FROM THE PRIESTS", s=0, at=0.0, c="ink"),
                  dict(k="italic", t="small crosses, and", s=0, at=0.45),
                  dict(k="big", t="RED SHOES", s=0, at=0.7, size=124, c="accent")]),
        # 17 wide: a quiet village under the hills (Duerer, dated 1518)
        dict(say=["By early September, the dancing had faded away.",
                  "But what caused it?"],
             img=I + "village.jpg", win=((1900, 790, 815), (2000, 790, 815)), **P,
             els=[dict(k="label", t="EARLY SEPTEMBER", s=0, at=0.0, c="ink"),
                  dict(k="big", t="IT FADED AWAY", s=0, at=0.5, size=92),
                  dict(k="gap", h=24),
                  dict(k="big", t="BUT WHAT\nCAUSED IT?", s=1, at=0.0, size=104, c="accent")]),
        # 18 medium: reapers in the grain (after Bruegel, 1570)
        dict(say=["Some blame ergot, a mold on rye that causes spasms and visions."],
             img=I + "harvest.jpg", win=((1150, 1330, 1350), (1500, 1330, 1350)), **P,
             els=[dict(k="label", t="THEORY ONE", s=0, at=0.0, c="ink"),
                  dict(k="big", t="ERGOT", s=0, at=0.18, size=150),
                  dict(k="italic", t="a mold on rye:\nspasms and visions", s=0, at=0.5)]),
        # 19 graphic: the problem with it
        dict(say=["But ergot poisoning makes it hard to move at all, let alone dance for days."],
             els=[dict(k="label", t="THE PROBLEM WITH ERGOT", s=0, at=0.0),
                  dict(k="gap", h=30),
                  dict(k="big", t="IT CRIPPLES", s=0, at=0.2, size=120, c="accent"),
                  dict(k="italic", t="Its victims can hardly move,\nlet alone dance for days.", s=0, at=0.5)]),
        # 20 close: a saint in stained glass (Austrian, 1340 to 1350)
        dict(say=["Others point to fear.",
                  "The city had suffered famine and disease, and it believed Saint Vitus could curse people to dance."],
             img=I + "glass.jpg", win=((633, 1200, 1260), (633, 1130, 1160)), sat=0.4, gain=0.8, img_dim=0.6, top=1010, img_bottom=1500,
             els=[dict(k="label", t="THEORY TWO", s=0, at=0.0, c="ink"),
                  dict(k="big", t="FEAR", s=0, at=0.3, size=160),
                  dict(k="italic", t="famine, disease,\nand a saint's curse", s=1, at=0.25)]),
        # 21 the ending: back to Duerer's dancers, whole; the question, then the follow prompt
        dict(say=["Perhaps belief was enough.",
                  "Five hundred years later, there is still no certain answer.",
                  "Was it poison, or panic, or something else?"],
             img=I + "couple.jpg", win=((1305, 2000, 2240), (1305, 2000, 2080)), **dict(P, gain=0.58),
             els=[dict(k="italic", t="Perhaps belief was enough.", s=0, at=0.1),
                  dict(k="big", t="POISON OR PANIC?", s=2, at=0.1, size=84),
                  dict(k="gap", h=44),
                  dict(k="italic", t="What do you think\nhappened?", s=2, at=1.04, c="ink", size=72)]),
    ])
