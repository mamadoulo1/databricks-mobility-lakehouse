# Schema utilities for handling data validation and transformation
from pyspark.sql import DataFrame
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, Timestamp

def get_ratp_stops_schema() -> StructType:
    """Returns the schema for RATP stops data."""
    return StructType([
        StructField("stop_id", StringType(), True),
        StructField("stop_name", StringType(), True),
        StructField("stop_lat", DoubleType(), True),
        StructField("stop_lon", DoubleType(), True),
        StructField("stop_desc", StringType(), True),
        StructField("created_at", Timestamp(), True),
        StructField("updated_at", Timestamp(), True)
    ])
