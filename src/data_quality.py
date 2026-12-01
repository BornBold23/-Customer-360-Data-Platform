import polars as pl

# Step 1: Read the dataset
df = pl.scan_csv("data/raw/events.csv")

# Step 2: Check missing values
print("\n--- MISSING VALUES ---")

missing_values = df.select([
    pl.col(column).is_null().sum().alias(column)
    for column in df.collect_schema().names()
]).collect()

for column in missing_values.columns:
    print(f"{column}: {missing_values[column][0]} missing values")

# Step 3: Count different event types
print("\n--- EVENT TYPE COUNTS ---")

event_counts = (
    df.group_by("event_type")
    .agg(pl.len().alias("total_events"))
    .sort("total_events", descending=True)
    .collect()
)

print(event_counts)

# Step 4: Check price statistics
print("\n--- PRICE STATISTICS ---")

price_stats = df.select([
    pl.col("price").min().alias("minimum_price"),
    pl.col("price").max().alias("maximum_price"),
    pl.col("price").mean().alias("average_price")
]).collect()

print(price_stats.row(0, named=True))

# Step 5: Investigate negative prices

print("\n--- NEGATIVE PRICE ANALYSIS ---")

negative_prices = (
    df.filter(pl.col("price") < 0)
    .select([
        pl.len().alias("negative_price_records")
    ])
    .collect()
)

print(negative_prices)

# Check duplicate records
df = pl.scan_csv("data/processed/cleaned_events.csv")

duplicate_count = (
    df.select(
        pl.struct(pl.all()).is_duplicated().sum().alias("duplicate_records")
    )
    .collect()
)

print("\n--- DUPLICATE RECORDS ---")
print(duplicate_count)

# Count unique records
unique_count = (
    df.unique()
    .select(pl.len())
    .collect()
    .item()
)

print("\n--- UNIQUE RECORDS ---")
print(unique_count)