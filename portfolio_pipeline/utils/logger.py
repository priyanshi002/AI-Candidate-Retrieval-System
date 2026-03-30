from loguru import logger
import sys

# Remove default logger
logger.remove()

# Add console logging
logger.add(
    sys.stdout,
    format="{time:HH:mm:ss} | {level} | {message}",
    level="INFO"
)

# Add file logging
logger.add(
    "logs/pipeline.log",
    rotation="5 MB",
    retention="10 days",
    level="INFO"
)

def get_logger():
    return logger