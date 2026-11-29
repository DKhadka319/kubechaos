#!/usr/bin/env python3
"""
Analyse the KubeChaos dataset: summary tables and figures.

    pip install pandas matplotlib
    python3 analyze_dataset.py results/dataset            (folder or the dataset zip)

Writes analysis/summary.md, analysis/summary.json and analysis/fig_*.png.
"""
import json, math, os, sys, zipfile, tempfile
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAMES = {"kind": "Kubernetes", "k3s": "K3s", "microk8s": "MicroK8s", "swarm": "Docker Swarm", "nomad": "Nomad"}
ORDER = ["kind", "k3s", "microk8s", "swarm", "nomad"]
COLORS = {"kind": "#326CE5", "k3s": "#0F9D58", "microk8s": "#E95420", "swarm": "#7B3FC4", "nomad": "#00A3A3"}
FILES = ["requests", "load_tests", "crash_probes", "crash_events", "lifecycle", "resources"]

def load(src):
    if src.endswith(".zip"):
        tmp = tempfile.mkdtemp()
        zipfile.ZipFile(src).extractall(tmp)
        src = os.path.join(tmp, "kubechaos_dataset")
    d = {}
    for f in FILES:
        p = os.path.join(src, f + ".csv")
        if os.path.exists(p):
            d[f] = pd.read_csv(p, dtype={"http_code": str})
    return d

def tools_in(df):
    return [t for t in ORDER if t in set(df["tool"])]

def ci95(x):
    """Mean and half-width of a 95% confidence interval (t distribution, small samples)."""
    x = pd.Series(x).dropna()
    n = len(x)
    if n < 2: return (round(x.mean(), 2) if n else None), None
    t = {2: 12.71, 3: 4.30, 4: 3.18, 5: 2.78, 6: 2.57, 7: 2.45, 8: 2.36, 9: 2.31, 10: 2.26}.get(n, 1.96)
    return round(x.mean(), 2), round(t * x.std(ddof=1) / math.sqrt(n), 2)

def md_table(df):
    cols = list(df.columns)
    out = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        out.append("| " + " | ".join("" if pd.isna(v) else str(v) for v in r) + " |")
    return "\n".join(out)

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join("results", "dataset")
    out = sys.argv[2] if len(sys.argv) > 2 else "analysis"
    os.makedirs(out, exist_ok=True)
    d = load(src)
    md, js = ["# KubeChaos dataset analysis", ""], {}

    # 1. size of the dataset
    size = pd.DataFrame([{"file": f + ".csv", "rows": len(d[f]), "columns": len(d[f].columns)}
                         for f in FILES if f in d])
    js["size"] = size.to_dict("records")
    md += ["## Files", "", md_table(size), "",
           f"Total rows {int(size['rows'].sum()):,}.", ""]

    # 2. per-request latency (requests.csv)
    if "requests" in d:
        r = d["requests"]
        rows = []
        for (tool, test, c), g in r.groupby(["tool", "test", "concurrency"]):
            x = g["total_ms"]
            rows.append({"tool": NAMES[tool], "test": test, "c": c, "requests": len(g),
                         "mean_ms": round(x.mean(), 2), "sd_ms": round(x.std(), 2),
                         "p50": x.quantile(.5), "p95": x.quantile(.95), "p99": x.quantile(.99),
                         "max": x.max(), "connect_mean": round(g["connect_ms"].mean(), 2)})
        lat = pd.DataFrame(rows)
        js["latency"] = lat.to_dict("records")
        md += ["## Latency of every request (total_ms)", "", md_table(lat), ""]

        fig, ax = plt.subplots(figsize=(7, 4))
        h = r[r["test"] == "heavy"]
        for t in tools_in(h):
            x = h[h["tool"] == t]["total_ms"].sort_values().reset_index(drop=True)
            ax.plot(x.clip(lower=0.5), (x.index + 1) / len(x), label=NAMES[t], color=COLORS[t], lw=2)
        ax.set_xscale("log"); ax.set_xlabel("Latency of one request (ms, log scale)")
        ax.set_ylabel("Share of requests"); ax.set_title("Heavy load, every request (CDF)")
        ax.grid(alpha=.3); ax.legend(frameon=False)
        fig.tight_layout(); fig.savefig(os.path.join(out, "fig_latency_cdf.png"), dpi=200); plt.close(fig)

    # 3. speed per run (load_tests.csv)
    if "load_tests" in d:
        lt = d["load_tests"]
        rows = []
        for (tool, test, c), g in lt.groupby(["tool", "test", "concurrency"]):
            m, h = ci95(g["rps"])
            rows.append({"tool": NAMES[tool], "test": test, "c": c, "runs": len(g),
                         "rps_mean": m, "rps_ci95": h,
                         "rps_cv_pct": round(100 * g["rps"].std() / g["rps"].mean(), 1) if len(g) > 1 and g["rps"].mean() else None,
                         "p95_mean": round(g["p95_ms"].mean(), 1), "failed": int(g["failed"].sum()),
                         "stopped_early": int(g["rps"].isna().sum())})
        sp = pd.DataFrame(rows)
        js["speed"] = sp.to_dict("records")
        md += ["## Speed per run (requests per second, mean with 95% confidence interval)", "",
               md_table(sp), ""]

        fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
        for ax, test in zip(axes, ["normal", "heavy"]):
            g = lt[lt["test"] == test]
            ts = tools_in(g)
            data = [g[g["tool"] == t]["rps"].dropna() for t in ts]
            bp = ax.boxplot(data, patch_artist=True, widths=.6)
            for patch, t in zip(bp["boxes"], ts):
                patch.set_facecolor(COLORS[t]); patch.set_alpha(.75)
            ax.set_xticks(range(1, len(ts) + 1), [NAMES[t] for t in ts], rotation=20)
            ax.set_title(f"{test.capitalize()} load, every run"); ax.set_ylabel("Requests per second")
            ax.grid(axis="y", alpha=.3)
        fig.tight_layout(); fig.savefig(os.path.join(out, "fig_rps_runs.png"), dpi=200); plt.close(fig)

        sw = lt[lt["test"].isin(["sweep", "normal", "heavy"])]
        if (sw["test"] == "sweep").any():
            fig, ax = plt.subplots(figsize=(7, 4))
            for t in tools_in(sw):
                g = sw[sw["tool"] == t].groupby("concurrency")["rps"].mean().dropna()
                ax.plot(g.index, g.values, marker="o", label=NAMES[t], color=COLORS[t], lw=2)
            ax.set_xscale("log"); ax.set_xlabel("Requests at the same time (log scale)")
            ax.set_ylabel("Requests per second"); ax.set_title("Speed as load grows")
            ax.grid(alpha=.3); ax.legend(frameon=False)
            fig.tight_layout(); fig.savefig(os.path.join(out, "fig_concurrency.png"), dpi=200); plt.close(fig)

    # 4. crashes
    if "crash_events" in d:
        ce = d["crash_events"]
        rows = []
        for tool, g in ce.groupby("tool"):
            m, h = ci95(g["recovery_s"])
            rows.append({"tool": NAMES[tool], "crashes": len(g), "recovery_mean_s": m, "ci95": h,
                         "min_s": g["recovery_s"].min(), "max_s": g["recovery_s"].max(),
                         "probes_sent": int(g["probes_sent"].sum()), "probes_failed": int(g["probes_failed"].sum()),
                         "failed_pct": round(100 * g["probes_failed"].sum() / max(g["probes_sent"].sum(), 1), 2)})
        cr = pd.DataFrame(rows)
        js["crash"] = cr.to_dict("records")
        md += ["## Crash recovery", "", md_table(cr), ""]

        fig, ax = plt.subplots(figsize=(7, 3.8))
        ts = tools_in(ce)
        for i, t in enumerate(ts, 1):
            y = ce[ce["tool"] == t]["recovery_s"].dropna()
            ax.scatter([i] * len(y), y, color=COLORS[t], s=40, alpha=.8, zorder=3)
            ax.hlines(y.mean(), i - .3, i + .3, color="black", lw=2, zorder=4)
        ax.set_xticks(range(1, len(ts) + 1), [NAMES[t] for t in ts])
        ax.set_ylabel("Seconds until 3 copies again"); ax.set_title("Recovery time of every crash (line = mean)")
        ax.grid(axis="y", alpha=.3)
        fig.tight_layout(); fig.savefig(os.path.join(out, "fig_recovery.png"), dpi=200); plt.close(fig)

    if "crash_probes" in d:
        cp = d["crash_probes"]
        fig, ax = plt.subplots(figsize=(7, 3.8))
        for t in tools_in(cp):
            g = cp[cp["tool"] == t].groupby("probe_index")["ok"].mean()
            ax.plot(g.index * 0.1, 100 * g.values, label=NAMES[t], color=COLORS[t], lw=2)
        ax.axvline(2, color="#B86A0A", ls="--", lw=1.5); ax.text(2.1, 3, "copy killed", color="#B86A0A")
        ax.set_xlabel("About seconds since the probe started"); ax.set_ylabel("Probes answered (%)")
        ax.set_ylim(0, 105); ax.set_title("Availability during a crash (all crash tests)")
        ax.grid(alpha=.3); ax.legend(frameon=False, loc="lower right")
        fig.tight_layout(); fig.savefig(os.path.join(out, "fig_availability.png"), dpi=200); plt.close(fig)

    # 5. start-up, deploy, idle
    if "lifecycle" in d:
        lc = d["lifecycle"]
        rows = []
        for (tool, metric), g in lc.groupby(["tool", "metric"]):
            m, h = ci95(g["value"])
            rows.append({"tool": NAMES[tool], "metric": metric, "n": len(g), "mean": m, "ci95": h,
                         "min": g["value"].min(), "max": g["value"].max()})
        lf = pd.DataFrame(rows)
        js["lifecycle"] = lf.to_dict("records")
        md += ["## Start-up, deploy and idle", "", md_table(lf), ""]

    # 6. resources over time
    if "resources" in d:
        rs = d["resources"]
        rows = []
        for (tool, phase), g in rs.groupby(["tool", "phase"]):
            rows.append({"tool": NAMES[tool], "phase": phase, "samples": len(g),
                         "tool_mem_mb": round(g["tool_mem_mb"].mean(), 1),
                         "vm_cpu_pct": round(g["vm_cpu_pct"].mean(), 1)})
        rf = pd.DataFrame(rows)
        js["resources"] = rf.to_dict("records")
        md += ["## Memory and CPU by phase", "", md_table(rf), ""]
        fig, ax = plt.subplots(figsize=(7, 3.8))
        for t in tools_in(rs):
            g = rs[rs["tool"] == t]
            ax.plot(g["elapsed_s"] / 60, g["tool_mem_mb"], label=NAMES[t], color=COLORS[t], lw=2)
        ax.set_xlabel("Minutes since the tool's tests began"); ax.set_ylabel("Memory of the tool (MB)")
        ax.set_title("Memory during the whole test"); ax.grid(alpha=.3); ax.legend(frameon=False)
        fig.tight_layout(); fig.savefig(os.path.join(out, "fig_memory_time.png"), dpi=200); plt.close(fig)

    with open(os.path.join(out, "summary.md"), "w") as f: f.write("\n".join(md) + "\n")
    with open(os.path.join(out, "summary.json"), "w") as f: json.dump(js, f, indent=2, default=str)
    print("\n".join(md))
    print(f"\nSaved {out}/summary.md, summary.json and figures")

if __name__ == "__main__":
    main()
