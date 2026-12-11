# data/ita.t4.rise-figs.py: prints the SVG timeline figure of ita.t4.rise (dates checked in the chapter's checks file).
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ita_t4_timefig import build

ROWS = [
    ("4 Nov 1918", "War ends for Italy", False),
    ("18 Jan 1919", "Popular Party founded", False),
    ("23 Mar 1919", "Fasci founded in Milan", False),
    ("12 Sep 1919", "D'Annunzio seizes Fiume", False),
    ("16 Nov 1919", "Election: PSI 156, PPI 100", False),
    ("Sep 1920", "Factory occupations", False),
    ("Dec 1920", "Army ends the Fiume regency", False),
    ("21 Jan 1921", "Communist Party founded", False),
    ("15 May 1921", "35 Fascists elected", False),
    ("Nov 1921", "National Fascist Party (PNF)", False),
    ("28 Oct 1922", "March on Rome", True),
    ("31 Oct 1922", "Mussolini becomes premier", True),
    ("6 Apr 1924", "National List wins 374 seats", False),
    ("10 Jun 1924", "Matteotti kidnapped", False),
    ("3 Jan 1925", "Mussolini's Chamber speech", True),
]
ARIA = ("Vertical timeline of Italy from 1918 to 1925: war ends 4 November 1918; Popular Party 18 January 1919; Fasci founded "
        "23 March 1919; Fiume seized 12 September 1919; election 16 November 1919; factory occupations September 1920; "
        "Fiume regency ends December 1920; Communist Party 21 January 1921; 35 Fascists elected 15 May 1921; PNF November 1921; "
        "March on Rome 28 October 1922; Mussolini premier 31 October 1922; National List 374 seats 6 April 1924; "
        "Matteotti kidnapped 10 June 1924; speech 3 January 1925.")
TITLE = "From the armistice to the speech of 1925"


def svg():
    return build(TITLE, ARIA, ROWS)


if __name__ == '__main__':
    print(svg())
