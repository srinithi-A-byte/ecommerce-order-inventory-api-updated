from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from pathlib import Path

db=SQLAlchemy()

def create_app(testing=False, database_uri=None):
 app=Flask(__name__)
 app.config.update(SQLALCHEMY_DATABASE_URI=database_uri or 'sqlite:///app.db',SQLALCHEMY_TRACK_MODIFICATIONS=False,TESTING=testing)
 db.init_app(app)
 from .routes import api
 app.register_blueprint(api)
 @app.get('/')
 def index(): return {'service': 'ecommerce_order_inventory', 'status': 'running', 'health': '/health', 'api_base': '/api/v1'}
 @app.get('/health')
 def health(): return {'status':'ok'}
 with app.app_context(): db.create_all()
 return app
