import logging
import os
from logging.handlers import RotatingFileHandler

LOG_FILE = "bot.log"
MAX_BYTES = 5 * 1024 * 1024   # 5 MB per log file
BACKUP_COUNT = 3               # Keep last 3 rotated files


def setup_logger(log_level=logging.INFO):
    """
    Configures the root logger with:
      - Rotating file handler  → bot.log  (max 5 MB, 3 backups)
      - Console (stream) handler for real-time output

    Args:
        log_level : Logging level (default: INFO)
    """

    logger = logging.getLogger()
    logger.setLevel(log_level)

    formatter = logging.Formatter(
        fmt="%(asctime)s  [%(levelname)-8s]  %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # --- Rotating File Handler ---
    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=MAX_BYTES,
        backupCount=BACKUP_COUNT,
        encoding="utf-8",
    )
    file_handler.setLevel(log_level)
    file_handler.setFormatter(formatter)

    # --- Console Handler ---
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)   # Only warnings+ to terminal
    console_handler.setFormatter(formatter)

    # Avoid duplicate handlers on re-import
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
