"""Episode 8: The Voynich Manuscript (1400s). 23 shots, 18 on pictures, 5 graphic. Evidence-first opening (Thursday).
Facts and image origins: episodes/ep08_sources.md. NO picture here shows the Voynich Manuscript itself: its pages could
not be fetched in this run (Wikimedia Commons refused the workspace three times; Yale's host is not on the allowlist).
All seventeen pictures are public-domain works from the Metropolitan Museum of Art's open-access collection, chosen for
period and place: a 1485 printed herbal, a pharmacy jar of 1400 to 1450, an astrolabe of 1462, a manuscript of 1400 to
1450, Falda's etching of the Villa Mondragone at Frascati, Hollar's Prague, Sadeler's portrait of Rudolf II and others.
Every picture is pulled toward one sepia tone; most have a band of their own paper or background tone added above the
crop so the lettering clears the subject (tools/prep_ep08.py). Scene 23 returns to scene 2's book box, framed closer."""
I = "images/ep08/"
P = dict(sat=1.0, gain=0.62, img_dim=0.5)            # light paper prints
D = dict(sat=1.0, gain=0.95, img_dim=0.5)            # dark photographs and paintings
O = dict(sat=1.0, gain=0.72, img_dim=0.48)           # objects on a studio ground
EP = dict(
    number=8, theme="sepia", header="HYSTORI MISTORY", title="The Voynich Manuscript",
    scenes=[
        # 1 wide: a heap of old books (Notman, 1870s photograph)
        dict(say=["No one has ever deciphered the Voynich Manuscript."],
             img=I + "books.jpg", img_move=(1.00, 1.08, 0.0, 0.3), **D,
             els=[dict(k="label", t="A BOOK NO ONE CAN READ", s=0, at=0.0, c="ink"),
                  dict(k="big", t="THE VOYNICH\nMANUSCRIPT", s=0, at=0.0, size=100),
                  dict(k="italic", t="Never deciphered.", s=0, at=0.0)]),
        # 2 object: a 15th-century leather book box
        dict(say=["Its script appears in no other book ever found."],
             img=I + "box.jpg", img_move=(1.10, 1.00, 0.0, 0.3), **O,
             els=[dict(k="label", t="THE SCRIPT", s=0, at=0.0, c="ink"),
                  dict(k="big", t="FOUND\nNOWHERE ELSE", s=0, at=0.2, size=96)]),
        # 3 detail: medal of Rudolf II (van Vianen)
        dict(say=["A letter kept with it says an emperor paid six hundred ducats."],
             img=I + "medal.jpg", img_move=(1.00, 1.12, 0.0, 0.5), **O,
             els=[dict(k="label", t="AN EMPEROR'S PRICE", s=0, at=0.0, c="ink"),
                  dict(k="big", t="600 DUCATS", s=0, at=0.55, size=120, c="accent")]),
        # 4 wide: the Villa Mondragone at Frascati (Falda)
        dict(say=["In nineteen twelve, a Polish book dealer named Wilfrid Voynich bought old manuscripts from a Jesuit college near Rome."],
             img=I + "villa.jpg", img_move=(1.10, 1.00, 0.3, 0.3), **P,
             els=[dict(k="label", t="NEAR ROME, 1912", s=0, at=0.0, c="ink"),
                  dict(k="big", t="WILFRID\nVOYNICH", s=0, at=0.3, size=110),
                  dict(k="italic", t="A Polish book dealer", s=0, at=0.5)]),
        # 5 medium: an open book of 1485
        dict(say=["Among them was a small book of more than two hundred pages.",
                  "Every line was in an unknown script."],
             img=I + "herbal.jpg", img_move=(1.00, 1.10, -0.2, 0.4), sat=1.0, gain=0.8, img_dim=0.5,
             els=[dict(k="label", t="ONE SMALL BOOK", s=0, at=0.0, c="ink"),
                  dict(k="big", t="OVER 200\nPAGES", s=0, at=0.4, size=110),
                  dict(k="italic", t="In an unknown script.", s=1, at=0.2)]),
        # 6 close: a plant from a 1485 herbal
        dict(say=["One section looks like a herbal, a book of healing plants.",
                  "But no one has clearly identified them."],
             img=I + "plants.jpg", img_move=(1.00, 1.10, 0.0, -0.3), **P,
             els=[dict(k="label", t="LIKE A HERBAL", s=0, at=0.0, c="ink"),
                  dict(k="big", t="ITS PLANTS", s=1, at=0.0, size=110),
                  dict(k="italic", t="Never clearly identified.", s=1, at=0.35, c="accent")]),
        # 7 object: an astrolabe of 1462
        dict(say=["Other pages hold astronomical charts."],
             img=I + "astrolabe.jpg", img_move=(1.12, 1.00, 0.0, 0.4), **O,
             els=[dict(k="label", t="OTHER PAGES", s=0, at=0.0, c="ink"),
                  dict(k="big", t="CHARTS OF\nTHE SKY", s=0, at=0.25, size=104)]),
        # 8 object: a pharmacy jar, 1400 to 1450
        dict(say=["Others show roots and pharmacy jars."],
             img=I + "jar.jpg", img_move=(1.00, 1.05, 0.2, 0.4), **O,
             els=[dict(k="label", t="AND OTHERS", s=0, at=0.0, c="ink"),
                  dict(k="big", t="ROOTS AND JARS", s=0, at=0.25, size=76)]),
        # 9 graphic: the bathers, and the point
        dict(say=["And some show women bathing in green pools.",
                  "No one knows what any of it means."],
             els=[dict(k="label", t="INSIDE THE BOOK", s=0, at=0.0),
                  dict(k="item", t="PLANTS", sub="NOT IDENTIFIED", s=0, at=0.0, mark="none", size=80),
                  dict(k="item", t="THE SKY", sub="CHARTS AND DIAGRAMS", s=0, at=0.15, mark="none", size=80),
                  dict(k="item", t="BATHERS", sub="WOMEN IN GREEN POOLS", s=0, at=0.4, mark="none", size=80, c="accent"),
                  dict(k="gap", h=30),
                  dict(k="italic", t="No one knows what it means.", s=1, at=0.2)]),
        # 10 wide: Prague (Hollar)
        dict(say=["With it came a letter, written in Prague in the sixteen sixties."],
             img=I + "prague.jpg", img_move=(1.00, 1.10, 0.3, 0.4), **P,
             els=[dict(k="label", t="PRAGUE, THE 1660s", s=0, at=0.0, c="ink"),
                  dict(k="big", t="A LETTER", s=0, at=0.2, size=130)]),
        # 11 medium: Rudolf II (Sadeler, 1603)
        dict(say=["It said Emperor Rudolf the Second had bought the book for six hundred ducats."],
             img=I + "rudolf.jpg", img_move=(1.08, 1.00, 0.0, 0.3), **P,
             els=[dict(k="label", t="THE LETTER'S CLAIM", s=0, at=0.0, c="ink"),
                  dict(k="big", t="EMPEROR\nRUDOLF II", s=0, at=0.2, size=110)]),
        # 12 medium: an old man writing in a book (17th-century etching)
        dict(say=["And it named a possible author: the English scholar Roger Bacon.",
                  "Bacon lived in the thirteenth century."],
             img=I + "writer.jpg", img_move=(1.00, 1.10, 0.0, 0.4), **P,
             els=[dict(k="label", t="A POSSIBLE AUTHOR", s=0, at=0.0, c="ink"),
                  dict(k="big", t="ROGER\nBACON", s=0, at=0.45, size=100),
                  dict(k="italic", t="Thirteenth century", s=1, at=0.2)]),
        # 13 close: a manuscript of 1400 to 1450
        dict(say=["In two thousand nine, the University of Arizona carbon-dated the pages."],
             img=I + "script.jpg", img_move=(1.10, 1.00, 0.0, -0.4), sat=1.0, gain=0.62, img_dim=0.36,
             els=[dict(k="label", t="UNIVERSITY OF ARIZONA, 2009", s=0, at=0.0, c="ink"),
                  dict(k="big", t="CARBON\nDATED", s=0, at=0.45, size=120)]),
        # 14 graphic: the date
        dict(say=["The vellum was made between fourteen oh four and fourteen thirty-eight.",
                  "Bacon had been dead for more than a century."],
             els=[dict(k="label", t="THE VELLUM", s=0, at=0.0),
                  dict(k="count", a=1404, b=1438, s=0, at=0.35, dur=1.6, size=250),
                  dict(k="italic", t="made between 1404 and 1438", s=0, at=0.6),
                  dict(k="gap", h=40),
                  dict(k="item", t="ROGER BACON", sub="DEAD FOR OVER A CENTURY", s=1, at=0.2, mark="cross", size=80)]),
        # 15 close: quill, book and skull (Claesz, 1628)
        dict(say=["So who wrote it?",
                  "For more than a century, people have tried to read it."],
             img=I + "quill.jpg", img_move=(1.00, 1.10, 0.3, 0.4), **D,
             els=[dict(k="big", t="WHO\nWROTE IT?", s=0, at=0.0, size=130),
                  dict(k="italic", t="A century of attempts.", s=1, at=0.3)]),
        # 16 graphic: Friedman
        dict(say=["William Friedman, a pioneering codebreaker of the Second World War, spent years on it.",
                  "He never cracked it."],
             els=[dict(k="label", t="THE CODEBREAKER", s=0, at=0.0),
                  dict(k="big", t="WILLIAM\nFRIEDMAN", s=0, at=0.05, size=120),
                  dict(k="italic", t="Years of work.", s=0, at=0.75),
                  dict(k="gap", h=40),
                  dict(k="big", t="NEVER\nCRACKED", s=1, at=0.15, size=140, c="accent")]),
        # 17 close: a printed page of 1499
        dict(say=["But one detail does not fit.",
                  "The text is not random.",
                  "Its words follow patterns found in real languages."],
             img=I + "page.jpg", img_move=(1.00, 1.12, 0.0, 0.4), sat=1.0, gain=0.62, img_dim=0.36,
             els=[dict(k="label", t="ONE DETAIL DOES NOT FIT", s=0, at=0.0, c="ink"),
                  dict(k="big", t="NOT\nRANDOM", s=1, at=0.0, size=140, c="accent"),
                  dict(k="italic", t="Patterns of a real language.", s=2, at=0.3)]),
        # 18 wide: a scholar at his desk (Duerer, 1514)
        dict(say=["And the handwriting shows that five different scribes worked on it."],
             img=I + "study.jpg", img_move=(1.10, 1.00, -0.2, 0.3), **P,
             els=[dict(k="label", t="THE HANDWRITING", s=0, at=0.0, c="ink"),
                  dict(k="big", t="FIVE\nSCRIBES", s=0, at=0.4, size=130)]),
        # 19 graphic: the theories
        dict(say=["Some believe it is a cipher.",
                  "Some think it is an invented language.",
                  "Others call it an elaborate hoax."],
             els=[dict(k="label", t="THE THEORIES", s=0, at=0.0),
                  dict(k="gap", h=20),
                  dict(k="item", t="A CIPHER", sub="A KNOWN LANGUAGE, HIDDEN", s=0, at=0.3, mark="none", size=80),
                  dict(k="item", t="A NEW LANGUAGE", sub="INVENTED FOR THIS BOOK", s=1, at=0.3, mark="none", size=80),
                  dict(k="item", t="A HOAX", sub="ELABORATE NONSENSE", s=2, at=0.3, mark="none", size=80, c="accent")]),
        # 20 medium: a man examining a manuscript with a magnifying glass (Adam-Salomon, 1870s)
        dict(say=["Many have claimed to solve it.",
                  "No solution has been accepted."],
             img=I + "reader.jpg", img_move=(1.00, 1.10, 0.2, 0.4), **D,
             els=[dict(k="label", t="CLAIMED SOLUTIONS", s=0, at=0.0, c="ink"),
                  dict(k="big", t="NONE ACCEPTED", s=1, at=0.0, size=76, c="accent")]),
        # 21 wide: a library interior (Marot)
        dict(say=["Today it is kept in a library at Yale University.",
                  "Every page can be viewed online."],
             img=I + "library.jpg", img_move=(1.10, 1.00, 0.0, 0.3), **P,
             els=[dict(k="label", t="TODAY", s=0, at=0.0, c="ink"),
                  dict(k="big", t="YALE\nUNIVERSITY", s=0, at=0.35, size=110),
                  dict(k="italic", t="Every page is online.", s=1, at=0.2)]),
        # 22 graphic: six hundred years
        dict(say=["About six hundred years ago, someone filled a book that no one can read."],
             els=[dict(k="label", t="ABOUT", s=0, at=0.0),
                  dict(k="big", t="600 YEARS", s=0, at=0.05, size=150),
                  dict(k="gap", h=30),
                  dict(k="italic", t="A book no one can read.", s=0, at=0.6, c="accent")]),
        # 23 the ending: back to the book box, framed closer; the question, then the follow prompt
        dict(say=["A cipher, an unknown language, or a hoax.",
                  "What do you think happened?"],
             img=I + "box.jpg", win=((912, 1900, 1500), (912, 2000, 1300)), sat=1.0, gain=1.0, img_dim=0.42,
             els=[dict(k="big", t="STILL UNREAD", s=0, at=0.0, size=100),
                  dict(k="italic", t="Cipher, language, or hoax?", s=0, at=0.3),
                  dict(k="gap", h=44),
                  dict(k="italic", t="What do you think\nhappened?", s=1, at=1.04, c="ink", size=72)]),
    ])
