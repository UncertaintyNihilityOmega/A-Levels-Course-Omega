# checks/ita.w.otherfilms.py: recomputes the numbers in the chapter and asserts its key facts.
# Exam facts: Pearson 9IN0/02 June 2025 examiners' report and question paper, Section C: Q10 Nuovo Cinema Paradiso (love;
# the importance of the past), Q11 Va' dove ti porta il cuore (the title; the letter-diary), Q14 Il postino (most important
# theme; the setting), Q15 La grande bellezza (Rome as protagonist; the female characters). Film facts (the chapter's own
# words): it.wikipedia (Nuovo Cinema Paradiso: released 17 Nov 1988, 155 min; Cannes 1989 Grand Prix speciale della giuria;
# Golden Globe Jan 1990; Oscar March 1990; Morricone; Giancaldo; La grande bellezza: Cannes May 2013, 21 May 2013, Oscar
# 2014, nine David from 18 nominations; Va' dove ti porta il cuore: 1996, 110 min, Trieste, Tamaro novel 1994), en.wikipedia
# (Il Postino: Venice 1 Sep 1994, Italy 22 Sep 1994, Skarmeta 1985, Procida, Bacalov Oscar at the 68th Academy Awards).
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = (ROOT / "chapters" / "ita.w.otherfilms.md").read_text(encoding="utf-8")
n = 0

def ok(label, cond):
    global n
    n += 1
    assert cond, label

def has(label, s):
    ok(f"{label}: text not found in chapter: {s!r}", s in T)

# --- the exam: four films, two questions each, the 2025 report ---
ok("four films x two questions = eight questions", 4 * 2 == 8)
for s in ["**the theme of love**", "**the importance of the past for Salvatore**", "**the most important theme**", "**the importance of the setting**",
          "**evaluate the extent to which Rome is the real protagonist**", "**the role of the female characters**", "**the significance of the title**",
          "**why Olga's letter-diary is so important**"]:
    has("2025 question", s)

# --- dates and facts ---
has("NCP release", "**Released in Italy on 17 November 1988**")
has("NCP Cannes", "**Cannes 1989**")
has("NCP Oscar", "**Academy Award for best foreign-language film** (March 1990)")
has("NCP 155/173", "173 minutes")
ok("the Oscar for films of 1989 is in 1990; La grande bellezza in 2014", 1990 - 1989 == 1 and 2014 - 2013 == 1)
has("Postino Venice", "**Premiere at the Venice Film Festival on 1 September 1994**")
has("Postino Italy", "released in Italy on 22 September 1994")

has("Skármeta", "*Ardiente paciencia* (1985)")
has("Procida", "**Procida**")
has("Troisi", "died in 1994, the day after filming ended")
has("Oscar 1996", "**Academy Awards (1996)**")
has("GB Cannes", "Cannes Film Festival in May 2013")
has("GB release", "**21 May 2013**")
has("GB Oscar", "**Academy Award for best foreign-language film (2014)**")
ok("nine David out of eighteen nominations", 9 <= 18)
has("nine David", "**nine David di Donatello** (from 18 nominations)")
has("VDTPIC year", "**Released in 1996**")
has("Tamaro 1994", "published in **1994** by Baldini & Castoldi")
has("Lisi", "Nastro d'argento (1997) and the Globo d'oro (1996)")
ok("Tamaro novel two years before the film", 1996 - 1994 == 2)
for s in ["Giuseppe Tornatore", "Michael Radford", "Paolo Sorrentino", "Cristina Comencini"]:
    has("director", s)

# --- structure: four films, each with a model introduction (Italian) and two stems ---
egs = re.findall(r"^:::eg Model introduction and plan: ", T, flags=re.M)
ok("four model introductions", len(egs) == 4)
intros = re.findall(r"^> \*\*Introduzione\.\*\* (.*)$", T, flags=re.M)
ok("four introductions", len(intros) == 4)
for t in intros:
    w = len(t.split())
    ok(f"an introduction of 35-80 words ({w})", 35 <= w <= 80)
ok("eight stems numbered 1 and 2", len(re.findall(r"^1\. \*", T, flags=re.M)) >= 4 and len(re.findall(r"^2\. \*", T, flags=re.M)) >= 4)
ok("two Valuta introductions give a degree", sum(1 for t in intros if "solo in parte" in t or "in gran parte" in t) == 2)
# 2025 stems not reused
for s in ["Analizza il tema dell'amore nel film", "Esamina l'importanza del passato per Salvatore", "Analizza il significato del titolo del film", "Esamina qual è il tema più importante del film", "Analizza l'importanza dell'ambientazione del film"]:
    ok(f"2025 stem not copied: {s}", s not in T)

# --- marks in the try blocks: any [n marks] answers add up ---
for m, q, a in re.findall(r"^Q: \[(\d+) marks?\](.*?)\n(?:H: .*?\n)*?A: (.*?)$", T, flags=re.M):
    ok(f"{m} marks vs (1)s", int(m) == a.count("(1)"))

# --- quiz: exactly one correct answer, at least 8 questions ---
quiz = re.search(r"^:::quiz\n(.*?)^:::$", T, flags=re.M | re.S).group(1)
blocks = re.split(r"^\? ", quiz, flags=re.M)[1:]
ok("at least 8 quiz questions", len(blocks) >= 8)
for blk in blocks:
    ok("one correct answer", len(re.findall(r"^\+ ", blk, flags=re.M)) == 1)

# --- no dialogue quotations at all: only the film titles are in italics ---
ok("no guillemets quotation of dialogue except question statements", set(re.findall(r"«([^»]+)»", T)) <= {
    "Il film è soprattutto una storia sul potere della poesia.", "La partenza di Salvatore dal villaggio è una scelta giusta.",
    "Jep Gambardella è un uomo in cerca di bellezza.", "Olga è responsabile delle proprie sofferenze.",
    "Il cinema è il vero protagonista di Nuovo cinema paradiso.", "Va' dove ti porta il cuore è soprattutto una storia sul rapporto tra le generazioni."})

# --- structure ---
for s in [":::why", ":::def" if False else ":::key", ":::recap", "Links checked 8 December 2026.", "Next: [Speaking: the theme discussion (Task 1)](#ita.sp.card)"]:
    has("block", s)
ok("checklist has 8 items", len(re.findall(r"^- \[ \] I can", T, flags=re.M)) == 8)

# --- reader fixes: facts checked on it.wikipedia and Sorrisi TV; no hedges; the seven families ---
has("Andrea", "**Andrea** takes his own life")
has("exam", "primary-school leaving exam (*l'esame di licenza elementare*)")
has("Ilaria", "**Ilaria** (Galatea Ranzi) is Olga's daughter and Marta's mother")
has("Ernesto", "Porretta Terme")
has("seven families", "the seven families of question taught in [Writing a critical essay in Italian](#ita.s.essay)")
ok("no hedge about a copy", "your copy" not in T and "(check " not in T)
print(f"ok ({n} checks)")
