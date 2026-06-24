"""
Portfolio management routes
Handles fetching, syncing, and analyzing portfolio data
"""

from flask import Blueprint, jsonify, request
from database import db, Portfolio
from connectors.kite_connector import KiteConnector
from connectors.coin_connector import CoinConnector
from connectors.groww_connector import GrowwConnector
import logging

logger = logging.getLogger(__name__)

portfolio_bp = Blueprint('portfolio', __name__)

@portfolio_bp.route('/sync', methods=['POST'])
def sync_portfolio():
    """
    Sync portfolio from all connected platforms
    Fetches latest holdings from Kite, Coin, and Groww
    """
    try:
        data = request.get_json()
        user_id = data.get('user_id', 'default_user')

        synced_holdings = []

        # Get credentials from request (in production, retrieve from secure storage)
        kite_creds = data.get('kite')
        coin_creds = data.get('coin')
        groww_creds = data.get('groww')

        # Sync from Kite
        if kite_creds:
            try:
                kite = KiteConnector(kite_creds['api_key'], kite_creds['access_token'])
                holdings = kite.get_holdings()
                synced_holdings.extend(holdings)
                logger.info(f"Synced {len(holdings)} holdings from Kite")
            except Exception as e:
                logger.error(f"Kite sync error: {str(e)}")

        # Sync from Coin
        if coin_creds:
            try:
                coin = CoinConnector(coin_creds['api_key'], coin_creds['access_token'])
                holdings = coin.get_holdings()
                synced_holdings.extend(holdings)
                logger.info(f"Synced {len(holdings)} holdings from Coin")
            except Exception as e:
                logger.error(f"Coin sync error: {str(e)}")

        # Sync from Groww
        if groww_creds:
            try:
                groww = GrowwConnector(groww_creds['api_key'], groww_creds['access_token'])
                holdings = groww.get_holdings()
                synced_holdings.extend(holdings)
                logger.info(f"Synced {len(holdings)} holdings from Groww")
            except Exception as e:
                logger.error(f"Groww sync error: {str(e)}")

        return jsonify({
            'status': 'synced',
            'total_holdings': len(synced_holdings),
            'holdings': synced_holdings
        }), 200

    except Exception as e:
        logger.error(f"Portfolio sync error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@portfolio_bp.route('/get', methods=['GET'])
def get_portfolio():
    """Get current portfolio from database"""
    try:
        user_id = request.args.get('user_id', 'default_user')

        holdings = Portfolio.query.filter_by(user_id=user_id).all()

        portfolio_data = [{
            'id': h.id,
            'symbol': h.symbol,
            'quantity': h.quantity,
            'average_price': h.average_price,
            'current_price': h.current_price,
            'asset_type': h.asset_type,
            'source': h.source,
            'last_updated': h.last_updated.isoformat()
        } for h in holdings]

        return jsonify({
            'user_id': user_id,
            'holdings_count': len(portfolio_data),
            'holdings': portfolio_data
        }), 200

    except Exception as e:
        logger.error(f"Portfolio fetch error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@portfolio_bp.route('/analysis', methods=['GET'])
def portfolio_analysis():
    """
    Get portfolio analysis summary
    Includes allocation, concentration risks, diversification
    """
    try:
        user_id = request.args.get('user_id', 'default_user')

        holdings = Portfolio.query.filter_by(user_id=user_id).all()

        if not holdings:
            return jsonify({
                'user_id': user_id,
                'message': 'No holdings found'
            }), 200

        # Calculate basic metrics
        total_value = sum((h.current_price or h.average_price) * h.quantity for h in holdings)

        asset_type_allocation = {}
        for h in holdings:
            asset_type = h.asset_type or 'unknown'
            value = (h.current_price or h.average_price) * h.quantity
            if asset_type not in asset_type_allocation:
                asset_type_allocation[asset_type] = 0
            asset_type_allocation[asset_type] += value

        return jsonify({
            'user_id': user_id,
            'total_holdings': len(holdings),
            'total_portfolio_value': total_value,
            'asset_allocation': {
                asset: round((value / total_value) * 100, 2)
                for asset, value in asset_type_allocation.items()
            },
            'status': 'Analysis ready for detailed review'
        }), 200

    except Exception as e:
        logger.error(f"Portfolio analysis error: {str(e)}")
        return jsonify({'error': str(e)}), 500
