# PIOS Development Instructions

## Project Overview

**PIOS** (Personal Investment Intelligence Operating System) is an institutional-grade, multi-agent investment intelligence system for analyzing stocks, mutual funds, and building investment strategies.

**Key Principle**: System provides analysis and information, never financial advice. User retains final decision-making authority.

## Core Requirements (From Requirements Document)

### User Objectives (Priority Order)
1. Early Retirement
2. Long-Term Wealth Creation
3. Passive Income Generation

### Strict Core Principles
1. Never hallucinate data
2. Never assume unknown facts
3. Never fabricate financial figures
4. Never present speculation as fact
5. Never generate recommendations when confidence < 85
6. Always cite supporting evidence
7. Always disclose uncertainty
8. Always show risk factors
9. Always show confidence score
10. User remains final decision maker

## Architecture

### Tech Stack
- **Backend**: Python Flask with SQLAlchemy ORM
- **Frontend**: Next.js with TypeScript & Tailwind CSS
- **Database**: SQLite (upgradeable to PostgreSQL)
- **APIs**: 
  - Zerodha Kite (stocks)
  - Zerodha Coin (mutual funds)
  - Groww (multi-asset platform)

### 8 Specialist Agents
1. **Market Research Analyst** - SWOT, valuation, company analysis
2. **Macro Economist** - RBI, Fed, rates, inflation, geopolitics
3. **News & Sentiment Analyst** - Market narratives, sentiment shifts
4. **IPO Analyst** - DRHP analysis, valuations, promoters
5. **Mutual Fund Analyst** - Expense ratio, manager changes, returns
6. **Portfolio Auditor** - Concentration, diversification, allocation
7. **Risk Officer** - Challenges recommendations, identifies risks
8. **Investment Committee** - Orchestrates agents, final recommendations

## Confidence Framework

Only confidence ≥ 85 should be actionable:

- 0-50: Insufficient Data
- 51-69: Weak Evidence
- 70-84: Watchlist
- 85-94: High Conviction ← **Actionable threshold**
- 95-100: Exceptional Conviction

## Trust Framework

### HIGH TRUST (Primary Evidence Required)
- Company annual/quarterly reports
- Earnings call transcripts
- Exchange filings (NSE/BSE/SEBI)
- RBI/Government publications
- Official company websites

### MEDIUM TRUST (Supporting)
- Reputed financial news
- Broker/institutional research
- Verified analysts

### LOW TRUST (Never primary evidence)
- Social media, Telegram, WhatsApp
- Unverified forums
- Anonymous sources

## Development Status

### ✅ Completed (Session 1)
- Project folder created at `C:\Users\gaura\PIOS`
- GitHub repo created: https://github.com/sonigaurav1901/PIOS
- Backend structure:
  - Flask app skeleton
  - Database models (Portfolio, Analysis, Evidence)
  - API connectors for Kite, Coin, Groww
  - Base agent framework
  - Route stubs (auth, portfolio, analysis)
  - Configuration management
- Frontend structure:
  - Next.js 14 with TypeScript
  - Tailwind CSS configured
  - App router setup
- Documentation:
  - ARCHITECTURE.md
  - SETUP.md
  - Backend README.md

### ⏳ Next Priority Tasks
1. **Implement API connectors** - Test real API calls to Kite/Coin/Groww
2. **Build portfolio sync** - Fetch actual holdings from platforms
3. **Create first agent** (Market Research Analyst) - Establish patterns
4. **Build portfolio dashboard** - Display user holdings with allocation
5. **Implement analysis endpoints** - Run agents on selected assets
6. **Create committee orchestrator** - Combine agent results

## Coding Standards

### Python (Backend)
- No comments unless WHY is non-obvious
- Type hints required
- Clear function/variable names (they document themselves)
- Logging for debugging
- No hallucination of data - validate everything
- Error handling at API boundaries only

### TypeScript/React (Frontend)
- TypeScript strict mode
- Functional components with hooks
- Clear component naming
- Accessibility-first (web-accessibility skill)
- Responsive design (responsive-layout skill)
- Form validation (form-validation skill)

### Database
- SQLite for development
- SQLAlchemy ORM (no raw SQL)
- Timestamps on all records
- Foreign keys for relationships

## API Contract

### Standard Response Format
```json
{
  "status": "success|error",
  "data": {...},
  "error": "error message if failed",
  "timestamp": "ISO 8601"
}
```

### Confidence Response
```json
{
  "recommendation": "BUY|HOLD|AVOID|WATCHLIST",
  "confidence_score": 87.5,
  "confidence_category": "High Conviction",
  "actionable": true,
  "evidence": [...],
  "risks": [...],
  "contradictions": [...]
}
```

## Credential Management

### Sensitive Handling
- **Never** log API keys
- **Never** commit .env files
- **Always** use environment variables
- **Always** validate credentials before storage
- Consider encryption for stored tokens (future)

### Credential Flow
1. User provides API keys through UI
2. System validates immediately
3. Stored securely (or in-memory per session)
4. Used only to fetch data
5. Never exposed in API responses

## Testing Strategy

### Backend Testing
- Unit tests for each agent
- API endpoint tests
- Database transaction tests
- Credential validation tests

### Frontend Testing
- Component tests
- Integration tests
- E2E tests for critical flows
- Accessibility tests

## Performance Considerations

- Cache API responses where appropriate
- Lazy load agent analyses
- Paginate large results
- Compress data transfers
- Optimize DB queries

## Security

- HTTPS required (production)
- User isolation by user_id
- Rate limiting on API endpoints
- Input validation everywhere
- No sensitive data in logs

## Future Enhancements

1. **Multi-user support** with authentication
2. **Alert system** for significant changes
3. **Historical tracking** of recommendations
4. **Custom alert thresholds**
5. **Export reports** (PDF, Excel)
6. **Mobile app** (React Native)
7. **Real-time updates** (WebSocket)
8. **Machine learning models** for pattern detection
9. **Integration with more brokers** (5Paisa, AngelOne)
10. **Backtesting framework** for strategies

## Important Notes

### What NOT to Do
- ❌ Provide financial advice
- ❌ Guarantee returns
- ❌ Hallucinate data or predictions
- ❌ Present speculation as fact
- ❌ Hide uncertainty
- ❌ Use low-trust sources as primary evidence
- ❌ Add recommendations < 85 confidence without warning

### What TO Always Do
- ✅ Show confidence scores
- ✅ List supporting evidence
- ✅ Disclose risks
- ✅ Note contradictions
- ✅ Let user decide
- ✅ Cite high-trust sources
- ✅ Validate all data

## Session Template

When working on PIOS:

1. **Understand requirements** - Read ARCHITECTURE.md + this file
2. **Check status** - Review last completed task below
3. **Plan approach** - Use /plan if complex
4. **Implement** - Follow standards above
5. **Test** - Verify functionality before committing
6. **Update memory** - Document learnings
7. **Commit** - Clear commit messages referencing what changed

## Last Session Status

**Session 1** (2026-06-24):
- Created project structure (backend + frontend)
- Initialized Flask with SQLAlchemy
- Created API connectors skeleton for Kite, Coin, Groww
- Set up base agent framework
- Initialized Next.js frontend
- Created comprehensive documentation

Next: Implement real API connectors and test portfolio sync.

---

**User Preferences** (From Memory):
- No paid tools/services (free-only approach)
- Show diffs before committing
- Add explanatory comments in unfamiliar domains
- Update this file after each session
