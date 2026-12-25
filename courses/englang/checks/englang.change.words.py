# checks/englang.change.words.py: text lengths, quotations, counts and facts used in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
names = ["Extract A", "Extract S", "Extract G", "Extract H", "Text N", "Table K", "Extract E", "Extract V"]
t = {n: c.text(n) for n in names}
n_n = c.length(t["Text N"], 80, 150)
n_e = c.length(t["Extract E"], 170, 195)          # the package asks for a 180-word extract
c.quotes(list(t.values()))

# the collocate table is five rows of two columns, and says it is invented
c.table_rows("Table K", 5)
assert "(invented data)" in c.src.split(":::text Table K:")[1].split("\n")[0]
# twenty word histories: four questions of five
for part in ["smog", "exam", "radar", "BBC", "burgle", "google", "sandwich", "shampoo", "laptop", "selfie",
             "goodbye", "fortnight", "blurb", "fridge", "superman", "meat", "holiday", "villain", "knight", "awful"]:
    assert part in c.block("Twenty word histories"), part
q = c.block("Twenty word histories")
assert len(re.findall(r"^Q:", q, flags=re.M)) == 4 and len(re.findall(r"\*", q)) >= 40
# things Extract E must really contain
for w in ["brunch", "podcast", "app", "exam", "fridge", "FOMO", "sandwiches", "Cardigans", "Text me", "google it",
          "wicked", "sick", "mouse", "babysits", "karaoke", "tsunami", "Pre-loved"]:
    assert w in t["Extract E"], w
assert "euery thing" in t["Extract A"] and "to-day" in t["Extract A"]
# the graph described in the text: radio peaks in 1940 and passes wireless in the 1920s; wireless rises again after 1990
src = (pathlib.Path(__file__).resolve().parents[1] / "data" / "englang.change.words.py").read_text(encoding="utf-8")
exec(src.split("if __name__")[0].split("from ngram import figure")[1])
r, w = dict(RADIO), dict(WIRELESS)
assert max(r, key=r.get) == 1940 and r[1920] < w[1920] and r[1930] > w[1930] and w[2000] > w[1990] > w[1970]
# date gaps used in the text
assert 2004 - 1925 > 0 and 1839 < 1905 < 1940 < 1965 < 2006
print("ok", n_n, n_e)
