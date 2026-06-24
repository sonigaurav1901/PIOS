"""
Base Agent Class - Foundation for all specialist agents
Implements core analysis patterns and evidence validation
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class BaseAgent(ABC):
    """
    Abstract base class for all specialist agents
    Enforces evidence-based analysis and confidence scoring
    """

    def __init__(self, agent_type: str):
        self.agent_type = agent_type
        self.analysis_timestamp = datetime.utcnow()

    @abstractmethod
    def analyze(self, data: Dict, context: Dict = None) -> Dict:
        """
        Analyze provided data and return evidence-based results

        Returns:
            {
                'recommendation': str,
                'confidence_score': float (0-100),
                'analysis': Dict,
                'evidence': List[Dict],
                'risks': List[str],
                'contradictions': List[str]
            }
        """
        pass

    def validate_evidence(self, source: str, data: any) -> Tuple[bool, str]:
        """
        Validate evidence against trust framework

        Trust Levels:
        - HIGH: Company reports, regulatory filings, official sources
        - MEDIUM: Reputed news, institutional research, verified experts
        - LOW: Social media, forums, unverified sources
        """
        high_trust_sources = [
            'annual_report',
            'quarterly_report',
            'earnings_call',
            'investor_presentation',
            'exchange_filing',
            'regulatory_filing',
            'sebi_notification',
            'rbi_publication',
            'government_notification',
            'company_website'
        ]

        medium_trust_sources = [
            'financial_news',
            'broker_research',
            'institutional_research',
            'verified_analyst',
            'verified_expert'
        ]

        if source.lower() in high_trust_sources:
            return True, 'HIGH'
        elif source.lower() in medium_trust_sources:
            return True, 'MEDIUM'
        else:
            return False, 'LOW'

    def calculate_confidence(self, evidence_quality: float, evidence_count: int,
                           contradictions: int) -> float:
        """
        Calculate overall confidence score (0-100)

        0-50: Insufficient Data
        51-69: Weak Evidence
        70-84: Watchlist
        85-94: High Conviction
        95-100: Exceptional Conviction

        Args:
            evidence_quality: Average quality of evidence (0-1)
            evidence_count: Number of supporting pieces of evidence
            contradictions: Number of contradicting factors

        Returns:
            Confidence score 0-100
        """
        base_score = evidence_quality * 100

        # Increase score with more evidence
        count_boost = min(evidence_count * 5, 20)

        # Decrease score with contradictions
        contradiction_penalty = contradictions * 10

        confidence = base_score + count_boost - contradiction_penalty
        return max(0, min(100, confidence))  # Clamp to 0-100

    def is_recommendation_actionable(self, confidence: float) -> bool:
        """Only recommendations with confidence >= 85 should be actionable"""
        return confidence >= 85

    def format_output(self, recommendation: str, confidence: float,
                     analysis: Dict, evidence: List[Dict],
                     risks: List[str], contradictions: List[str]) -> Dict:
        """Format agent output according to PIOS standards"""

        return {
            'agent_type': self.agent_type,
            'recommendation': recommendation,
            'confidence_score': confidence,
            'confidence_category': self._categorize_confidence(confidence),
            'actionable': self.is_recommendation_actionable(confidence),
            'analysis': analysis,
            'evidence': evidence,
            'risks': risks,
            'contradictions': contradictions,
            'timestamp': self.analysis_timestamp.isoformat(),
            'requires_human_review': confidence < 85 or len(contradictions) > 0
        }

    @staticmethod
    def _categorize_confidence(score: float) -> str:
        """Categorize confidence score"""
        if score <= 50:
            return "Insufficient Data"
        elif score <= 69:
            return "Weak Evidence"
        elif score <= 84:
            return "Watchlist"
        elif score <= 94:
            return "High Conviction"
        else:
            return "Exceptional Conviction"
