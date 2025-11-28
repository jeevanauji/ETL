from pyspark.sql import SparkSession
from etl.ingestion import load_raw_data
from etl.transformations import transform_data
from etl.aggregations import aggregate_data
import os
import pandas as pd


def create_spark_session(app_name: str = "BigDataETLPipeline") -> SparkSession:
    """Create Spark session without Hadoop/S3 configs."""
    return (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "4")
        .getOrCreate()
    )


def main():

    input_path = "data/raw/input_data.csv"

    clean_output_path = "outputs/clean_data"
    agg_output_path = "outputs/agg_data"

    # Create output folders
    os.makedirs(clean_output_path, exist_ok=True)
    os.makedirs(agg_output_path, exist_ok=True)

    spark = create_spark_session()

    # Debug path
    print("DEBUG PATH:", os.path.abspath(input_path))
    print("FILE EXISTS:", os.path.isfile(os.path.abspath(input_path)))

    # Step 1: Load data
    raw_df = load_raw_data(spark, input_path)

    # Step 2: Transform
    clean_df = transform_data(raw_df)
    print("After transformation:", clean_df.count(), "records")

    # Step 3: Aggregate
    agg_df = aggregate_data(clean_df)
    print("Aggregation completed.")

    # Step 4: Convert to Pandas and write WITHOUT Hadoop
    clean_pdf = clean_df.toPandas()
    agg_pdf = agg_df.toPandas()

    clean_pdf.to_csv(os.path.join(clean_output_path, "clean_output.csv"), index=False)
    agg_pdf.to_csv(os.path.join(agg_output_path, "agg_output.csv"), index=False)

    print("ETL pipeline completed successfully (NO Hadoop).")

    spark.stop()


if __name__ == "__main__":
    main()
