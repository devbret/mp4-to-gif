import logging
from pathlib import Path

DEFAULT_LOG_FILE = Path(__file__).parent.parent / "conversion.log"


def configure_logging(log_file):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
