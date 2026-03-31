# main.py
import argparse
from pyspark.sql import SparkSession
from utils.config_loader import load_config
from pipelines.silver_pipeline import SilverRatpStopsPipeline

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--env", default="dev")
    parser.add_argument("--pipeline", required=True)
    args = parser.parse_args()

    spark = SparkSession.builder.getOrCreate()
    config = load_config(args.env, args.pipeline)  # charge dev.yml ou prod.yml

    pipelines = {
        "silver_ratp_stops": SilverRatpStopsPipeline,
    }

    pipeline_cls = pipelines[args.pipeline]
    pipeline_cls(spark, config).run()

if __name__ == "__main__":
    main()