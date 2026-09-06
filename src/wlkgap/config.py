# Copyright (c) 2026 Martial Systems LLC
"""White Lick vs the Nora+Fall Creek+Eagle stack at Centerton. Does not read p_sfha. Does not download NWM."""

from __future__ import annotations

from datetime import date

QUESTION = (
    "Does lagged White Lick 00060 plus Nora + Fall Creek + Eagle beat that stack "
    "at Centerton on the same WY2019 to 2020 split?"
)

NORA_ID = "03351000"
NORA_NAME = "WHITE RIVER NEAR NORA, IN"
FALL_CREEK_ID = "03352500"
FALL_CREEK_NAME = "FALL CREEK AT MILLERSVILLE, IN"
EAGLE_CREEK_ID = "03353500"
EAGLE_CREEK_NAME = "EAGLE CREEK AT INDIANAPOLIS, IN"
WHITE_LICK_ID = "03353800"
WHITE_LICK_NAME = "WHITE LICK CREEK AT MOORESVILLE, IN"
CENTERTON_ID = "03354000"
CENTERTON_NAME = "WHITE RIVER NEAR CENTERTON, IN"
# Not features.
INDY_ID = "03353000"
LITTLE_EAGLE_ID = "03353600"
ZIONSVILLE_ID = "03353200"
BELOW_RESERVOIR_ID = "03353451"
BROWNSBURG_ID = "03353670"
BROWNSBURG_NAME = "WHITE LICK CREEK NEAR BROWNSBURG, IN"

LAG_DAYS = 1
MAX_FIGURES = 2
LIVE_START = date(2016, 10, 1)
LIVE_END = date(2020, 12, 31)
TRAIN_END = date(2018, 9, 30)
HOLDOUT_START = date(2018, 10, 1)

# Cited, not recomputed.
ANDERSON_NORA_CITATION = "58859be"
EAGLE_GAP_CITATION = "8e4fdca"
EAGLE_PERS_CITATION = "ea1c0e1"
FALL_CREEK_CITATION = "962d503"
NWM_CITATION = "fa2e315"
LOCKED_LIVE_COMMIT = "5c7607f"
EAGLE_STACK_RMSE_CFS = 1607.310143497027
EAGLE_STACK_MAE_CFS = 822.939471722204
NWM_CENTERTON_RMSE_CFS = 2414.32
NWM_CENTERTON_PERS_RMSE_CFS = 1794.5698760698078

USER_AGENT = "MartialSystemsResearch/white_river_white_lick_gap"
NWIS_DV_URL = (
    "https://waterservices.usgs.gov/nwis/dv/?format=json&sites={site}"
    "&startDT={start}&endDT={end}&parameterCd=00060&siteStatus=all"
)
