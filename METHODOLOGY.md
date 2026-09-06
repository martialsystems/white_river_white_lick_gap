# Methodology: White Lick plus the Centerton stack

Question: Does lagged White Lick 00060 plus Nora + Fall Creek + Eagle beat that stack at Centerton on the same WY2019 to 2020 split?

The fixture is not the result. Live science is `5c7607f`. Holdout: White Lick plus the stack 1,447 RMSE / 700 MAE versus stack 1,607 / 823 versus persistence 1,795 / 810.

Control is Nora + Fall Creek + Eagle lag-1 OLS at Centerton and must match `8e4fdca` on this matrix: 1,607 RMSE / 823 MAE. Persistence is Centerton lag-1 00060 (1,795 / 810). NWM Centerton 2,414 (`fa2e315`) is cited, not recomputed. This repo does not download NWM.

Features are lag-1 USGS daily mean 00060 at Nora (03351000), Fall Creek at Millersville (03352500), Eagle Creek at Indianapolis (03353500), and WHITE LICK CREEK AT MOORESVILLE, IN (03353800). Label is WHITE RIVER NEAR CENTERTON, IN (03354000). Indianapolis is not a feature. 03353670 Brownsburg is complete on the window and unused. Little Eagle 03353600 and Eagle below-reservoir 03353451 are not White Lick. Empty or late 03353800 00060 stops. No alternate.

OLS weight on White Lick is not a pour. RMSE yes with MAE worse is not a closed reach.

## Layers

| Layer | Role | Source |
|-------|------|--------|
| Feature | lag-1 00060 | NWIS 03351000 Nora |
| Feature | lag-1 00060 | NWIS 03352500 FALL CREEK AT MILLERSVILLE, IN |
| Feature | lag-1 00060 | NWIS 03353500 EAGLE CREEK AT INDIANAPOLIS, IN |
| Feature | lag-1 00060 | NWIS 03353800 WHITE LICK CREEK AT MOORESVILLE, IN |
| Label | 00060 | NWIS 03354000 Centerton |
| Split | same as Eagle / Fall Creek / Anderson-Nora / NWM-error | Train through 2018-09-30, hold out 2018-10-01 to 2020-12-31 |

Lag locked at 1 calendar day. Train-only OLS. No 2026 overlay.

## Figures

1. Holdout hydrograph at Centerton: observed 00060, target lag 1 d, Nora+Fall Creek+Eagle, plus White Lick. cfs.
2. Scatter of stack OLS contribution versus White Lick OLS contribution.

## Claims

Allowed: lagged White Lick 00060 plus Nora, Fall Creek, and Eagle versus that stack at Centerton; 03353800 as the official White Lick site; citing Eagle and NWM RMSEs; RMSE yes with MAE worse.

Banned: P as a forecast; HAND as a FIRM; lag-scatter as inundation; inverting Q to feet; a third figure; restamping Eagle, Fall Creek, or NWM-error; calling 03353600 or 03353451 White Lick; swapping Brownsburg for Mooresville; inventing a tributary when 00060 is empty or late; treating MAE-worse as a closed reach.
