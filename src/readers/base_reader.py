# Classe abstraite définissant le squelette de base pour les lecteurs de données et les sous classes implémentent  les détails

from abc import ABC, abstractmethod
from pyspark.sql import DataFrame, SparkSession
from utils.logger import getlogger

class BaseReader(ABC):
    """Contrat commun à tous les readers."""

    def __init__(self, spark: SparkSession, config: dict):
        self.spark = spark
        self.config = config
        self.logger = getlogger(self.__class__.__name__)

    @abstractmethod
    def read(self) -> DataFrame:
        """Méthode à implémenter pour lire les données et retourner un DataFrame."""
        pass

    def validate(self, df: DataFrame) -> DataFrame:
        """Méthode optionnelle pour valider les données après lecture."""
        return df
    
    def load(self) -> DataFrame:
        """Méthode pour orchestrer la lecture et la validation des données."""
        self.logger.info(f"Reading from {self.config.get('source')}")
        df = self.read()
        self.logger.info("Data read successfully. Starting validation.")
        validated_df = self.validate(df)
        self.logger.info("Data validation completed.")
        return validated_df
