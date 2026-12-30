# DS_CAP1: U.S. Mortgage & Real Estate Analytics

End-to-end capstone combining Python feature/regression pipelines (Notebooks 1–5) with Tableau Public dashboards (`DB1`–`DB3`) and a guided story (`US_Mortgage_RealEstate_Overview`).

## Repository Structure
- `notebooks/` — Notebooks 1–5 (audit, debt/mortgage features, demographics/rent burden, factor analysis, national & state OLS).
- `src/` — Reusable Python helpers (`io_utils.py`, `features.py`, `modeling.py`, `export_tableau.py`).
- `data/` — `raw/`, `interim/`, `processed/` (including `fips_state_lookup.csv`), and `TableauWD_imports/`.
- `outputs/` — `tables/`, `figures/`, `reports/executive_summary.md`, and `TableauWD_exports/`.
- `models/` — Saved regression/handoff artifacts.

## Key Artifacts & Findings
- **National OLS (`05_national_ols_summary.csv`):** Full-rank specification removes exact debt/income identities; `p01–p99` clipping improves fit to `R² = 0.7829` (`RMSE = 290.0227`).
- **State OLS Audit (`05_state_ols_summary.csv`):** `52` jurisdictions mapped via FIPS (`fips_state_lookup.csv`) and surfaced in `V10. state_ols_audit_summary` and `DB3`.
- **Tableau Deliverables (`outputs/TableauWD_exports/`):** Finalized exports for `V8`, `V9`, `V10`, `DB3_Rent_Burden_&_Model_Audit_2.jpg`, and story points for `US_Mortgage_RealEstate_Overview`.

## Guardrails
- `Rent Mean` is excluded as an owner-income proxy due to unpaired tenancies, cash/unmortgaged landlords, and unmodeled operating expenses.
- `test_processed.csv` (`11,677` rows) has `245` missing targets (`deployment_RE.xlsx` not provided).
- Notebook 4 factorability carried a `KMO = 0.4210` (`scipy_fallback`) caveat; interpret factor outputs diagnostically.

## TableauWD_exports
- Watch out for the ('outputs\TableauWD_exports') for Tableau Deliverables. Please Note: Some data information inside stories images may get clipped affected due to scrolling screenshot feature bug. 
- Please contact the author for comprehensive legibility of information, or thorough presentation to gain clarity about the deliverables.

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

## Author:
Pradipta M. (MPradM)# DS_CAP1: U.S. Mortgage & Real Estate Analytics

End-to-end capstone combining Python feature/regression pipelines (Notebooks 1–5) with Tableau Public dashboards (`DB1`–`DB3`) and a guided story (`US_Mortgage_RealEstate_Overview`).

## Repository Structure
- `notebooks/` — Notebooks 1–5 (audit, debt/mortgage features, demographics/rent burden, factor analysis, national & state OLS).
- `src/` — Reusable Python helpers (`io_utils.py`, `features.py`, `modeling.py`, `export_tableau.py`).
- `data/` — `raw/`, `interim/`, `processed/` (including `fips_state_lookup.csv`), and `TableauWD_imports/`.
- `outputs/` — `tables/`, `figures/`, `reports/executive_summary.md`, and `TableauWD_exports/`.
- `models/` — Saved regression/handoff artifacts.

## Key Artifacts & Findings
- **National OLS (`05_national_ols_summary.csv`):** Full-rank specification removes exact debt/income identities; `p01–p99` clipping improves fit to `R² = 0.7829` (`RMSE = 290.0227`).
- **State OLS Audit (`05_state_ols_summary.csv`):** `52` jurisdictions mapped via FIPS (`fips_state_lookup.csv`) and surfaced in `V10. state_ols_audit_summary` and `DB3`.
- **Tableau Deliverables (`outputs/TableauWD_exports/`):** Organized into `dashboards/`, `images/` (`V8. statewise_rent_burden.png`, `V9. Income_vs_Mortgage_Scatter.png`, `V10. state_ols_audit_summary.png`), `stories/` (`Story A.png`–`Story C.png`), and `workbooks/` (`DS_CAP1_US_Mortgage_Real_Estate_Analytics.twbx`).

## Guardrails
- `Rent Mean` is excluded as an owner-income proxy due to unpaired tenancies, cash/unmortgaged landlords, and unmodeled operating expenses.
- `test_processed.csv` (`11,677` rows) has `245` missing targets (`deployment_RE.xlsx` not provided).
- Notebook 4 factorability carried a `KMO = 0.4210` (`scipy_fallback`) caveat; interpret factor outputs diagnostically.

## TableauWD_exports Notes
- Static story captures (`stories/Story A.png`–`Story C.png`) can clip long tables or secondary scrollbars compared to the interactive Tableau Public workbook.
- For full interactivity and drill-downs, open `workbooks/DS_CAP1_US_Mortgage_Real_Estate_Analytics.twbx` or check the workbook link in the project notes.

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
```
## Author
Pradipta M. (MPradM.)