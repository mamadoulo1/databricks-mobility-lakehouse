# Create base transformer class that defines the common contract for all transformers and the subclasses implement the details

from abc import ABC, abstractmethod
from pyspark.sql import DataFrame
import pyspark.sql.functions as F
from utils.logger import getlogger
import unicodedata, re

class BaseTransformer(ABC):
    """Contrat commun à tous les transformers."""

    def __init__(self, config: dict):
        self.config = config
        self.logger = getlogger(self.__class__.__name__)

    @abstractmethod
    def transform(self, df: DataFrame) -> DataFrame:
        """Méthode à implémenter pour transformer les données et retourner un DataFrame."""
        pass

    @staticmethod
    def normalize_str(col_name: str) -> F.Column:
        """Déduplique ta logique normalize_str() en un seul endroit."""
        return F.regexp_replace(
            F.translate(F.upper(F.col(col_name)),
                        "ÀÂÄÉÈÊËÎÏÔÖÙÛÜ", "AAAEEEEIIOOUUU"),
            r"[^A-Z0-9 ]", ""
        )