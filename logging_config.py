import logging
import os
from pythonjsonlogger import jsonlogger
from config import Config

def setup_logging():
    log_level = getattr(logging, Config.LOG_LEVEL)
    logger = logging.getLogger()
    logger.setLevel(log_level)
    logHandler = logging.StreamHandler()
    formatter = jsonlogger.JsonFormatter('%(asctime)s %(levelname)s %(message)s')
    logHandler.setFormatter(formatter)
    logger.handlers = [logHandler]