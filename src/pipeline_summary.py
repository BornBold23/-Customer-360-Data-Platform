import polars as pl

# Read original and cleaned datasets
raw_df = pl.scan_csv("data/raw/events.csv")
cleaned_df = pl.scan_csv("data/processed/cleaned_events.csv")

# Count records
total_raw = raw_df.select(pl.len()).collect().item()

total_cleaned = cleaned_df.select(pl.len()).collect().item()

invalid_records = total_raw - total_cleaned

# Count duplicate records
duplicate_records = (
    cleaned_df
    .select(
        pl.struct(pl.all()).is_duplicated().sum()
        .alias("duplicates")
    )
    .collect()
    .item()
)

# Count unique records
unique_records = (
    cleaned_df.unique()
    .select(pl.len())
    .collect()
    .item()
)

# Create summary report
summary = pl.DataFrame({
    "Metric": [
        "Total Raw Records",
        "Valid Records",
        "Invalid Records Removed",
        "Duplicate Records",
        "Unique Records"
    ],
    "Count": [
        total_raw,
        total_cleaned,
        invalid_records,
        duplicate_records,
        unique_records
    ]
})

# Display report
print("\n========== PIPELINE SUMMARY ==========")
print(summary)

# Save report
summary.write_csv("data/processed/pipeline_summary.csv")

print("\nPipeline summary saved successfully!")