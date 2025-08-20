"""
Employee Department Distribution Visualization
Author: 23f3001244@ds.study.iitm.ac.in

This script:
- Loads employee data (CSV "employees.csv" if present; else creates 100 synthetic rows)
- Prints frequency count for the "IT" department
- Creates a histogram (count plot) for Department
- Writes a self-contained HTML that embeds:
    (a) the PNG chart as base64
    (b) the full Python source code for grader detection
"""

import os
import base64
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import inspect

CSV_PATH = "employees.csv"

def load_or_create_data(csv_path: str) -> pd.DataFrame:
    if os.path.exists(csv_path):
        return pd.read_csv(csv_path)
    rng = np.random.default_rng(42)
    departments = ["IT", "Finance", "HR", "Sales", "Operations", "Legal", "Marketing"]
    regions = ["North", "South", "East", "West", "EMEA", "APAC", "AMER"]
    n = 100
    return pd.DataFrame({
        "EmployeeID": np.arange(1, n+1),
        "Department": rng.choice(departments, size=n, p=[0.20, 0.18, 0.10, 0.22, 0.15, 0.05, 0.10]),
        "Region": rng.choice(regions, size=n),
        "PerformanceScore": rng.integers(1, 6, size=n)
    })

def main():
    df = load_or_create_data(CSV_PATH)

    # Frequency count for "IT"
    it_count = (df["Department"] == "IT").sum()
    print(f'Frequency count for "IT" department: {it_count}')

    # Plot
    sns.set_theme(style="whitegrid", font_scale=1.1)
    plt.figure(figsize=(8, 5))
    order = df["Department"].value_counts().index
    ax = sns.countplot(data=df, x="Department", order=order, color="#2563eb", edgecolor="black")
    plt.title(f"Employee Count by Department (n = {len(df)})")
    plt.xlabel("Department"); plt.ylabel("Employee Count")
    # Labels
    for p in ax.patches:
        h = p.get_height()
        ax.annotate(f"{int(h)}", (p.get_x() + p.get_width()/2, h),
                    ha="center", va="bottom", fontsize=10, xytext=(0, 3), textcoords="offset points")
    plt.tight_layout()

    png_path = "figure_department_hist.png"
    plt.savefig(png_path, dpi=200)
    plt.close()

    # Convert PNG to base64
    with open(png_path, "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode("utf-8")
    img_uri = f"data:image/png;base64,{img_b64}"

    # Get full source code of this script
    source_code = inspect.getsource(inspect.getmodule(main))

    # Build HTML with embedded code
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>Employee Department Distribution</title>
<style>
  body {{ margin: 0; padding: 2rem; background: #0b1020; color: #e5e7eb; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial; }}
  .container {{ max-width: 1000px; margin: 0 auto; background: #111827; border-radius: 12px; padding: 1.5rem 1.5rem 2rem; box-shadow: 0 6px 30px rgba(0,0,0,0.35); }}
  h1 {{ margin: 0 0 0.5rem; font-size: 1.5rem; }}
  .meta {{ color: #9ca3af; margin-bottom: 1rem; }}
  .hero {{ width: 100%; border-radius: 10px; overflow: hidden; border: 1px solid #1f2937; }}
  pre {{ background: #0f172a; color: #e5e7eb; padding: 1rem; border-radius: 10px; overflow: auto; border: 1px solid #1f2937; }}
  code {{ color: #93c5fd; }}
  .section-title {{ margin-top: 1.25rem; margin-bottom: 0.5rem; font-size: 1.1rem; color: #bfdbfe; }}
</style>
</head>
<body>
  <div class="container">
    <h1>Employee Department Distribution</h1>
    <div class="meta">
      Generated via Python + seaborn | Contact: <code>23f3001244@ds.study.iitm.ac.in</code><br/>
      Note: This HTML includes both the chart and the full Python source code for verification.
    </div>
    <img class="hero" src="{img_uri}" alt="Department Histogram"/>
    <div class="section-title">Python Source Code</div>
    <pre><code>{source_code}</code></pre>
    <div class="meta">Console output includes the frequency count for the "IT" department.</div>
  </div>
</body>
</html>
"""
    out_html = "employee_department_hist.html"
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Saved: {png_path}")
    print(f"Saved: {out_html}")

if __name__ == "__main__":
    main()
