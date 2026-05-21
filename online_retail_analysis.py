import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── 1. Load & sample ──────────────────────────────────────────────────────────
df_raw = pd.read_excel("Online Retail.xlsx")
df = df_raw.sample(frac=0.10, random_state=42).copy()
print(f"Sampled rows : {len(df):,}  (10% of {len(df_raw):,})")

# ── 2. Clean ──────────────────────────────────────────────────────────────────
# Drop rows missing Description or CustomerID
df.dropna(subset=["Description", "CustomerID"], inplace=True)

# Fix data types
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["CustomerID"] = df["CustomerID"].astype(int)
df["InvoiceNo"] = df["InvoiceNo"].astype(str)

# Remove returns (InvoiceNo starts with 'C') and free / negative-price items
df = df[~df["InvoiceNo"].str.startswith("C")]
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

print(f"Clean rows   : {len(df):,}")
print(df.dtypes)

# ── 3. Feature engineering ────────────────────────────────────────────────────
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# ── 4. Top 10 countries by revenue ───────────────────────────────────────────
top10 = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)
top10.columns = ["Country", "Total Revenue (£)"]
print("\nTop 10 Countries by Revenue:")
print(top10.to_string(index=False))

# ── 5. Plot ───────────────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted")

fig, ax = plt.subplots(figsize=(12, 6))

bars = sns.barplot(
    data=top10,
    x="Total Revenue (£)",
    y="Country",
    palette="Blues_r",
    ax=ax,
)

# Annotate bars with formatted values
for bar, value in zip(ax.patches, top10["Total Revenue (£)"]):
    ax.text(
        bar.get_width() + top10["Total Revenue (£)"].max() * 0.01,
        bar.get_y() + bar.get_height() / 2,
        f"£{value:,.0f}",
        va="center",
        fontsize=9,
    )

ax.set_title("Top 10 Countries by Total Revenue (10% Sample)", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Total Revenue (£)", fontsize=11)
ax.set_ylabel("")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"£{x:,.0f}"))
plt.tight_layout()

output_path = "top10_countries_revenue.png"
plt.savefig(output_path, dpi=150, bbox_inches="tight")
print(f"\nChart saved → {output_path}")
plt.show()
