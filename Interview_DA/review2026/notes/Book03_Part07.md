# Book03_Part07 review notes (2026-12-24)

Fixed
- Q5: follow-up on floor-dividing days by 365.25 (wrong on an exact first anniversary).
- Q14: common mistake now "only three of start/end/periods/freq".
- Q21: dayfirst=True on ISO text turned 2026-04-03 into 4 March.
- Q30: removed unsupported "1-3%" monthly attrition claim. Q33: removed self-contradiction on asfreq.
- Q46: hedge replaced after running ME, QE, YE and weekly. Q3, Q18: .dt.day_of_week (pandas 3.1.2 deprecates dayofweek).
- Cross-references wrapped. Follow-ups added to Q6, Q10, Q11.

Added: Q47 (absent 3+ working days in a row).

Unresolved
- Q5 output depends on today's date (stated as run on 9 Nov 2026).
- Q14: DatetimeIndex repr wraps lines differently on pandas 3.1.2.
