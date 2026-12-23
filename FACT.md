# Fact sheet (excluded from DataHub sync)

Run `python3 scripts/facts.py` to print these again. Retrieved 23 December 2026.

```
== recent: 503 months to 2026-11; share of articles averages 3.00% to 2019
  index: top [('2001-10', 512.53), ('2001-09', 498.65), ('1991-01', 379.25), ('2003-03', 358.71), ('1991-02', 339.36), ('2026-03', 330.18), ('2022-03', 318.95), ('2001-11', 306.79)] | lowest ('1997-06', 39.05)
    March 2026 330.18, rank 6; last month as high: ('2003-03', 358.71)
  threats: top [('2022-03', 403.71), ('2003-03', 362.41), ('1991-01', 360.03), ('1990-08', 353.76), ('2022-02', 320.61), ('2026-03', 319.2), ('2003-02', 296.76), ('2025-06', 288.11)] | lowest ('1997-06', 36.69)
    March 2026 319.2, rank 6; last month as high: ('2022-03', 403.71)
  acts: top [('2001-10', 854.07), ('2001-09', 841.18), ('2001-11', 509.75), ('1991-02', 490.27), ('1991-01', 479.72), ('2026-03', 450.36), ('2003-03', 429.14), ('2001-12', 381.97)] | lowest ('2020-08', 28.45)
    March 2026 450.36, rank 6; last month as high: ('2001-11', 509.75)
  latest 2026-11 {'index': 119.04, 'threats': 133.37, 'acts': 113.27, 'share_of_articles': 3.57, 'articles': 13164.0}
  yearly averages [('2026', 180.5), ('2003', 176.3), ('2001', 168.8), ('2022', 157.6), ('2002', 156.0), ('1991', 149.5)] | 2020-2026 [('2020', 77.3), ('2021', 82.1), ('2022', 157.6), ('2023', 121.7), ('2024', 134.5), ('2025', 145.6), ('2026', 180.5)]
== historical: 1523 months to 2026-11; share of articles averages 3.61% to 2019
  index: top [('1939-09', 484.19), ('1944-06', 473.22), ('1914-08', 472.3), ('1941-12', 447.51), ('1944-08', 417.79), ('1918-09', 409.23), ('1918-07', 408.35), ('1943-07', 402.74)] | lowest ('1908-09', 21.81)
    March 2026 252.1, rank 92; last month as high: ('2001-10', 303.59)
  threats: top [('1939-09', 480.02), ('1914-08', 432.6), ('1962-10', 376.59), ('1939-10', 356.36), ('1938-09', 316.11), ('1950-12', 315.17), ('1990-08', 314.06), ('1917-02', 314.02)] | lowest ('1908-09', 14.84)
    March 2026 281.94, rank 15; last month as high: ('1991-01', 285.02)
  acts: top [('1944-06', 746.15), ('1941-12', 665.72), ('1918-07', 628.42), ('1944-08', 624.89), ('1944-07', 621.93), ('1944-05', 609.53), ('1918-08', 609.12), ('1943-07', 608.98)] | lowest ('1926-01', 19.14)
    March 2026 314.01, rank 99; last month as high: ('2001-11', 317.59)
  latest 2026-11 {'index': 104.63, 'threats': 136.64, 'acts': 87.37, 'share_of_articles': 3.775, 'articles': 7789.0}
  yearly averages [('1944', 376.7), ('1943', 344.4), ('1918', 331.6), ('1942', 306.1), ('1917', 297.0), ('1915', 269.6)] | 2020-2026 [('2020', 66.2), ('2021', 58.6), ('2022', 112.9), ('2023', 99.5), ('2024', 100.7), ('2025', 115.6), ('2026', 152.9)]
historical higher than March 2026 after August 1945: [('2001-09', 289.94), ('2001-10', 303.59)]
September 1939 / March 2026: 1.92
months in a row above 100 to the latest: 28
October 1962: threats 376.59 acts 81.8 | June 1944: threats 138.13 acts 746.15
country highs since 1985: [('United States', 13.229, '2001-09'), ('Russia', 8.8012, '2022-03'), ('Ukraine', 8.7049, '2022-03'), ('Israel', 6.3911, '2026-03'), ('United Kingdom', 5.9946, '2001-09'), ('Saudi Arabia', 3.572, '1990-08')]
highs set in 2026: [('Denmark', 0.5101, '2026-01'), ('Israel', 6.3911, '2026-03'), ('Switzerland', 0.5731, '2026-06'), ('Venezuela', 1.9283, '2026-01')]
```

Checked once by hand:

- The Stata file read here and the authors' `data_gpr_export.xls` hold the same 1,523 rows and 113 columns, with no difference in any cell (23 December 2026).
- All 15 historical values in Table 2 of the paper match `data/historical.csv` to one decimal: 1914-08 472.3, 1939-09 484.2, 1950-07 242.4, 1962-10 228.1, 2001-09 289.9. The table also gives the event names used on the first chart.
- Revisions, from earlier versions in the git history of github.com/iacoviel/iacoviel.github.io (gpr_files/data_gpr_export.dta): recent index for March 2026 297.3 on 1 April 2026 (commit 68d51351fb7a), now 330.2; July 2026 152.7 on 3 August (40ade9cf4af8), now 168.7; August 117.9 on 1 September (349e28eb02e7), now 125.7; September 146.2 on 1 October (c19c420c0f8b), now 156.4. Also raised: April 230.8 to 253.4, May 184.2 to 205.2, June 173.6 to 178.0, October 150.5 to 159.2. The historical index moved by about 1 point or less.
- Start dates of the ten newspapers: online appendix, section A.2 (https://www.matteoiacoviello.com/gpr_files/GPR_APPENDIX.pdf). "Capture the U.S. perspective": https://www.matteoiacoviello.com/gpr_country.htm.
- Neither the paper nor the website labels 2022 or 2026. Russia invaded Ukraine on 24 February 2022. The United States and Israel attacked Iran on 28 February 2026 and a ceasefire began on 8 April (news reports; the ECB's Economic Bulletin 4/2026 also names the war in the Middle East as the March 2026 event). The labels say what was in the news, not what caused a value.
- 2026 has only 11 months, so no claim is made about it as a record year: it averages 180.5 against 176.3 for 2003, and a December below about 130 would put it under.
