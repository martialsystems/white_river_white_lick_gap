# Agent notes: white_river_white_lick_gap

Public GitHub. MITNC-1.0. Question: Does lagged White Lick 00060 plus Nora + Fall Creek + Eagle beat that stack at Centerton on the same WY2019 to 2020 split?

Science lock: `5c7607f`. Live: 1,447 / 700 vs stack 1,607 / 823 vs persistence 1,795 / 810. Control matches `8e4fdca`. OLS White Lick 3.04; Eagle weight -0.35. Not a pour.

Site: 03353800 WHITE LICK CREEK AT MOORESVILLE, IN. 03353670 Brownsburg is complete and unused. Empty or late Mooresville 00060 stops. No Brownsburg swap. No invented tributary.

Do not restamp Eagle gap (`8e4fdca`), Eagle persistence (`ea1c0e1`), Fall Creek (`962d503`), NWM-error (`fa2e315`), or Anderson-Nora (`58859be`). Cite their RMSEs. Do not download NWM. Do not paint HAND. Do not read `p_sfha`. Do not invert Q to feet. Indianapolis is not in X. Little Eagle 03353600 and 03353451 are not White Lick. Hydrology gist only. The fixture is not the result.

`wlkgapforge/` GraphForge pin: no `p_sfha`, lag-1 locked, White Lick 00060 fetch-or-stop (empty or late), no invented tributary, no NWM download. Verify-before-done is the finish gate.

## Verify

`python3 ~/agent_laws_verify_before_done/vbd_gate.py check --app-root . --claim-done`
