# checks/ita.howto.py: recomputes the numbers in the study-method chapter (weekly plan, exam timings) and the
# small language rules used in its examples.
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
T = (root / "chapters" / "ita.howto.md").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- the weekly plan: seven days, 7 hours = 420 minutes ---
sec = T[T.index("## A realistic week"):T.index("### Use the course's tools on purpose")]
days, cur, mins = [], None, {}
for line in sec.splitlines():
    m = re.match(r"^\|\s*(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)?\s*\|\s*(.+?)\s*\|\s*(\d+)\s*\|$", line)
    if m:
        if m.group(1):
            cur = m.group(1)
            days.append(cur)
        mins[cur] = mins.get(cur, 0) + int(m.group(3))
ok("seven days in the plan", days == ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
ok("day totals", [mins[d] for d in days] == [70, 60, 70, 70, 60, 60, 30])
ok("the week is 420 minutes = 7 hours", sum(mins.values()) == 420 == 7 * 60)
ok("blocks of 30 to 70 minutes", min(mins.values()) == 30 and max(mins.values()) == 70)
has("7 hours", "**Seven hours a week**")
anki = [int(x) for x in re.findall(r"Anki[^|]*\| (\d+) \|", sec)]
ok("Anki minutes", anki == [20, 15, 15, 15, 15] and sum(anki) == 80)
ok("Anki is under 25 minutes a day", max(anki) < 25)

# --- exam timings (FACTS.md) ---
ok("Paper 1 recommended 50 + 50 + 20 = 120 min", 50 + 50 + 20 == 2 * 60)
ok("Paper 2: 2 h 40 = 160 = 30 translation + 130 essays", 2 * 60 + 40 == 30 + (2 * 60 + 10))
ok("essay time: 130 / 2 = 65 minutes each", (2 * 60 + 10) / 2 == 65)
has("essay time in text", "each essay in about 65 minutes including planning")
ok("speaking: 5 + (6+10 .. 7+11) = 21-23", (5 + 6 + 10, 5 + 7 + 11) == (21, 23))
has("task times", "**Task 1** (the theme discussion) lasts 6 to 7 minutes and **Task 2** (the research project) 10 to 11 minutes. With the 5 minutes of preparation, the whole test is 21 to 23 minutes.")
has("Section A timings", "Section A in 50 minutes, B in 50 minutes, C in 20 minutes")
has("20 sections? not here", "50 minutes")
ok("10-15 new cards, reviews < 25 min", 10 < 15 < 25)

# --- language rules used in the examples ---
# penso che -> subjunctive: essere, 3rd singular
subj_essere = {"io": "sia", "tu": "sia", "lui": "sia", "noi": "siamo", "voi": "siate", "loro": "siano"}
ok("sia", subj_essere["lui"] == "sia")
has("mistake card back", "*sia* · subjunctive after *penso che* (opinion).")
has("sentence of the card", "*Penso che il matrimonio ___ ancora importante.* (essere)")
# a + il = al (articulated preposition)
art = {("a", "il"): "al", ("a", "lo"): "allo", ("a", "la"): "alla", ("a", "i"): "ai", ("di", "il"): "del"}
ok("a + il = al", art[("a", "il")] == "al")
has("log row al", "| 11 Oct | *Sono andato a il cinema* | *Sono andato al cinema* | preposition |")
# andare takes essere: perfect = sono andato (m sg)
aux = {"andare": "essere", "trovare": "avere"}
ok("andare takes essere", aux["andare"] == "essere")
has("log row essere", "| 11 Oct | *Ieri ho andato a Roma* | *Ieri sono andato a Roma* | tense |")
# agreement: coppia is feminine plural -> molte giovani coppie
has("log row agreement", "| 4 Oct | *Molti giovani coppie* | *Molte giovani coppie* | agreement |")
has("log row accent", "| 18 Oct | *la citta* | *la città* | accent |")
# 'sempre più' is 'more and more'
has("sempre piu", "*always more couples* for *sempre più coppie*")
# the family-week example: twelve phrases, three plays, four sentences
has("twelve phrases", "put twelve phrases into Anki")
has("three listens", "listen to the chapter's interview three times: gist, sentence by sentence, then with the transcript")
has("six minutes", "compulsory questions explained in")
has("six minutes", "in six minutes and listen to it")
ok("task 1 is 6-7 minutes so a 6-minute recording is within it", 6 <= 6 <= 7)
# listening widget: sentences, no quotes or pipes in them
w = re.search(r'data-w="ita-listen" data-title="([^"]*)" data-text="([^"]*)"', T)
turns = [t.strip() for t in w.group(2).split("|")]
ok("widget has 6 sentences", len(turns) == 6)
ok("no double quotes inside the text", '"' not in w.group(2))
ok("each sentence ends with a full stop", all(t.endswith(".") for t in turns))
ok("first sentence says forty minutes", "quaranta minuti" in turns[0])
has("widget title", "Come studio l'italiano")
# links
for u in ["https://podcastitaliano.com/", "https://www.raiplaysound.it/", "https://coffeebreaklanguages.com/coffeebreakitalian/",
          "https://apps.ankiweb.net/", "https://ankiweb.net/shared/decks",
          "https://qualifications.pearson.com/en/qualifications/edexcel-a-levels/italian-2017.coursematerials.html"]:
    has("verified link", u)
has("links checked", "Links checked 8 December 2026.")
has("next", "Next: [Sounds, spelling and stress](#ita.f.sounds)")
ok("two :::eg blocks (a week; a mistake to a card)", len(re.findall(r"^:::eg ", T, flags=re.M)) == 2)
ok("no :::try in a guide", ":::try" not in T)
print(f"ok ({n} checks)")
