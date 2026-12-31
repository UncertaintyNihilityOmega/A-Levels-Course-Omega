# data/make_texts.py: made data/texts/*.txt from the raw downloads in scratch/web/g (Project Gutenberg, MIT Shakespeare,
# Internet Archive, Project Gutenberg Australia, Wikisource). Kept as the record of how each text was cut; the output is what counts.
# Plays and the Wife of Bath are tab-separated: place <TAB> speaker <TAB> words. Poems and stories start with "## Title".
import re, html, pathlib, unicodedata
R = pathlib.Path(__file__).resolve().parents[1]; G = R / "scratch/web/g"; T = R / "data/texts"; T.mkdir(exist_ok=True)
D = "opened 31 December 2026"
def rd(n):
    b = (G / n).read_bytes()
    try: s = b.decode("utf-8-sig")
    except UnicodeDecodeError: s = b.decode("latin-1")
    s = s.replace("\r\n", "\n")
    m = re.search(r"\*\*\* ?START OF TH.*?\*\*\*\n", s); 
    if m: s = s[m.end():]
    m = re.search(r"\*\*\* ?END OF TH", s)
    return s[:m.start()] if m else s
def wr(n, head, body):
    (T / n).write_text("# " + head + "; " + D + "\n" + body.strip("\n") + "\n", encoding="utf-8"); print(n, len(body.split()), "words")
# the four plays are made by data/make_plays.py
gut = lambda n, i, ed: wr(n, f"{ed}; Project Gutenberg eBook {i}, https://www.gutenberg.org/ebooks/{i}", rd(f"pg{i}.txt"))
gut("sonnets.txt", 1041, "Shakespeare's Sonnets (1609), modern spelling")
gut("mansfieldpark.txt", 141, "Jane Austen, Mansfield Park (1814)"); gut("jude.txt", 153, "Thomas Hardy, Jude the Obscure (1895)")
gut("middlemarch.txt", 145, "George Eliot, Middlemarch (1871-72)"); gut("twocities.txt", 98, "Charles Dickens, A Tale of Two Cities (1859)")
L = (G / "pg21339.txt").read_text(encoding="utf-8-sig").splitlines()
wr("rover.txt", "Aphra Behn, The Rover, Part I (1677), ed. Montague Summers, Works vol. I (1915); Project Gutenberg eBook 21339; cite act and scene", "\n".join(L[1737:6260]))
# Chaucer, Skeat's text: number the lines from the ones printed every five
s = rd("pg22120.txt"); a = s.index("THE WIFE OF BATH’S PROLOGUE."); b = s.index("THE FRERES PROLOGUE", a) if "THE FRERES PROLOGUE" in s[a:] else s.index("FRIAR’S PROLOGUE", a)
out = []; n = 0; last = 0; bad = []
S = s[a:b].splitlines()
for q, l in enumerate(S):
    if re.match(r"    \S", l) and q + 1 < len(S) and re.match(r"  \S", S[q + 1]) and not S[q - 1].strip(): l = l[2:]   # first line of a paragraph
    if not re.match(r"  \S", l) or re.match(r"  [\[=]", l): 
        if re.match(r"  +=", l): out.append("## " + l.strip(" =."))
        continue
    m = re.match(r"  (.*?)(?:\s{3,}[\[(]?(\d+)[\])]?)?\s*$", l); n += 1
    if m[2]:
        k = int(m[2]);
        if k != n: bad.append((n, k)); n = k if abs(k - n) < 8 else n
    out.append(f"{n}\tWIFE\t{m[1].strip()}")
wr("chaucer-wife.txt", "Chaucer, The Wife of Bath's Prologue and Tale, ed. W. W. Skeat, Works vol. 4 (1900), group D line numbers (the same numbering as the Riverside, fragment III); Project Gutenberg eBook 22120", "\n".join(out)); print("  chaucer mismatches", bad[:12], "last line", n)
# poems by first line: from the first line down to the next title or gap of three blank lines
CAP = {"The Bargain (Sidney)": 10, "So, We'll Go No More a Roving": 12, "I Dream of You (Songs of Ourselves)": 14}
def poem(srcs, first, title, stop=r"^\s*[A-Z][A-Z'’ ,.;:!?\-—&]{4,}\.?(\[.*)?$|^FOOTNOTES|^\s*\* \* |^\s*\[(?:First|MS|Pub)"):
    nz = lambda x: re.sub(r"[^a-z]", "", re.sub(r"\[.*?\]", "", x).lower())
    for f in srcs:
        L = rd(f).splitlines(); h = [i for i, l in enumerate(L) if nz(l).startswith(nz(first)) and len(l.strip()) < 90]
        h = [i for i in h if not re.search(r"\d+$|_", L[i])] 
        if not h: continue
        i = h[-1] if len(h) == 1 else h[0]; out = [L[i]]; blank = 0
        for l in L[i + 1:]:
            if re.match(stop, l) and not re.match(r"^\s*[IVX\d]+\.?$", l): break
            blank = blank + 1 if not l.strip() else 0
            if blank >= 3 or sum(1 for x in out if x.strip()) >= CAP.get(title, 9999): break
            out.append(re.sub(r"\s*\[(?:\d+|[ivxlc]+|[A-Za-z]{1,2})\]|\s{4,}\d+$|\{\d+\}", "", l))
        ind = min((len(l) - len(l.lstrip()) for l in out if l.strip()), default=0)
        return f"## {title}\n" + "\n".join(l[ind:].rstrip() for l in out).strip() + "\n", f, sum(1 for l in out if l.strip())
    return None, None, 0
def poems(name, head, srcs, items, extra=""):
    body = []
    for t, first in items:
        p, f, k = poem(srcs, first, t); print("   ", t, f, k); 
        if p: body.append(p)
    wr(name, head, "\n".join(body) + extra)
ROS = [("Heart's Chill Between","I did not chide him"),("Death's Chill Between","Chide not; let me breathe"),("Sweet Death","The sweetest blossoms die"),("Dream-Land","Where sunless rivers weep"),("Remember","Remember me when I am gone away"),("The World","By day she wooes me"),("Echo","Come to me in the silence of the night"),("My Dream","Hear now a curious dream"),("May","I cannot tell you how it was"),("Shut Out","The door was shut"),("A Better Resurrection","I have no wit"),("An Apple-Gathering","I plucked pink blossoms"),("Winter: My Secret","I tell my secret"),("Maude Clare","Out of the church she followed"),("At Home","When I was dead, my spirit turned"),("Up-Hill","Does the road wind up"),("L E L","Downstairs I laugh"),("'No, Thank You, John'","I never said I loved you"),("Who Shall Deliver Me?","God strengthen me to bear"),("Twice","I took my heart in my hand"),("Memory","I nursed it in my bosom"),("A Daughter of Eve","A fool I was to sleep"),("Autumn Violets","Keep love for youth"),("Confluents","As rivers seek the sea"),("Passing and Glassing","All things that pass"),("The Thread of Life","The irresponsive silence"),("I Dream of You (Songs of Ourselves)","I dream of you")]
SCAN = (R / "data/rossetti-1904.txt").read_text(encoding="utf-8")
poems("rossetti.txt", "Christina Rossetti, set poems; Project Gutenberg eBooks 19188 (Poems) and 16950 (Goblin Market, The Prince's Progress and Other Poems); the last four from The Poetical Works, ed. W. M. Rossetti (1904), archive.org/details/poeticalworksofc00ross", ["pg19188.txt", "pg16950.txt"], ROS, "\n" + SCAN)
BYR = [("A Fragment (When, to their airy hall)","When, to their airy hall"),("Damaetas","In law an infant"),("Written Beneath a Picture","Dear object of defeated care"),("Stanzas (And thou art dead)","And thou art dead, as young"),("Stanzas for Music (I speak not)","I speak not, I trace not"),("They Say that Hope is Happiness","They say that Hope is happiness"),("Stanzas for Music (There's not a joy)","There's not a joy the world"),("She Walks in Beauty","She walks in beauty, like"),("Sun of the Sleepless!","Sun of the sleepless"),("The Destruction of Semnacherib","The Assyrian came down"),("When We Two Parted","When we two parted"),("Fare Thee Well!","Fare thee well! and if"),("A Fragment (Could I remount)","Could I remount the river"),("Prometheus","Titan! to whose immortal"),("Stanzas to Augusta","Though the day of my destiny"),("Epistle to Augusta","My Sister! my sweet"),("Darkness","I had a dream, which was not"),("So, We'll Go No More a Roving","So we'll go no more a"),("To the Po","River, that rollest"),("Stanzas (Could Love for ever)","Could Love for ever"),("On This Day I Complete My Thirty-Sixth Year","'T is time this heart")]
poems("byron.txt", "Byron, set poems; The Works of Lord Byron: Poetry, ed. E. H. Coleridge, vols 1, 3, 4 and 7 (1898-1904); Project Gutenberg eBooks 8861, 21811, 20158, 27577; 'Thoughts on Freedom' not found yet", ["pg8861.txt","pg21811.txt","pg20158.txt","pg27577.txt"], BYR)
SNG = [("Last Sonnet (Keats)","Bright star"),("The Bargain (Sidney)","My true love hath my heart"),("Late Wisdom (Crabbe)","We've trod the maze"),("The Exequy (Henry King)","Accept, thou shrine"),("To My Dear and Loving Husband (Bradstreet)","If ever two were one"),("Amoretti, Sonnet 86 (Spenser)","Since I did leave the presence"),("I Years had been from Home (Dickinson)","I years had been from home"),("Excelsior (Longfellow)","The shades of night were falling"),("I Have a Rendezvous with Death (Seeger)","I have a rendezvous with Death")]
poems("songs.txt", "Songs of Ourselves 2, poems out of copyright found so far; Project Gutenberg eBooks 66619 (Oxford Book of English Verse), 6854, 10602, 12242, 1365, 617", ["pg66619.txt","pg1304.txt","pg6854.txt","pg10602.txt","pg12242.txt","pg1365.txt","pg617.txt"], SNG)
def cut(f, start, end, title, src):
    L = rd(f).splitlines(); i = [k for k, l in enumerate(L) if re.match(start, l)][-1]
    j = next((k for k in range(i + 3, len(L)) if end and re.match(end, L[k])), len(L))
    print("   ", title, len(" ".join(L[i:j]).split())); return f"## {title}\n# {src}\n" + "\n".join(L[i + 1:j]).strip() + "\n"
wh = re.sub(r"  +", " ", rd("wharton.txt")); i = wh.index("NORA FRENWAY"); j = wh.index("A BOTTLE OF", i) if "A BOTTLE OF" in wh[i:] else i + 34000
wh = re.sub(r"¬\s*\n", "", wh[i:j]); 
ST = [cut("pg882.txt", r"CHAPTER VI—THE BLACK VEIL", r"CHAPTER VII", "The Black Veil (Dickens)", "Sketches by Boz (1836), Tales; Project Gutenberg 882"),
 cut("pg2148.txt", r"^\s*THE TELL-TALE HEART", r"^\s*BERENICE", "The Tell-Tale Heart (Poe)", "1843; Works vol. 2, Project Gutenberg 2148"),
 cut("pg346.txt", r"^A Wagner Matinee", r"^Paul", "A Wagner Matinee (Cather)", "The Troll Garden (1905) text, Project Gutenberg 346; Cather revised the story later: the anthology may print another version"),
 cut("pg2814.txt", r"^ARABY", r"^EVELINE", "Araby (Joyce)", "Dubliners (1914), Project Gutenberg 2814"),
 cut("pg33665.txt", r"^THE PRELIMINARIES$", r"^\s+THE LONG INHERITANCE", "The Preliminaries (Cornelia Comer)", "The Preliminaries and Other Stories (1912), Project Gutenberg 33665"),
 "## The Nightmare Room (Conan Doyle)\n# 1921; Wikisource, The Nightmare Room\n" + re.sub(r"\{\{.*?\}\}", "", rd("ws_nightmare.txt"), flags=re.S).strip() + "\n",
 cut("km_childish.txt", r"^THE WOMAN AT THE STORE", r"^OLE UNDERWOOD", "The Woman at the Store (Mansfield)", "1912; Something Childish and Other Stories (1924), Project Gutenberg Australia 0800221"),
 "## Atrophy (Wharton)\n# Certain People (1930); machine-read scan, archive.org/details/certainpeople0000whar: check wording by eye\n" + wh + "\n"]
wr("stories-pd.txt", "Stories of Ourselves 3, the eight stories out of copyright; the source of each is under its title", "\n".join(ST))
wr("kmansfield.txt", "Katherine Mansfield: In a German Pension (1911), Project Gutenberg 1472; Something Childish and Other Stories (1924), Gutenberg Australia 0800221; Bliss (1920), 44385; The Garden Party (1922), 1429. 'A Cup of Tea' is not here",
   "\n\n".join(f"#### {t}\n" + rd(f) for t, f in [("In a German Pension", "pg1472.txt"), ("Something Childish", "km_childish.txt"), ("Bliss", "pg44385.txt"), ("The Garden Party", "pg1429.txt")]))
