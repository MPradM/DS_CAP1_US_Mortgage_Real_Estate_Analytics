"""Verification and manifest helpers for TableauWD_exports."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

DEFAULT_EXPECTED_EXPORTS: tuple[str, ...] = (
    "dashboards/DB1_Bad_Debt_overview.png",
    "dashboards/DB2_Debt_Mortgage_Composition.png",
    "dashboards/DB3_Rent_Burden_&_Model_Audit.png",
    "images/V8. statewise_rent_burden.png",
    "images/V9. Income_vs_Mortgage_Scatter.png",
    "images/V10. state_ols_audit_summary.png",
    "stories/Story A.png",
    "stories/Story B.png",
    "stories/Story C.png",
    "workbooks/DS_CAP1_US_Mortgage_Real_Estate_Analytics.twbx",
)


def verify_tableau_exports(
    exports_dir: str | Path,
    expected_files: Iterable[str] = DEFAULT_EXPECTED_EXPORTS,
) -> dict[str, list[str]]:
    """Check which expected Tableau export files exist under outputs/TableauWD_exports."""
    base = Path(exports_dir)
    present: list[str] = []
    missing: list[str] = []

    for rel_path in expected_files:
        if (base / rel_path).exists():
            present.append(rel_path)
        else:
            missing.append(rel_path)

    return {"present": present, "missing": missing}


def write_export_manifest(
    exports_dir: str | Path,
    manifest_path: str | Path,
    workbook_name: str = "DS_CAP1_US_Mortgage_Real_Estate_Analytics.twbx",
    story_name: str = "US_Mortgage_RealEstate_Overview",
) -> Path:
    """Write a recursive inventory JSON of files under TableauWD_exports."""
    base = Path(exports_dir)
    files = (
        sorted(p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_file())
        if base.exists()
        else []
    )
    payload = {
        "workbook": workbook_name,
        "story": story_name,
        "exports_dir": str(base),
        "file_count": len(files),
        "files": files,
    }
    out = Path(manifest_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return out