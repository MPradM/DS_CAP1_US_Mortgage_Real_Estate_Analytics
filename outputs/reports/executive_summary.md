# Executive Summary — US Mortgage & Real Estate Analytics (`DS_CAP1`)

## Headline Takeaway
Across the modeled census-tract dataset (`27,161` raw training tracts; `442` missing-target rows excluded; `26,719` target-modeled tracts; `26,690` complete-case OLS fits after dropping `29` predictor-NA rows), mortgage obligations track household and family income closely nationally—yet **bad-debt concentration, rent burden, and OLS model fit vary sharply by state**. Pairing tract-level Tableau views (`DB1`–`DB3` and the `US_Mortgage_RealEstate_Overview` story) with a full-rank regression audit prevents over-interpreting national averages in large, heterogeneous markets.

## Pipeline & Model Lineage
- **Data & feature lineage:** Versioned CSV artifacts from Notebooks 1–5 (`data/interim/`, `data/processed/`, `outputs/tables/`) serve as the single source of truth for Tableau exports in `outputs/TableauWD_exports/`.
- **National OLS progression (Notebook 5):**
  - Full-rank base and debt-composition OLS specs removed exact linear identities (`good_debt = debt - bad_debt` and derived income identities) to eliminate `SingularMatrixWarning` rank deficiency.
  - National fit progressed from `R² = 0.7770` (`RMSE = 293.9030`, `AIC = 379132.8112`) in base/composition runs to `R² = 0.7806` (`RMSE = 291.5649`) with Notebook 4 factors, and `R² = 0.7829` (`RMSE = 290.0227`, `AIC = 378431.3585`) under `p01–p99` clipping.
- **State-level OLS audit (`05_state_ols_summary.csv`):** Modeled `52` jurisdictions (`FIPS`-mapped via `fips_state_lookup.csv` on `Stateid`), surfaced in `V10. state_ols_audit_summary` and `DB3`.
- **Test-split audit (`05_test_target_audit.csv`):** `test_processed.csv` contains `11,677` rows with `245` missing targets (`deployment_RE.xlsx` not provided).

## Dashboard Synthesis (`DB1` → `DB2` → `DB3`)
- **`DB1_Bad_Debt_Overview`:** Maps state-level `AVG(Bad Debt)` (`0.0134`–`0.1670` in the verified state audit) alongside Top 15 and Bottom 15 rankings.
- **`DB2_Debt_Mortgage_Comparison`:** Contrasts good vs. bad debt composition (`$` and `%` share) with the audit KPI summary table.
- **`DB3_Rent_Burden_&_Model_Audit`:** Combines `V8` (FIPS-mapped rent burden summary), `V9` (dual-panel `Hi Mean` and `Family Mean` vs. `Hc Mortgage Mean` scatter colored by `AVG(Bad Debt)`, `442` nulls excluded), and `V10` (state OLS audit table).

## Mandatory Guardrails & Limitations
1. **No `Rent Mean` as landlord income:** Unpaired tenancies, cash/unmortgaged landlords, and omitted expenses (taxes, insurance, vacancy, maintenance) distort owner-income proxies.
2. **Factorability caveat:** Notebook 4 carried a `KMO = 0.4210` (`scipy_fallback`) caveat and heavy tail sensitivity; treat factor loadings as diagnostic rather than causal.
3. **Deployment gap:** Missing targets in `test_processed.csv` (`245` of `11,677`) preclude unadjusted scoring claims without `deployment_RE.xlsx`.

## Next Recommended Actions
- Archive the finalized workbook (`DS_CAP1_US_Mortgage_Real_Estate_Analytics.twbx`) and `SOURCE_SNAPSHOT.txt` run metadata alongside `outputs/TableauWD_exports/`.
- Keep `src/` modular and reproducible so any future refresh re-runs Notebooks 1–5 and re-exports `outputs/tables/` before touching Tableau.