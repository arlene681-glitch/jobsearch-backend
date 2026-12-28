import os


class BaseConfig:
  DEBUG = False
  TESTING = False
  SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")
  JWT_SECRET = os.environ.get("JWT_SECRET")


class DevelopmentConfig(BaseConfig):
  DEBUG = True
  SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or "sqlite:///dev.db"


class TestingConfig(BaseConfig):
  DEBUG = False
  TESTING = True


class ProductionConfig(BaseConfig):
  DEBUG = False


config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}

DEFAULT_CONFIG = "development"
