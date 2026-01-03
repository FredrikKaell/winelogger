"""
Logging module for Reserving

Defines logging functions and writes to logfiles. 
"""

import logging
from datetime import date

from winelog import config


def _setup_logger():
    """
    Configure and return logger for Reserving
    """

    logger = logging.getLogger("Winelog")
    logger.setLevel(logging.DEBUG)

    if logger.handlers:
        return logger

    try:
        log_dir = config.LOG_DIR

        log_filename = f"reserving_{date.today().strftime("%Y%m%d")}.log"
        log_file = log_dir / log_filename

        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)

        file_format = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_format)

        logger.addHandler(file_handler)

    except Exception as e:  # pylint: disable=broad-except
        # If file logging fails, continue with console only
        # pylint: disable=logging-fstring-interpolation
        logger.warning(f"Could not setup file logging: {e}")

    return logger


_logger = _setup_logger()

# === PUBLIC API FUNCTIONS ===
# These provide a simple interface for other modules to use


def log(msg):
    """
    Log an info message (backward compatible with old utils.log).

    Args:
        msg: Message to log
    """
    _logger.info(msg)


def debug(msg):
    """
    Log a debug message (detailed info for developers).

    Args:
        msg: Debug message
    """
    _logger.debug(msg)


def info(msg):
    """
    Log an info message (normal operation).

    Args:
        msg: Info message
    """
    _logger.info(msg)


def warning(msg):
    """
    Log a warning message (something unexpected but not critical).

    Args:
        msg: Warning message
    """
    _logger.warning(msg)


def error(msg):
    """
    Log an error message (something failed).

    Args:
        msg: Error message
    """
    _logger.error(msg)


def critical(msg):
    """
    Log a critical message (severe error, possible shutdown).

    Args:
        msg: Critical error message
    """
    _logger.critical(msg)
