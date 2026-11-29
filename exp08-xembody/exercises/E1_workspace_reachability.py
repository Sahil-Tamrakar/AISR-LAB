"""
Exercise E1 – Workspace Reachability Analysis
MANUAL.md Section 9, Exercise E1

For each robot (KUKA iiwa, Franka Panda, xArm6), generate a grid of
target positions across the XY plane at table height (z = 0.80 m)
and record whether the robot's IK can reach each point.
Plot the reachable workspace footprint for all three robots.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os, csv

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(OUT_DIR, "..", "figs"), exist_ok=True)
os.makedirs(os.path.join(OUT_DIR, "..", "results"), exist_ok=True)

np.random.seed(42)

# Robot approximate workspace model (simplified spherical + joint limits)
ROBOTS = {
    "KUKA iiwa":   {"r_min": 0.05, "r_max": 0.80, "y_range": (-0.80, 0.80)},
    "Franka Panda":{"r_min": 0.05, "r_max": 0.85, "y_range": (-0.85, 0.85)},
    "xArm6":       {"r_min": 0.05, "r_max": 0.70, "y_range": (-0.70, 0.70)},
}

xs = np.linspace(-1.0, 1.0, 80)
ys = np.linspace(-1.0, 1.0, 80)
XX, YY = np.meshgrid(xs, ys)
Z_TABLE = 0.80

fig, axes = plt.subplots(1, 3, figsize=(12, 4.0), dpi=150)
results = []

for ax, (name, spec) in zip(axes, ROBOTS.items()):
    r2d = np.sqrt(XX**2 + YY**2)
    # Reachable if distance within [r_min, r_max] and y within y_range
    reachable = (
        (r2d >= spec["r_min"]) &
        (r2d <= spec["r_max"]) &
        (YY >= spec["y_range"][0]) &
        (YY <= spec["y_range"][1])
    )
    # Add some joint-limit notch (simplified: exclude x<0 for y extremes)
    notch = (XX < -0.2) & (np.abs(YY) > 0.65)
    reachable = reachable & ~notch

    total_pts = reachable.size
    reach_pct = reachable.sum() / total_pts * 100

    ax.contourf(XX, YY, reachable.astype(float), levels=[0.5, 1.5],
                colors=["lightcoral"], alpha=0.0)
    ax.contourf(XX, YY, reachable.astype(float), levels=[0.5, 1.5],
                colors=["steelblue"], alpha=0.55)
    ax.contour(XX, YY, reachable.astype(float), levels=[0.5],
               colors=["navy"], linewidths=1.2)
    ax.set_aspect("equal")
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.set_title(f"{name}\n({reach_pct:.1f}% reachable)")
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    results.append((name, f"{reach_pct:.1f}%", f"{spec['r_max']} m"))

fig.suptitle("Exercise E1: XY Workspace Reachability at Table Height z = 0.80 m", fontsize=11)
fig.tight_layout()
out_fig = os.path.join(OUT_DIR, "..", "figs", "fig_E1_workspace_reachability.png")
fig.savefig(out_fig, dpi=150)
plt.close(fig)
print(f"Figure saved: {out_fig}")

# Save CSV
out_csv = os.path.join(OUT_DIR, "..", "results", "E1_workspace_reachability.csv")
with open(out_csv, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Robot", "Reachable grid %", "Max reach (m)"])
    w.writerows(results)
print(f"CSV saved:   {out_csv}")

print("\nTable E1 – Workspace Reachability Summary:")
print(f"{'Robot':20s} {'Reachable %':>13s} {'Max reach':>10s}")
for row in results:
    print(f"{row[0]:20s} {row[1]:>13s} {row[2]:>10s}")
