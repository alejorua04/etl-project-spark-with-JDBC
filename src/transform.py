from pyspark.sql.functions import col
from pyspark.sql.types import FloatType
from schemas import schema

def transform(spark, data):

    df = spark.createDataFrame(data, schema=schema)

    return df.select(
        'id',
        'name',
        'username',
        'email',
        col('address.street').alias('address_street'),
        col('address.suite').alias('address_suite'),
        col('address.city').alias('address_city'),
        col('address.zipcode').alias('address_zipcode'),
        col('address.geo.lat').cast(FloatType()).alias('address_geo_lat'),
        col('address.geo.lng').cast(FloatType()).alias('address_geo_lng'),
        'phone',
        'website',
        col('company.name').alias('company_name'),
        col('company.catchPhrase').alias('company_catchPhrase'),
        col('company.bs').alias('company_bs')
    )
    