"""
Groww API Connector
Fetches portfolio data from Groww investment platform
Documentation: https://www.groww.in/
"""

import requests
from typing import Dict, List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class GrowwConnector:
    def __init__(self, api_key: str, access_token: str):
        """
        Initialize Groww connector

        Args:
            api_key: Groww API key
            access_token: Authenticated access token from Groww login
        """
        self.api_key = api_key
        self.access_token = access_token
        self.base_url = "https://api.groww.in"
        self.headers = {
            'Authorization': f'Bearer {access_token}',
            'X-API-Key': api_key,
            'Content-Type': 'application/json'
        }

    def get_portfolio(self) -> Dict:
        """
        Fetch complete portfolio overview

        Returns:
            Portfolio dictionary with all holdings, value, returns, etc.
        """
        try:
            url = f"{self.base_url}/v1/portfolio/overview"
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()

            return response.json().get('data', {})

        except Exception as e:
            logger.error(f"Error fetching Groww portfolio: {str(e)}")
            return {}

    def get_holdings(self) -> List[Dict]:
        """
        Fetch all holdings from Groww account

        Returns:
            List of holdings including stocks, mutual funds, ETFs, etc.
        """
        try:
            url = f"{self.base_url}/v1/portfolio/holdings"
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()

            holdings = response.json().get('data', [])
            parsed_holdings = []

            for holding in holdings:
                parsed_holdings.append({
                    'symbol': holding.get('symbol') or holding.get('isin'),
                    'scheme_name': holding.get('name'),
                    'quantity': holding.get('quantity'),
                    'average_price': holding.get('investment_value'),
                    'current_price': holding.get('current_value'),
                    'returns': holding.get('returns'),
                    'asset_type': holding.get('asset_type'),  # stock, mutual_fund, etf
                    'source': 'groww',
                    'last_updated': datetime.utcnow().isoformat()
                })

            return parsed_holdings

        except Exception as e:
            logger.error(f"Error fetching Groww holdings: {str(e)}")
            return []

    def get_sips(self) -> List[Dict]:
        """Fetch all active SIP investments"""
        try:
            url = f"{self.base_url}/v1/sip/active"
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()

            return response.json().get('data', [])

        except Exception as e:
            logger.error(f"Error fetching Groww SIPs: {str(e)}")
            return []

    def get_asset_details(self, asset_id: str) -> Dict:
        """
        Get detailed information about an asset

        Args:
            asset_id: ID of the asset

        Returns:
            Asset details dictionary
        """
        try:
            url = f"{self.base_url}/v1/asset/{asset_id}/details"
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()

            return response.json().get('data', {})

        except Exception as e:
            logger.error(f"Error fetching asset details: {str(e)}")
            return {}

    def is_authenticated(self) -> bool:
        """Check if authentication is valid"""
        try:
            url = f"{self.base_url}/v1/user/profile"
            response = requests.get(url, headers=self.headers)
            return response.status_code == 200
        except:
            return False
