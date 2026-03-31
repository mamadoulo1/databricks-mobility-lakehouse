# silver_transformer is responsible for transforming the data from bronze to silver layer. It will implement the BaseTransformer and define the transform method to perform the necessary transformations on the data.

from transformers.base_transformer import BaseTransformer
from pyspark.sql import DataFrame
import pyspark.sql.functions as F

class RatpStopsTransformer(BaseTransformer):
    """Transformer for RATP stops data from bronze to silver layer."""

    def transform(self, df: DataFrame) -> DataFrame:
        """Implémentation de la méthode de transformation pour les données des arrêts RATP."""
        self.logger.info("Starting transformation of RATP stops data.")
        
        # Normalisation des noms d'arrêts
        transformed_df = (df
                          .withColumn("stop_name_normalized", self.normalize_str("stop_name"))
                          .withColumn("ingestion_ts", F.current_timestamp())
                          .filter(F.col("stop_id").isNotNull())
                          .dropDuplicates(["stop_id"])
        )
        
        # Sélection des colonnes pertinentes
        transformed_df = transformed_df.select(
            "stop_id",
            "stop_name",
            "stop_name_normalized",
            "stop_lat",
            "stop_lon",
            "ingestion_ts"
        )
        
        self.logger.info("Transformation completed successfully.")
        return transformed_df