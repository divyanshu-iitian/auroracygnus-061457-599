# utils/config.py

import os

class Config:
    """
    Configuration class for setting up environment variables and configurations.
    """

    @property
    def DEBUG(self) -> bool:
        """
        Define whether the application should run in debug mode.
        
        Returns:
            bool: True if running in debug mode, False otherwise.
        """
        return os.getenv('DEBUG', 'False').lower() == 'true'

    @property
    def DATABASE_URI(self) -> str:
        """
        Get the database URI from environment variables.
        
        Returns:
            str: The database URI or a default value if not set.
        """
        return os.getenv('DATABASE_URI', 'sqlite:///development.db')

    @property
    def SECRET_KEY(self) -> str:
        """
        Get the secret key for security purposes.
        
        Returns:
            str: The secret key from environment variables.
        """
        return os.getenv('SECRET_KEY', 'your_secret_key_here')

    @property
    def TOKEN_EXPIRATION_MINUTES(self) -> int:
        """
        Define the token expiration time in minutes.
        
        Returns:
            int: The token expiration time in minutes.
        """
        return int(os.getenv('TOKEN_EXPIRATION_MINUTES', 60))

    @property
    def LOG_LEVEL(self) -> str:
        """
        Get the logging level from environment variables.
        
        Returns:
            str: The logging level. Default is 'INFO'.
        """
        return os.getenv('LOG_LEVEL', 'INFO').upper()

    def __init__(self):
        """
        Initialize the Config instance and validate required settings.
        """
        self.validate_config()

    def validate_config(self):
        """
        Validate necessary environment variables and configurations.
        
        Raises:
            ValueError: If any critical configuration is missing or invalid.
        """
        if not self.SECRET_KEY:
            raise ValueError("SECRET_KEY must be set in the environment variables.")

# End of utils/config.py