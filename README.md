# White River White Lick vs the Centerton stack

Does lagged White Lick 00060 plus Nora + Fall Creek + Eagle beat that stack at Centerton on the same WY2019 to 2020 split?

Yes on RMSE and MAE. Adding White Lick drops holdout RMSE from 1,607 to 1,447 and MAE from 823 to 700. Persistence at Centerton is 1,795 / 810. NWM v2.1 is 2,414 (`fa2e315`). The control stack matches [Eagle Creek gap](https://github.com/martialsystems/white_river_eagle_creek_gap) `8e4fdca` on this matrix. Science lock: `5c7607f`. The fixture is not the result.

OLS White Lick weight 3.04. Eagle weight goes to -0.35 when White Lick is in the fit. That is collinear OLS, not a pour and not a closed reach. Other laterals below Indianapolis stay unasked. Fall Creek (`962d503`), Eagle vs persistence (`ea1c0e1`), Anderson-Nora (`58859be`) stay frozen.

White Lick site: **03353800** WHITE LICK CREEK AT MOORESVILLE, IN. Mouth-ward gage into the Centerton reach. **03353670** WHITE LICK CREEK NEAR BROWNSBURG, IN is also complete on 2016-10-01 to 2020-12-31. It is documented. It is not the feature. Empty or late Mooresville 00060 stops. No Brownsburg swap. Indianapolis 03353000 is not in X. Little Eagle 03353600 and Eagle below-reservoir 03353451 are not White Lick.

| USGS site | Official name | Role |
|-----------|---------------|------|
| 03351000 | WHITE RIVER NEAR NORA, IN | Feature: daily mean **00060**, lag 1 calendar day |
| 03352500 | FALL CREEK AT MILLERSVILLE, IN | Feature: daily mean **00060**, lag 1 calendar day |
| 03353500 | EAGLE CREEK AT INDIANAPOLIS, IN | Feature: daily mean **00060**, lag 1 calendar day |
| 03353800 | WHITE LICK CREEK AT MOORESVILLE, IN | Feature: daily mean **00060**, lag 1 calendar day |
| 03354000 | WHITE RIVER NEAR CENTERTON, IN | Label. Persistence bar is this gage lag 1 d. |

Lag is 1 calendar day. Train-only OLS. Holdout 2018-10-01 to 2020-12-31. cfs, not feet. This tree does not read `p_sfha` and does not paint HAND.

![Figure 1. Holdout hydrograph at Centerton](logs/nora_live/hydrograph.png)

Figure 1. Centerton 00060, Centerton lag 1 d, Nora+Fall Creek+Eagle, plus White Lick. cfs. 1,447 beats 1,607 and 1,795 on RMSE. 700 beats 823 and 810 on MAE.

![Figure 2. Stack vs White Lick contributions](logs/nora_live/contributions.png)

Figure 2. Holdout OLS contributions at Centerton: Nora plus Fall Creek plus Eagle versus White Lick. Weights 0.94, 0.61, -0.35, 3.04. Not a routing mass balance.

## Stage 0

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src:. python3 scripts/run_fixture.py logs/stage0_fixture
.venv/bin/python -m pytest tests -q
PYTHONPATH=src:. python3 scripts/run_live.py logs/nora_live
```

## Live skill (holdout 2018-10-01 to 2020-12-31)

| Predictor of Centerton 00060 on day t | RMSE (cfs) | MAE (cfs) |
|---------------------------------------|-----------:|----------:|
| 0.94 * Nora + 0.61 * Fall Creek - 0.35 * Eagle + 3.04 * White Lick + 730 | 1,447 | 700 |
| Nora + Fall Creek + Eagle (control, matches 8e4fdca) | 1,607 | 823 |
| Centerton 00060 lag 1 calendar day | 1,795 | 810 |
| NWM v2.1 at Centerton (cited fa2e315) | 2,414 | n/a |

Two figures max. Empty or late White Lick 00060 stops (`run_live.py` exit 2).

| File | Role |
|------|------|
| [METHODOLOGY.md](METHODOLOGY.md) | Locked contract |
| [AGENTS.md](AGENTS.md) | Agent rules |
| [CHECKLIST.md](CHECKLIST.md) | Operator list |
| `src/wlkgap/` | NWIS 00060, lag-1 OLS, skill, figures |
| `wlkgapforge/` | GraphForge pin |

[Eagle Creek gap](https://github.com/martialsystems/white_river_eagle_creek_gap) [Eagle vs persistence](https://github.com/martialsystems/white_river_eagle_persistence) [Fall Creek gap](https://github.com/martialsystems/white_river_fall_creek_gap) [NWM v2.1 vs yesterday](https://github.com/martialsystems/white_river_nwm_error) [White River Q](https://gist.github.com/martialsystems/1104e5e47b8a04006ec694d289d43639)

Research index: https://gist.github.com/martialsystems/66b896b0a4a0b8cba2b478aef64312f3
