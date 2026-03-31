# Create DeltaWriter class that implements the BaseWriter contract to write data to a Delta Lake table

from pyspark.sql import DataFrame, SparkSession
from writers.base_writer import BaseWriter


class DeltaWriter(BaseWriter):
    """Writer for Delta Lake tables."""

    def write(self, df: DataFrame):
        """Implémentation de la méthode d'écriture pour les tables Delta Lake."""
        destination_path = self.config.get('destination')
        if not destination_path:
            self.logger.error("Destination path is not provided in the configuration.")
            raise ValueError("Destination path is required.")
        
        self.logger.info(f"Writing data to Delta Lake at: {destination_path}")
        df.write.format("delta").mode("overwrite").save(destination_path)