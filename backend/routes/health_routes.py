"""Health check endpoints"""

from flask import Blueprint, jsonify

health_bp = Blueprint('health', __name__)

@health_bp.route('/status', methods=['GET'])
def status():
    """Check API status"""
    return jsonify({
        'status': 'healthy',
        'service': 'PIOS Backend',
        'version': '1.0.0'
    }), 200

@health_bp.route('/ready', methods=['GET'])
def ready():
    """Check if service is ready"""
    return jsonify({
        'ready': True,
        'timestamp': None
    }), 200
