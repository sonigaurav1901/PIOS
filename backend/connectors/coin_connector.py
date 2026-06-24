"""
Zerodha Coin API Connector
Fetches mutual fund holdings from Coin platform
Documentation: https://coin.zerodha.com/
"""

import requests
from typing import Dict, List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class CoinConnector:
    def __init__(self, api_key: str, access_token: str):
        """
        Initialize Coin connector

        Args:
            api_key: Coin API key
            access_token: Authenticated access token from Coin login
        """
        self.api_key = api_key
        self.access_token = access_token
        self.base_url = "https://api.coin.zerodha.com"
        self.headers = {
            'Authorization': f'Bearer {access_token}',
            'X-API-Key': api_key
        }

    def get_holdings(self) -> List[Dict]:
        """
        Fetch all mutual fund holdings from Coin account

        Returns:
            List of mutual fund holdings with units, cost, etc.
        """
        try:
            url = f"{self.base_url}/api/portfolio/holdings"
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()

            holdings = response.json().get('data', [])
            parsed_holdings = []

            for holding in holdings:
                parsed_holdings.append({
                    'symbol': holding.get('isin'),
                    'scheme_name': holding.get('fund_name'),
                    'quantity': holding.get('units'),
                    'average_price': holding.get('average_nav'),
                    'current_price': holding.get('last_nav'),
                    'nav_date': holding.get('nav_date'),
                    'asset_type': 'mutual_fund',
                    'source': 'coin',
                    'last_updated': datetime.utcnow().isoformat()
                })

            return parsed_holdings

        except Exception as e:
            logger.error(f"Error fetching Coin holdings: {str(e)}")
            return []

    def get_folio_details(self) -> List[Dict]:
        """Fetch detailed folio information"""
        try:
            url = f"{self.base_url}/api/portfolio/folios"
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()

            return response.json().get('data', [])

        except Exception as e:
            logger.error(f"Error fetching Coin folios: {str(e)}")
            return []

    def get_scheme_info(self, isin: str) -> Dict:
        """
        Get detailed information about a mutual fund scheme

        Args:
            isin: ISIN code of the mutual fund

        Returns:
            Scheme information dictionary
        """
        try:
            url = f"{self.base_url}/api/fund_info/{isin}"
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()

            return response.json().get('data', {})

        except Exception as e:
            logger.error(f"Error fetching scheme info: {str(e)}")
            return {}

    def is_authenticated(self) -> bool:
        """Check if authentication is valid"""
        try:
            url = f"{self.base_url}/api/portfolio/holdings"
            response = requests.get(url, headers=self.headers)
            return response.status_code == 200
        except:
            return False
