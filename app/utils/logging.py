from loguru import logger
import sys

def setup_logging():
    logger.remove()  # Remove the default logger
    logger.add(sys.stderr, level="INFO", format="{time} {level} {message}", backtrace=True, colorize=True, diagnose=True)
    return logger
    