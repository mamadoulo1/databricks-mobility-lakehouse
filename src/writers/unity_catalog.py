# Unity Catalog writer for handling data persistence in Unity Catalog
from pyspark.sql import DataFrame
from writers.base_writer import BaseWriter

class UnityCatalogWriter(BaseWriter):
    """Writer for Unity Catalog tables."""

    def write(self, df: DataFrame):
        """Implémentation de la méthode d'écriture pour les tables Unity Catalog."""
        destination_table = self.config.get('destination')
        if not destination_table:
            self.logger.error("Destination table is not provided in the configuration.")
            raise ValueError("Destination table is required.")
        
        self.logger.info(f"Writing data to Unity Catalog table: {destination_table}")
        df.write.format("delta").mode("overwrite").saveAsTable(destination_table)