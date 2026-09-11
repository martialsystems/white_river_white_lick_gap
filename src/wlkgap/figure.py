# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

from wlkgap.claims import require_clean
from wlkgap.config import MAX_FIGURES
from wlkgap.errors import FigureCapError


def _cap(n: int) -> None:
    if n > MAX_FIGURES:
        raise FigureCapError(f"this tree stops at {MAX_FIGURES} figures")


def write_hydrograph(dest: Path, *, fit: dict[str, Any], title: str, subtitle: str) -> Path:
    require_clean(title, source="fig1_title")
    require_clean(subtitle, source="fig1_sub")
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.dates as mdates
    import matplotlib.pyplot as plt

    ho = fit["holdout"]
    dates = [datetime.strptime(str(x)[:10], "%Y-%m-%d") for x in ho["dates"]]
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.plot(dates, ho["centerton_cfs"], color="#222222", lw=1.4, label="Centerton 00060")
    ax.plot(
        dates,
        ho["persistence_cfs"],
        color="#7a7a7a",
        lw=1.0,
        ls="--",
        label="Centerton 00060 lag 1 d",
    )
    ax.plot(
        dates,
        ho["nora_fc_eagle_cfs"],
        color="#b36b00",
        lw=1.1,
        label="Nora + Fall Creek + Eagle Creek",
    )
    ax.plot(
        dates,
        ho["nora_fc_eagle_wl_cfs"],
        color="#1b6ca8",
        lw=1.2,
        label="stack + White Lick",
    )
    ax.set_ylabel("USGS daily mean 00060 (cfs)")
    ax.set_title(title, fontsize=10)
    ax.legend(loc="upper left", fontsize=7, frameon=False)
    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    fig.text(0.5, 0.02, subtitle, ha="center", fontsize=8)
    fig.subplots_adjust(bottom=0.16, top=0.88, left=0.12, right=0.98)
    dest.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(dest, dpi=130)
    plt.close(fig)
    return dest


def write_contributions(dest: Path, *, fit: dict[str, Any], title: str, subtitle: str) -> Path:
    require_clean(title, source="fig2_title")
    require_clean(subtitle, source="fig2_sub")
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    sk = fit["skill"]
    labels = ["yesterday", "Nora+FC+Eagle", "plus White Lick", "NWM cited"]
    rmse = [
        float(sk["persistence_target"]["rmse_cfs"]),
        float(sk["nora_fc_eagle"]["rmse_cfs"]),
        float(sk["nora_fc_eagle_wl"]["rmse_cfs"]),
        float(sk["nwm_cited"]["rmse_cfs"]),
    ]
    mae = [
        float(sk["persistence_target"]["mae_cfs"]),
        float(sk["nora_fc_eagle"]["mae_cfs"]),
        float(sk["nora_fc_eagle_wl"]["mae_cfs"]),
        float("nan"),
    ]
    x = np.arange(len(labels), dtype=float)
    colors = ["#64748b", "#7aa2c8", "#1b6ca8", "#334155"]
    fig, axes = plt.subplots(2, 1, figsize=(7.4, 6.2), sharex=True)
    for ax, vals, ylab in (
        (axes[0], rmse, "Holdout RMSE (cfs)"),
        (axes[1], mae, "Holdout MAE (cfs)"),
    ):
        bars = ax.bar(x, [0.0 if v != v else v for v in vals], color=colors)
        ax.set_ylabel(ylab)
        for rect, v in zip(bars, vals):
            if v != v:
                ax.text(rect.get_x() + rect.get_width() / 2, 0.02, "n/a", ha="center", va="bottom", fontsize=8)
            else:
                ax.text(
                    rect.get_x() + rect.get_width() / 2,
                    rect.get_height(),
                    f"{v:,.0f}",
                    ha="center",
                    va="bottom",
                    fontsize=8,
                )
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(labels, fontsize=8)
    fig.suptitle(title, fontsize=11)
    fig.text(0.5, 0.02, subtitle, ha="center", fontsize=8)
    fig.subplots_adjust(bottom=0.14, top=0.90, hspace=0.18, left=0.14, right=0.98)
    dest.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(dest, dpi=130)
    plt.close(fig)
    return dest


def write_two(log_dir: Path, *, fit: dict[str, Any]) -> list[Path]:
    sk = fit["skill"]
    four = sk["nora_fc_eagle_wl"]
    three = sk["nora_fc_eagle"]
    pers = sk["persistence_target"]
    cn = float(four["coef_nora"])
    cf = float(four["coef_fall_creek"])
    ce = float(four["coef_eagle_creek"])
    cw = float(four["coef_white_lick"])
    paths = [
        write_hydrograph(
            log_dir / "hydrograph.png",
            fit=fit,
            title="Centerton holdout: USGS daily mean 00060",
            subtitle="Observed Centerton 00060, lag 1 d, Nora+Fall Creek+Eagle, plus White Lick. cfs.",
        ),
        write_contributions(
            log_dir / "contributions.png",
            fit=fit,
            title="Centerton holdout RMSE and MAE",
            subtitle=(
                f"plus White Lick {four['rmse_cfs']:,.0f} / {four['mae_cfs']:,.0f} beats "
                f"stack {three['rmse_cfs']:,.0f} / {three['mae_cfs']:,.0f} and "
                f"yesterday {pers['rmse_cfs']:,.0f} / {pers['mae_cfs']:,.0f}. "
                f"OLS {cn:.2f}, {cf:.2f}, {ce:.2f}, {cw:.2f}. Not a routing mass balance."
            ),
        ),
    ]
    _cap(len(paths))
    return paths
