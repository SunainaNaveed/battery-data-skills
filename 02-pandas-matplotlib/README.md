# 02 pandas: looking at a battery cycling file

**What this notebook does:** loads a raw cycler file and takes a first look: size, column names, data types, summary statistics, one column, one cycle, and the number of rows in each cycle.

**Data:** `../data/cycling_raw.csv`, a synthetic file for a pretend 100 mAh lithium-ion cell cycled 100 times at C/2 (50 mA). All data in this repository is synthetic.

**What I found**
- 44,314 rows and 5 columns (cycle, step, time_s, current_mA, voltage_V), with no missing values.
- Voltage stays between 3.03 V and 4.17 V. Current is about +50 mA on charge and -50 mA on discharge.
- Cycle 1 has the most rows (492) because the first charge takes longer; cycles 2 to 5 have 482.
- The average current during the discharge of cycle 10 is -50.0 mA, as expected for C/2.

**Run:** open `01_pandas_look.ipynb` in Jupyter and choose Run All.

## Notebook 2: checking a messy file

`02_data_checks_messy_file.ipynb` runs a short set of checks on `../data/cycling_raw_messy.csv` and finds 8 planted problems: empty voltage cells, text in a number column, an impossible voltage, time going backwards, a missing cycle, current in the wrong units, an inconsistent step label and duplicated rows. It only finds the problems and does not clean them.