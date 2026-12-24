"""Episode 4: The Dancing Plague of Strasbourg (1518). Script and shot list.
Built in the drawn style (every picture drawn in code): drawn/ep04.py reads SHOTS from here.
Sources for every fact: episodes/ep04_sources.md."""
TITLE = "The Dancing Plague of Strasbourg"; NUMBER = 4; THEME = "ember"
# one entry per shot: (picture, [sentences])
SHOTS = [
    ("crowd", ["In fifteen eighteen, hundreds of people in Strasbourg danced for days and could not stop."]),
    ("city", ["It is remembered as the Dancing Plague.", "And no one has ever explained it."]),
    ("street", ["It began in July, in a narrow street.", "A woman known as Frau Troffea stepped outside and started to dance."]),
    ("feet", ["There was no music.", "She did not stop to rest."]),
    ("days", ["She danced until she collapsed, then rose and danced again.", "By most accounts, she kept going for four to six days."]),
    ("joiners", ["Within a week, dozens of others had joined her."]),
    ("count400", ["By August, chronicles put the number as high as four hundred."]),
    ("night", ["They danced by day and by night.", "Many of them ate nothing."]),
    ("flask", ["The city council turned to its physicians.", "Their diagnosis was hot blood.", "And their cure was more dancing."]),
    ("hall", ["The city cleared guildhalls and the grain market.", "It even built a stage."]),
    ("band", ["Musicians were hired to play pipes, fiddles and drums."]),
    ("bigcrowd", ["It made everything worse.", "The crowd only grew."]),
    ("silence", ["So the council reversed itself, and banned music and dancing."]),
    ("deaths", ["A later chronicle claims that as many as fifteen people died each day.", "The city's own records do not mention any deaths."]),
    ("wagon", ["At last the dancers were loaded onto wagons.", "They were taken to a shrine of Saint Vitus, in the hills near Saverne."]),
    ("shoes", ["There, priests gave them small crosses, and red shoes."]),
    ("dawn", ["By early September, the dancing had faded away."]),
    ("question", ["But what caused it?"]),
    ("rye", ["Some blame ergot, a mold on rye that causes spasms and visions.",
             "But ergot poisoning makes it hard to move at all, let alone dance for days."]),
    ("window", ["Others point to fear.", "The city had suffered famine and disease, and it believed Saint Vitus could curse people to dance.",
                "Perhaps belief was enough."]),
    ("close", ["Five hundred years later, there is still no certain answer.", "Was it poison, or panic, or something else?"]),
]
SENTENCES = [x for _, ss in SHOTS for x in ss]
if __name__ == "__main__":
    t = " ".join(SENTENCES); print(len(SHOTS), "shots,", len(SENTENCES), "sentences,", len(t.split()), "words,", len(t), "characters"); print(t)
