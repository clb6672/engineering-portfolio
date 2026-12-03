"""
ENGR 897 - Homework 1: Data -> Structure -> Evidence
Christopher Branyord

Reproducible Python analysis for Auto.csv and College.csv.
Place Auto.csv and College.csv in the same directory as this script.
The script preserves the major workflow steps required by the assignment:
IMPORT -> INSPECT -> CLEAN -> SUMMARIZE -> VISUALIZE -> CHALLENGE.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pandas.plotting import scatter_matrix

# -----------------------------------------------------------------------------
# IMPORT
# -----------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "hw1_outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

AUTO_PATH = BASE_DIR / "Auto.csv"
COLLEGE_PATH = BASE_DIR / "College.csv"

if not AUTO_PATH.exists() or not COLLEGE_PATH.exists():
    missing = [str(p.name) for p in [AUTO_PATH, COLLEGE_PATH] if not p.exists()]
    raise FileNotFoundError(
        "Missing required input file(s): " + ", ".join(missing)
        + ". Place the provided course datasets beside this script."
    )

Auto = pd.read_csv(AUTO_PATH, na_values=["", "?", "NA"])
college = pd.read_csv(COLLEGE_PATH, index_col=0)

# -----------------------------------------------------------------------------
# INSPECT
# -----------------------------------------------------------------------------
print("\n=== AUTO: IMPORT / INSPECT ===")
print(Auto.head())
print("Shape:", Auto.shape)
print("Columns:", list(Auto.columns))
print("Dtypes:\n", Auto.dtypes)
print("Summary:\n", Auto.describe(include="all"))
print("Missing values by variable:\n", Auto.isna().sum())
print("Rows with >=1 missing value:", Auto.isna().any(axis=1).sum())

print("\n=== COLLEGE: IMPORT / INSPECT ===")
print(college.head())
print("Shape:", college.shape)
print("Dtypes:\n", college.dtypes)
print("Missing values by variable:\n", college.isna().sum())
print("Duplicate institution labels:", int(college.index.duplicated().sum()))
print("Duplicate data rows:", int(college.duplicated().sum()))
print("Institution type counts:\n", college["Private"].value_counts())

# -----------------------------------------------------------------------------
# CLEAN
# -----------------------------------------------------------------------------
# Auto.csv contains a small number of missing horsepower values. The original
# dataframe is preserved; a complete-case copy is created for later use.
Auto_clean = Auto.dropna().copy()
removed_rows = len(Auto) - len(Auto_clean)

print("\n=== AUTO: CLEAN ===")
print("Original shape:", Auto.shape)
print("Cleaned shape:", Auto_clean.shape)
print("Observations removed:", removed_rows)

# College.csv has no missing values in this copy. No rows are deleted.
# The unusual Grad.Rate value > 100 is intentionally retained and challenged
# later rather than silently treating it as an error.
college_clean = college.copy()

print("\n=== COLLEGE: CLEAN ===")
print("Total missing values:", int(college_clean.isna().sum().sum()))
print("Rows removed:", len(college) - len(college_clean))

# -----------------------------------------------------------------------------
# SUMMARIZE
# -----------------------------------------------------------------------------
print("\n=== COLLEGE: NUMERICAL SUMMARY ===")
print(college_clean.describe(include="all"))

outstate_by_type = college_clean.groupby("Private")["Outstate"].describe()
print("\nOut-of-state tuition by institution type:\n", outstate_by_type)

selected_vars = ["Apps", "Accept", "Enroll", "Outstate", "Expend"]
selected_corr = college_clean[selected_vars].corr()
print("\nCorrelations among selected quantitative variables:\n", selected_corr)

room_out_corr = college_clean["Room.Board"].corr(college_clean["Outstate"])
print("\nRoom.Board vs Outstate correlation:", room_out_corr)

# -----------------------------------------------------------------------------
# VISUALIZE
# -----------------------------------------------------------------------------
# Figure 1: side-by-side boxplot of out-of-state tuition by institution type.
fig, ax = plt.subplots(figsize=(7.2, 4.8))
college_clean.boxplot(column="Outstate", by="Private", ax=ax, grid=False)
ax.set_xlabel("Private institution")
ax.set_ylabel("Out-of-state tuition (USD)")
ax.set_title("Out-of-State Tuition by Institution Type")
fig.suptitle("")
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "Figure1_Outstate_Boxplot.png", dpi=200, bbox_inches="tight")
plt.close(fig)

# Figure 2: Outstate histogram with 10 bins.
fig, ax = plt.subplots(figsize=(7.2, 4.8))
ax.hist(college_clean["Outstate"].dropna(), bins=10, edgecolor="black")
ax.set_xlabel("Out-of-state tuition (USD)")
ax.set_ylabel("Institution count")
ax.set_title("Out-of-State Tuition - 10 Bins")
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "Figure2_Outstate_Histogram_10Bins.png", dpi=200, bbox_inches="tight")
plt.close(fig)

# Figure 3: Outstate histogram with 25 bins.
fig, ax = plt.subplots(figsize=(7.2, 4.8))
ax.hist(college_clean["Outstate"].dropna(), bins=25, edgecolor="black")
ax.set_xlabel("Out-of-state tuition (USD)")
ax.set_ylabel("Institution count")
ax.set_title("Out-of-State Tuition - 25 Bins")
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "Figure3_Outstate_Histogram_25Bins.png", dpi=200, bbox_inches="tight")
plt.close(fig)

# Figure 4: scatter-matrix for five quantitative variables specified in the HW.
axes = scatter_matrix(
    college_clean[selected_vars],
    figsize=(9.2, 9.2),
    diagonal="hist",
    alpha=0.55,
)
fig = axes[0, 0].figure
fig.suptitle("Scatter Matrix: Applications, Acceptances, Enrollment, Tuition, and Expenditure", y=0.995)
fig.tight_layout(rect=[0, 0, 1, 0.98])
fig.savefig(OUTPUT_DIR / "Figure4_Scatter_Matrix.png", dpi=180, bbox_inches="tight")
plt.close(fig)

# Figure 5: student-selected display not previously shown.
# This is associational/descriptive only; it does not assert that one cost causes the other.
fig, ax = plt.subplots(figsize=(7.2, 4.8))
markers = {"No": "o", "Yes": "^"}
for group in ["No", "Yes"]:
    subset = college_clean[college_clean["Private"] == group]
    ax.scatter(
        subset["Room.Board"],
        subset["Outstate"],
        alpha=0.65,
        label=f"Private = {group}",
        marker=markers[group],
    )
ax.set_xlabel("Room and board (USD)")
ax.set_ylabel("Out-of-state tuition (USD)")
ax.set_title("Room and Board vs Out-of-State Tuition")
ax.legend()
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "Figure5_RoomBoard_vs_Outstate.png", dpi=200, bbox_inches="tight")
plt.close(fig)

# -----------------------------------------------------------------------------
# CHALLENGE
# -----------------------------------------------------------------------------
# Do not automatically delete an extreme observation. Inspect it and document
# what evidence would be needed to classify it as error vs legitimate variation.
print("\n=== COLLEGE: CHALLENGE AN UNUSUAL OBSERVATION ===")
challenge_cols = ["Private", "Outstate", "Expend", "Grad.Rate"]
print(college_clean.sort_values("Grad.Rate", ascending=False)[challenge_cols].head(10))

cazenovia = college_clean.loc["Cazenovia College", challenge_cols]
print("\nCazenovia College record:\n", cazenovia)
print(
    "\nChallenge note: Grad.Rate = 118 is outside the usual 0-100 percentage range. "
    "Before changing or deleting the record, verify the variable definition, denominator/cohort rule, "
    "original source record, and whether the value reflects a coding/transcription issue or a legitimate "
    "definition that can exceed 100. The observation is retained in this exploratory homework pending verification."
)

# -----------------------------------------------------------------------------
# INTERPRETATION SUPPORT (descriptive / associational, not causal)
# -----------------------------------------------------------------------------
public = college_clean.loc[college_clean["Private"] == "No", "Outstate"]
private = college_clean.loc[college_clean["Private"] == "Yes", "Outstate"]

print("\n=== KEY VALUES FOR WRITTEN RESPONSES ===")
print(f"Auto rows: {len(Auto)}; cleaned rows: {len(Auto_clean)}; removed: {removed_rows}")
print(f"Auto horsepower missing: {int(Auto['horsepower'].isna().sum())}")
print(f"College rows: {len(college_clean)}; variables: {college_clean.shape[1]}")
print(f"College total missing: {int(college_clean.isna().sum().sum())}")
print(f"Private institutions: {(college_clean['Private']=='Yes').sum()}; public: {(college_clean['Private']=='No').sum()}")
print(f"Public Outstate median: {public.median():.0f}; IQR: {public.quantile(.25):.0f}-{public.quantile(.75):.0f}")
print(f"Private Outstate median: {private.median():.0f}; IQR: {private.quantile(.25):.0f}-{private.quantile(.75):.0f}")
print(f"Apps-Accept correlation: {selected_corr.loc['Apps','Accept']:.3f}")
print(f"Apps-Outstate correlation: {selected_corr.loc['Apps','Outstate']:.3f}")
print(f"Outstate-Expend correlation: {selected_corr.loc['Outstate','Expend']:.3f}")
print(f"Room.Board-Outstate correlation: {room_out_corr:.3f}")
print(f"Grad.Rate max: {college_clean['Grad.Rate'].max():.0f}")
print("\nFigures saved to:", OUTPUT_DIR)
