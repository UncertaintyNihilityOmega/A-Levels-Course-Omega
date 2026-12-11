# Italian number words (0 to 999,999,999): used by checks/ita.s.listening.py to verify the spoken numbers in the transcripts.
U = ["zero","uno","due","tre","quattro","cinque","sei","sette","otto","nove","dieci","undici","dodici","tredici","quattordici",
     "quindici","sedici","diciassette","diciotto","diciannove"]
T = ["","","venti","trenta","quaranta","cinquanta","sessanta","settanta","ottanta","novanta"]
def _lt100(n):
    if n < 20: return U[n]
    t, u = divmod(n, 10)
    w = T[t]
    if u in (1, 8): w = w[:-1]          # ventuno, ventotto
    return w + (U[u] if u else "")
def _lt1000(n):
    h, r = divmod(n, 100)
    if h == 0: return _lt100(r)
    w = "cento" if h == 1 else U[h] + "cento"
    if r == 0: return w
    if 80 <= r < 90: w = w[:-1]          # centottanta
    return w + _lt100(r)
def it(n):
    if n < 1000: return _lt1000(n)
    if n < 1_000_000:
        th, r = divmod(n, 1000)
        head = "mille" if th == 1 else _lt1000(th) + "mila"
        return head + (_lt1000(r) if r else "")
    m, r = divmod(n, 1_000_000)
    head = "un milione" if m == 1 else _lt1000(m) + " milioni"
    return head + (" " + it(r) if r else "")
