import polars as pl

# Step 1: Read cleaned data
df = pl.scan_csv("data/processed/cleaned_events.csv")

# Step 2: Analyse purchase events
purchase_analysis = (
    df.filter(pl.col("event_type") == "purchase")
    .select([
        pl.len().alias("total_purchases"),
        pl.col("price").sum().alias("total_purchase_value"),
        pl.col("price").mean().alias("average_purchase_value")
    ])
    .collect()
)

# Step 3: Display results
print("\n--- PURCHASE ANALYSIS ---")
print(purchase_analysis)

# Step 4: Find top 10 purchased products

top_products = (
    df.filter(pl.col("event_type") == "purchase")
    .group_by("product_id")
    .agg(pl.len().alias("total_purchases"))
    .sort("total_purchases", descending=True)
    .head(10)
    .collect()
)

print("\n--- TOP 10 PURCHASED PRODUCTS ---")
print(top_products)

# Step 5: Find top 10 purchased brands

top_brands = (
    df.filter(pl.col("event_type") == "purchase")
    .group_by("brand")
    .agg(pl.len().alias("total_purchases"))
    .sort("total_purchases", descending=True)
    .head(10)
    .collect()
)

print("\n--- TOP 10 PURCHASED BRANDS ---")
print(top_brands)

# Step 6: Calculate revenue by brand

brand_revenue = (
    df.filter(pl.col("event_type") == "purchase")
    .group_by("brand")
    .agg(
        pl.col("price").sum().alias("total_revenue")
    )
    .sort("total_revenue", descending=True)
    .head(10)
    .collect()
)

print("\n--- TOP 10 BRANDS BY REVENUE ---")
print(brand_revenue)

# Step 7: Daily purchase trends

daily_purchases = (
    df.filter(pl.col("event_type") == "purchase")
    .with_columns(
        pl.col("event_time").str.to_datetime(
            format="%Y-%m-%d %H:%M:%S UTC"
        ).alias("event_time")
    )
    .group_by(
        pl.col("event_time").dt.date().alias("purchase_date")
    )
    .agg(
        pl.len().alias("total_purchases"),
        pl.col("price").sum().alias("daily_revenue")
    )
    .sort("purchase_date")
    .collect()
)

print("\n--- DAILY PURCHASE TRENDS ---")
print(daily_purchases.head(10))

# Step 8: Top 10 customers by purchases

top_customers = (
    df.filter(pl.col("event_type") == "purchase")
    .group_by("user_id")
    .agg([
        pl.len().alias("total_purchases"),
        pl.col("price").sum().alias("total_spent")
    ])
    .sort("total_purchases", descending=True)
    .head(10)
    .collect()
)

print("\n--- TOP 10 CUSTOMERS ---")
print(top_customers)

# Step 9: Save daily purchase trends

daily_purchases.write_csv(
    "data/processed/daily_purchase_trends.csv"
)

print("\nDaily purchase trends saved successfully!")

# Step 10: Export analysis results

top_products.write_csv("data/processed/top_products.csv")

top_brands.write_csv("data/processed/top_brands.csv")

brand_revenue.write_csv("data/processed/brand_revenue.csv")

top_customers.write_csv("data/processed/top_customers.csv")

print("\nAll analysis results exported successfully!")