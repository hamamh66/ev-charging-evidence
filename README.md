# Flexible electric vehicle charging: replication package

H. Hamam · Version 2.0.0 · MIT · Evidence snapshot of 22 December 2026

Data and code for the numerical comparisons in a critical review of flexible electric vehicle charging. The review asks how a reported benefit changes with the reference case, the accounting boundary and the service delivered to drivers.

## Contents

| File | Content |
|---|---|
| `Referrals.csv` | 747 reports referred for full-text assessment, with DOI, screening result, assessment group, status and use |
| `EV009.csv` | Bills and emissions for four charging schedules in six fleet scenarios (Li et al. 2023, doi:10.1016/j.scs.2023.104708, Tables 6 and 7) |
| `Grid.csv` | Reinforcement savings on the added cost and on the total cost (Heider et al. 2025, doi:10.1109/tia.2025.3532914) |
| `Swap.csv` | Reported savings and savings recomputed from printed means (Zhou et al. 2025, doi:10.1109/iecon58223.2025.11221029) |
| `replicate.py` | Recomputes the results below |
| `Hamam_EV_Charging_v2.ipynb` | The same checks as a notebook |

## Run

`python3 replicate.py`, with Python 3.9 or later. No other library or network connection is needed. For the notebook, keep the CSV files in the same folder.

## What the script recomputes

- Report counts by status, use and source
- Emissions valuations at which the preferred charging schedule changes, and the extra cost that would reverse the choice
- Grid savings expressed on the added cost and on the total budget
- Differences between averaged savings and savings from averaged levels
- Bounds on the share of charging requests that meet access, time and grid conditions together

## Reading the data

Of 883 screened records, 747 were referred. At the snapshot date 160 reports were retained, 45 excluded and one was unresolved. The other 541 had no final eligibility decision, so the set is not exhaustive and no pooled effect is estimated.

Language models completed many of the screening assessments. An author recorded the final decisions. The agreement between assessments should not be read as agreement between human reviewers.

The script reproduces calculations from the supplied inputs. Checking the extraction itself requires the primary reports. No article PDFs or individual assessment forms are distributed. The MIT licence covers the original contributions here, and the source publications keep their own rights.

## Changes from version 1.0.0

The register now covers all 747 referrals and reflects the outcome audit, which replaced the earlier map of 131 reports. The switching values, cost margins and feasibility bounds are new. Version 1.0.0 remains available under its tag.
