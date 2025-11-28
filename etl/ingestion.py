from pyspark.sql import SparkSession, DataFrame

def load_raw_data(spark: SparkSession, input_path: str) -> DataFrame:
    print("DEBUG: Trying to load:", input_path)

    df = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .option("sep", ",")        # important
        .csv(input_path)
    )

    print("DEBUG: Columns loaded:", df.columns)
    print("DEBUG: Row count:", df.count())
    df.show(10, truncate=False)
    return df
