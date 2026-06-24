"""
PIOS Backend - Personal Investment Intelligence Operating System
Flask REST API for portfolio analysis and investment intelligence
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from config import DevelopmentConfig
from database import db
from connectors.kite_connector import KiteConnector
from connectors.coin_connector import CoinConnector
from connectors.groww_connector import GrowwConnector
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_app(config_class=DevelopmentConfig):
    """Application factory"""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    CORS(app)

    with app.app_context():
        db.create_all()

    # Register blueprints
    register_blueprints(app)

    return app

def register_blueprints(app):
    """Register API blueprints"""
    from routes.auth_routes import auth_bp
    from routes.portfolio_routes import portfolio_bp
    from routes.analysis_routes import analysis_bp
    from routes.health_routes import health_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(portfolio_bp, url_prefix='/api/portfolio')
    app.register_blueprint(analysis_bp, url_prefix='/api/analysis')
    app.register_blueprint(health_bp, url_prefix='/api/health')

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='127.0.0.1', port=5000)
