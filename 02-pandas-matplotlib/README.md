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

## Notebook 3: plotting

`03_plotting.ipynb` plots voltage against time and capacity against cycle number for the synthetic cycling data. To run it, set `folder` to the folder that contains the data files.

![Voltage against time, cycle 1](figures/voltage_vs_time_cycle1_colours.png)
![Voltage against time, cycles 1, 50 and 100](figures/voltage_vs_time_cycles_1_50_100.png)
![Charge and discharge capacity against cycle number](figures/capacity_both_80percent.png)

**What the plots show**
- In cycle 1 the charge takes about 2.1 h and the discharge about 1.9 h. In cycle 50 the charge takes about 1.8 h and the discharge takes about 1.9h, and in cycle 100 both steps last about 1.6 h, because the capacity has faded and each step finishes sooner.
- Discharge capacity starts at 96.5 mAh, reaches about 99.9 mAh at cycle 3, and falls to about 78 mAh by cycle 100, faster after about cycle 60.
- Measured against 80 percent of the best capacity, the discharge capacity first falls below the line at cycle 96.
- In cycle 1 the charge capacity is well above the discharge capacity, because the first cycle is less efficient.