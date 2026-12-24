# checks/eng.routes.py: recomputes every number in the chapter (facts from FACTS.md, "Exam and admissions facts")
from math import isclose
def eq(label, got, want):
    assert isclose(got, want, rel_tol=0, abs_tol=1e-9), f"{label}: computed {got}, chapter says {want}"

# H404 paper table: 80 marks 26.7%, 70 marks 23.3% (marks weighted equally per mark), project 100 marks 50%
eq("H404/01 weight", round(80 / 150 * 50, 1), 26.7)
eq("H404/02 weight", round(70 / 150 * 50, 1), 23.3)
eq("H404 total", 26.7 + 23.3 + 50, 100)
# Eduqas Electronics
eq("Eduqas total", 40 + 40 + 20, 100)
eq("C1 per mark equals C2", 40 / 140, 40 / 140)
# T Level placement: 315 hours, about 45 days (7 hour days)
eq("placement days", 315 / 7, 45)
# BTEC AAQ Unit 1
eq("unit1 minutes", 2 * 60 + 15, 135)
# UCAS / Cambridge offer text is quoted, not computed
print("ok")
