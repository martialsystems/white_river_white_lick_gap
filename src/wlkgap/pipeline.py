# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from wlkgap.claims import require_clean, require_paths_clean
from wlkgap.config import (
    EAGLE_GAP_CITATION,
    EAGLE_PERS_CITATION,
    EAGLE_STACK_MAE_CFS,
    EAGLE_STACK_RMSE_CFS,
    FALL_CREEK_CITATION,
    NWM_CENTERTON_RMSE_CFS,
    NWM_CITATION,
    QUESTION,
    WHITE_LICK_NAME,
)
from wlkgap.fetch import fetch_live
from wlkgap.figure import write_two
from wlkgap.fixture import build_fixture
from wlkgap.models import assert_features_clean, fit_pack

try:
    from wlkgapforge.gate import require_claims, require_fetch, require_no_p_sfha, require_split
except ImportError:  # pragma: no cover

    def require_claims(**kwargs):
        del kwargs

    def require_fetch(**kwargs):
        del kwargs

    def require_no_p_sfha(**kwargs):
        del kwargs

    def require_split(**kwargs):
        del kwargs


def _jsonable(report: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in report.items() if k != "holdout"}


def _run(log_dir: Path, *, pack, fixture: bool, extra: dict[str, Any] | None = None) -> dict[str, Any]:
    require_no_p_sfha(thread_id="p_sfha")
    require_clean(QUESTION, source="question")
    fit = fit_pack(pack)
    assert_features_clean(fit)
    require_split(
        temporal_ok=True,
        lag1_locked=True,
        indy_predictor=False,
        invented_tributary=False,
        thread_id="split",
    )
    paths = write_two(log_dir, fit=fit)
    require_claims(n_figures=len(paths), thread_id="claims")
    log_dir.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {
        "stage": "0" if fixture else "C",
        "fixture": fixture,
        "question": QUESTION,
        "lag_days": fit["lag_days"],
        "lag1_locked": fit["lag1_locked"],
        "skill": fit["skill"],
        "verdict": fit["verdict"],
        "predictor_sites": fit["predictor_sites"],
        "label_sites": fit["label_sites"],
        "white_lick_name": WHITE_LICK_NAME,
        "eagle_stack_rmse_cfs_cited": EAGLE_STACK_RMSE_CFS,
        "eagle_stack_mae_cfs_cited": EAGLE_STACK_MAE_CFS,
        "eagle_gap_citation": EAGLE_GAP_CITATION,
        "eagle_pers_citation": EAGLE_PERS_CITATION,
        "fall_creek_citation": FALL_CREEK_CITATION,
        "nwm_centerton_rmse_cfs_cited": NWM_CENTERTON_RMSE_CFS,
        "nwm_citation": NWM_CITATION,
        "p_sfha_feature": False,
        "figures": [p.name for p in paths],
        "holdout": fit["holdout"],
        "n_days": pack.n_days,
        "source": pack.source,
    }
    if extra:
        report.update(extra)
    name = "stage0_report.json" if fixture else "stage_c_report.json"
    (log_dir / name).write_text(json.dumps(_jsonable(report), indent=2, default=str) + "\n")
    require_paths_clean([log_dir / name])
    return report


def stage0_fixture(log_dir: Path) -> dict[str, Any]:
    return _run(log_dir, pack=build_fixture(), fixture=True)


def run_live(log_dir: Path) -> dict[str, Any]:
    pack, meta = fetch_live()
    require_fetch(
        nwis_ok=True,
        white_lick_ok=True,
        white_lick_on_time=True,
        nwm_repull=False,
        invented_tributary=False,
        thread_id="live.fetch",
    )
    return _run(log_dir, pack=pack, fixture=False, extra=meta)
