# data/ita.t4.regime-figs.py: prints the SVG timeline figure of ita.t4.regime (dates checked in the chapter's checks file).
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ita_t4_timefig import build

ROWS = [
    ("3 Jan 1925", "Mussolini's Chamber speech", False),
    ("5 Nov 1925", "Luce becomes a public body", False),
    ("3 Apr 1926", "Opera nazionale Balilla law", False),
    ("Nov 1926", "Special Tribunal created", False),
    ("11 Feb 1929", "Lateran Pacts", True),
    ("23 Jan 1933", "IRI founded", False),
    ("3 Oct 1935", "Invasion of Ethiopia", False),
    ("18 Nov 1935", "League sanctions begin", False),
    ("18 Dec 1935", "Day of the Faith (gold rings)", False),
    ("9 May 1936", "Empire proclaimed", True),
    ("23 Oct 1936", "Italo-German protocol (Axis)", False),
    ("15 Jul 1938", "Manifesto of race published", False),
    ("5 Sep 1938", "Jews barred from schools", False),
    ("17 Nov 1938", "Racial decree-law n. 1728", True),
    ("22 May 1939", "Pact of Steel signed", False),
]
ARIA = ("Vertical timeline of the Fascist regime from 1925 to 1939: speech 3 January 1925; Luce public body 5 November 1925; "
        "Opera nazionale Balilla law 3 April 1926; Special Tribunal November 1926; Lateran Pacts 11 February 1929; IRI 23 January 1933; "
        "invasion of Ethiopia 3 October 1935; League sanctions 18 November 1935; Day of the Faith 18 December 1935; empire proclaimed "
        "9 May 1936; Italo-German protocol 23 October 1936; Manifesto of race 15 July 1938; Jews barred from schools 5 September 1938; "
        "racial decree-law 1728 on 17 November 1938; Pact of Steel 22 May 1939.")
TITLE = "The regime in fifteen dates, 1925–1939"


def svg():
    return build(TITLE, ARIA, ROWS)


if __name__ == '__main__':
    print(svg())
