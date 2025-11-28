from pyspark.sql import DataFrame
from pyspark.sql.functions import col, trim, to_timestamp, when


def transform_data(df: DataFrame) -> DataFrame:
    """
    Apply cleaning and transformation logic.
    Adapt column names as per your dataset.
    Example assumes columns: id, category, amount, event_time.
    """

    # Example: standardize column names (if needed)
    # df = df.toDF(*[c.strip().lower() for c in df.columns])

    # Example cleaning:
    clean_df = df

    # Trim string columns
    for c in clean_df.dtypes:
        col_name, col_type = c
        if col_type == "string":
            clean_df = clean_df.withColumn(col_name, trim(col(col_name)))

    # Cast amount to double (if exists)
    if "amount" in clean_df.columns:
        clean_df = clean_df.withColumn("amount", col("amount").cast("double"))

    # Parse event_time to timestamp (if exists)
    if "event_time" in clean_df.columns:
        clean_df = clean_df.withColumn(
            "event_time",
            to_timestamp(col("event_time"))
        )

    # Drop rows with null critical fields (e.g., id)
    if "id" in clean_df.columns:
        clean_df = clean_df.filter(col("id").isNotNull())

    # Example: handle negative amounts
    if "amount" in clean_df.columns:
        clean_df = clean_df.withColumn(
            "amount",
            when(col("amount") < 0, 0).otherwise(col("amount"))
        )

    print(f"After transformation: {clean_df.count()} records")
    return clean_df
