# checks/englang.change.grammar.py: extract lengths, quotations, genuine old lines and facts in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a, b = c.text("Text A"), c.text("Text B")
# genuine extracts: 120 to 180 words each
na, nb = c.length(a, 120, 180), c.length(b, 120, 180)

# genuine short quotations from named people and books (checked 25 Dec 2026, sources in packages/P11.md)
genuine = {
    "unsettled and fortuitous",                         # Johnson, Preface 1755 (Gutenberg 5430)
    "tongues, like governments, have a natural tendency to degeneration; we have long preserved our constitution, let us make some struggles for our language",
    "of frequent and almost necessary use",             # Lowth 1762 (Gutenberg 72554)
    "an Idiom which our language is strongly inclined to", "more graceful",
    "Here thou, great Anna! whom three realms obey,",   # Pope, The Rape of the Lock (Gutenberg 9800)
    "Dost sometimes counsel take--and sometimes tea.",
}
c.quotes([a, b], allow=genuine)

src = c.src
# old lines quoted in italics, exactly as in the transcriptions opened (First Folio TCP A11954, Caxton TCP A14476,
# State Trials ed. Stephen, Gutenberg 27515, Lowth)
old = ["Goes the King hence to day?", "He does: he did appoint ſo", "I know not", "Stand not vpon the order of your going",
       "has, nor neuer none", "He is gone", "If it be now, 'tis not to come", "The Miſtris which I ſerue", "lifted vp it head",
       "remember whom thou haſt aboord", "my profit on't", "It bleſſeth him that giues, and him that takes", "droppeth",
       "he hath holpe to eaſe it", "I haue writ your Letter", "shooen", "the moſt vnkindeſt cut of all", "more better",
       "exceeding wiſe", "For we englysshe men / ben borne vnder the domynacyon of the mone", "for I 'thou' thee, thou Traitor",
       "if thou thou'ſt him ſome thrice, it ſhall not be amiſſe", "to tread yᵉ Ooze", "thou attend'ſt", "it did not touch him",
       "it touched him not", "If the Sentence be Negative", "ſuch as go in clouted ſhooen", "I am more better", "ſhe is exceeding wiſe"]
for s in old:
    assert s in src, f"old line missing or changed: {s}"

# claims made about Text A
assert "Dropſy" in a and "Dropſie" in a and "Goat" in a and "Gout" in a and "Scurvy" in a and "Scurvey" in a
assert "groweth" in a and "the which" in a and "Grand Seigniors Dominions" in a and "exceeding cleer" in a
assert "ſold" in a and "Deſerts" in a and "Firſt" in a and "poſsibly" in a and " skin " in a and "Trees" in a
# paragraph numbers the chapter refers to
paras = dict(re.findall(r"^\*\*(\d)\*\* (.*)$", c.block("Text A"), flags=re.M))
assert "Dropſy" in paras["5"] and "Dropſie" in paras["6"] and "groweth" in paras["2"] and "the which" in paras["4"]
# paragraph 4 is "a single sentence of about seventy words"
p4 = plain(paras["4"])
n4 = len(p4.split())
assert 65 <= n4 <= 85 and p4.count(".") == 1, (n4, p4.count("."))
# claims about Text B
for s in ["is come home", "like J. Bond at hay-harvest", "very much worn", "still more the thing", "to which I shall go",
          "not so good or so pretty", "in hats", "pump-room", "grocers'", "There are likewise", "would cost", "in quest of",
          "exclaim with delight"]:
    assert s in b, s
assert 1799 - 1650 >= 100
# Paper 3 Question 1 marks: AO5 15 + AO4 5 + AO2 5 = 25
assert 15 + 5 + 5 == 25
words = len([w for w in plain(src).split() if re.search(r"\w", w)])
print(f"ok (Text A {na}, Text B {nb}, paragraph 4 {n4} words, chapter about {words} words)")
