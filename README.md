# Skill Variance Tracker — 45-Day AI Roadmap

**Tier 2 Learning Activity | Transfer Learning & T-Shaped Developer Model**

## What's in this repo

| File | Description |
|------|-------------|
| `dashboard.html` | Interactive browser dashboard — skill tracker, T-shape radar, dependency graph, insights |
| `skills_tracker_chart.py` | Python script using Matplotlib + Seaborn to visualise skill ratings |

## How to run the Python script

```bash
# 1. Install dependencies
pip install matplotlib seaborn numpy

# 2. Run the script
python skills_tracker_chart.py
```

Edit the `skills` dictionary at the top of the file to update your own ratings (1–5).

## How to open the dashboard

Just open `dashboard.html` in any browser — no server needed.

## Key concepts visualised

- **Transfer Learning**: Week 2 (Python Foundations) acts as the **base model**. All downstream weeks (especially Week 6 Generative AI) are **fine-tuned** on top of it.
- **T-Shaped Developer**: The vertical bar = your deep skill. The horizontal bar = broad exposure across the stack.
- **Dependency Graph**: The roadmap as a PM would draw it — nodes and edges, not just a timeline.
- **Skill Variance**: High variance = uneven training data = unpredictable performance in production.

## Adjusting your ratings

In `dashboard.html` — click any skill row and drag the slider.  
In `skills_tracker_chart.py` — edit the `rating` values in the `skills` dict at the top.

---
*Built as part of a 45-day AI/ML learning roadmap.*
