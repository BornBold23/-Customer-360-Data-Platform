import polars as pl

# Location of our dataset
file_path = "data/raw/events.csv"

# Read the CSV file
df = pl.read_csv(file_path)

# Display first 5 records
print(df.head(5))

# Display dataset dimensions
print("Dataset Shape:", df.shape)

# Display column names
print("Column Names:", df.columns)

# Display data types
print("Data Types:", df.dtypes)