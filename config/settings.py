import os

class Config:
    """Base configuration class."""

    SECRET_KEY: str = os.getenv('SECRET_KEY', 'default_secret_key')

    SQLALCHEMY_DATABASE_URI: str = os.getenv(
        'SQLALCHEMY_DATABASE_URI', 'sqlite:///app.db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False


class DevelopmentConfig(Config):
    """Development configuration class."""

    ENVIRONMENT: str = 'development'


class TestingConfig(Config):
    """Testing configuration class."""

    ENVIRONMENT: str = 'testing'
    TESTING: bool = True
    SQLALCHEMY_DATABASE_URI: str = os.getenv(
        'SQLALCHEMY_DATABASE_TEST_URI', 'sqlite:///app_test.db'
    )


class ProductionConfig(Config):
    """Production configuration class."""

    ENVIRONMENT: str = 'production'
    SECRET_KEY: str = os.getenv('SECRET_KEY', 'default_secret_key_in_production')

    SQLALCHEMY_DATABASE_URI: str = os.getenv(
        'SQLALCHEMY_DATABASE_URI', 'postgres://user:password@localhost/dbname'
    )


class ConfigFactory:
    """Class to create configuration objects based on the environment."""

    @staticmethod
    def get_config() -> Config:
        """Get a configuration object."""
        env = os.getenv('FLASK_ENV', 'development')
        if env == 'development':
            return DevelopmentConfig()
        elif env == 'testing':
            return TestingConfig()
        elif env == 'production':
            return ProductionConfig()
        else:
            raise ValueError(f"Unsupported environment: {env}")