"""Episode 6: The Princes in the Tower (1483). 23 shots, 19 on pictures, 4 graphic.
Facts and image origins: episodes/ep06_sources.md. No picture here shows the princes or the events of 1483.
Fifteen are public-domain works from the Metropolitan Museum of Art's open-access collection: Hollar's etchings of the
Tower of London, Westminster and London, a gold coin of Edward IV, a genealogical roll of the kings of England made in
his reign, a Tudor stained-glass badge, a 1730s medal, a Burgkmair woodcut, a Duerer engraving, an 1845 photograph of
Westminster Abbey and others. Scenes 12, 13 and 15 are AI illustrations in an engraving style. Every picture is pulled
toward one sepia tone; several have a band of their own paper tone added above the crop so the lettering clears the
subject (tools/prep_ep06.py). Scene 23 returns to scene 1's etching, framed on the White Tower."""
I = "images/ep06/"
P = dict(sat=1.0, gain=0.62, img_dim=0.5)            # light paper prints
A = dict(sat=0.8, gain=1.0, img_dim=0.5)             # the three illustrations
EP = dict(
    number=6, theme="sepia", header="HYSTORI MISTORY", title="The Princes in the Tower",
    scenes=[
        # 1 wide: the Tower of London from the river (Hollar)
        dict(say=["In fourteen eighty-three, the Princes in the Tower vanished without a trace.",
                  "No one has ever proved what happened."],
             img=I + "tower.jpg", win=((720, 1230, 1340), (700, 1200, 1240)), **P,
             els=[dict(k="label", t="LONDON, 1483", s=0, at=0.0, c="ink"),
                  dict(k="big", t="THE PRINCES\nIN THE TOWER", s=0, at=0.0, size=100),
                  dict(k="italic", t="Two boys vanished.", s=0, at=0.0)]),
        # 2 close: a gold coin of Edward IV
        dict(say=["That April, King Edward the Fourth died.",
                  "His heir was his son Edward, aged twelve."],
             img=I + "coin.jpg", img_move=(1.00, 1.10, 0.0, 0.4), sat=1.0, gain=0.7, img_dim=0.46,
             els=[dict(k="label", t="APRIL 1483", s=0, at=0.0, c="ink"),
                  dict(k="big", t="THE KING\nIS DEAD", s=0, at=0.25, size=104),
                  dict(k="italic", t="His heir was twelve.", s=1, at=0.3)]),
        # 3 medium: an 18th-century medal of Edward V
        dict(say=["The boy was now King Edward the Fifth.",
                  "He was never crowned."],
             img=I + "medal.jpg", img_move=(1.10, 1.00, 0.2, 0.3), sat=1.0, gain=0.55, img_dim=0.5,
             els=[dict(k="label", t="THE NEW KING", s=0, at=0.0, c="ink"),
                  dict(k="big", t="EDWARD V", s=0, at=0.3, size=130),
                  dict(k="italic", t="He was never crowned.", s=1, at=0.1, c="accent")]),
        # 4 medium: armour and banners, "The House of York" (Loutherbourg)
        dict(say=["His uncle Richard, Duke of Gloucester, was named Lord Protector."],
             img=I + "york.jpg", img_move=(1.00, 1.10, -0.2, 0.4), **P,
             els=[dict(k="label", t="LORD PROTECTOR", s=0, at=0.0, c="ink"),
                  dict(k="big", t="HIS UNCLE\nRICHARD", s=0, at=0.15, size=110),
                  dict(k="italic", t="Duke of Gloucester", s=0, at=0.4)]),
        # 5 wide: the streets of London (Hollar)
        dict(say=["Richard met the young king on the road to London, and lodged him in the Tower."],
             img=I + "map.jpg", img_move=(1.12, 1.00, 0.3, -0.2), **P,
             els=[dict(k="label", t="MAY 1483", s=0, at=0.0, c="ink"),
                  dict(k="big", t="LODGED IN\nTHE TOWER", s=0, at=0.5, size=104)]),
        # 6 wide: Westminster Abbey from the river (Hollar)
        dict(say=["In June, his brother Richard, aged nine, joined him.",
                  "He had been in sanctuary at Westminster Abbey."],
             img=I + "abbey.jpg", img_move=(1.00, 1.10, 0.3, 0.4), **P,
             els=[dict(k="label", t="JUNE 16, 1483", s=0, at=0.0, c="ink"),
                  dict(k="big", t="HIS BROTHER\nJOINS HIM", s=0, at=0.2, size=100),
                  dict(k="italic", t="Richard, aged nine", s=0, at=0.5)]),
        # 7 close: a genealogical roll of the kings of England, 1460s
        dict(say=["Days later, both boys were declared illegitimate.",
                  "That barred them from the throne."],
             img=I + "chronicle.jpg", img_move=(1.00, 1.12, 0.0, 0.5), sat=1.0, gain=0.6, img_dim=0.46,
             els=[dict(k="label", t="LATE JUNE 1483", s=0, at=0.0, c="ink"),
                  dict(k="big", t="DECLARED\nILLEGITIMATE", s=0, at=0.3, size=96),
                  dict(k="italic", t="Barred from the throne.", s=1, at=0.1)]),
        # 8 wide: a coronation in Westminster Abbey (Hollar, 1662)
        dict(say=["On July the sixth, their uncle was crowned King Richard the Third."],
             img=I + "coronation.jpg", img_move=(1.10, 1.00, 0.0, 0.4), **P,
             els=[dict(k="label", t="JULY 6, 1483", s=0, at=0.0, c="ink"),
                  dict(k="big", t="KING\nRICHARD III", s=0, at=0.45, size=110)]),
        # 9 medium: children at play with bows (Burgkmair)
        dict(say=["That summer, the boys were seen shooting arrows in the Tower garden."],
             img=I + "play.jpg", img_move=(1.00, 1.10, 0.3, 0.3), **P,
             els=[dict(k="label", t="SUMMER 1483", s=0, at=0.0, c="ink"),
                  dict(k="big", t="SEEN IN THE\nGARDEN", s=0, at=0.3, size=100)]),
        # 10 graphic: the last sightings
        dict(say=["Then they were seen more rarely, behind windows.",
                  "By autumn, they were not seen at all."],
             els=[dict(k="label", t="THE LAST SIGHTINGS", s=0, at=0.0),
                  dict(k="italic", t="Seen more rarely,\nbehind windows.", s=0, at=0.2),
                  dict(k="gap", h=40),
                  dict(k="label", t="AUTUMN 1483", s=1, at=0.0),
                  dict(k="big", t="NOT SEEN\nAT ALL", s=1, at=0.35, size=140, c="accent")]),
        # 11 close: a crown in a hawthorn bush, a Tudor badge in stained glass
        dict(say=["Two years later, Richard was killed at Bosworth.",
                  "Henry Tudor took the crown as Henry the Seventh."],
             img=I + "glass.jpg", img_move=(1.00, 1.12, 0.0, 0.3), sat=1.0, gain=0.7, img_dim=0.5,
             els=[dict(k="label", t="BOSWORTH, 1485", s=0, at=0.0, c="ink"),
                  dict(k="big", t="RICHARD III\nKILLED", s=0, at=0.4, size=100),
                  dict(k="italic", t="Henry VII takes the crown.", s=1, at=0.3)]),
        # 12 close: quill, book and candle (AI illustration)
        dict(say=["Decades later, Sir Thomas More wrote an account of their deaths."],
             img=I + "quill.jpg", win=((576, 1024, 1150), (576, 1070, 1050)), **A,
             els=[dict(k="label", t="DECADES LATER", s=0, at=0.0, c="ink"),
                  dict(k="big", t="SIR THOMAS\nMORE", s=0, at=0.3, size=110)]),
        # 13 medium: an empty bed in a stone chamber (AI illustration)
        dict(say=["He said they were smothered in their beds, on their uncle's orders."],
             img=I + "bed.jpg", win=((576, 1024, 1050), (576, 1060, 1150)), **A,
             els=[dict(k="label", t="MORE'S ACCOUNT", s=0, at=0.0, c="ink"),
                  dict(k="big", t="SMOTHERED\nIN THEIR BEDS", s=0, at=0.2, size=92),
                  dict(k="italic", t="on their uncle's orders", s=0, at=0.6)]),
        # 14 graphic: the turn
        dict(say=["But a story is not proof.",
                  "And for nearly two hundred years, there were no bodies."],
             els=[dict(k="big", t="A STORY\nIS NOT\nPROOF", s=0, at=0.1, size=150, c="accent"),
                  dict(k="gap", h=40),
                  dict(k="label", t="FOR NEARLY 200 YEARS", s=1, at=0.1),
                  dict(k="big", t="NO BODIES", s=1, at=0.55, size=130)]),
        # 15 wide: workmen at the foot of a stair (AI illustration)
        dict(say=["Then, in sixteen seventy-four, workmen at the Tower dug beneath a staircase."],
             img=I + "stair.jpg", win=((576, 1024, 1150), (576, 1080, 1040)), **A,
             els=[dict(k="label", t="THE TOWER, 1674", s=0, at=0.0, c="ink"),
                  dict(k="big", t="BENEATH A\nSTAIRCASE", s=0, at=0.5, size=104)]),
        # 16 close: a skull (Duerer, 1503)
        dict(say=["Ten feet down, they found a wooden chest.",
                  "Inside were the skeletons of two children."],
             img=I + "skull.jpg", win=((936, 1700, 1800), (990, 2170, 1300)), **P,
             els=[dict(k="label", t="TEN FEET DOWN", s=0, at=0.0, c="ink"),
                  dict(k="big", t="A WOODEN\nCHEST", s=0, at=0.4, size=104),
                  dict(k="italic", t="Two small skeletons.", s=1, at=0.3, c="accent")]),
        # 17 medium: King Charles II, in silk embroidery
        dict(say=["King Charles the Second accepted them as the princes."],
             img=I + "charles.jpg", img_move=(1.08, 1.00, 0.0, 0.3), sat=1.0, gain=0.8, img_dim=0.5,
             els=[dict(k="label", t="KING CHARLES II", s=0, at=0.0, c="ink"),
                  dict(k="big", t="THE PRINCES?", s=0, at=0.45, size=110)]),
        # 18 medium: a design for an urn, about 1690
        dict(say=["He had the bones placed in a marble urn at Westminster Abbey.",
                  "They are still there."],
             img=I + "urn.jpg", img_move=(1.00, 1.10, 0.0, 0.4), **P,
             els=[dict(k="label", t="WESTMINSTER ABBEY, 1678", s=0, at=0.0, c="ink"),
                  dict(k="big", t="A MARBLE URN", s=0, at=0.35, size=100),
                  dict(k="italic", t="They are still there.", s=1, at=0.1)]),
        # 19 graphic: 1933
        dict(say=["In nineteen thirty-three, the urn was opened.",
                  "It held the bones of two children, but no proof of who they were."],
             els=[dict(k="label", t="THE URN IS OPENED", s=0, at=0.0),
                  dict(k="count", a=1674, b=1933, s=0, at=0.05, dur=1.4, size=250),
                  dict(k="gap", h=30),
                  dict(k="item", t="TWO CHILDREN", sub="THE BONES IN THE URN", s=1, at=0.15, mark="check", size=70),
                  dict(k="item", t="WHO THEY WERE", sub="NOT PROVEN", s=1, at=0.6, mark="cross", size=70)]),
        # 20 wide: Westminster Abbey, photographed before 1845
        dict(say=["Requests to test the bones again have been refused."],
             img=I + "front.jpg", img_move=(1.10, 1.00, -0.2, 0.3), **P,
             els=[dict(k="label", t="NEW TESTS", s=0, at=0.0, c="ink"),
                  dict(k="big", t="REFUSED", s=0, at=0.5, size=150, c="accent")]),
        # 21 graphic: the suspects
        dict(say=["Richard the Third remains the chief suspect.",
                  "Others point to the Duke of Buckingham, or Henry the Seventh."],
             els=[dict(k="label", t="THE SUSPECTS", s=0, at=0.0),
                  dict(k="gap", h=20),
                  dict(k="item", t="RICHARD III", sub="THE UNCLE WHO TOOK THE THRONE", s=0, at=0.3, mark="none", size=92, c="accent"),
                  dict(k="item", t="BUCKINGHAM", sub="HENRY STAFFORD, THE DUKE", s=1, at=0.3, mark="none", size=92),
                  dict(k="item", t="HENRY VII", sub="THE KING WHO CAME NEXT", s=1, at=0.7, mark="none", size=92)]),
        # 22 medium: Henry VII, a 16th-century chalk drawing
        dict(say=["In the fourteen nineties, Perkin Warbeck claimed to be the younger prince.",
                  "Henry the Seventh had him hanged."],
             img=I + "henry.jpg", img_move=(1.00, 1.10, 0.2, 0.3), sat=1.0, gain=0.7, img_dim=0.5,
             els=[dict(k="label", t="THE 1490s", s=0, at=0.0, c="ink"),
                  dict(k="big", t="PERKIN\nWARBECK", s=0, at=0.35, size=110),
                  dict(k="italic", t="Hanged in 1499.", s=1, at=0.3, c="accent")]),
        # 23 the ending: back to the first etching, framed on the White Tower; the question, then the follow prompt
        dict(say=["Two boys.", "One fortress.",
                  "And no answer in over five hundred years.",
                  "What really happened to the Princes in the Tower?"],
             img=I + "tower.jpg", win=((600, 1480, 1000), (600, 1540, 900)), **P,
             els=[dict(k="big", t="TWO BOYS.", s=0, at=0.1, size=110),
                  dict(k="italic", t="One fortress. No answer.", s=1, at=0.1),
                  dict(k="gap", h=44),
                  dict(k="italic", t="What do you think\nhappened?", s=3, at=1.04, c="ink", size=72)]),
    ])
