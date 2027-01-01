"""Rebuilds the counts in the paper from the files in data/. Needs only Python 3.

    python scripts/tally.py
"""
import csv
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    with open(os.path.join(HERE, "..", "data", name), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


DOCS = table("all_documents.csv")

VUL, BOTH, ANY, YOUNG, NONE = ("mainly vulnerable people", "both vulnerable people and others", "anyone, or only people with no history", "young people", "not stated")
ORDER = (VUL, BOTH, ANY, YOUNG, NONE)


def yes(row, column):
    return row[column] == "yes"


news = [d for d in DOCS if yes(d, "In the news count")]
ill = [d for d in news if d["Use of the word"] == "about illness"]
read = [d for d in ill if d["How it was read"] == "start to finish"]
research = [d for d in DOCS if yes(d, "In the research count")]
log = [d for d in DOCS if yes(d, "In the log")]


def names_hlp(d):
    return yes(d, "Names HLP or Brisson") or yes(d, "Names Brooks")


def risk_table(title, rows):
    c = Counter(d["Who is at risk"] for d in rows)
    print("\n%s (%d)" % (title, len(rows)))
    for k in ORDER:
        print("  %-40s %4d  %5.1f%%" % (k, c[k], 100 * c[k] / len(rows) + 1e-9))
    named = c[VUL] + c[BOTH]
    print("  %-40s %4d  %5.1f%%" % ("name a vulnerability or a history", named, 100 * named / len(rows) + 1e-9))


def no_history(rows):
    """Stories that say who is at risk, and those of them that bring in people with no history."""
    said = [d for d in rows if d["Who is at risk"] != NONE]
    return sum(d["Brings in people with no history"].startswith("yes") for d in said), len(said)


print("Documents:", len(DOCS), "| news stories:", len(news), "| research papers:", len(research), "| log:", len(log))
print("News stories about illness:", len(ill), "| seen whole:", len(read))
# Four entries are another name for an outlet that has an entry of its own
SAME = {"Yahoo Health": "Yahoo", "Yahoo Tech": "Yahoo", "Time Magazine": "Time", "SMH.com.au": "The Sydney Morning Herald"}
names = {d["Who published it"] for d in ill}
print("Names of outlets on those stories:", len(names), "| outlets:", len({SAME.get(n, n) for n in names}))
risk_table("Research papers", research)
risk_table("News stories", ill)
risk_table("Log", log)

print("\nHow often news stories that say who is at risk bring in people with no history")
print("  %-40s %-16s %-16s %s" % ("", "name HLP", "do not", "times as often"))
CUTS = [
    ("all of them", lambda d: True, names_hlp),
    ("without the ones that name Brooks", lambda d: True, lambda d: names_hlp(d) and not yes(d, "Names Brooks")),
    ("without Futurism", lambda d: d["Who published it"] != "Futurism", names_hlp),
    ("only those that use the term", lambda d: yes(d, "Uses the term"), names_hlp),
    ("only those that do not", lambda d: not yes(d, "Uses the term"), names_hlp),
    ("only those from 2025", lambda d: d["Date"].startswith("2025"), names_hlp),
    ("only those from 2026", lambda d: d["Date"].startswith("2026"), names_hlp),
]
for title, keep, group in CUTS:
    a, b = no_history([d for d in ill if keep(d) and group(d)])
    c, e = no_history([d for d in ill if keep(d) and not names_hlp(d)])
    print("  %-40s %3d of %-3d %3.0f%%   %3d of %-3d %3.0f%%   %.1f" % (title, a, b, 100 * a / b, c, e, 100 * c / e, (a / b) / (c / e)))

anyone = [d for d in ill if d["Who is at risk"] == ANY]
print("\nStories that say anyone:", len(anyone), "| name HLP or its people, or ran in Futurism:", sum(names_hlp(d) or d["Who published it"] == "Futurism" for d in anyone))

print("\nWhat readers were told about the owner's tie to OpenAI")
for label, column in (("contract", "Owner had a contract with OpenAI that day"), ("lawsuit", "Owner was suing OpenAI that day")):
    rows = [d for d in ill if yes(d, column)]
    print("  %-9s %3d stories, %d tell readers" % (label, len(rows), sum(yes(d, "Does it say so") for d in rows)))

print("\nHeadlines with psychosis or psychotic in them, and how many use it as an insult, a joke, or a boast")
for year in ("2025", "2026"):
    rows = [d for d in news if yes(d, "Psychosis or psychotic in the headline") and d["Date"].startswith(year)]
    n = sum(d["Use of the word"] != "about illness" for d in rows)
    print("  %s  %d of %d (%.0f%%)" % (year, n, len(rows), 100 * n / len(rows)))

print("\nNews stories about the problem, month by month: all, those that use the term, and those with AI psychosis in the headline")
for month in sorted({d["Date"][:7] for d in ill}):
    rows = [d for d in ill if d["Date"].startswith(month)]
    print("  %s  %3d  %3d  %3d" % (month, len(rows), sum(yes(d, "Uses the term") for d in rows), sum(bool(re.search(r"(?i)\b(?:AI|A\.I\.?)[ -]?psychosis", d["Title"])) for d in rows)))

said = table("brooks_after_he_sued.csv")
print("\nWhat %d news stories told readers about Allan Brooks after he sued OpenAI" % len(said))
SUING, PART = "Says he is suing OpenAI", "Says he has a part in HLP"
print("  %-44s %d" % ("he is suing OpenAI", sum(yes(d, SUING) for d in said)))
print("  %-44s %d" % ("he has a part in HLP or its support group", sum(yes(d, PART) for d in said)))
print("  %-44s %d" % ("both", sum(yes(d, SUING) and yes(d, PART) for d in said)))
print("  %-44s %d" % ("neither", sum(not yes(d, SUING) and not yes(d, PART) for d in said)))
print("  %-44s %d" % ("HLP pays him", sum(yes(d, "Says HLP pays him") for d in said)))
print("  %-44s %d" % ("he has a hand in choosing who joins", sum(yes(d, "Says he has a hand in who joins") for d in said)))
print("  %-44s %d" % ("he is one of HLP's officers", sum(yes(d, "Says he is an officer") for d in said)))

weeks = {d["Week starting"]: int(d["Searches, 0 to 100"]) for d in table("weekly_searches.csv")}
print("\nGoogle searches for AI psychosis, week starting (0 to 100)")
for w in ("2025-07-27", "2025-08-03", "2025-08-10", "2026-05-31"):
    print("  %s  %d" % (w, weeks[w]))
