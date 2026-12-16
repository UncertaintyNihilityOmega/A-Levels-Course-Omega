"""Puts the first names (praenomina) of the edition of Nepos, Hannibal back in full. Safe to run again."""
import re
from pathlib import Path
p = Path(__file__).parent / "texts/nepos-hannibal.txt"
R = [("cum Cornelio Scipione", "cum Publio Cornelio Scipione"), ("collega longo apud", "collega Tiberio Longo apud"), ("Flaminium consulem", "Gaium Flaminium consulem"),
 ("Centenium praetorem", "Gaium Centenium praetorem"), ("Terentius et Aemilius", "Gaius Terentius et Lucius Aemilius"), ("Servilium Geminum", "Gnaeum Servilium Geminum"),
 ("Fabius maximus", "Quintus Fabius Maximus"), ("Minucium Rufum", "Marcum Minucium Rufum"), ("Sempronium Gracchum", "Tiberium Sempronium Gracchum"),
 ("Claudium Marcellum", "Marcum Claudium Marcellum"), ("adversus Scipionem, filium", "adversus Publium Scipionem, filium"), ("Sulpicium Aurelium consules", "Publium Sulpicium Gaium Aurelium consules"),
 ("Claudio Furio consulibus", "Marco Claudio Lucio Furio consulibus"), ("Cornelio Minucio consulibus", "Lucio Cornelio Quinto Minucio consulibus"), ("Quintium Flamininum consularem", "Titum Quintium Flamininum consularem"),
 ("Claudio Marcello Fabio Labeone", "Marco Claudio Marcello Quinto Fabio Labeone"), ("Aemilio Paulo Baebio Tamphilo", "Lucio Aemilio Paulo Gnaeo Baebio Tamphilo"),
 ("Cornelio Cethego Baebio Tamphilo", "Publio Cornelio Cethego Marco Baebio Tamphilo"), ("de Manlii Volsonis", "de Gnaei Manlii Volsonis")]
s = p.read_text(encoding="utf-8")
for a, b in R:
    if b in s: continue
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
p.write_text(s, encoding="utf-8", newline="\n"); print("praenomina ok", len(R))
