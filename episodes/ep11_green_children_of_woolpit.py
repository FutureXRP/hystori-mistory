"""Episode 11: The Green Children of Woolpit (1100s). 24 shots, 21 on pictures, 3 graphic. Evidence-first opening
(Tuesday; Growth playbook, active experiment 2): sentence 1 names the case, sentences 2 and 3 are two physical details
(the clothes; the food), each its own shot on three different pictures (wide, object, medium); scene-setting starts at
sentence 4. Facts and image origins: episodes/ep11_sources.md. Two pictures show a real place in the story: scenes 6
and 13 are 1850s photographs of the abbey at Bury St Edmunds, whose bells the chronicle mentions. NO picture shows
Woolpit or the children. Fifteen more are public-domain objects, paintings, prints and one photograph from the
Metropolitan Museum of Art's open-access collection (five of them made in the 1100s or 1200s), used as atmosphere;
three are AI illustrations in a woodcut style (the children, the pit, the girl). Every picture is printed in one dark
green ink (tools/prep_ep11.py). Scene 24 returns to scene 1's children, framed close."""
I = "images/ep11/"
L = dict(sat=1.0, gain=0.68, img_dim=0.50)           # pale photographs and drawings
M = dict(sat=1.0, gain=0.80, img_dim=0.46)           # mid-toned pictures and museum objects
D = dict(sat=1.0, gain=1.25, img_dim=0.42)           # dark paintings and prints
A = dict(sat=1.0, gain=1.10, img_dim=0.40)           # the woodcut-style illustrations: black ground, green line
EP = dict(
    number=11, theme="timber", header="HYSTORI MISTORY", title="The Green Children of Woolpit",
    scenes=[
        # 1 wide: two children at the edge of a grain field, a village beyond (AI illustration)
        dict(say=["In medieval England, two green-skinned children appeared in the village of Woolpit."],
             img=I + "children.jpg", win=((576, 1060, 1150), (576, 1130, 1000)), **A,
             els=[dict(k="label", t="WOOLPIT, ENGLAND: THE 1100s", s=0, at=0.0, c="ink"),
                  dict(k="big", t="THE GREEN\nCHILDREN", s=0, at=0.0, size=116),
                  dict(k="italic", t="Two children with green skin.", s=0, at=0.0)]),
        # 2 close object: a patterned silk of the late 1100s or early 1200s
        dict(say=["Their clothes were of a strange colour and an unknown cloth."],
             img=I + "cloth.jpg", img_move=(1.12, 1.00, 0.2, 0.2), sat=1.0, gain=0.80, img_dim=0.50,
             els=[dict(k="label", t="THEIR CLOTHES", s=0, at=0.0, c="ink"),
                  dict(k="big", t="AN UNKNOWN\nCLOTH", s=0, at=0.45, size=108, c="accent")]),
        # 3 medium: a countrywoman at a bare table (Lhermitte, 1874)
        dict(say=["For days they refused all food, then ate only raw beans."],
             img=I + "table.jpg", img_move=(1.00, 1.10, -0.2, 0.4), sat=1.0, gain=1.00, img_dim=0.46,
             els=[dict(k="label", t="FOR DAYS: NO FOOD", s=0, at=0.0, c="ink"),
                  dict(k="big", t="ONLY RAW\nBEANS", s=0, at=0.55, size=116, c="accent")]),
        # 4 object: a gilded figure of a man writing, made about 1150-60
        dict(say=["The story comes from two chroniclers: William of Newburgh and Ralph of Coggeshall."],
             img=I + "scribe.jpg", img_move=(1.00, 1.12, 0.0, 0.3), **M,
             els=[dict(k="label", t="TWO CHRONICLERS", s=0, at=0.0, c="ink"),
                  dict(k="big", t="WILLIAM OF NEWBURGH", s=0, at=0.40, size=62),
                  dict(k="big", t="RALPH OF COGGESHALL", s=0, at=0.70, size=62, c="accent")]),
        # 5 graphic: the reign
        dict(say=["William set it in the reign of King Stephen, in the eleven hundreds."],
             els=[dict(k="label", t="WILLIAM'S DATE", s=0, at=0.0),
                  dict(k="big", t="KING\nSTEPHEN", s=0, at=0.35, size=150),
                  dict(k="rule"),
                  dict(k="big", t="1135 \u2013 1154", s=0, at=0.7, size=96, c="accent")]),
        # 6 wide: the Abbey Gate at Bury St Edmunds (photograph, 1858)
        dict(say=["Woolpit lies in Suffolk, a few miles from Bury Saint Edmunds."],
             img=I + "gate.jpg", img_move=(1.10, 1.00, 0.0, 0.5), **L,
             els=[dict(k="label", t="SUFFOLK, ENGLAND", s=0, at=0.0, c="ink"),
                  dict(k="big", t="WOOLPIT", s=0, at=0.05, size=130),
                  dict(k="italic", t="a few miles from\nBury St Edmunds", s=0, at=0.5, c="ink")]),
        # 7 close: a pit at the edge of a harvested field (AI illustration)
        dict(say=["It took its name from old pits dug to trap wolves."],
             img=I + "pit.jpg", win=((576, 1024, 1150), (600, 1200, 940)), **A,
             els=[dict(k="label", t="THE NAME", s=0, at=0.0, c="ink"),
                  dict(k="big", t="WOLF PITS", s=0, at=0.45, size=130, c="accent")]),
        # 8 wide: reapers cutting grain (Bruegel, 1565)
        dict(say=["At harvest time, reapers found a boy and a girl beside one of them."],
             img=I + "harvest.jpg", win=((800, 1422, 1590), (760, 1670, 1300)), sat=1.0, gain=0.90, img_dim=0.46,
             els=[dict(k="label", t="AT HARVEST TIME", s=0, at=0.0, c="ink"),
                  dict(k="big", t="A BOY\nAND A GIRL", s=0, at=0.35, size=110),
                  dict(k="italic", t="found by reapers, beside a pit", s=0, at=0.65)]),
        # 9 object: a walrus-ivory chess knight, English, about 1250
        dict(say=["No one could understand a word they said.",
                  "They were taken to the house of a local knight."],
             img=I + "knight.jpg", img_move=(1.00, 1.12, 0.0, 0.5), **M,
             els=[dict(k="big", t="NO ONE\nUNDERSTOOD THEM", s=0, at=0.15, size=76),
                  dict(k="label", t="TAKEN TO A KNIGHT'S HOUSE", s=1, at=0.2, c="ink"),
                  dict(k="italic", t="Sir Richard de Calne", s=1, at=0.55, c="accent")]),
        # 10 close: bread on a table (Flegel, about 1625-30)
        dict(say=["Bread was set before them.",
                  "They would not touch it."],
             img=I + "bread.jpg", win=((900, 1600, 1790), (1060, 2140, 1070)), sat=1.0, gain=1.35, img_dim=0.42,
             els=[dict(k="label", t="BREAD WAS SET BEFORE THEM", s=0, at=0.0, c="ink"),
                  dict(k="big", t="UNTOUCHED", s=1, at=0.2, size=124, c="accent")]),
        # 11 medium: country people shelling beans (photograph, 1851)
        dict(say=["Given bean plants, they searched the stalks and not the pods."],
             img=I + "beans.jpg", win=((774, 1376, 1540), (800, 1690, 1180)), sat=1.0, gain=0.85, img_dim=0.50,
             els=[dict(k="label", t="GIVEN BEAN PLANTS", s=0, at=0.0, c="ink"),
                  dict(k="big", t="THEY SEARCHED\nTHE STALKS", s=0, at=0.35, size=88),
                  dict(k="italic", t="not the pods", s=0, at=0.75, c="accent", size=70)]),
        # 12 graphic: the change
        dict(say=["For a long time, beans were all they ate.",
                  "Slowly, they took other food.",
                  "The green faded."],
             els=[dict(k="label", t="FOR A LONG TIME", s=0, at=0.0),
                  dict(k="big", t="ONLY BEANS", s=0, at=0.3, size=130),
                  dict(k="gap", h=30),
                  dict(k="italic", t="Slowly, other food.", s=1, at=0.2, c="ink"),
                  dict(k="gap", h=30),
                  dict(k="big", t="THE GREEN\nFADED", s=2, at=0.1, size=130, c="accent")]),
        # 13 wide: the ruined abbey church at Bury St Edmunds, headstones in front (photograph, 1857)
        dict(say=["The boy sickened and soon died.",
                  "The girl lived.",
                  "She learned English."],
             img=I + "abbey.jpg", img_move=(1.00, 1.10, 0.2, 0.5), **L,
             els=[dict(k="label", t="THE BOY", s=0, at=0.0, c="ink"),
                  dict(k="big", t="DIED SOON AFTER", s=0, at=0.45, size=78),
                  dict(k="label", t="THE GIRL LIVED", s=1, at=0.0, c="ink"),
                  dict(k="big", t="LEARNED ENGLISH", s=2, at=0.2, size=78, c="accent")]),
        # 14 medium: a young woman in a doorway at dusk, seen from behind (AI illustration)
        dict(say=["But the strangest part was still to come: her own account."],
             img=I + "girl.jpg", win=((576, 1100, 1150), (576, 1235, 900)), sat=1.0, gain=1.25, img_dim=0.40,
             els=[dict(k="label", t="THE STRANGEST PART", s=0, at=0.0, c="ink"),
                  dict(k="big", t="HER OWN\nACCOUNT", s=0, at=0.6, size=120, c="accent")]),
        # 15 wide: a river landscape after sunset (van der Neer, 1650s)
        dict(say=["She said they came from a land where the sun never rose.",
                  "The light there was like twilight."],
             img=I + "dusk.jpg", img_move=(1.10, 1.00, -0.2, 0.3), sat=1.0, gain=1.20, img_dim=0.42,
             els=[dict(k="label", t="WHERE THEY CAME FROM", s=0, at=0.0, c="ink"),
                  dict(k="big", t="NO SUNRISE", s=0, at=0.55, size=120),
                  dict(k="italic", t="Only a light like twilight.", s=1, at=0.2, c="accent")]),
        # 16 medium: the inside of a wood at evening (Whittredge, 1876)
        dict(say=["William calls it Saint Martin's Land.",
                  "In Ralph's version, everything there was green."],
             img=I + "woods.jpg", img_move=(1.00, 1.12, 0.0, 0.2), sat=1.0, gain=1.30, img_dim=0.42,
             els=[dict(k="label", t="WILLIAM'S NAME FOR IT", s=0, at=0.0, c="ink"),
                  dict(k="big", t="ST MARTIN'S\nLAND", s=0, at=0.35, size=110),
                  dict(k="italic", t="Ralph: everything was green.", s=1, at=0.3, c="accent")]),
        # 17 medium: herdsmen resting beside cattle (Cuyp, about 1655-60)
        dict(say=["They were minding their father's animals when they heard a sound like bells."],
             img=I + "herd.jpg", win=((900, 1600, 1790), (1000, 1900, 1450)), sat=1.0, gain=1.05, img_dim=0.44,
             els=[dict(k="label", t="WITH THEIR FATHER'S ANIMALS", s=0, at=0.0, c="ink"),
                  dict(k="big", t="A SOUND\nLIKE BELLS", s=0, at=0.55, size=116, c="accent")]),
        # 18 wide: a river pouring from a cave mouth (Courbet, 1864)
        dict(say=["One chronicler has them appear in the fields at once.",
                  "The other has them walk out through a cavern."],
             img=I + "cave.jpg", img_move=(1.12, 1.00, 0.0, 0.2), sat=1.0, gain=1.30, img_dim=0.42,
             els=[dict(k="italic", t="William: in the fields, at once", s=0, at=0.3, c="ink"),
                  dict(k="label", t="RALPH", s=1, at=0.0, c="ink"),
                  dict(k="big", t="THROUGH\nA CAVERN", s=1, at=0.4, size=110, c="accent")]),
        # 19 medium: a Flemish village (drawing, about 1570-1629)
        dict(say=["Many historians read the story as folklore.",
                  "In nineteen ninety-eight, Paul Harris proposed lost children of persecuted Flemish immigrants."],
             img=I + "flemish.jpg", img_move=(1.00, 1.10, 0.2, 0.4), **L,
             els=[dict(k="big", t="FOLKLORE?", s=0, at=0.3, size=110),
                  dict(k="label", t="PAUL HARRIS, 1998", s=1, at=0.0, c="ink"),
                  dict(k="big", t="LOST FLEMISH\nCHILDREN?", s=1, at=0.5, size=92, c="accent")]),
        # 20 graphic: the colour
        dict(say=["Their colour is put down to green sickness, an anaemia brought on by hunger."],
             els=[dict(k="label", t="THE COLOUR", s=0, at=0.0),
                  dict(k="big", t="GREEN\nSICKNESS", s=0, at=0.3, size=150, c="accent"),
                  dict(k="gap", h=30),
                  dict(k="italic", t="an anaemia brought on by hunger", s=0, at=0.6, c="ink")]),
        # 21 object: a mounted knight in copper alloy, about 1250
        dict(say=["Critics answer that an educated knight would have recognised Flemish."],
             img=I + "rider.jpg", img_move=(1.12, 1.00, 0.0, -0.2), **M,
             els=[dict(k="label", t="THE OBJECTION", s=0, at=0.0, c="ink"),
                  dict(k="big", t="A KNIGHT WOULD\nKNOW FLEMISH", s=0, at=0.4, size=84, c="accent")]),
        # 22 wide: a tower on a hill under the stars (Palmer, 1879)
        dict(say=["Others have suggested a world beneath the earth, or even another planet."],
             img=I + "tower.jpg", img_move=(1.00, 1.10, 0.2, 0.0), sat=1.0, gain=1.50, img_dim=0.40,
             els=[dict(k="label", t="OTHER IDEAS", s=0, at=0.0, c="ink"),
                  dict(k="big", t="A WORLD\nBELOW?", s=0, at=0.3, size=104),
                  dict(k="big", t="ANOTHER PLANET?", s=0, at=0.75, size=78, c="accent")]),
        # 23 close: a hand writing at a desk, enamel of about 1175-1200
        dict(say=["William himself long doubted the story.",
                  "He wrote that so many witnesses compelled him to believe it."],
             img=I + "writing.jpg", img_move=(1.00, 1.10, 0.0, 0.5), sat=1.0, gain=1.00, img_dim=0.44,
             els=[dict(k="label", t="WILLIAM OF NEWBURGH", s=0, at=0.0, c="ink"),
                  dict(k="big", t="HE DOUBTED IT", s=0, at=0.3, size=96),
                  dict(k="italic", t="Then, so many witnesses:", s=1, at=0.2, c="ink"),
                  dict(k="big", t="COMPELLED TO BELIEVE", s=1, at=0.55, size=62, c="accent")]),
        # 24 the ending: the two children again, close (the one return); the question, then the follow prompt
        dict(say=["Lost children, an old folk tale, or something stranger.",
                  "What do you think happened?"],
             img=I + "children.jpg", win=((500, 1240, 900), (510, 1310, 800)), sat=1.0, gain=1.00, img_dim=0.50,
             els=[dict(k="big", t="LOST CHILDREN, A FOLK TALE\nOR SOMETHING STRANGER", s=0, at=0.1, size=52),
                  dict(k="gap", h=30),
                  dict(k="italic", t="What do you think\nhappened?", s=1, at=1.04, c="ink", size=72)]),
    ])
