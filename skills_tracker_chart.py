"""
Skill Variance Visualizer
T-Shaped Developer | 45-Day AI Roadmap
Week 2 Transfer Learning Activity
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ── Skills Tracker Data (update your ratings here) ──────────────────────────
skills = {
    "Python":            {"rating": 4, "category": "deep"},
    "Data Structures":   {"rating": 3, "category": "deep"},
    "APIs / HTTP":       {"rating": 3, "category": "broad"},
    "Git & CLI":         {"rating": 3, "category": "broad"},
    "SQL / Databases":   {"rating": 2, "category": "broad"},
    "ML Concepts":       {"rating": 2, "category": "broad"},
    "Prompt Eng.":       {"rating": 3, "category": "broad"},
    "Product Thinking":  {"rating": 2, "category": "broad"},
    "Data Viz":          {"rating": 1, "category": "broad"},
    "System Design":     {"rating": 2, "category": "broad"},
    "Gen AI / LLMs":     {"rating": 2, "category": "broad"},
    "Communication":     {"rating": 3, "category": "broad"},
}

# ── Derived stats ────────────────────────────────────────────────────────────
names    = list(skills.keys())
ratings  = [skills[s]["rating"] for s in names]
cats     = [skills[s]["category"] for s in names]

avg      = np.mean(ratings)
variance = np.var(ratings)
gaps     = sum(1 for r in ratings if r <= 2)

def bar_color(rating, category):
    if category == "deep":
        return "#534AB7"          # purple  – vertical bar of T
    if rating >= 4:
        return "#1D9E75"          # green   – strong broad
    if rating >= 3:
        return "#3B8BD4"          # blue    – decent broad
    if rating == 2:
        return "#BA7517"          # amber   – needs work
    return "#E24B4A"              # red     – critical gap

colors = [bar_color(ratings[i], cats[i]) for i in range(len(names))]

# ── Figure layout ─────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(16, 10), facecolor="#0F0F0F")
fig.suptitle(
    "Skill Variance Tracker  |  T-Shaped Developer  |  45-Day AI Roadmap",
    fontsize=14, fontweight="bold", color="white", y=0.98
)

gs = fig.add_gridspec(2, 2, hspace=0.45, wspace=0.35,
                      left=0.07, right=0.97, top=0.93, bottom=0.08)

ax_bar   = fig.add_subplot(gs[0, :])   # top full-width bar chart
ax_radar = fig.add_subplot(gs[1, 0], polar=True)   # bottom-left radar
ax_heat  = fig.add_subplot(gs[1, 1])   # bottom-right heat map

# ── 1. Bar chart ──────────────────────────────────────────────────────────────
bars = ax_bar.bar(names, ratings, color=colors, width=0.6,
                  edgecolor="#1a1a1a", linewidth=0.5, zorder=3)

# Baseline reference lines
for level, label, ls in [(avg, f"avg {avg:.1f}", "-"),
                          (3.0, "target 3.0", "--")]:
    ax_bar.axhline(level, color="#888", linewidth=0.8,
                   linestyle=ls, zorder=2, alpha=0.7)
    ax_bar.text(len(names) - 0.4, level + 0.08, label,
                color="#888", fontsize=8, ha="right")

# Value labels on bars
for bar, val in zip(bars, ratings):
    ax_bar.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.06,
                str(val), ha="center", va="bottom",
                fontsize=9, color="white", fontweight="bold")

ax_bar.set_ylim(0, 6)
ax_bar.set_ylabel("Rating (1–5)", color="#aaa", fontsize=9)
ax_bar.set_title(
    f"Skill Ratings   |   avg {avg:.2f}   |   variance {variance:.2f}"
    f"   |   gaps (≤2): {gaps}",
    color="white", fontsize=10, pad=8
)
ax_bar.set_facecolor("#1a1a1a")
ax_bar.tick_params(axis="x", rotation=35, colors="#ccc", labelsize=8)
ax_bar.tick_params(axis="y", colors="#aaa", labelsize=8)
for spine in ax_bar.spines.values():
    spine.set_edgecolor("#333")

# Legend
legend_handles = [
    mpatches.Patch(color="#534AB7", label="Deep skill (vertical bar)"),
    mpatches.Patch(color="#1D9E75", label="Strong broad (4–5)"),
    mpatches.Patch(color="#3B8BD4", label="Decent broad (3)"),
    mpatches.Patch(color="#BA7517", label="Needs work (2)"),
    mpatches.Patch(color="#E24B4A", label="Critical gap (1)"),
]
ax_bar.legend(handles=legend_handles, loc="upper right",
              fontsize=7, facecolor="#1a1a1a",
              edgecolor="#444", labelcolor="white", framealpha=0.8)

# ── 2. Radar chart ────────────────────────────────────────────────────────────
angles = np.linspace(0, 2 * np.pi, len(names), endpoint=False).tolist()
angles += angles[:1]
vals   = ratings + ratings[:1]

ax_radar.set_facecolor("#1a1a1a")
ax_radar.plot(angles, vals, color="#3B8BD4", linewidth=1.5, linestyle="solid")
ax_radar.fill(angles, vals, color="#3B8BD4", alpha=0.2)
ax_radar.set_xticks(angles[:-1])
ax_radar.set_xticklabels(names, color="#ccc", fontsize=7)
ax_radar.set_yticks([1, 2, 3, 4, 5])
ax_radar.set_yticklabels(["1", "2", "3", "4", "5"],
                          color="#666", fontsize=6)
ax_radar.set_ylim(0, 5)
ax_radar.tick_params(colors="#555")
ax_radar.spines["polar"].set_color("#333")
ax_radar.grid(color="#333", linewidth=0.5)
ax_radar.set_title("T-Shape Radar", color="white", fontsize=10, pad=14)

# ── 3. Heatmap (skill × rating grid) ─────────────────────────────────────────
category_order = sorted(skills.keys(),
                         key=lambda s: (skills[s]["category"], -skills[s]["rating"]))
heat_data = np.array([[skills[s]["rating"]] for s in category_order])

im = ax_heat.imshow(heat_data, cmap="RdYlGn", aspect="auto",
                    vmin=1, vmax=5, interpolation="nearest")
ax_heat.set_yticks(range(len(category_order)))
ax_heat.set_yticklabels(category_order, color="#ccc", fontsize=8)
ax_heat.set_xticks([])
ax_heat.set_title("Skill Heatmap\n(sorted by category)", color="white", fontsize=10)
ax_heat.set_facecolor("#1a1a1a")
for spine in ax_heat.spines.values():
    spine.set_edgecolor("#333")

# Annotate heatmap cells
for row_i, skill in enumerate(category_order):
    r = skills[skill]["rating"]
    ax_heat.text(0, row_i, str(r), ha="center", va="center",
                 fontsize=9, fontweight="bold",
                 color="white" if r <= 2 else "#111")

cbar = fig.colorbar(im, ax=ax_heat, orientation="vertical",
                     fraction=0.05, pad=0.04)
cbar.ax.tick_params(colors="#aaa", labelsize=7)
cbar.set_label("Rating", color="#aaa", fontsize=8)

# ── Save + show ───────────────────────────────────────────────────────────────
plt.savefig("/mnt/user-data/outputs/skills_chart.png",
            dpi=150, bbox_inches="tight", facecolor="#0F0F0F")
print("Chart saved as skills_chart.png")
plt.show()
