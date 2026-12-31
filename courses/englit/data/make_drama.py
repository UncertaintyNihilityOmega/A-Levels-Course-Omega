# data/make_drama.py: how data/texts/drama.txt was cut from four Project Gutenberg files (run once, 31 Dec 2026).
# Usage: py data/make_drama.py <folder with pg844.txt pg994.txt pg2542.txt pg1974.txt pg12222.txt>
import sys, pathlib
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(__file__).resolve().parent / "texts" / "drama.txt"
def cut(n, a, b):
    L = (src / f"pg{n}.txt").read_text(encoding="utf-8-sig").splitlines()
    i = next(k for k, l in enumerate(L) if a in l)
    j = next(k for k in range(i, len(L)) if b in L[k])
    return "\n".join(L[i:j + 1])
head = ("# Short extracts for englit drama chapters. Project Gutenberg, opened 31 December 2026: Wilde, The Importance of Being Earnest (gutenberg.org/ebooks/844); "
        "Synge, Riders to the Sea (ebooks/994); Ibsen, A Doll's House, translated by R. Farquharson Sharp (ebooks/2542); Aristotle, Poetics, translated by S. H. Butcher (ebooks/1974); Fletcher, The Faithful Shepherdess, the preface (ebooks/12222).\n")
parts = [
    ("Earnest: the tea scene", "GWENDOLEN.\n" + cut(844, "Do you allude to me, Miss Cardew", "you may go too far")),
    ("Riders to the Sea: the opening", "NORA.\n" + cut(994, "_In a low voice._—Where is she?", "She’ll be coming in a minute")),
    ("A Doll's House: the last moments", "NORA.\n" + cut(2542, "No. I can receive nothing from a stranger", "sound of a door shutting")),
    ("Poetics: comedy", cut(1974, "Comedy is, as we have said", "does not imply pain")),
    ("Poetics: tragedy", cut(1974, "Tragedy, then, is an imitation of an action that is serious", "purgation of these emotions")),
    ("Poetics: reversal and recognition", cut(1974, "Reversal of the Situation is a change by which", "There are indeed other forms")),
    ("Poetics: the error", cut(1974, "A well constructed plot should, therefore", "The practice of the stage")),
    ("Fletcher: tragicomedy", cut(12222, "A tragie-comedie is not so called", "to make it no comedie")),
]
out.write_text(head + "".join(f"\n## {t}\n\n{b}\n" for t, b in parts), encoding="utf-8")
print(out, len(out.read_text(encoding="utf-8")))
