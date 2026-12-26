# Notes: capacity and capacity fade (in my own words)

1. What is capacity?
A1. Capacity is the amount of charge a battery delivers during one full discharge.

2. How is it calculated from current and time? 
A2. Capacity(mAh)= Current(mA)*time(hours). Seconds divided by 3600 gives hours.

3. What are capacity fade and capacity retention?
A3. After some cycles the battery stores less charge, the comparison with the initial storage capacity gives capacity fade. And the capacity that remains is called capacity retention.

4. What four choices must I write down when I report fade? 
a.  Which capacity. Use discharge capacity, because it is what the user gets out of the cell.
b.  Which reference, Q_ref. Cycle 1 is common, but the first cycles can behave differently (extra loss while the surface layer forms, or capacity that rises as the electrode wets). Many researchers use the highest value in the first few cycles, or a cycle after the first conditioning cycles. Say which one you used.
c.  Which cycle n. For example, the last cycle, or cycle 500.
c.  Same test conditions. Fade is only meaningful if current, voltage window and temperature were the same. Never compare the first cycle at C/10 with the hundredth at 1C.

5. One mistake I made while learning this, and how I fixed it.
A5. I try to use same type of code without even realising what the question is being asked for each data.