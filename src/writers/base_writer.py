# Create writer base class that defines the common contract for all writers and the subclasses implement the details

from abc import ABC, abstractmethod
from pyspark.sql import DataFrame, SparkSession
from utils.logger import getlogger

class BaseWriter(ABC):
    """Contrat commun à tous les writers."""

    def __init__(self, spark: SparkSession, config: dict):
        self.spark = spark
        self.config = config
        self.logger = getlogger(self.__class__.__name__)

    @abstractmethod
    def write(self, df: DataFrame):
        """Méthode à implémenter pour écrire les données."""
        pass

    def save(self, df: DataFrame):
        """Méthode pour orchestrer le processus d'écriture des données."""
        self.logger.info(f"Writing to {self.config.get('destination')}")
        self.write(df)
        self.logger.info("Data written successfully.")