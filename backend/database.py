from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Portfolio(db.Model):
    """User portfolio holdings"""
    __tablename__ = 'portfolio'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(50), nullable=False)
    symbol = db.Column(db.String(20), nullable=False)
    quantity = db.Column(db.Float, nullable=False)
    average_price = db.Column(db.Float, nullable=False)
    current_price = db.Column(db.Float)
    asset_type = db.Column(db.String(20))  # stock, mutual_fund, etf, etc
    source = db.Column(db.String(20))  # kite, coin, groww
    last_updated = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Analysis(db.Model):
    """Agent analysis results"""
    __tablename__ = 'analysis'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(50), nullable=False)
    asset_symbol = db.Column(db.String(20), nullable=False)
    agent_type = db.Column(db.String(50))  # market_research, macro_economist, etc
    analysis_result = db.Column(db.JSON)
    confidence_score = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class PortfolioAudit(db.Model):
    """Portfolio audit results"""
    __tablename__ = 'portfolio_audit'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(50), nullable=False)
    audit_result = db.Column(db.JSON)
    health_score = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Evidence(db.Model):
    """Evidence sources for recommendations"""
    __tablename__ = 'evidence'

    id = db.Column(db.Integer, primary_key=True)
    asset_symbol = db.Column(db.String(20), nullable=False)
    source = db.Column(db.String(100))
    trust_level = db.Column(db.String(20))  # high, medium, low
    content = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
