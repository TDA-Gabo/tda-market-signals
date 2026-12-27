"""Shared event dates for the warning, benchmark and replication notebooks."""

# The original paper sample ends in 2016. Keep later events out of that comparison.
PAPER_CRASHES = {"Dot-com": "2000-03-10", "Lehman": "2008-09-15"}
ALL_CRASHES = {**PAPER_CRASHES, "COVID": "2020-02-19"}
