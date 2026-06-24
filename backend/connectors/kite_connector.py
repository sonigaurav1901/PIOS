"""
Zerodha Kite API Connector
Fetches stock holdings and trading data from Kite
Documentation: https://kite.trade/
"""

import requests
from typing import Dict, List, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class KiteConnector:
    def __init__(self, api_key: str, access_token: str):
        """
        Initialize Kite connector

        Args:
            api_key: Kite API key
            access_token: Authenticated access token from Kite login
        """
        self.api_key = api_key
        self.access_token = access_token
        self.base_url = "https://api.kite.trade"
        self.headers = {
            'X-Kite-Version': '3',
            'Authorization': f'token {api_key}:{access_token}'
        }

    def get_holdings(self) -> List[Dict]:
        """
        Fetch all stock holdings from Kite account

        Returns:
            List of holding dictionaries with quantity, average price, etc.
        """
        try:
            url = f"{self.base_url}/portfolio/holdings"
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()

            holdings = response.json().get('data', [])
            parsed_holdings = []

            for holding in holdings:
                parsed_holdings.append({
                    'symbol': holding.get('tradingsymbol'),
                    'quantity': holding.get('quantity'),
                    'average_price': holding.get('average_price'),
                    'current_price': holding.get('last_price'),
                    'pnl': holding.get('pnl'),
                    'asset_type': 'stock',
                    'source': 'kite',
                    'last_updated': datetime.utcnow().isoformat()
                })

            return parsed_holdings

        except Exception as e:
            logger.error(f"Error fetching Kite holdings: {str(e)}")
            return []

    def get_positions(self) -> List[Dict]:
        """Fetch current open positions"""
        try:
            url = f"{self.base_url}/portfolio/positions"
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()

            return response.json().get('data', {}).get('net', [])

        except Exception as e:
            logger.error(f"Error fetching Kite positions: {str(e)}")
            return []

    def get_quote(self, symbols: List[str]) -> Dict:
        """
        Get current quote for symbols

        Args:
            symbols: List of trading symbols

        Returns:
            Dictionary of symbol quotes
        """
        try:
            params = {'i': ','.join(symbols)}
            url = f"{self.base_url}/quote"
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status()

            return response.json().get('data', {})

        except Exception as e:
            logger.error(f"Error fetching Kite quotes: {str(e)}")
            return {}

    def is_authenticated(self) -> bool:
        """Check if authentication is valid"""
        try:
            url = f"{self.base_url}/user/profile"
            response = requests.get(url, headers=self.headers)
            return response.status_code == 200
        except:
            return False
