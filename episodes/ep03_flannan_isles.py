"""Episode 3: The Flannan Isles lighthouse (1900). 23 shots, 18 on pictures, 5 graphic.
Facts and image origins: episodes/ep03_sources.md. The photographs are illustrative: none was taken on the
Flannan Isles and none shows anything from 1900. Scene 1 is an AI illustration (engraving style)."""
I = "images/ep03/"
EP = dict(
    number=3, theme="frost", header="HYSTORI MISTORY", title="The Flannan Isles Lighthouse",
    scenes=[
        # 1 wide: the illustration of a lighthouse on its rock
        dict(say=["In nineteen hundred, three keepers vanished from the Flannan Isles lighthouse.",
                  "No trace of them has ever been found."],
             img=I + "lighthouse.jpg", win=((576, 1024, 1150), (576, 1000, 1010)), sat=0.6, cold=True, gain=0.95, img_dim=0.42,
             els=[dict(k="label", t="1900: THREE KEEPERS VANISH", s=0, at=0.0, c="ink"),
                  dict(k="big", t="FLANNAN ISLES", s=0, at=0.0, size=112)]),
        # 2 wide: rocky islets on the horizon
        dict(say=["The Flannan Isles are a cluster of rocky islands in the Atlantic, west of Scotland's Outer Hebrides."],
             img=I + "stacks.jpg", img_move=(1.00, 1.10, 0.3, 0.2), sat=0.25, cold=True, gain=0.85, img_dim=0.40,
             els=[dict(k="label", t="IN THE ATLANTIC", s=0, at=0.1, c="ink"),
                  dict(k="italic", t="west of Scotland's\nOuter Hebrides", s=0, at=0.5)]),
        # 3 medium, from above: a steep grassy islet
        dict(say=["The lighthouse stood on the largest, Eilean Mor."],
             img=I + "skerries.jpg", win=((1900, 1450, 1600), (1850, 1500, 1450)), sat=0.25, cold=True, gain=0.8, img_dim=0.44,
             els=[dict(k="label", t="THE LARGEST ISLAND", s=0, at=0.0, c="ink"),
                  dict(k="big", t="EILEAN MOR", s=0, at=0.45, size=110, c="accent")]),
        # 4 close: a lighthouse lens
        dict(say=["Its lamp was first lit in December, eighteen ninety-nine.",
                  "One year later, it went dark."],
             img=I + "lens.jpg", win=((1750, 2500, 2300), (1800, 2700, 1900)), sat=0.35, cold=True, gain=0.9, img_dim=0.42,
             els=[dict(k="label", t="FIRST LIT", s=0, at=0.1, c="ink"),
                  dict(k="big", t="DECEMBER 1899", s=0, at=0.3, size=100),
                  dict(k="italic", t="One year later, it went dark.", s=1, at=0.1)]),
        # 5 graphic: the three men
        dict(say=["Three men were on duty.", "James Ducat.", "Thomas Marshall.", "Donald McArthur."],
             els=[dict(k="label", t="ON DUTY", s=0, at=0.0),
                  dict(k="dots", n=3, s=0, at=0.2, cols=3, pitch=90),
                  dict(k="gap", h=30),
                  dict(k="big", t="JAMES DUCAT", s=1, at=0.0, size=90),
                  dict(k="big", t="THOMAS MARSHALL", s=2, at=0.0, size=90),
                  dict(k="big", t="DONALD McARTHUR", s=3, at=0.0, size=90)]),
        # 6 wide: a dark sea at night
        dict(say=["On the night of December fifteenth, a passing steamer saw no light from the island."],
             img=I + "nightsea.jpg", img_move=(1.00, 1.10, 0.0, 0.4), sea=dict(horizon=3350, amp=3.2, par=40, depth=1100),
             sat=0.6, gain=1.5, img_dim=0.5,
             els=[dict(k="label", t="DECEMBER 15, 1900", s=0, at=0.0, c="ink"),
                  dict(k="big", t="NO LIGHT", s=0, at=0.6, size=150, c="accent")]),
        # 7 graphic: eleven days
        dict(say=["It was eleven more days before a ship reached the island."],
             els=[dict(k="label", t="DAYS BEFORE A SHIP CAME", s=0, at=0.0),
                  dict(k="count", a=0, b=11, s=0, at=0.1, dur=1.6, size=300)]),
        # 8 wide, from above: a rocky shore
        dict(say=["On December twenty-sixth, the relief ship Hesperus arrived.",
                  "She signalled.", "No one answered."],
             img=I + "cliffs.jpg", img_move=(1.10, 1.00, 0.2, 0.3), sat=0.25, cold=True, gain=0.8, img_dim=0.42,
             els=[dict(k="label", t="DECEMBER 26", s=0, at=0.0, c="ink"),
                  dict(k="italic", t="The relief ship Hesperus arrived.", s=0, at=0.3),
                  dict(k="gap", h=16),
                  dict(k="big", t="NO ANSWER", s=2, at=0.1, size=130)]),
        # 9 medium: steps cut into a cliff
        dict(say=["Relief keeper Joseph Moore went ashore, and climbed to the lighthouse."],
             img=I + "steps.jpg", win=((1750, 2850, 1850), (1850, 2600, 1650)), sat=0.2, cold=True, gain=0.85, img_dim=0.44,
             els=[dict(k="label", t="THE RELIEF KEEPER", s=0, at=0.0, c="ink"),
                  dict(k="big", t="JOSEPH MOORE", s=0, at=0.15, size=104)]),
        # 10 close: a stopped clock
        dict(say=["Inside, he found no one.", "The clock had stopped."],
             img=I + "clock.jpg", img_move=(1.00, 1.12, -0.2, 0.2), sat=0.3, cold=True, gain=0.8, img_dim=0.46,
             els=[dict(k="big", t="NO ONE", s=0, at=0.4, size=150),
                  dict(k="italic", t="The clock had stopped.", s=1, at=0.1)]),
        # 11 close: an oil lamp
        dict(say=["The lamp was cleaned and filled, ready to be lit."],
             img=I + "lamp.jpg", win=((1500, 2500, 2400), (1560, 2800, 2000)), sat=0.35, cold=True, gain=0.85, img_dim=0.46,
             els=[dict(k="label", t="THE LAMP", s=0, at=0.0, c="ink"),
                  dict(k="italic", t="Cleaned and filled.\nReady to be lit.", s=0, at=0.3)]),
        # 12 medium: a coat on a hook
        dict(say=["Two sets of outdoor clothing were gone.",
                  "The third man's coat was still inside."],
             img=I + "coat.jpg", win=((1900, 2800, 1900), (1800, 3000, 1650)), sat=0.3, cold=True, gain=0.8, img_dim=0.44,
             els=[dict(k="big", t="TWO COATS GONE", s=0, at=0.2, size=100),
                  dict(k="italic", t="The third was still inside.", s=1, at=0.3)]),
        # 13 graphic: the record stops
        dict(say=["The log ended on December thirteenth.",
                  "Notes on a slate ran to the morning of the fifteenth.",
                  "After that, nothing."],
             els=[dict(k="label", t="THE RECORD", s=0, at=0.0),
                  dict(k="gap", h=20),
                  dict(k="item", t="DECEMBER 13", sub="LAST ENTRY IN THE LOG", s=0, at=0.2, mark="check", size=84),
                  dict(k="item", t="DECEMBER 15", sub="LAST NOTES ON A SLATE", s=1, at=0.3, mark="check", size=84),
                  dict(k="gap", h=30),
                  dict(k="big", t="THEN NOTHING.", s=2, at=0.1, size=110, c="accent")]),
        # 14 medium: iron railings above grey water
        dict(say=["At the west landing, there was damage.",
                  "Iron railings were twisted out of shape."],
             img=I + "railing.jpg", img_move=(1.00, 1.12, 0.3, 0.4), sat=0.3, cold=True, gain=0.7, img_dim=0.5,
             els=[dict(k="label", t="THE WEST LANDING", s=0, at=0.0, c="ink"),
                  dict(k="big", t="IRON RAILINGS\nTWISTED", s=1, at=0.1, size=100)]),
        # 15 close: blocks of stone at the water's edge
        dict(say=["A block of stone weighing about a ton had been moved."],
             img=I + "boulders.jpg", win=((1900, 2700, 1900), (1800, 2900, 1650)), sat=0.25, cold=True, gain=0.75, img_dim=0.46,
             els=[dict(k="label", t="A BLOCK OF STONE, ABOUT", s=0, at=0.0, c="ink"),
                  dict(k="big", t="ONE TON", s=0, at=0.35, size=170, c="accent"),
                  dict(k="italic", t="had been moved.", s=0, at=0.7)]),
        # 16 graphic: the height
        dict(say=["A lifebuoy had been torn from its ropes, one hundred and ten feet above the sea."],
             els=[dict(k="label", t="A LIFEBUOY, TORN AWAY", s=0, at=0.0),
                  dict(k="count", a=0, b=110, s=0, at=0.45, dur=1.4, size=300),
                  dict(k="big", t="FEET ABOVE THE SEA", s=0, at=0.7, size=84, c="accent")]),
        # 17 close: a wave breaking over rocks
        dict(say=["The investigator, Robert Muirhead, concluded that a huge wave had swept the men away."],
             img=I + "wave.jpg", img_move=(1.12, 1.00, 0.0, 0.3), sat=0.4, cold=True, gain=0.9, img_dim=0.44,
             els=[dict(k="label", t="THE OFFICIAL CONCLUSION", s=0, at=0.0, c="ink"),
                  dict(k="big", t="A HUGE WAVE", s=0, at=0.5, size=130)]),
        # 18 close: the coat again, tighter (the episode's one return)
        dict(say=["But one detail does not fit.",
                  "Why did the third man leave without his coat?"],
             img=I + "coat.jpg", win=((1750, 3300, 1250), (1700, 3200, 1050)), sat=0.2, cold=True, gain=0.9, img_dim=0.46,
             els=[dict(k="big", t="ONE DETAIL", s=0, at=0.2, size=130, c="accent"),
                  dict(k="italic", t="Why did the third man leave\nwithout his coat?", s=1, at=0.05)]),
        # 19 medium: a stone doorway open to the sea (the sign and rail below it are outside the frame)
        dict(say=["Some think he went looking for the others, and the sea took him too."],
             img=I + "doorway.jpg", win=((1650, 1200, 1260), (1650, 1300, 1150)), sat=0.25, cold=True, gain=0.8, img_dim=0.44,
             els=[dict(k="label", t="ONE THEORY", s=0, at=0.0, c="ink"),
                  dict(k="italic", t="He went looking for the others.", s=0, at=0.15)]),
        # 20 medium: a cliff above a stony shore
        dict(say=["Others suspect a fight at the cliff edge.",
                  "There is no evidence for it."],
             img=I + "cliff.jpg", img_move=(1.00, 1.10, -0.3, 0.2), sat=0.25, cold=True, gain=0.85, img_dim=0.44,
             els=[dict(k="label", t="ANOTHER", s=0, at=0.0, c="ink"),
                  dict(k="italic", t="A fight at the cliff edge?", s=0, at=0.3),
                  dict(k="gap", h=16),
                  dict(k="big", t="NO EVIDENCE", s=1, at=0.1, size=120)]),
        # 21 close, from above: an old book
        dict(say=["The legend adds an untouched meal and an overturned chair.",
                  "Both come from a poem, written twelve years later."],
             img=I + "book.jpg", win=((1500, 1924, 2160), (1500, 1924, 2000)), sat=0.2, cold=True, gain=0.6, img_dim=0.46,
             els=[dict(k="label", t="THE LEGEND ADDS", s=0, at=0.0, c="ink"),
                  dict(k="italic", t="a meal, and a fallen chair", s=0, at=0.3),
                  dict(k="big", t="A POEM, 1912", s=1, at=0.2, size=90, c="accent")]),
        # 22 graphic: the diary entries
        dict(say=["It also adds diary entries, full of fear and prayer.",
                  "Researchers have found no evidence they ever existed."],
             els=[dict(k="label", t="THE LEGEND ALSO ADDS", s=0, at=0.0),
                  dict(k="gap", h=20),
                  dict(k="item", t="DIARY ENTRIES", sub="FULL OF FEAR AND PRAYER", s=0, at=0.2, mark="none", size=84),
                  dict(k="gap", h=30),
                  dict(k="big", t="NO EVIDENCE\nTHEY EXISTED", s=1, at=0.3, size=110, c="accent")]),
        # 23 the ending: a lighthouse lantern against the sky; the question, then the follow prompt (runbook 3b)
        dict(say=["Three men.", "One empty lighthouse.",
                  "Was it one great wave, or something we will never know?"],
             img=I + "tower.jpg", win=((1500, 2000, 2300), (1500, 1750, 2000)), sat=0.15, cold=True, gain=0.6, img_dim=0.44,
             els=[dict(k="big", t="THREE MEN.", s=0, at=0.1, size=120),
                  dict(k="italic", t="One empty lighthouse.", s=1, at=0.1),
                  dict(k="gap", h=44),
                  dict(k="italic", t="What do you think\nhappened?", s=2, at=1.04, c="ink", size=72)]),
    ])
