"""
Authentication routes for connecting to investment platforms
Handles Kite, Coin, and Groww account linking
"""

from flask import Blueprint, jsonify, request
from connectors.kite_connector import KiteConnector
from connectors.coin_connector import CoinConnector
from connectors.groww_connector import GrowwConnector
import logging

logger = logging.getLogger(__name__)

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/connect/kite', methods=['POST'])
def connect_kite():
    """
    Connect Zerodha Kite account

    Request body:
    {
        "api_key": "your_kite_api_key",
        "access_token": "your_kite_access_token"
    }
    """
    try:
        data = request.get_json()
        api_key = data.get('api_key')
        access_token = data.get('access_token')

        if not api_key or not access_token:
            return jsonify({'error': 'Missing api_key or access_token'}), 400

        # Test connection
        connector = KiteConnector(api_key, access_token)
        if not connector.is_authenticated():
            return jsonify({'error': 'Authentication failed. Invalid credentials.'}), 401

        # Store credentials (in production, encrypt and store securely)
        # For now, return success
        return jsonify({
            'status': 'connected',
            'platform': 'kite',
            'message': 'Successfully connected to Kite account'
        }), 200

    except Exception as e:
        logger.error(f"Kite connection error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/connect/coin', methods=['POST'])
def connect_coin():
    """
    Connect Zerodha Coin account

    Request body:
    {
        "api_key": "your_coin_api_key",
        "access_token": "your_coin_access_token"
    }
    """
    try:
        data = request.get_json()
        api_key = data.get('api_key')
        access_token = data.get('access_token')

        if not api_key or not access_token:
            return jsonify({'error': 'Missing api_key or access_token'}), 400

        # Test connection
        connector = CoinConnector(api_key, access_token)
        if not connector.is_authenticated():
            return jsonify({'error': 'Authentication failed. Invalid credentials.'}), 401

        return jsonify({
            'status': 'connected',
            'platform': 'coin',
            'message': 'Successfully connected to Coin account'
        }), 200

    except Exception as e:
        logger.error(f"Coin connection error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/connect/groww', methods=['POST'])
def connect_groww():
    """
    Connect Groww account

    Request body:
    {
        "api_key": "your_groww_api_key",
        "access_token": "your_groww_access_token"
    }
    """
    try:
        data = request.get_json()
        api_key = data.get('api_key')
        access_token = data.get('access_token')

        if not api_key or not access_token:
            return jsonify({'error': 'Missing api_key or access_token'}), 400

        # Test connection
        connector = GrowwConnector(api_key, access_token)
        if not connector.is_authenticated():
            return jsonify({'error': 'Authentication failed. Invalid credentials.'}), 401

        return jsonify({
            'status': 'connected',
            'platform': 'groww',
            'message': 'Successfully connected to Groww account'
        }), 200

    except Exception as e:
        logger.error(f"Groww connection error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/status', methods=['GET'])
def auth_status():
    """Get authentication status for all platforms"""
    return jsonify({
        'kite': {'connected': False, 'platform': 'Zerodha Kite'},
        'coin': {'connected': False, 'platform': 'Zerodha Coin'},
        'groww': {'connected': False, 'platform': 'Groww'}
    }), 200
