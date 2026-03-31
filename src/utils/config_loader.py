# Create config loader utility to load configuration from a YAML file and provide it to the readers, transformers, and writers

import yaml
import logging

class ConfigLoader:
    """Utility class to load configuration from a YAML file."""

    def __init__(self, config_path: str):
        self.config_path = config_path
        self.logger = logging.getLogger(self.__class__.__name__)

    def load_config(self) -> dict:
        """Load configuration from the specified YAML file."""
        try:
            with open(self.config_path, 'r') as file:
                config = yaml.safe_load(file)
                self.logger.info(f"Configuration loaded successfully from {self.config_path}")
                return config
        except Exception as e:
            self.logger.error(f"Failed to load configuration: {e}")
            raise e
