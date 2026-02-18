import logging
import sys

def setup_logger():
    logger = logging.getLogger('http_server')
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger

def log_request(logger, method, path, status, duration):
    logger.info(f'"{method} {path}" {status} {duration:.3f}s')