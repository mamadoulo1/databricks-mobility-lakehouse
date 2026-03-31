# Générer un logger pour l'application

import logging

def getlogger(name: str) -> logging.Logger:
    """Génère un logger configuré pour l'application."""
    logger = logging.getLogger(name)
    if not logger.hasHandlers():
        logger.setLevel(logging.INFO)
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger

# Exemple d'utilisation du logger
if __name__ == "__main__":
    logger = getlogger("ExampleLogger")
    logger.info("This is an info message.")
    logger.error("This is an error message.")