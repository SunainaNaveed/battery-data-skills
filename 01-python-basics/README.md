# 01 Python basics: capacity and fade

**Question:** How much capacity does a cell lose over cycling, and when does it fall below 80 percent?

**Data:** synthetic "Cell A", a pretend 100 mAh lithium-ion cell, 100 cycles (see the data folder).

**Method:** capacity = current x time; retention = capacity / reference x 100; fade = 100 - retention.

**Result:** With cycle 1 as the reference, retention at cycle 100 is about 80.9 percent, so the cell never falls below 80 percent. With the best of the first five cycles as the reference, it falls below 80 percent at cycle 96. The choice of reference changes the answer, so it must always be stated.

**Run:** `python capacity_fade.py`