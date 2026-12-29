import logging

class Logger:

    @staticmethod
    def setup():
        # Logging Configuration
        logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(message)s")
