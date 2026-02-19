# Fixed code here

# utils/helpers.py

import os
import logging
from datetime import datetime

def log_message(message, level='info'):
    """
    Logs a message with the specified level.

    Args:
        message (str): The message to log.
        level (str, optional): The logging level. Defaults to 'info'.
    """
    levels = {
        'debug': logging.DEBUG,
        'info': logging.INFO,
        'warning': logging.WARNING,
        'error': logging.ERROR,
        'critical': logging.CRITICAL,
    }
    
    logger = logging.getLogger(__name__)
    log_level = levels.get(level.lower(), logging.INFO)
    logger.setLevel(log_level)
    
    # Create file handler which logs even debug messages
    fh = logging.FileHandler('app.log')
    fh.setLevel(logging.DEBUG)
    
    # Create formatter and add it to the handlers
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    fh.setFormatter(formatter)
    
    logger.addHandler(fh)
    
    if level.lower() == 'debug':
        logger.debug(message)
    elif level.lower() == 'info':
        logger.info(message)
    elif level.lower() == 'warning':
        logger.warning(message)
    elif level.lower() == 'error':
        logger.error(message)
    elif level.lower() == 'critical':
        logger.critical(message)

def get_timestamp():
    """
    Returns the current timestamp as a string in the format '%Y-%m-%d %H:%M:%S'.
    
    Returns:
        str: The current timestamp.
    """
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

def is_valid_email(email):
    """
    Checks if the provided email address is valid.

    Args:
        email (str): The email address to validate.

    Returns:
        bool: True if the email is valid, False otherwise.
    """
    import re
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if re.match(pattern, email):
        return True
    return False

def read_config(file_path):
    """
    Reads a configuration file and returns its contents as a dictionary.

    Args:
        file_path (str): The path to the configuration file.

    Returns:
        dict: A dictionary containing the configuration settings.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Config file '{file_path}' does not exist.")
    
    with open(file_path, 'r') as file:
        config = {}
        for line in file:
            line = line.strip()
            if line and '=' in line:
                key, value = line.split('=', 1)
                config[key.strip()] = value.strip().strip('"\'')
        return config