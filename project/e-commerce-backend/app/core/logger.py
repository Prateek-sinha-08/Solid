import logging
from datetime import datetime
from pathlib import Path

#project root directory
BASE_DIR = Path(__file__).resolve().parents[2] # Go up two levels to reach the project root

#log dir
LOG_DIR = BASE_DIR / "logs"

#generate unique log file for every server startup
STARTUPT_TIME = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
LOG_FILE = LOG_DIR / f"app_{STARTUPT_TIME}.log"

def configure_logging() -> None:
    """
    Configure centralized application logging.
    Logs are written to:
    1. console
    2. A new timestamped log file for every server startup
    """
    LOG_DIR.mkdir(parents=True, exist_ok=True)  # Ensure the log directory exists

    log = logging.getLogger("ecommerce_app")
    log.setLevel(logging.DEBUG) # Set the logging level to DEBUG

    # prevent duplicate log output
    log.propagate = False

    #avoid adding multiple handlers if configure_logging is called multiple times
    if log.handlers:
        return

    #common log format
    formatter = logging.Formatter(
        fmt=(
            "%(asctime)s | %(levelname)s | "
            "%(name)s | %(filename)s:%(lineno)d | %(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    #console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)  # Set the console logging level to INFO
    console_handler.setFormatter(formatter)

    #timestamped file handler
    file_handler = logging.FileHandler(
        filename = LOG_FILE,
        mode = "a", #append mode
        encoding = "utf-8"
    )

    file_handler.setLevel(logging.DEBUG)  # Set the file logging level to DEBUG
    file_handler.setFormatter(formatter)

    #register handlers
    log.addHandler(console_handler)
    log.addHandler(file_handler)

    log.info(f"Logging configured. Log file: {LOG_FILE}")

def get_logger(module_name: str) -> logging.Logger:
    """
    Get a logger instance for the specified module.
    :param module_name: Name of the module for which the logger is requested.
    :return: Configured logger instance.
    """
    # configure_logging()  # Ensure logging is configured ## called in main.py lifespan
    return logging.getLogger(f"ecommerce_app.{module_name}")
