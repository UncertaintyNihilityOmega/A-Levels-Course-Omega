# data/ita.t4.war-figs.py: prints the SVG timeline figure of ita.t4.war (dates checked in the chapter's checks file).
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ita_t4_timefig import build

ROWS = [
    ("6 May 1940", "Rationing law n. 577", False),
    ("10 Jun 1940", "Italy enters the war", True),
    ("9 Sep 1940", "Invasion of Egypt ordered", False),
    ("28 Oct 1940", "Invasion of Greece", False),
    ("9 Dec 1940", "British offensive begins", False),
    ("Jul 1941", "Italian corps sent to Russia", False),
    ("1 Oct 1941", "Bread ration: 200 g a day", False),
    ("Oct 1942", "Battle of El Alamein", False),
    ("Dec 1942", "Soviet attack on the Don", False),
    ("26 Jan 1943", "Break-out at Nikolayevka", False),
    ("5 Mar 1943", "Strikes begin in Turin", True),
    ("13 May 1943", "Axis surrender in Tunisia", False),
    ("10 Jul 1943", "Allied landing in Sicily", False),
    ("19 Jul 1943", "Rome bombed (San Lorenzo)", False),
    ("25 Jul 1943", "Mussolini arrested", True),
]
ARIA = ("Vertical timeline of Italy at war from 1940 to 1943: rationing law 6 May 1940; Italy enters the war 10 June 1940; invasion of Egypt "
        "ordered 9 September 1940; invasion of Greece 28 October 1940; British offensive 9 December 1940; Italian corps sent to Russia July 1941; "
        "bread ration 200 grams a day from 1 October 1941; El Alamein October 1942; Soviet attack on the Don December 1942; break-out at "
        "Nikolayevka 26 January 1943; strikes begin in Turin 5 March 1943; Axis surrender in Tunisia 13 May 1943; Allied landing in Sicily "
        "10 July 1943; Rome bombed 19 July 1943; Mussolini arrested 25 July 1943.")
TITLE = "Italy at war, 1940–1943"


def svg():
    return build(TITLE, ARIA, ROWS)


if __name__ == '__main__':
    print(svg())
