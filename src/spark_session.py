from pyspark.sql import SparkSession

def create_spark():

    spark = (
        SparkSession.builder
        .appName("ETL Project")
        .getOrCreate()
    )

    return spark