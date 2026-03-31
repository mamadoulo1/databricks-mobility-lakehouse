# transport_pipeline/pipelines/base_pipeline.py
from abc import ABC, abstractmethod

class BasePipeline(ABC):

    def __init__(self, spark, config: dict):
        self.spark = spark
        self.config = config

    @abstractmethod
    def extract(self): ...

    @abstractmethod
    def transform(self, df): ...

    @abstractmethod
    def load(self, df): ...

    def run(self):
        """Template Method : ETL séquentiel avec gestion d'erreur."""
        try:
            df_raw   = self.extract()
            df_clean = self.transform(df_raw)
            self.load(df_clean)
        except Exception as e:
            raise RuntimeError(f"Pipeline {self.__class__.__name__} failed: {e}") from e