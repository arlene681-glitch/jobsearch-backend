from dotenv import load_dotenv

load_dotenv()

from flask import Flask
from .config import DEFAULT_CONFIG, config_by_name
from .extensions import db, migrate


def create_app(config_name=None):
  app = Flask(__name__)

  env = config_name or DEFAULT_CONFIG
  config_class = config_by_name[env]
  app.config.from_object(config_class)

  print("DB URI from config:", app.config["SQLALCHEMY_DATABASE_URI"])

  db.init_app(app)
  migrate.init_app(app, db)

  from .main.routes import main_bp

  app.register_blueprint(main_bp)

  return app
