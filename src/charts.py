"""Grafik Plotly untuk hasil benchmark."""
import numpy as np
import plotly.graph_objects as go

LABELS = {"iterative": "Iteratif", "recursive": "Rekursif"}
COLORS = {"iterative": "#4F46E5", "recursive": "#F97316"}


def _layout(fig, title, y_title, log_scale):
    fig.update_layout(
        title=title,
        xaxis_title="Ukuran input (n)",
        yaxis_title=y_title,
        template="plotly_white",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0),
        margin=dict(l=10, r=10, t=80, b=10),
        height=460,
    )
    if log_scale:
        fig.update_xaxes(type="log")
        fig.update_yaxes(type="log")
    return fig


def running_time_chart(res, log_scale=False, show_theory=False):
    """Grafik garis running time (ms) terhadap n untuk tiap algoritma."""
    fig = go.Figure()
    for algo, grp in res.groupby("algoritma"):
        grp = grp.dropna(subset=["waktu_ms"]).sort_values("n")
        fig.add_trace(go.Scatter(
            x=grp["n"], y=grp["waktu_ms"], mode="lines+markers",
            name=LABELS[algo], line=dict(color=COLORS[algo], width=3),
            marker=dict(size=8),
        ))

    valid = res.dropna(subset=["waktu_ms"])
    if show_theory and not valid.empty:
        # skala kurva teoritis disamakan dengan titik n terbesar
        n_max = float(valid["n"].max())
        t_ref = valid.loc[valid["n"] == valid["n"].max(), "waktu_ms"].mean()
        ns = np.array(sorted(res["n"].unique()), dtype=float)
        curves = {
            "n log n": lambda x: x * np.log2(np.maximum(x, 2)),
            "n²": lambda x: x ** 2,
        }
        for name, f in curves.items():
            c = t_ref / f(n_max)
            fig.add_trace(go.Scatter(
                x=ns, y=c * f(ns), mode="lines", name=f"Teoritis {name}",
                line=dict(dash="dash", width=1.5),
            ))

    return _layout(fig, "Running Time Quick Sort", "Running time (ms)",
                   log_scale)


def comparisons_chart(res, log_scale=False):
    """Grafik batang jumlah perbandingan untuk tiap n."""
    fig = go.Figure()
    for algo, grp in res.groupby("algoritma"):
        grp = grp.dropna(subset=["perbandingan"]).sort_values("n")
        fig.add_trace(go.Bar(
            x=grp["n"].astype(str), y=grp["perbandingan"],
            name=LABELS[algo], marker_color=COLORS[algo],
        ))
    fig.update_layout(barmode="group")
    fig = _layout(fig, "Jumlah Perbandingan", "Jumlah perbandingan", False)
    fig.update_xaxes(type="category")
    if log_scale:
        fig.update_yaxes(type="log")
    return fig
