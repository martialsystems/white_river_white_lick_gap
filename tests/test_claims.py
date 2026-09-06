# Copyright (c) 2026 Martial Systems LLC

from wlkgap.claims import scan_text
from wlkgap.config import QUESTION


def test_question_and_bans() -> None:
    assert scan_text(QUESTION) == []
    assert "lag_wet" in scan_text("lag-scatter is a wet mask")
    assert "nwm_repull" in scan_text("re-pulling NWM")
    assert "little_as_wl" in scan_text("03353600 is White Lick")
    assert "below_res_as_wl" in scan_text("03353451 is White Lick")
    assert "brownsburg_swap" in scan_text("03353670 is the White Lick feature")
    assert "centerton_closed" in scan_text("White Lick explains Centerton")
    assert "feet_invert" in scan_text("inverting Nora Q to feet")
