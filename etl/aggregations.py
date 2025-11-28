from pyspark.sql import DataFrame
from pyspark.sql.functions import col, sum as spark_sum, count as spark_count


def aggregate_data(df: DataFrame) -> DataFrame:
    """
    Example aggregation:
    - Group by 'category'
    - Compute total_amount and record_count
    Adapt group-by columns and metrics for your dataset.
    """
    if "category" not in df.columns or "amount" not in df.columns:
        # If your schema is different, adjust here
        raise ValueError(
            "Expected columns 'category' and 'amount' for aggregation. "
            "Please update aggregate_data() for your schema."
        )

    agg_df = (
        df.groupBy("category")
        .agg(
            spark_sum(col("amount")).alias("total_amount"),
            spark_count("*").alias("record_count")
        )
    )

    print("Aggregation completed.")
    return agg_df
