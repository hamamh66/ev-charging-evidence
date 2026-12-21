# Electric vehicle charging and the energy transition — interim systematic review replication package

H. Hamam · Version 1.0.0 · MIT · Review snapshot of 21 December 2026

Reproducible checks for an interim review of renewable integration, grid flexibility and equitable access. Includes aggregate screening counts, a provisional map of 131 reports and within-study numerical comparisons. No pooled effect is estimated.

## What the numbers mean

Of 883 screened records, 747 were referred for full-text assessment. Of these, 135 were assessed locally, 452 had platform listings with access still unverified and 160 lacked a retrieved report. The local decisions retained 131 and excluded four, including one provisional exclusion. The counts describe reports and may include multiple reports about one study.

## Reproduction

Run `python3 replicate.py` with Python 3.9 or later and assertions enabled. No network connection or external libraries are needed. Alternatively, run all cells of `Hamam_EV_Charging_v1.ipynb` in a Python 3 kernel. The notebook embeds the same data and can be used independently.

## Data guide

- **flow.json** contains aggregate counts. Rows and columns of the paired matrix represent the first and second assessments, respectively, each ordered include then exclude. Agreement is calculated before adjudication.
- **Evidence131.csv** links report IDs to indexed DOIs, years, file checks, topics, designs, page counts and evidence use. A DOI match establishes file identity only. Thirteen versions remain to be checked. “Hold claim” withholds a particular finding from synthesis.
- **Contrasts.csv** contains 29 within-report comparisons. Read the reference, unit and boundary together. Differences between percentages are percentage points. A tabulated contrast can be checked arithmetically even if its interpretation remains on hold.
- **EV009.csv** compares four strategies within each day and fleet combination against strategy 1. **Grid.csv** rescales EV-031 savings from incremental to total investment using 88.4 / 188.4.
- **Swap.csv** compares EV-206 printed savings with ratios of displayed means. Rounding and averaging procedures can affect agreement. A discrepancy alone does not establish a reporting error.

The checks reproduce calculations from supplied inputs. Independent assessment of extraction accuracy requires consulting the primary reports via their DOI links. No article PDFs, individual reviewer votes or correspondence are distributed. The MIT license covers original contributions. Source publications retain their own rights.
