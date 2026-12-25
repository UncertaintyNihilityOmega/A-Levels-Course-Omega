# checks/englang.cla.sounds.py: transcripts, quotations, symbols, and every target / child form pair
# Each pair is proved: applying exactly the named processes to the target gives the child's form, and no
# smaller set of processes does. The chapter may not contain a /…/ form that is not in this list.
import sys, re, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
texts = [c.text("Text %s:" % x) for x in "ABCD"]

def rows(title):
    out = []
    for l in c.block(title).splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*(\w+)\s*\|(.*)\|\s*$", l)
        if m:
            out.append((int(m.group(1)), m.group(2), m.group(3).strip()))
    assert [r[0] for r in out] == list(range(1, len(out) + 1)), title
    return out

assert [len(rows("Text %s:" % x)) for x in "ABCD"] == [8, 6, 12, 25]

# transcript rules and overlaps: // in pairs on each line, and two neighbouring speakers overlap together
for n in "ABCD":
    r = rows("Text %s:" % n)
    marked = [num for num, who, w in r if "//" in w]
    for num, who, w in r:
        assert w.count("//") in (0, 2), (n, num)
        bare = re.sub(r"<\/?u>|&lt;.*?&gt;|\[\*.*?\*\]|/[^/ ]+/|\(\.\)|\(\d\)|↗|↘|°|//|\*", " ", w)
        assert not re.search(r"[’'\"“”.,;:!?]", bare), (n, num, bare)
        for tok in bare.split():
            assert tok.islower() or tok.isupper() and len(tok) > 1, (n, num, tok)
    for a, b in zip(marked[::2], marked[1::2]):
        assert b == a + 1 and r[a - 1][1] != r[b - 1][1], (n, a, b)

c.quotes(texts, allow=set())

# ---- phonemes ----
V = ["iː","ɑː","ɔː","ɜː","uː","eɪ","aɪ","ɔɪ","aʊ","əʊ","ɪə","eə","ʊə","ɪ","e","æ","ʌ","ɒ","ə","ʊ"]
# consonant: (place, manner, voiced)
C = {"p":("lips","plosive",0),"b":("lips","plosive",1),"t":("alv","plosive",0),"d":("alv","plosive",1),
     "k":("vel","plosive",0),"g":("vel","plosive",1),"ʔ":("glot","plosive",0),
     "f":("lipteeth","fric",0),"v":("lipteeth","fric",1),"θ":("dent","fric",0),"ð":("dent","fric",1),
     "s":("alv","fric",0),"z":("alv","fric",1),"ʃ":("post","fric",0),"ʒ":("post","fric",1),"h":("glot","fric",0),
     "tʃ":("post","affr",0),"dʒ":("post","affr",1),"m":("lips","nasal",1),"n":("alv","nasal",1),"ŋ":("vel","nasal",1),
     "l":("alv","lat",1),"r":("post","appr",1),"w":("lips","appr",1),"j":("pal","appr",1)}
TOKS = sorted(V + list(C), key=len, reverse=True)

def tok(s):
    out, i = [], 0
    while i < len(s):
        for t in TOKS:
            if s.startswith(t, i):
                out.append(t); i += len(t); break
        else:
            raise AssertionError("symbol not in the printed table: %r in /%s/" % (s[i], s))
    return out

def parse(target):
    """'bə.ˈnɑː.nə' -> tuple of (phoneme, syllable, stressed)"""
    out = []
    for n, syl in enumerate(target.split(".")):
        st = syl.startswith("ˈ")
        out += [(p, n, st) for p in tok(syl.lstrip("ˈ"))]
    return tuple(out)

SWAP = {
    "front": {"k":["t"],"g":["d"],"ŋ":["n"],"ʃ":["s"],"ʒ":["z"]},
    "stop": {"f":["p"],"v":["b"],"θ":["t"],"ð":["d"],"s":["t"],"z":["d"],"ʃ":["t"],"ʒ":["d"],"tʃ":["t"],"dʒ":["d"]},
    "glide": {"r":["w"],"l":["w","j"]},
}
PAIR = {"p":"b","t":"d","k":"g","f":"v","s":"z","θ":"ð","ʃ":"ʒ","tʃ":"dʒ"}

def apply(seq, proc):
    ph = [x[0] for x in seq]
    n = len(seq)
    def sub(i, new):
        return seq[:i] + ((new, seq[i][1], seq[i][2]),) + seq[i+1:]
    if proc in SWAP:
        for i, p in enumerate(ph):
            for q in SWAP[proc].get(p, []):
                yield sub(i, q)
    elif proc == "voice":            # voiceless to voiced before a vowel
        for i, p in enumerate(ph):
            if p in PAIR and i + 1 < n and ph[i+1] in V:
                yield sub(i, PAIR[p])
    elif proc == "devoice":          # voiced to voiceless at the end of the word
        inv = {v: k for k, v in PAIR.items()}
        if ph[-1] in inv:
            yield sub(n - 1, inv[ph[-1]])
    elif proc == "final":
        if ph[-1] in C:
            yield seq[:-1]
    elif proc == "cluster":
        for i, p in enumerate(ph):
            if p in C and ((i > 0 and ph[i-1] in C) or (i + 1 < n and ph[i+1] in C)):
                yield seq[:i] + seq[i+1:]
    elif proc == "weak":
        for s in {x[1] for x in seq if not x[2]}:
            if any(x[2] for x in seq):
                yield tuple(x for x in seq if x[1] != s)
    elif proc == "add":
        for i in range(1, n + 1):
            if ph[i-1] in C and (i == n or ph[i] in C):
                yield seq[:i] + (("ə", seq[i-1][1], False),) + seq[i:]
    elif proc == "redup":
        k = next(i for i, p in enumerate(ph) if p in V) + 1
        half = seq[:k]
        if seq != half + half:
            yield half + half
    elif proc == "harmony":
        for i, p in enumerate(ph):
            if p not in C:
                continue
            for j, o in enumerate(ph):
                if j == i or o not in C:
                    continue
                for q in C:
                    if q != p and C[q][0] == C[o][0] and (q == o or C[q][1:] == C[p][1:]):
                        yield sub(i, q)
    else:
        raise AssertionError("unknown process " + proc)

def reaches(target, child, procs):
    goal = tok(child)
    start = (parse(target), frozenset())
    seen, todo = {start}, [(start, 0)]
    while todo:
        (seq, used), depth = todo.pop()
        if [x[0] for x in seq] == goal and used == frozenset(procs):
            return True
        if depth == 5:
            continue
        for pr in set(procs):
            for new in apply(seq, pr):
                st = (new, used | {pr})
                if new and st not in seen:
                    seen.add(st); todo.append((st, depth + 1))
    return False

# word: (target with syllables and stress, child's form, processes)
PAIRS = [
 ("banana","bə.ˈnɑː.nə","nɑːnə","weak"), ("tomato","tə.ˈmɑː.təʊ","mɑːtəʊ","weak"), ("elephant","ˈe.lɪ.fənt","efənt","weak"),
 ("potato","pə.ˈteɪ.təʊ","teɪtəʊ","weak"),
 ("dog","ˈdɒg","dɒ","final"), ("cup","ˈkʌp","kʌ","final"), ("ball","ˈbɔːl","bɔː","final"), ("pen","ˈpen","pe","final"),
 ("gone","ˈgɒn","gɒ","final"),
 ("spoon","ˈspuːn","puːn","cluster"), ("blue","ˈbluː","buː","cluster"), ("tree","ˈtriː","tiː","cluster"), ("nest","ˈnest","nes","cluster"),
 ("brush","ˈbrʌʃ","bʌʃ","cluster"), ("snake","ˈsneɪk","neɪk","cluster"), ("train","ˈtreɪn","teɪn","cluster"),
 ("floor","ˈflɔː","fɔː","cluster"), ("swimming","ˈswɪ.mɪŋ","wɪmɪŋ","cluster"), ("bread","ˈbred","bed","cluster"),
 ("please","ˈpliːz","piːz","cluster"), ("froggy","ˈfrɒ.gɪ","fɒgɪ","cluster"), ("green","ˈgriːn","giːn","cluster"),
 ("splash","ˈsplæʃ","pæʃ","cluster"), ("tractor","ˈtræk.tə","tætə","cluster"),
 ("bottle","ˈbɒ.təl","bɒbɒ","redup"), ("water","ˈwɔː.tə","wɔːwɔː","redup"), ("biscuit","ˈbɪs.kɪt","bɪbɪ","redup"),
 ("blue","ˈbluː","bəluː","add"), ("dog","ˈdɒg","dɒgə","add"),
 ("key","ˈkiː","tiː","front"), ("go","ˈgəʊ","dəʊ","front"), ("sing","ˈsɪŋ","sɪn","front"), ("shoe","ˈʃuː","suː","front"),
 ("cake","ˈkeɪk","teɪt","front"), ("cat","ˈkæt","tæt","front"), ("gate","ˈgeɪt","deɪt","front"), ("duck","ˈdʌk","dʌt","front"),
 ("again","ə.ˈgen","əden","front"),
 ("sea","ˈsiː","tiː","stop"), ("zoo","ˈzuː","duː","stop"), ("sock","ˈsɒk","tɒk","stop"), ("jam","ˈdʒæm","dæm","stop"),
 ("fork","ˈfɔːk","pɔːk","stop"), ("bus","ˈbʌs","bʌt","stop"), ("van","ˈvæn","bæn","stop"), ("fish","ˈfɪʃ","pɪʃ","stop"),
 ("that","ˈðæt","dæt","stop"), ("there","ˈðeə","deə","stop"), ("jump","ˈdʒʌmp","dʌmp","stop"),
 ("rabbit","ˈræ.bɪt","wæbɪt","glide"), ("leg","ˈleg","jeg","glide"), ("lolly","ˈlɒ.lɪ","wɒwɪ","glide"),
 ("lion","ˈlaɪ.ən","waɪən","glide"), ("look","ˈlʊk","wʊk","glide"), ("ready","ˈre.dɪ","wedɪ","glide"),
 ("spread","ˈspred","spwed","glide"),
 ("pig","ˈpɪg","bɪg","voice"), ("tea","ˈtiː","diː","voice"), ("bed","ˈbed","bet","devoice"),
 ("duck","ˈdʌk","gʌk","harmony"), ("yellow","ˈje.ləʊ","leləʊ","harmony"), ("tub","ˈtʌb","bʌb","harmony"),
 ("doggy","ˈdɒ.gɪ","gɒgɪ","harmony"),
 ("sleep","ˈsliːp","tiːp","cluster stop"), ("crocodile","ˈkrɒ.kə.daɪl","kɒkədaɪ","cluster final"),
 ("giraffe","dʒə.ˈrɑːf","wɑːf","weak glide"), ("computer","kəm.ˈpjuː.tə","puːtə","weak cluster"),
 ("coat","ˈkəʊt","gəʊ","voice final"), ("flower","ˈflaʊ.ə","waʊə","cluster glide"), ("green","ˈgriːn","diːn","cluster front"),
 ("climb","ˈklaɪm","taɪm","cluster front"), ("box","ˈbɒks","bɒt","cluster front"),
 ("thank","ˈθæŋk","tæŋk","stop"), ("secret","ˈsiː.krət","tiːkrət","stop"), ("glasses","ˈglɑː.sɪz","dɑːtɪ","cluster front stop final"),
]
known = set()
for word, target, child, procs in PAIRS:
    plain_target = target.replace(".", "").replace("ˈ", "")
    pr = procs.split()
    assert reaches(target, child, pr), f"{word}: {procs} does not give /{child}/"
    for k in range(1, len(pr)):
        for sub in itertools.combinations(pr, k):
            assert not reaches(target, child, sub), f"{word}: {sub} is already enough for /{child}/"
    known |= {plain_target, child}

# forms that are not a pair of their own: heard by the adult, syllables, clusters quoted on their own
OTHER = {"fɪs", "bə", "pə", "juː", "ks", "sl", "br", "sn", "fl", "gr", "tr", "kl", "gl", "sp", "str", "wɪv"}
body = c.src.split(":::links")[0].replace("//", " ")
body = re.sub(r"<[^>]*>", " ", body)
body = body.replace("*", "")
seen = 0
used = set()
for m in re.finditer(r"/([^/\n]*)/", body):
    inside = m.group(1)
    if not inside.strip():
        continue
    for word in inside.split():
        assert len(tok(word)) == 1 or word in known or word in OTHER, f"unchecked form /{word}/"
        seen += 1
        used.add(word)
assert seen > 200
for word, _, child, _ in PAIRS:
    assert child in used, f"/{child}/ ({word}) is checked here but not in the chapter"

# the widget set "bath": every /child=word/ form is the named processes applied to the target word
w = (pathlib.Path(__file__).resolve().parents[1] / "widgets" / "lang-transcript-bath.js").read_text(encoding="utf-8")
WIDGET = {("wɒsɪŋ","washing"): ("ˈwɒ.ʃɪŋ","front"), ("wɔːwɔː","water"): ("ˈwɔː.tə","redup"), ("deə","there"): ("ˈðeə","stop"),
          ("bəʊ","boat"): ("ˈbəʊt","final"), ("buː","blue"): ("ˈbluː","cluster"), ("tiːp","sleep"): ("ˈsliːp","cluster stop")}
forms = re.findall(r"/([^/\s=']+)=(\w+)/", w.split("lines: [", 1)[1])
assert sorted(set(forms)) == sorted(WIDGET), forms
for child, word in set(forms):
    target, procs = WIDGET[(child, word)]
    pr = procs.split()
    assert reaches(target, child, pr), f"widget: {word} /{child}/"
    assert not any(reaches(target, child, sub) for k in range(1, len(pr)) for sub in itertools.combinations(pr, k)), word
assert len([1 for l in re.findall(r"\{ who: '", w)]) == 20

# the fifteen forms of the practice set
q = c.block("Fifteen forms")
assert len(re.findall(r"^Q: ", q, flags=re.M)) == 15
for line in re.findall(r"^Q: \*(\w+)\* /([^/]+)/ said as /([^/]+)/", q, flags=re.M):
    assert any(line[0] == w and line[2] == ch for w, _, ch, _ in PAIRS), line
assert len(re.findall(r"^Q: \*\w+\* /[^/]+/ said as /[^/]+/", q, flags=re.M)) == 15

# every row of a "Target | Child's form" table is a checked pair, with the right target
rows_seen = 0
for w, t, ch in re.findall(r"^\| \*(\w+)\* /([^/]+)/ \| /([^/]+)/", c.src, flags=re.M):
    assert any(w == a and t == b.replace(".", "").replace("ˈ", "") and ch == d for a, b, d, _ in PAIRS), (w, t, ch)
    rows_seen += 1
assert rows_seen >= 30

# process names beside the worked multi-process table
for w, ch, names in [("sleep","tiːp","cluster stop"),("crocodile","kɒkədaɪ","cluster final"),("giraffe","wɑːf","weak glide"),
                     ("computer","puːtə","weak cluster"),("tractor","tætə","cluster")]:
    assert any(a == w and d == ch and e == names for a, b, d, e in PAIRS)
c.done()
