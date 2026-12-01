import polars as pl

# Read raw dataset
df = pl.scan_csv("data/raw/events.csv")

# Separate invalid records
invalid_data = df.filter(pl.col("price") < 0)

# Keep valid records and fill missing values
clean_data = (
    df
    .filter(pl.col("price") >= 0)
    .with_columns([
        pl.col("brand").fill_null("Unknown"),
        pl.col("user_session").fill_null("Unknown"),
        pl.col("category_code").fill_null("Unknown")
    ])
)

# Remove exact duplicate records
clean_data = clean_data.unique(maintain_order=True)

# Save invalid records
invalid_data.sink_csv("data/quarantine/invalid_prices.csv")

# Save final cleaned dataset
clean_data.sink_csv("data/processed/cleaned_events.csv")

print("Data cleaning completed successfully!")

# Verify record counts
cleaned_df = pl.scan_csv("data/processed/cleaned_events.csv")
quarantine_df = pl.scan_csv("data/quarantine/invalid_prices.csv")

print("UNIQUE CLEANED RECORDS:",
      cleaned_df.select(pl.len()).collect().item())

print("INVALID RECORDS:",
      quarantine_df.select(pl.len()).collect().item())

# Check missing values
missing_check = cleaned_df.select([
    pl.col("brand").is_null().sum().alias("missing_brand"),
    pl.col("user_session").is_null().sum().alias("missing_session"),
    pl.col("category_code").is_null().sum().alias("missing_category")
]).collect()

print("\n--- MISSING VALUES AFTER CLEANING ---")
print(missing_check)