import polars as pl

# Read the raw dataset
df = pl.scan_csv("data/raw/events.csv")

# Separate records with negative prices
invalid_data = df.filter(pl.col("price") < 0)

clean_data = (
    df
    .filter(pl.col("price") >= 0)
 .with_columns([
    pl.col("brand").fill_null("Unknown"),
    pl.col("user_session").fill_null("Unknown"),
    pl.col("category_code").fill_null("Unknown")
])
)

# Save invalid records in quarantine
invalid_data.sink_csv("data/quarantine/invalid_prices.csv")

# Save valid records in processed
clean_data.sink_csv("data/processed/cleaned_events.csv")

print("Data cleaning completed successfully!")

# Verify the number of records
cleaned_df = pl.scan_csv("data/processed/cleaned_events.csv")
quarantine_df = pl.scan_csv("data/quarantine/invalid_prices.csv")

print("VALID RECORDS:", cleaned_df.select(pl.len()).collect().item())
print("INVALID RECORDS:", quarantine_df.select(pl.len()).collect().item())

# Check missing values after cleaning
cleaned_df = pl.scan_csv("data/processed/cleaned_events.csv")

missing_check = cleaned_df.select([
    pl.col("brand").is_null().sum().alias("missing_brand"),
    pl.col("user_session").is_null().sum().alias("missing_session")
]).collect()

print("\n--- MISSING VALUES AFTER CLEANING ---")
print(missing_check)

# Verify missing values after cleaning
cleaned_df = pl.scan_csv("data/processed/cleaned_events.csv")

missing_check = cleaned_df.select([
    pl.col("brand").is_null().sum().alias("missing_brand"),
    pl.col("user_session").is_null().sum().alias("missing_session"),
    pl.col("category_code").is_null().sum().alias("missing_category")
]).collect()

print("\n--- MISSING VALUES AFTER CLEANING ---")
print(missing_check)

# Remove exact duplicate records
clean_data = clean_data.unique(maintain_order=True)