# Delta reader class that inherits from BaseReader and implements the read method to read data from a Delta Lake source.

from pyspark.sql import DataFrame
from readers.base_reader import BaseReader

class DeltaReader(BaseReader):
    """Reader for Delta Lake sources."""

    def read(self) -> DataFrame:
        """Implémentation de la méthode de lecture pour les sources Delta Lake."""
        source_path = self.config.get('source')
        if not source_path:
            self.logger.error("Source path is not provided in the configuration.")
            raise ValueError("Source path is required.")
        
        self.logger.info(f"Reading data from Delta Lake at: {source_path}")
        df = self.spark.read.format("delta").load(source_path)
        return df