"""Episode 10: The Dyatlov Pass (1959). 24 shots, 18 on pictures, 6 graphic. Standard opening (Monday).
Facts and image origins: episodes/ep10_sources.md. NO picture here shows the hikers, their tent, the pass or the
Urals: the group's own photographs have no clear licence, Wikimedia Commons was not tried after three days of refusals,
and Unsplash did not connect. Fourteen pictures are public-domain photographs, paintings and drawings from the
Metropolitan Museum of Art's open-access collection, used as atmosphere (snow passes, forest, a ravine, a night sky);
three are AI illustrations in an etching style (the tent, the footprints, the cedar and the dead fire). Every picture
is pulled toward one cold blue-grey tone (tools/prep_ep10.py). Scene 8 returns to scene 2's tent, framed wide."""
I = "images/ep10/"
L = dict(sat=1.0, gain=0.60, img_dim=0.50)           # pale photographs, watercolours and drawings
M = dict(sat=1.0, gain=0.78, img_dim=0.46)           # mid-toned pictures
D = dict(sat=1.0, gain=1.25, img_dim=0.42)           # dark paintings
A = dict(sat=1.0, gain=0.92, img_dim=0.42)           # the etching-style illustrations: dark sky, bright snow
Q = "\u201c{}\u201d".format
EP = dict(
    number=10, theme="frost", header="HYSTORI MISTORY", title="The Dyatlov Pass",
    scenes=[
        # 1 wide: a party crossing a snow pass under a peak (Bourne, 1860s)
        dict(say=["In nineteen fifty-nine, nine hikers fled their tent at Dyatlov Pass and died."],
             img=I + "pass.jpg", img_move=(1.00, 1.08, 0.0, 0.4), sat=1.0, gain=0.74, img_dim=0.48,
             els=[dict(k="label", t="1959: NINE HIKERS DEAD", s=0, at=0.0, c="ink"),
                  dict(k="big", t="DYATLOV\nPASS", s=0, at=0.0, size=124),
                  dict(k="italic", t="They fled their own tent.", s=0, at=0.0)]),
        # 2 close: the slit canvas of a tent (AI illustration)
        dict(say=["They had cut their way out from the inside.",
                  "Why they ran is still argued over."],
             img=I + "tent.jpg", win=((740, 1140, 820), (752, 1160, 720)), **A,
             els=[dict(k="label", t="THE TENT", s=0, at=0.0, c="ink"),
                  dict(k="big", t="CUT FROM\nINSIDE", s=0, at=0.2, size=110),
                  dict(k="italic", t="Why did they run?", s=1, at=0.2, c="accent")]),
        # 3 graphic: the party
        dict(say=["Ten skiers set out that January.",
                  "Most were students at the Ural Polytechnic Institute."],
             els=[dict(k="label", t="JANUARY 1959", s=0, at=0.0),
                  dict(k="count", a=0, b=10, s=0, at=0.1, dur=1.0, size=300),
                  dict(k="label", t="SKIERS", s=0, at=0.5),
                  dict(k="gap", h=30),
                  dict(k="big", t="URAL POLYTECHNIC\nINSTITUTE", s=1, at=0.3, size=72, c="accent")]),
        # 4 medium: a snow-capped mountain above dark firs (Thayer, 1917)
        dict(say=["Their leader was Igor Dyatlov, aged twenty-three.",
                  "Their goal was Mount Otorten, in the Ural Mountains."],
             img=I + "peak.jpg", img_move=(1.00, 1.10, 0.2, 0.3), sat=1.0, gain=1.30, img_dim=0.40,
             els=[dict(k="label", t="THE LEADER", s=0, at=0.0, c="ink"),
                  dict(k="big", t="IGOR DYATLOV", s=0, at=0.25, size=92),
                  dict(k="italic", t="aged 23", s=0, at=0.6),
                  dict(k="big", t="GOAL: MOUNT OTORTEN", s=1, at=0.3, size=60, c="accent")]),
        # 5 medium: a line of climbers on a snow slope (Bisson, 1861)
        dict(say=["One man, Yuri Yudin, fell ill and turned back.",
                  "Seven men and two women went on."],
             img=I + "ascent.jpg", img_move=(1.10, 1.00, 0.0, 0.3), **L,
             els=[dict(k="label", t="ONE TURNED BACK", s=0, at=0.0, c="ink"),
                  dict(k="italic", t="Yuri Yudin, ill", s=0, at=0.4),
                  dict(k="big", t="NINE WENT ON", s=1, at=0.2, size=104, c="accent")]),
        # 6 wide: a snow massif (Sargent, about 1909-11)
        dict(say=["On February first, they pitched their tent on a snowy slope.",
                  "The mountain's name is often translated as Dead Mountain."],
             img=I + "massif.jpg", img_move=(1.00, 1.10, -0.2, 0.4), **L,
             els=[dict(k="label", t="FEBRUARY 1, 1959", s=0, at=0.0, c="ink"),
                  dict(k="big", t="KHOLAT\nSYAKHL", s=0, at=0.4, size=104),
                  dict(k="italic", t=Q("Dead Mountain"), s=1, at=0.5, c="accent", size=70)]),
        # 7 wide: a snowfield under the moon (Farrer, 1869)
        dict(say=["That night, something drove all nine out into the dark."],
             img=I + "moon.jpg", img_move=(1.10, 1.00, 0.2, -0.2), sat=1.0, gain=0.85, img_dim=0.44,
             els=[dict(k="label", t="THAT NIGHT", s=0, at=0.0, c="ink"),
                  dict(k="big", t="ALL NINE\nLEFT", s=0, at=0.3, size=120)]),
        # 8 wide: the tent on the slope (AI illustration; the one return)
        dict(say=["Searchers found the tent on February twenty-sixth.",
                  "It had been slashed open from the inside."],
             img=I + "tent.jpg", win=((576, 1024, 1150), (600, 1090, 1010)), **A,
             els=[dict(k="label", t="THE SEARCH", s=0, at=0.0, c="ink"),
                  dict(k="big", t="FEBRUARY 26", s=0, at=0.3, size=104),
                  dict(k="italic", t="Slashed open from the inside.", s=1, at=0.2, c="ink")]),
        # 9 graphic: what was left
        dict(say=["Boots, warm clothes and food were still in place."],
             els=[dict(k="label", t="STILL IN THE TENT", s=0, at=0.0),
                  dict(k="item", t="BOOTS", s=0, at=0.0, mark="none", size=96),
                  dict(k="item", t="WARM CLOTHES", s=0, at=0.25, mark="none", size=96),
                  dict(k="item", t="FOOD", s=0, at=0.55, mark="none", size=96, c="accent")]),
        # 10 medium: footprints leading to a forest (AI illustration)
        dict(say=["Footprints led away across the snow.",
                  "Some of the hikers had left without shoes."],
             img=I + "tracks.jpg", win=((576, 1024, 1150), (576, 980, 1000)), **A,
             els=[dict(k="label", t="THE TRAIL", s=0, at=0.0, c="ink"),
                  dict(k="big", t="FOOTPRINTS", s=0, at=0.2, size=110),
                  dict(k="italic", t="Some without shoes.", s=1, at=0.3, c="accent")]),
        # 11 close: the foot of a cedar and a dead fire (AI illustration)
        dict(say=["Under a cedar tree, beside a dead campfire, lay two men in their underwear."],
             img=I + "cedar.jpg", win=((560, 1000, 1150), (620, 1280, 900)), sat=1.0, gain=1.10, img_dim=0.42,
             els=[dict(k="label", t="UNDER A CEDAR", s=0, at=0.0, c="ink"),
                  dict(k="big", t="TWO MEN", s=0, at=0.45, size=120),
                  dict(k="italic", t="A dead fire. Only underwear.", s=0, at=0.7)]),
        # 12 medium: pines under snow (photograph, 1880s-90s)
        dict(say=["Three more, Dyatlov among them, lay between the tree and the tent.",
                  "All five appeared to have frozen to death."],
             img=I + "pines.jpg", img_move=(1.00, 1.10, -0.2, 0.3), sat=1.0, gain=0.90, img_dim=0.44,
             els=[dict(k="label", t="BETWEEN TREE AND TENT", s=0, at=0.0, c="ink"),
                  dict(k="big", t="THREE MORE", s=0, at=0.1, size=110),
                  dict(k="italic", t="Five dead of cold, it appeared.", s=1, at=0.2, c="ink")]),
        # 13 wide: a mountain ravine (Vigier, 1853)
        dict(say=["The last four were not found until May.",
                  "They lay in a ravine, under deep snow."],
             img=I + "gorge.jpg", img_move=(1.08, 1.00, 0.2, 0.4), **L,
             els=[dict(k="label", t="MAY 1959", s=0, at=0.0, c="ink"),
                  dict(k="big", t="THE LAST\nFOUR", s=0, at=0.2, size=120),
                  dict(k="italic", t="In a ravine, under deep snow.", s=1, at=0.3)]),
        # 14 close: snow on dark boulders (Courbet, about 1865)
        dict(say=["But one detail does not fit.",
                  "Three of them had not simply frozen."],
             img=I + "boulders.jpg", img_move=(1.00, 1.12, 0.0, 0.3), **D,
             els=[dict(k="label", t="ONE DETAIL DOES NOT FIT", s=0, at=0.0, c="ink"),
                  dict(k="big", t="NOT THE\nCOLD", s=1, at=0.2, size=124, c="accent")]),
        # 15 graphic: the injuries
        dict(say=["They had a fractured skull and broken ribs.",
                  "The force was compared to a car crash."],
             els=[dict(k="label", t="THE INJURIES", s=0, at=0.0),
                  dict(k="item", t="A FRACTURED SKULL", s=0, at=0.15, mark="none", size=80),
                  dict(k="item", t="BROKEN RIBS", s=0, at=0.6, mark="none", size=80),
                  dict(k="gap", h=40),
                  dict(k="italic", t="A force compared to", s=1, at=0.0),
                  dict(k="big", t="A CAR CRASH", s=1, at=0.45, size=110, c="accent")]),
        # 16 medium: a dark winter forest (Rousseau)
        dict(say=["Yet there were no outward wounds to match.",
                  "One woman was missing her tongue.",
                  "Traces of radiation were found on some of the clothing."],
             img=I + "forest.jpg", img_move=(1.10, 1.00, -0.2, 0.2), sat=1.0, gain=2.3, img_dim=0.36,
             els=[dict(k="big", t="NO OUTWARD\nWOUNDS", s=0, at=0.2, size=104, c="ink"),
                  dict(k="italic", t="One woman's tongue was missing.", s=1, at=0.2, c="ink"),
                  dict(k="big", t="TRACES OF RADIATION", s=2, at=0.1, size=64, c="accent")]),
        # 17 graphic: the 1959 verdict
        dict(say=["Soviet investigators blamed a compelling natural force.",
                  "Then the files were locked away for years."],
             els=[dict(k="label", t="THE 1959 VERDICT", s=0, at=0.0),
                  dict(k="italic", t=Q("a compelling\nnatural force"), s=0, at=0.4, c="ink", size=88),
                  dict(k="gap", h=40),
                  dict(k="big", t="FILES LOCKED AWAY", s=1, at=0.3, size=76, c="accent")]),
        # 18 wide: a storm cloud (Denis, about 1786-1806)
        dict(say=["Theories filled the silence: a secret weapons test, a yeti, even a U.F.O."],
             img=I + "storm.jpg", img_move=(1.00, 1.10, 0.0, -0.2), sat=1.0, gain=0.80, img_dim=0.46,
             els=[dict(k="label", t="THE THEORIES", s=0, at=0.0, c="ink"),
                  dict(k="big", t="A WEAPONS TEST", s=0, at=0.38, size=84),
                  dict(k="big", t="A YETI", s=0, at=0.68, size=84),
                  dict(k="big", t="A UFO", s=0, at=0.86, size=84, c="accent")]),
        # 19 wide: a glacier pouring down a valley (Coghill, 1850s)
        dict(say=["In twenty nineteen, Russia reopened the case.",
                  "A year later, prosecutors gave their answer: an avalanche."],
             img=I + "glacier.jpg", img_move=(1.10, 1.00, 0.0, 0.4), **L,
             els=[dict(k="label", t="2019: CASE REOPENED", s=0, at=0.0, c="ink"),
                  dict(k="italic", t="2020: the prosecutors' answer", s=1, at=0.0),
                  dict(k="big", t="AVALANCHE", s=1, at=0.6, size=124, c="accent")]),
        # 20 graphic: the study
        dict(say=["In twenty twenty-one, two scientists in Switzerland tested that idea."],
             els=[dict(k="label", t="2021", s=0, at=0.0),
                  dict(k="big", t="A SWISS\nSTUDY", s=0, at=0.3, size=130),
                  dict(k="italic", t="Could a slab of snow do this?", s=0, at=0.65, c="accent")]),
        # 21 close: broken snow and ice (Sargent, about 1908-9)
        dict(say=["They found that a small slab of snow could have slid, hours after the hikers cut into the slope."],
             img=I + "ice.jpg", img_move=(1.00, 1.12, 0.2, 0.4), **L,
             els=[dict(k="label", t="WHAT THEY FOUND", s=0, at=0.0, c="ink"),
                  dict(k="big", t="A SMALL SLAB\nOF SNOW", s=0, at=0.2, size=96),
                  dict(k="italic", t="hours after they cut the slope", s=0, at=0.6)]),
        # 22 medium: a mountain valley under snow (Kensett)
        dict(say=["In twenty twenty-two, an expedition filmed traces of two slab avalanches nearby."],
             img=I + "valley.jpg", img_move=(1.08, 1.00, -0.2, 0.3), **L,
             els=[dict(k="label", t="2022: NEAR THE PASS", s=0, at=0.0, c="ink"),
                  dict(k="big", t="TWO SLAB\nAVALANCHES", s=0, at=0.5, size=96),
                  dict(k="italic", t="filmed by an expedition", s=0, at=0.75)]),
        # 23 graphic: the scientists' own verdict
        dict(say=["Even so, the scientists do not claim to have solved it."],
             els=[dict(k="label", t="THE SCIENTISTS' OWN VERDICT", s=0, at=0.0),
                  dict(k="big", t="NOT\nSOLVED", s=0, at=0.35, size=170, c="accent")]),
        # 24 the ending: a snow face (Sargent, 1873); the question, then the follow prompt
        dict(say=["An avalanche, a secret test, or something else.",
                  "What do you think happened?"],
             img=I + "face.jpg", img_move=(1.00, 1.08, 0.0, 0.5), sat=1.0, gain=0.62, img_dim=0.52,
             els=[dict(k="big", t="AN AVALANCHE, A SECRET TEST\nOR SOMETHING ELSE", s=0, at=0.1, size=52),
                  dict(k="gap", h=30),
                  dict(k="italic", t="What do you think\nhappened?", s=1, at=1.04, c="ink", size=72)]),
    ])
