# Operator checklist

1. Live science is `5c7607f`. RMSE 1,447 vs 1,607 vs 1,795. MAE 700 vs 823 vs 810. Control matches `8e4fdca`. Do not re-fit.
2. White Lick site is 03353800 WHITE LICK CREEK AT MOORESVILLE, IN. Brownsburg 03353670 is documented and unused.
3. Lag is 1 calendar day. Train-only OLS. Same holdout as Eagle / Fall Creek / NWM-error.
4. Control is Nora+Fall Creek+Eagle and must match `8e4fdca` (1,607 / 823). Cite NWM 2,414. Do not download NWM.
5. Two figures: Centerton hydrograph; stack vs White Lick contributions. Weight is OLS, not a pour. cfs, not feet. No 2026.
6. Hydrology gist only. Gists stay unwired until live JSON exists.
7. Empty or late White Lick 00060 stops. Do not invent a tributary. Do not swap Brownsburg.
8. RMSE and MAE both columns. The fixture is not the result.
