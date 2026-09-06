# Copyright (c) 2026 Martial Systems LLC

import json
from pathlib import Path

from wlkgap.config import (
    BROWNSBURG_ID,
    CENTERTON_ID,
    EAGLE_CREEK_ID,
    EAGLE_STACK_RMSE_CFS,
    FALL_CREEK_ID,
    INDY_ID,
    LITTLE_EAGLE_ID,
    NORA_ID,
    NWM_CENTERTON_PERS_RMSE_CFS,
    WHITE_LICK_ID,
)
from wlkgap.errors import LeakError
from wlkgap.fixture import build_fixture
from wlkgap.models import assert_features_clean, fit_pack

LIVE_REPORT = Path(__file__).resolve().parents[1] / "logs" / "nora_live" / "stage_c_report.json"


def test_fixture_white_lick_beats_stack() -> None:
    fit = fit_pack(build_fixture())
    assert fit["lag_days"] == 1
    assert fit["lag1_locked"] is True
    assert fit["predictor_sites"] == [NORA_ID, FALL_CREEK_ID, EAGLE_CREEK_ID, WHITE_LICK_ID]
    assert INDY_ID not in fit["predictor_sites"]
    assert CENTERTON_ID not in fit["predictor_sites"]
    assert LITTLE_EAGLE_ID not in fit["predictor_sites"]
    assert BROWNSBURG_ID not in fit["predictor_sites"]
    assert_features_clean(fit)
    skill = fit["skill"]
    assert skill["nora_fc_eagle_wl"]["rmse_cfs"] < skill["nora_fc_eagle"]["rmse_cfs"]
    assert skill["nora_fc_eagle_wl"]["coef_white_lick"] > 0.3
    assert skill["nwm_cited"]["source"] == "fa2e315"
    dirty = dict(fit)
    dirty["predictor_sites"] = [NORA_ID, FALL_CREEK_ID, EAGLE_CREEK_ID, WHITE_LICK_ID, INDY_ID]
    try:
        assert_features_clean(dirty)
        raise AssertionError("expected leak")
    except LeakError:
        pass
    dirty2 = dict(fit)
    dirty2["predictor_sites"] = [NORA_ID, FALL_CREEK_ID, EAGLE_CREEK_ID, BROWNSBURG_ID]
    try:
        assert_features_clean(dirty2)
        raise AssertionError("expected brownsburg leak")
    except LeakError:
        pass


def test_live_three_feature_matches_eagle_citation() -> None:
    if not LIVE_REPORT.is_file():
        return
    report = json.loads(LIVE_REPORT.read_text(encoding="utf-8"))
    three = report["skill"]["nora_fc_eagle"]["rmse_cfs"]
    pers = report["skill"]["persistence_target"]["rmse_cfs"]
    four = report["skill"]["nora_fc_eagle_wl"]["rmse_cfs"]
    assert abs(three - EAGLE_STACK_RMSE_CFS) < 0.05
    assert abs(pers - NWM_CENTERTON_PERS_RMSE_CFS) < 0.05
    assert report["nwm_citation"] == "fa2e315"
    assert report["eagle_gap_citation"] == "8e4fdca"
    assert report["predictor_sites"] == [NORA_ID, FALL_CREEK_ID, EAGLE_CREEK_ID, WHITE_LICK_ID]
    assert four != three
