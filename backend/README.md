# PIOS Backend - Personal Investment Intelligence Operating System

Institutional-grade investment intelligence system with multi-specialist agents for portfolio analysis.

## Architecture

### API Connectors
- **Kite**: Zerodha stock trading platform
- **Coin**: Zerodha mutual fund platform  
- **Groww**: Investment platform for stocks, ETFs, mutual funds

### Specialist Agents (8 agents)
1. **Market Research Analyst** - Company, sector, valuation analysis
2. **Macro Economist** - Interest rates, inflation, RBI/Fed policies
3. **News & Sentiment Analyst** - Market narratives and sentiment shifts
4. **IPO Analyst** - Initial public offering analysis
5. **Mutual Fund Analyst** - Fund performance and metrics
6. **Portfolio Auditor** - Risk and allocation analysis
7. **Risk Officer** - Identifies hidden risks and weak assumptions
8. **Investment Committee** - Final recommendations and consensus

## Setup

### 1. Create Virtual Environment
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Credentials
```bash
cp .env.example .env
# Edit .env with your API keys:
# - KITE_API_KEY and KITE_API_SECRET
# - COIN_API_KEY
# - GROWW_API_KEY
```

## Running the Server

```bash
python app.py
```

Server will run on `http://127.0.0.1:5000`

## API Endpoints

### Authentication
- `POST /api/auth/connect/kite` - Connect Zerodha Kite account
- `POST /api/auth/connect/coin` - Connect Zerodha Coin account
- `POST /api/auth/connect/groww` - Connect Groww account
- `GET /api/auth/status` - Check authentication status

### Portfolio
- `POST /api/portfolio/sync` - Sync portfolio from all platforms
- `GET /api/portfolio/get` - Fetch current portfolio
- `GET /api/portfolio/analysis` - Portfolio analysis summary

### Analysis
- `POST /api/analysis/analyze/asset` - Analyze specific asset
- `GET /api/analysis/analyze/portfolio` - Run portfolio audit
- `GET /api/analysis/committee-report` - Get committee recommendations

### Health
- `GET /api/health/status` - API health status
- `GET /api/health/ready` - Service readiness

## Confidence Framework

- **0-50**: Insufficient Data
- **51-69**: Weak Evidence
- **70-84**: Watchlist
- **85-94**: High Conviction
- **95-100**: Exceptional Conviction

*Only recommendations ≥ 85 are actionable*

## Trust Framework

### High Trust Sources
- Company annual/quarterly reports
- Earnings call transcripts
- Regulatory filings (SEBI, RBI)
- Government notifications
- Official company websites

### Medium Trust Sources
- Reputed financial news
- Broker research reports
- Institutional research
- Verified analysts

### Low Trust Sources (NOT used as primary evidence)
- Anonymous social accounts
- Telegram channels
- WhatsApp forwards
- Unverified forums

## Core Principles

1. Never hallucinate data
2. Never assume unknown facts
3. Always cite supporting evidence
4. Always disclose uncertainty
5. Always show risk factors
6. User remains final decision maker
7. Only present analysis, not financial advice
