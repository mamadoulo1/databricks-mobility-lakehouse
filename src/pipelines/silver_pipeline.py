# silver_pipeline.py is responsible for orchestrating the extraction, transformation, and loading of data from the bronze layer to the silver layer. It will implement the BasePipeline and define the extract, transform, and load methods to perform the necessary operations on the data.

from pipelines.base_pipeline import BasePipeline
from readers.delta_reader import DeltaReader
from transformers.silver_transformer import RatpStopsTransformer
from writers.delta_writer import DeltaWriter

class SilverPipeline(BasePipeline):
    """Pipeline for processing RATP stops data from bronze to silver layer."""

    def extract(self):
        """Implémentation de la méthode d'extraction pour les données des arrêts RATP."""
        self.logger.info("Starting data extraction for Silver Pipeline.")
        reader = DeltaReader(self.spark, self.config)
        df = reader.load()
        self.logger.info("Data extraction completed successfully.")
        return df

    def transform(self, df):
        """Implémentation de la méthode de transformation pour les données des arrêts RATP."""
        self.logger.info("Starting data transformation for Silver Pipeline.")
        transformer = RatpStopsTransformer(self.spark, self.config)
        transformed_df = transformer.transform(df)
        self.logger.info("Data transformation completed successfully.")
        return transformed_df

    def load(self, df):
        """Implémentation de la méthode de chargement pour les données des arrêts RATP."""
        self.logger.info("Starting data loading for Silver Pipeline.")
        writer = DeltaWriter(self.spark, self.config)
        writer.write(df)
        self.logger.info("Data loading completed successfully.")
