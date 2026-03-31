# gtfs_reader class that inherits from BaseReader and implements the read method to read data from a GTFS source.
from pyspark.sql import DataFrame
from readers.base_reader import BaseReader
from utils.schema_utils import get_ratp_stops_schema

class GTFSReader(BaseReader):
    """Reader for GTFS sources."""

    def read(self) -> DataFrame:
        """Implémentation de la méthode de lecture pour les sources GTFS."""
        source_path = self.config.get('source')
        schema = get_ratp_stops_schema()
        if not source_path:
            self.logger.error("Source path is not provided in the configuration.")
            raise ValueError("Source path is required.")
        
        self.logger.info(f"Reading data from GTFS source at: {source_path}")
        df = self.spark.read.format("csv").schema(schema).option("header", "true").option("encoding", "UTF-8").load(source_path)
        return df