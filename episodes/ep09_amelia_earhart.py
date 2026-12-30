"""Episode 9: Amelia Earhart (1937). 23 shots, 17 on pictures, 6 graphic. Standard opening (Friday).
Facts and image origins: episodes/ep09_sources.md. NO picture here shows Amelia Earhart, her aeroplane, the Itasca,
Howland Island or Nikumaroro: Wikimedia Commons refused the workspace three times, the Library of Congress item pages
(and so their rights statements) could not be opened, and Unsplash did not connect. Thirteen pictures are public-domain
works from the Metropolitan Museum of Art's open-access collection, used as atmosphere (sea, sky, palms, a globe);
three are AI illustrations in an etching style (the aeroplane, the cutter, the radio room). Every picture is pulled
toward one cold blue-grey tone (tools/prep_ep09.py). Scene 23 returns to scene 1's sea, framed closer."""
I = "images/ep09/"
D = dict(sat=1.0, gain=0.80, img_dim=0.46)           # dark photographs
L = dict(sat=1.0, gain=0.58, img_dim=0.50)           # light watercolours and studio grounds
A = dict(sat=1.0, gain=1.45, img_dim=0.40)           # the etching-style illustrations, which are dark
Q = "\u201c{}\u201d".format
EP = dict(
    number=9, theme="atlantic", header="HYSTORI MISTORY", title="Amelia Earhart",
    scenes=[
        # 1 wide: open sea under broken cloud (Le Gray, 1857)
        dict(say=["In nineteen thirty-seven, Amelia Earhart vanished over the Pacific Ocean."],
             img=I + "sea.jpg", img_move=(1.00, 1.08, 0.0, 0.4), sea=dict(horizon=1700, amp=3.2, par=40, depth=1280), **D,
             els=[dict(k="label", t="VANISHED OVER THE PACIFIC", s=0, at=0.0, c="ink"),
                  dict(k="big", t="AMELIA\nEARHART", s=0, at=0.0, size=110),
                  dict(k="italic", t="July 2, 1937", s=0, at=0.0)]),
        # 2 object: a terrestrial globe (Wilson, 1828)
        dict(say=["She was flying around the world."],
             img=I + "globe.jpg", img_move=(1.00, 1.10, 0.0, 0.2), **L,
             els=[dict(k="label", t="1937", s=0, at=0.0, c="ink"),
                  dict(k="big", t="AROUND\nTHE WORLD", s=0, at=0.3, size=104)]),
        # 3 medium: a twin-engine aeroplane low over the sea (AI illustration)
        dict(say=["Her plane was a twin-engine Lockheed Electra.",
                  "Her navigator was Fred Noonan."],
             img=I + "plane.jpg", win=((576, 1024, 1150), (560, 1080, 1030)), **A,
             els=[dict(k="label", t="THE PLANE", s=0, at=0.0, c="ink"),
                  dict(k="big", t="LOCKHEED\nELECTRA", s=0, at=0.35, size=100),
                  dict(k="italic", t="Navigator: Fred Noonan", s=1, at=0.3)]),
        # 4 graphic: the distance
        dict(say=["They had already flown twenty-two thousand miles.",
                  "Seven thousand remained, all over the Pacific."],
             els=[dict(k="label", t="MILES FLOWN", s=0, at=0.0),
                  dict(k="count", a=0, b=22000, comma=True, s=0, at=0.3, dur=1.5, size=210),
                  dict(k="gap", h=40),
                  dict(k="item", t="7,000 TO GO", sub="ALL OF IT OVER THE PACIFIC", s=1, at=0.1, mark="none", size=80, c="accent")]),
        # 5 wide: a stand of palms (Gerome, 1855/56)
        dict(say=["On July second, they took off from Lae, New Guinea."],
             img=I + "palms.jpg", img_move=(1.00, 1.10, -0.3, 0.3), sat=1.0, gain=0.95, img_dim=0.46,
             els=[dict(k="label", t="JULY 2, 1937", s=0, at=0.0, c="ink"),
                  dict(k="big", t="LAE", s=0, at=0.45, size=170),
                  dict(k="italic", t="New Guinea", s=0, at=0.6)]),
        # 6 graphic: the target
        dict(say=["Their target was Howland Island, about twenty-five hundred miles away.",
                  "It is a speck of coral barely two miles long."],
             els=[dict(k="label", t="THE TARGET", s=0, at=0.0),
                  dict(k="big", t="HOWLAND\nISLAND", s=0, at=0.2, size=120),
                  dict(k="italic", t="about 2,500 miles away", s=0, at=0.6),
                  dict(k="gap", h=40),
                  dict(k="item", t="2 MILES LONG", sub="BARELY. A SPECK OF CORAL", s=1, at=0.3, mark="none", size=80, c="accent")]),
        # 7 wide: a cutter beside a low island (AI illustration)
        dict(say=["The Coast Guard cutter Itasca waited there to guide her in."],
             img=I + "cutter.jpg", win=((576, 1024, 1150), (600, 1090, 1000)), sea=dict(horizon=1242, amp=2.6, par=40, depth=800, hull=(140, 600, 1290)), **A,
             els=[dict(k="label", t="WAITING AT HOWLAND", s=0, at=0.0, c="ink"),
                  dict(k="big", t="THE ITASCA", s=0, at=0.3, size=100),
                  dict(k="italic", t="U.S. Coast Guard cutter", s=0, at=0.5)]),
        # 8 close: a radio operator from behind (AI illustration)
        dict(say=["The ship could hear her voice.",
                  "But most of its replies never reached her."],
             img=I + "radio.jpg", win=((576, 900, 1010), (610, 950, 940)), **A,
             els=[dict(k="label", t="THE RADIO", s=0, at=0.0, c="ink"),
                  dict(k="big", t="SHE WAS\nHEARD", s=0, at=0.2, size=104),
                  dict(k="italic", t="Most replies never reached her.", s=1, at=0.25, c="ink")]),
        # 9 wide: a dark empty sea (Le Gray, 1857)
        dict(say=["Then she radioed: We must be on you but cannot see you.",
                  "Gas is running low."],
             img=I + "horizon.jpg", img_move=(1.08, 1.00, 0.0, 0.4), sea=dict(horizon=2030, amp=3.2, par=40, depth=1030), **D,
             els=[dict(k="label", t="HER MESSAGE", s=0, at=0.0, c="ink"),
                  dict(k="italic", t=Q("We must be on you\nbut cannot see you."), s=0, at=0.3, c="ink", size=66),
                  dict(k="gap", h=20),
                  dict(k="italic", t=Q("Gas is running low."), s=1, at=0.05, c="accent", size=66)]),
        # 10 graphic: the line
        dict(say=["At eight forty-three, she called again.",
                  "We are on the line one five seven, three three seven."],
             els=[dict(k="label", t="8:43 A.M.", s=0, at=0.0),
                  dict(k="italic", t="She called again.", s=0, at=0.4),
                  dict(k="gap", h=40),
                  dict(k="big", t="157 337", s=1, at=0.35, size=190, c="accent"),
                  dict(k="italic", t=Q("We are on the line 157 337."), s=1, at=0.1)]),
        # 11 medium: a dark cloud over the sea (Le Gray, 1856-57)
        dict(say=["We are running north and south.",
                  "It is her last confirmed message."],
             img=I + "clouds.jpg", img_move=(1.00, 1.10, 0.2, -0.3), **D,
             els=[dict(k="italic", t=Q("We are running\nnorth and south."), s=0, at=0.0, c="ink", size=66),
                  dict(k="gap", h=30),
                  dict(k="big", t="HER LAST\nMESSAGE", s=1, at=0.1, size=110, c="accent")]),
        # 12 wide: surf, and a steamer on the horizon (Homer, 1899)
        dict(say=["The Navy and Coast Guard searched for more than two weeks.",
                  "It cost about four million dollars.",
                  "No trace of the plane was found."],
             img=I + "search.jpg", img_move=(1.10, 1.00, 0.0, 0.2), sat=1.0, gain=0.72, img_dim=0.50,
             els=[dict(k="label", t="THE SEARCH", s=0, at=0.0, c="ink"),
                  dict(k="big", t="TWO WEEKS", s=0, at=0.4, size=96),
                  dict(k="italic", t="About $4 million", s=1, at=0.3),
                  dict(k="big", t="NOTHING FOUND", s=2, at=0.2, size=72, c="accent")]),
        # 13 graphic: declared dead
        dict(say=["In January nineteen thirty-nine, Amelia Earhart was declared legally dead."],
             els=[dict(k="label", t="JANUARY 1939", s=0, at=0.0),
                  dict(k="big", t="AMELIA\nEARHART", s=0, at=0.15, size=120),
                  dict(k="gap", h=30),
                  dict(k="italic", t="declared legally dead", s=0, at=0.6, c="accent", size=70)]),
        # 14 close: dark surf under a storm sky (Courbet)
        dict(say=["The Navy concluded that the Electra ran out of fuel and crashed into the sea."],
             img=I + "surf.jpg", img_move=(1.00, 1.12, 0.0, 0.5), sat=1.0, gain=1.15, img_dim=0.44,
             els=[dict(k="label", t="THE NAVY'S CONCLUSION", s=0, at=0.0, c="ink"),
                  dict(k="big", t="OUT OF FUEL", s=0, at=0.35, size=96),
                  dict(k="italic", t="Crashed into the sea.", s=0, at=0.7)]),
        # 15 wide: a broken overcast sky (Marville, 1855-56)
        dict(say=["But one detail does not fit.",
                  "After she vanished, radio listeners reported a woman's distress calls."],
             img=I + "overcast.jpg", img_move=(1.10, 1.00, -0.2, -0.3), **D,
             els=[dict(k="label", t="ONE DETAIL DOES NOT FIT", s=0, at=0.0, c="ink"),
                  dict(k="big", t="DISTRESS\nCALLS", s=1, at=0.35, size=120, c="accent"),
                  dict(k="italic", t="reported after she vanished", s=1, at=0.6)]),
        # 16 medium: a palm in the wind (Homer, 1898)
        dict(say=["And in nineteen forty, human bones were found on Nikumaroro, about four hundred miles southeast of Howland."],
             img=I + "palm.jpg", img_move=(1.00, 1.10, 0.2, 0.4), **L,
             els=[dict(k="label", t="1940", s=0, at=0.0, c="ink"),
                  dict(k="big", t="HUMAN\nBONES", s=0, at=0.25, size=120),
                  dict(k="italic", t="Nikumaroro, 400 miles southeast", s=0, at=0.55)]),
        # 17 graphic: what the island gave up
        dict(say=["The bones were later lost.",
                  "Searchers there also found a broken jar that may have held freckle cream."],
             els=[dict(k="label", t="ON NIKUMARORO", s=0, at=0.0),
                  dict(k="item", t="THE BONES", sub="LATER LOST", s=0, at=0.1, mark="cross", size=80),
                  dict(k="item", t="A BROKEN JAR", sub="FRECKLE CREAM, PERHAPS", s=1, at=0.3, mark="none", size=80, c="accent")]),
        # 18 wide: an empty shore (La Farge, 1883)
        dict(say=["A third theory says she came down in the Japanese-held Marshall Islands and was taken to Saipan."],
             img=I + "shore.jpg", img_move=(1.00, 1.10, 0.3, 0.3), sat=1.0, gain=0.72, img_dim=0.50,
             els=[dict(k="label", t="A THIRD THEORY", s=0, at=0.0, c="ink"),
                  dict(k="big", t="CAPTURED?", s=0, at=0.1, size=120),
                  dict(k="italic", t="The Marshall Islands, then Saipan", s=0, at=0.5)]),
        # 19 medium: sea cliffs (Bedford, 1870s)
        dict(say=["Sonar has scanned the deep seabed near Howland.",
                  "In twenty twenty-four, one promising image proved to be a rock formation."],
             img=I + "rocks.jpg", img_move=(1.00, 1.10, 0.3, 0.3), sat=1.0, gain=0.60, img_dim=0.56,
             els=[dict(k="label", t="SONAR NEAR HOWLAND", s=0, at=0.0, c="ink"),
                  dict(k="big", t="2024", s=1, at=0.05, size=140),
                  dict(k="italic", t="One image: a rock formation.", s=1, at=0.5, c="ink")]),
        # 20 graphic: the 2026 expedition
        dict(say=["In October twenty twenty-six, an expedition examined a shape seen in satellite images of Nikumaroro."],
             els=[dict(k="label", t="OCTOBER 2026", s=0, at=0.0),
                  dict(k="big", t="NIKUMARORO", s=0, at=0.3, size=104),
                  dict(k="gap", h=20),
                  dict(k="italic", t="A shape seen\nin satellite images", s=0, at=0.6)]),
        # 21 close: palmetto fronds (Sargent, 1917)
        dict(say=["It was not a plane.",
                  "It was most likely fallen trees."],
             img=I + "palmettos.jpg", img_move=(1.12, 1.00, 0.0, 0.3), sat=1.0, gain=0.62, img_dim=0.60,
             els=[dict(k="big", t="NOT A PLANE", s=0, at=0.0, size=104, c="ink"),
                  dict(k="italic", t="Most likely fallen trees.", s=1, at=0.2)]),
        # 22 wide: an empty sea under heavy cloud (Le Gray, 1856)
        dict(say=["Nearly ninety years on, no confirmed trace of the plane has been found."],
             img=I + "empty.jpg", img_move=(1.08, 1.00, 0.2, 0.4), sea=dict(horizon=1925, amp=3.0, par=40, depth=920), **D,
             els=[dict(k="label", t="NEARLY 90 YEARS ON", s=0, at=0.0, c="ink"),
                  dict(k="big", t="NO TRACE", s=0, at=0.4, size=140)]),
        # 23 the ending: back to the opening sea, framed closer; the question, then the follow prompt
        dict(say=["Lost at sea, cast away on an island, or captured.",
                  "What do you think happened?"],
             img=I + "sea.jpg", win=((900, 1750, 1300), (860, 1850, 1120)), sea=dict(horizon=1700, amp=3.2, par=40, depth=1280), sat=1.0, gain=0.80, img_dim=0.44,
             els=[dict(k="label", t="AMELIA EARHART, 1937", s=0, at=0.0, c="ink"),
                  dict(k="big", t="LOST AT SEA, CAST AWAY\nOR CAPTURED", s=0, at=0.2, size=58),
                  dict(k="gap", h=30),
                  dict(k="italic", t="What do you think happened?", s=1, at=1.04, c="ink", size=72)]),
    ])
