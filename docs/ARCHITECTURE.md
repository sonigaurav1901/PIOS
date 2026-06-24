# PIOS Architecture & Design

## System Overview

PIOS is a multi-agent investment intelligence system designed to provide institutional-grade analysis without providing financial advice.

### Core Philosophy
- **No Financial Advice**: System analyzes and ranks, user decides
- **Evidence-Based**: Every claim must have supporting evidence
- **Uncertainty Disclosure**: Always show confidence and risks
- **Human Oversight**: Final decisions remain with the user

## Technical Stack

### Backend
- **Framework**: Flask 2.3.0
- **Database**: SQLite (SQLAlchemy ORM)
- **Language**: Python 3.8+
- **APIs**: Kite, Coin, Groww connectors

### Frontend
- **Framework**: Next.js 14
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Components**: React

### Infrastructure
- **Local**: SQLite database
- **APIs**: REST endpoints
- **Communication**: JSON/HTTP

## Agent Architecture

### 1. Market Research Analyst
Analyzes individual companies and sectors.

**Input:**
- Company financials
- Quarterly reports
- Competitive analysis
- Industry trends

**Output:**
```json
{
  "recommendation": "BUY|HOLD|AVOID",
  "confidence_score": 85,
  "analysis": {
    "strengths": [...],
    "weaknesses": [...],
    "opportunities": [...],
    "threats": [...]
  },
  "evidence": [...],
  "risks": [...]
}
```

### 2. Macro Economist
Tracks macroeconomic factors affecting markets.

**Monitors:**
- Interest rates (RBI, Fed)
- Inflation trends
- GDP growth
- Currency movements
- Commodity prices
- Geopolitical events

### 3. News & Sentiment Analyst
Detects market sentiment and emerging trends.

**Analyzes:**
- Financial news (high-trust sources only)
- Market narratives
- Sentiment shifts
- Fear/greed events

### 4. IPO Analyst
Evaluates initial public offerings.

**Reviews:**
- DRHP (Draft Red Herring Prospectus)
- Financial health
- Promoter background
- Debt position
- Industry comparison

### 5. Mutual Fund Analyst
Analyzes mutual fund investments.

**Checks:**
- Expense ratio
- Fund manager changes
- Rolling returns (1Y, 3Y, 5Y, 10Y)
- Risk metrics (Sharpe, Sortino)
- Portfolio overlap
- Sector exposure

### 6. Portfolio Auditor
Reviews user's entire portfolio.

**Analyzes:**
- Concentration risk
- Sector exposure
- Diversification metrics
- Asset allocation
- Historical performance
- Drawdown risk

### 7. Risk Officer
Challenges all recommendations.

**Identifies:**
- Hidden risks
- Weak assumptions
- Overvaluation signs
- Macro threats
- Worst-case scenarios

### 8. Investment Committee
Orchestrates all agents and produces final recommendations.

**Responsibilities:**
- Resolves conflicts between agents
- Calculates weighted confidence
- Determines recommendation category
- Generates final evidence summary

## Data Flow

```
Portfolio Sync
    ↓
[Kite] [Coin] [Groww]
    ↓
Database (SQLite)
    ↓
Agent Analysis
    ├→ Market Research Analyst
    ├→ Macro Economist
    ├→ News & Sentiment Analyst
    ├→ IPO Analyst
    ├→ Mutual Fund Analyst
    ├→ Portfolio Auditor
    └→ Risk Officer
    ↓
Investment Committee
    ↓
Final Report & Recommendations
    ↓
Frontend Display
```

## Confidence Scoring System

Confidence scores range from 0-100:

- **0-50**: Insufficient Data
  - Action: Collect more evidence
  
- **51-69**: Weak Evidence
  - Action: Place on watchlist, monitor
  
- **70-84**: Watchlist
  - Action: Monitor for changes
  
- **85-94**: High Conviction
  - Action: Consider as actionable opportunity
  
- **95-100**: Exceptional Conviction
  - Action: Strong actionable recommendation

**Rule**: Only recommendations with confidence ≥ 85 should be acted upon.

## Trust Framework

Evidence is weighted by source reliability:

### HIGH TRUST (Primary Evidence)
- Company annual/quarterly reports
- Earnings call transcripts
- Investor presentations
- Exchange filings (NSE, BSE)
- SEBI notifications
- RBI publications
- Government notifications
- Official company websites

### MEDIUM TRUST (Supporting Evidence)
- Reputed financial news outlets
- Broker research reports
- Institutional research
- Verified financial analysts
- Verified market experts

### LOW TRUST (Never Primary Evidence)
- Anonymous social media accounts
- Telegram channels
- WhatsApp forwards
- Unverified forums
- Random blog posts
- Influencer recommendations

## Database Schema

### Tables

**Portfolio**
- User holdings from all platforms
- Current and historical prices
- Asset type and source tracking

**Analysis**
- Agent analysis results
- Confidence scores
- Analysis timestamps

**PortfolioAudit**
- Portfolio health scores
- Rebalancing suggestions

**Evidence**
- Sources for all recommendations
- Trust level classification
- Timestamp tracking

## API Contract

### Authentication Flow
1. User provides credentials (API keys)
2. System validates with platform
3. Credentials stored securely
4. System maintains session

### Portfolio Sync Flow
1. Fetch holdings from each platform
2. Normalize data format
3. Store in local database
4. Calculate current metrics

### Analysis Flow
1. Receive user query (asset or portfolio)
2. Queue analysis across agents
3. Each agent produces analysis
4. Committee resolves conflicts
5. Generate final report

## Security Considerations

1. **Credentials**: Never log API keys or sensitive data
2. **Database**: Use encryption for sensitive fields
3. **API Communication**: HTTPS required for all external APIs
4. **User Data**: Isolate user portfolios by user_id
5. **Access Control**: Authentication required for all endpoints

## Error Handling

### Insufficient Data
```json
{
  "status": "insufficient_data",
  "message": "Not enough verified evidence to produce reliable assessment"
}
```

### Source Reliability Warning
```json
{
  "status": "source_reliability_warning",
  "message": "Primary evidence from low-trust sources only"
}
```

### Human Review Required
```json
{
  "status": "requires_human_review",
  "contradictions": [...],
  "message": "Conflicting evidence requires human judgment"
}
```

## Scalability Notes

Current design is single-user focused. For scaling:

1. Move to PostgreSQL
2. Implement user authentication
3. Add caching layer (Redis)
4. Queue system (Celery) for async analysis
5. Vector database for evidence similarity
6. Multi-tenancy support
