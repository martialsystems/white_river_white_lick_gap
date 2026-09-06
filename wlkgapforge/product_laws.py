# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from typing import Any


def laws() -> list[dict[str, Any]]:
    from wlkgapforge.graphs.claim_bans import build_graph as claim_bans
    from wlkgapforge.graphs.fetch_nwis import build_graph as fetch_nwis
    from wlkgapforge.graphs.no_p_sfha import build_graph as no_p_sfha
    from wlkgapforge.graphs.temporal_split import build_graph as temporal_split

    return [
        {
            "id": "wlkgap.no_p_sfha",
            "build": no_p_sfha,
            "state": {"p_sfha_feature": False, "p_sfha_label": False, "p_sfha_figure": False},
            "allow_decisions": ["allow"],
        },
        {
            "id": "wlkgap.temporal_split",
            "build": temporal_split,
            "state": {"temporal_ok": True, "lag1_locked": True, "indy_predictor": False, "invented_tributary": False},
            "allow_decisions": ["allow"],
        },
        {
            "id": "wlkgap.fetch_nwis",
            "build": fetch_nwis,
            "state": {
                "nwis_ok": True,
                "white_lick_ok": True,
                "white_lick_on_time": True,
                "nwm_repull": False,
                "invented_tributary": False,
            },
            "allow_decisions": ["allow"],
        },
        {
            "id": "wlkgap.claim_bans",
            "build": claim_bans,
            "state": {
                "lag_as_wet_mask": False,
                "flood_warning": False,
                "feet_invert": False,
                "closed_reach": False,
                "n_figures": 2,
            },
            "allow_decisions": ["allow"],
        },
    ]
