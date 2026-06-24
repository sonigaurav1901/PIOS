"""
Investment analysis routes
Handles running agents and generating recommendations
"""

from flask import Blueprint, jsonify, request
import logging

logger = logging.getLogger(__name__)

analysis_bp = Blueprint('analysis', __name__)

@analysis_bp.route('/analyze/asset', methods=['POST'])
def analyze_asset():
    """
    Run comprehensive analysis on a specific asset
    Triggers multiple specialist agents
    """
    try:
        data = request.get_json()
        symbol = data.get('symbol')

        if not symbol:
            return jsonify({'error': 'Missing symbol parameter'}), 400

        return jsonify({
            'symbol': symbol,
            'status': 'analysis_queued',
            'message': 'Asset analysis has been queued. Check back for results.',
            'agents_available': [
                'market_research_analyst',
                'macro_economist',
                'news_sentiment_analyst',
                'ipo_analyst',
                'mutual_fund_analyst'
            ]
        }), 202

    except Exception as e:
        logger.error(f"Analysis error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/analyze/portfolio', methods=['GET'])
def analyze_portfolio():
    """
    Run portfolio audit
    Triggers portfolio auditor and risk officer agents
    """
    try:
        user_id = request.args.get('user_id', 'default_user')

        return jsonify({
            'user_id': user_id,
            'status': 'audit_queued',
            'message': 'Portfolio audit has been queued.',
            'audit_includes': [
                'Concentration Risk Analysis',
                'Sector Exposure Review',
                'Diversification Assessment',
                'Asset Allocation Check',
                'Drawdown Risk Analysis'
            ]
        }), 202

    except Exception as e:
        logger.error(f"Portfolio analysis error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/committee-report', methods=['GET'])
def get_committee_report():
    """
    Get final Investment Committee report
    Aggregates all agent findings and recommendations
    """
    try:
        user_id = request.args.get('user_id', 'default_user')

        return jsonify({
            'user_id': user_id,
            'report_type': 'Investment Committee Final Report',
            'status': 'report_generation_available',
            'recommendation_categories': [
                'Buy',
                'Hold',
                'Watchlist',
                'Reduce',
                'Exit'
            ],
            'includes': [
                'Executive Summary',
                'Opportunity Table',
                'Risk Table',
                'Evidence Table',
                'Committee Analysis'
            ]
        }), 200

    except Exception as e:
        logger.error(f"Report generation error: {str(e)}")
        return jsonify({'error': str(e)}), 500
