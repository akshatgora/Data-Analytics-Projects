
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------------------------
# 1. LOAD DATA
# --------------------------------------------------

df = pd.read_csv("data.csv")

# --------------------------------------------------
# 2. DATA CLEANING
# --------------------------------------------------

df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Remove duplicate records
df = df.drop_duplicates()

# Convert numerical columns safely
for column in ["price", "area", "rate_per_sqft", "bhk_count"]:
    df[column] = pd.to_numeric(
        df[column].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

# Clean categorical columns
for column in ["status", "flat_type", "locality", "company_name", "society"]:
    df[column] = df[column].astype("string").str.strip()

df["status"] = df["status"].str.lower()
df["flat_type"] = df["flat_type"].str.lower()

# Convert RERA approval into Boolean values
df["rera_approval"] = (
    df["rera_approval"]
    .astype("string")
    .str.strip()
    .str.lower()
    .map({
        "approved by rera": True,
        "not approved by rera": False
    })
)

# Remove records missing essential numerical values
df = df.dropna(subset=["price", "area", "rate_per_sqft"])

# Create folder for charts
os.makedirs("visualizations", exist_ok=True)

sns.set_theme(style="whitegrid")


# --------------------------------------------------
# 3. BUSINESS QUESTIONS AND ANALYSIS
# --------------------------------------------------

# Question 1: Which is the costliest flat?
costliest_flat = df.loc[df["price"].idxmax()]

print("\n1. COSTLIEST PROPERTY")
print(
    f"The costliest flat is a {costliest_flat['bhk_count']} BHK "
    f"property in {costliest_flat['locality']}, priced at "
    f"₹{costliest_flat['price'] / 10000000:.2f} crore, "
    f"in {costliest_flat['society']}."
)


# Question 2: Which locality has the highest average price?
locality_prices = (
    df.groupby("locality")["price"]
    .agg(["mean", "count"])
)

# Consider localities with at least 10 listings
locality_prices = locality_prices[locality_prices["count"] >= 10]

highest_avg_price_locality = locality_prices["mean"].idxmax()

print("\n2. LOCALITY WITH HIGHEST AVERAGE PRICE")
print(f"{highest_avg_price_locality}")


# Question 3: Which locality has the highest rate per sq. ft.?
locality_rates = (
    df.groupby("locality")["rate_per_sqft"]
    .agg(["mean", "count"])
)

locality_rates = locality_rates[locality_rates["count"] >= 10]

highest_rate_locality = locality_rates["mean"].idxmax()

print("\n3. LOCALITY WITH HIGHEST RATE PER SQ. FT.")
print(f"{highest_rate_locality}")


# Question 4: Ready-to-move vs under-construction properties
status_prices = df.groupby("status")["price"].mean()

ready_to_move_avg = status_prices.get("ready to move")
under_construction_avg = status_prices.get("under construction")

print("\n4. PROPERTY STATUS PRICE COMPARISON")

if pd.notna(ready_to_move_avg) and pd.notna(under_construction_avg):
    print(f"Ready-to-move average: ₹{ready_to_move_avg / 10000000:.2f} crore")
    print(f"Under-construction average: ₹{under_construction_avg / 10000000:.2f} crore")

    if ready_to_move_avg > under_construction_avg:
        print("Ready-to-move properties have a higher average listing price.")
    else:
        print("Under-construction properties have a higher average listing price.")
else:
    print("Insufficient data for both property statuses.")


# Question 5: Do RERA-approved properties command a price premium?
rera_prices = df.groupby("rera_approval")["price"].mean()

approved_avg = rera_prices.get(True)
not_approved_avg = rera_prices.get(False)

print("\n5. RERA APPROVAL PRICE COMPARISON")

if pd.notna(approved_avg) and pd.notna(not_approved_avg):
    print(f"RERA-approved average: ₹{approved_avg / 10000000:.2f} crore")
    print(f"Not-approved average: ₹{not_approved_avg / 10000000:.2f} crore")

    if approved_avg > not_approved_avg:
        print("RERA-approved listings have a higher average price.")
    else:
        print("RERA-approved listings do not have a higher average price.")
else:
    print("Insufficient data for both RERA categories.")


# Question 6: How does area impact price?
print("\n6. AREA AND PROPERTY PRICE")
print("Analysing the relationship using a scatter plot.")


# Question 7: Which BHK configuration is most expensive?
# Exclude unrealistic BHK values for this comparison
valid_bhk_df = df[df["bhk_count"].between(1, 10)]

bhk_prices = valid_bhk_df.groupby("bhk_count")["price"].mean()

most_expensive_bhk = bhk_prices.idxmax()

print("\n7. MOST EXPENSIVE BHK CONFIGURATION")
print(f"{most_expensive_bhk} BHK")


# Question 8: Which property type has the highest average price?
property_type_prices = df.groupby("flat_type")["price"].mean()

most_expensive_property_type = property_type_prices.idxmax()

print("\n8. PROPERTY TYPE WITH HIGHEST AVERAGE PRICE")
print(f"{most_expensive_property_type}")


# Question 9: Do certain builders price higher?
builder_prices = (
    df.dropna(subset=["company_name"])
    .groupby("company_name")["price"]
    .agg(["mean", "count"])
)

# Consider builders with at least 10 listings
builder_prices = builder_prices[builder_prices["count"] >= 10]

top_5_builders = builder_prices.sort_values(
    by="mean", ascending=False
).head(5)

print("\n9. TOP 5 BUILDERS BY AVERAGE PROPERTY PRICE")

for builder, row in top_5_builders.iterrows():
    print(
        f"{builder}: ₹{row['mean'] / 10000000:.2f} crore "
        f"({int(row['count'])} listings)"
    )


# Question 10: Are larger homes more expensive per sq. ft.?
print("\n10. AREA AND PRICE PER SQ. FT.")
print("Analysing the relationship using a scatter plot.")


# --------------------------------------------------
# 4. DATA VISUALISATIONS
# --------------------------------------------------

# Chart 1: Top 10 localities by average property price
top_localities = (
    locality_prices.sort_values("mean", ascending=False)
    .head(10)
    .sort_values("mean")
)

plt.figure(figsize=(12, 7))
sns.barplot(
    x=top_localities["mean"] / 10000000,
    y=top_localities.index
)
plt.title("Top 10 Gurgaon Localities by Average Property Price")
plt.xlabel("Average Property Price (₹ Crore)")
plt.ylabel("Locality")
plt.tight_layout()
plt.savefig("visualizations/01_top_localities.png", dpi=300)
plt.close()


# Chart 2: Average property price by BHK configuration
plt.figure(figsize=(10, 6))
sns.barplot(
    x=bhk_prices.index.astype(str),
    y=bhk_prices.values / 10000000
)
plt.title("Average Property Price by BHK Configuration")
plt.xlabel("BHK Configuration")
plt.ylabel("Average Price (₹ Crore)")
plt.tight_layout()
plt.savefig("visualizations/02_price_by_bhk.png", dpi=300)
plt.close()


# Chart 3: Property area vs property price
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=df,
    x="area",
    y=df["price"] / 10000000,
    alpha=0.5
)
plt.title("Relationship Between Property Area and Price")
plt.xlabel("Area (Square Feet)")
plt.ylabel("Property Price (₹ Crore)")
plt.tight_layout()
plt.savefig("visualizations/03_area_vs_price.png", dpi=300)
plt.close()


# Chart 4: Average property price by property type
plt.figure(figsize=(10, 6))
sns.barplot(
    x=property_type_prices.index,
    y=property_type_prices.values / 10000000
)
plt.title("Average Property Price by Property Type")
plt.xlabel("Property Type")
plt.ylabel("Average Price (₹ Crore)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("visualizations/04_price_by_property_type.png", dpi=300)
plt.close()


# Chart 5: Average property price by status
plt.figure(figsize=(9, 6))
sns.barplot(
    x=status_prices.index,
    y=status_prices.values / 10000000
)
plt.title("Average Property Price by Construction Status")
plt.xlabel("Property Status")
plt.ylabel("Average Price (₹ Crore)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("visualizations/05_price_by_status.png", dpi=300)
plt.close()


# Chart 6: Average property price by RERA approval
plt.figure(figsize=(9, 6))
sns.barplot(
    x=rera_prices.index.map({
        True: "RERA Approved",
        False: "Not RERA Approved"
    }),
    y=rera_prices.values / 10000000
)
plt.title("Average Property Price by RERA Approval")
plt.xlabel("RERA Approval")
plt.ylabel("Average Price (₹ Crore)")
plt.tight_layout()
plt.savefig("visualizations/06_price_by_rera.png", dpi=300)
plt.close()


# Chart 7: Area vs price per square foot
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=df,
    x="area",
    y="rate_per_sqft",
    alpha=0.5
)
plt.title("Relationship Between Area and Price per Square Foot")
plt.xlabel("Area (Square Feet)")
plt.ylabel("Price per Square Foot (₹)")
plt.tight_layout()
plt.savefig("visualizations/07_area_vs_rate.png", dpi=300)
plt.close()


print("\nAll 7 visualisations have been saved in the 'visualizations' folder.")
