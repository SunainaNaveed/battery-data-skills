"""Module 1: capacity and capacity fade.

Small functions I wrote while learning to analyse battery data in Python.
All data used here is synthetic (see ../data/README.md).
"""
from pathlib import Path

import pandas as pd


def capacity_mAh(time_s, current_mA):
    """Capacity of one discharge (or charge) step in mAh.

    Capacity = current x time, added up over small time steps.
    time_s is a list or column of times in seconds, current_mA the current in mA.
    """
    df = pd.DataFrame({'time_s': time_s, 'current_mA': current_mA})
    dt_h = df['time_s'].diff().fillna(0) / 3600          # time step in hours
    return (df['current_mA'].abs() * dt_h).sum()


def capacity_fade(c):
    """Capacity fade in percent between the first and the last value of a list c."""
    return (c[0] - c[-1]) / c[0] * 100


def retention_percent(c, reference=None):
    """Capacity retention in percent for every cycle in the list c.

    By default the reference is the first value. Pass reference=... to use another one.
    """
    ref = c[0] if reference is None else reference
    return [q / ref * 100 for q in c]


def first_cycle_below(c, limit=80, reference=None):
    """First cycle number (counting from 1) where retention is below limit, or None."""
    for i, r in enumerate(retention_percent(c, reference)):
        if r < limit:
            return i + 1
    return None


if __name__ == '__main__':
    data = Path(__file__).resolve().parent.parent / 'data'

    one = pd.read_csv(data / 'one_discharge.csv')
    print('Capacity of one discharge (mAh):', round(capacity_mAh(one['time_s'], one['current_mA']), 2))

    summary = pd.read_csv(data / 'capacity_per_cycle.csv')
    c = summary['discharge_mAh'].tolist()
    print('Fade from first to last cycle (%):', round(capacity_fade(c), 1))
    print('First cycle below 80% (reference = cycle 1):', first_cycle_below(c))
    print('First cycle below 80% (reference = best of first 5):',
          first_cycle_below(c, reference=max(c[:5])))