# PIOS Setup Guide

Complete setup instructions for Personal Investment Intelligence Operating System.

## Prerequisites

- Python 3.8+ (for backend)
- Node.js 18+ (for frontend)
- Git
- Zerodha account (Kite + Coin) or Groww account or both
- API keys from your investment platforms

## Quick Start

### 1. Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API credentials

# Run server
python app.py
```

Server will start on `http://127.0.0.1:5000`

### 2. Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be available at `http://localhost:3000`

## Getting API Credentials

### Zerodha Kite (Stocks)
1. Go to https://kite.trade
2. Sign in with your Zerodha account
3. Generate API key from Settings → API Tokens
4. Get access token through authentication flow

### Zerodha Coin (Mutual Funds)
1. Go to https://coin.zerodha.com
2. Sign in with Zerodha credentials
3. Generate API key from account settings

### Groww
1. Go to https://www.groww.in
2. Sign in or create account
3. Generate API key from settings
4. Note your Groww User ID

## Configuration

### Backend .env File

```env
KITE_API_KEY=<your_kite_api_key>
KITE_API_SECRET=<your_kite_api_secret>
COIN_API_KEY=<your_coin_api_key>
GROWW_API_KEY=<your_groww_api_key>
SECRET_KEY=<your_secret_key>
DEBUG=True
```

### Environment Variables

- `FLASK_ENV`: development or production
- `DEBUG`: True for development, False for production
- `SECRET_KEY`: Secret key for session management
- `DATABASE_URL`: Database connection URL

## First Run

### 1. Connect Your Accounts

```bash
# Via API
curl -X POST http://127.0.0.1:5000/api/auth/connect/kite \
  -H "Content-Type: application/json" \
  -d '{
    "api_key": "your_api_key",
    "access_token": "your_access_token"
  }'
```

### 2. Sync Portfolio

```bash
curl -X POST http://127.0.0.1:5000/api/portfolio/sync \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "default_user",
    "kite": {
      "api_key": "...",
      "access_token": "..."
    }
  }'
```

### 3. View Portfolio

```bash
curl http://127.0.0.1:5000/api/portfolio/get?user_id=default_user
```

## Project Structure

```
PIOS/
├── backend/                    # Python Flask backend
│   ├── app.py                 # Main Flask application
│   ├── config.py              # Configuration management
│   ├── database.py            # SQLAlchemy models
│   ├── requirements.txt        # Python dependencies
│   ├── connectors/            # API connectors
│   │   ├── kite_connector.py
│   │   ├── coin_connector.py
│   │   └── groww_connector.py
│   ├── agents/                # Specialist agents
│   │   └── base_agent.py      # Agent framework
│   └── routes/                # API endpoints
│       ├── auth_routes.py
│       ├── portfolio_routes.py
│       └── analysis_routes.py
├── frontend/                  # Next.js React frontend
│   ├── app/                   # App directory
│   ├── components/            # React components
│   └── public/                # Static assets
├── docs/                      # Documentation
│   ├── ARCHITECTURE.md        # System architecture
│   └── API.md                 # API documentation
├── config/                    # Configuration files
└── README.md                  # Project overview
```

## Development Workflow

### Backend Development
1. Make changes in `backend/`
2. Test with curl or Postman
3. Check logs in console
4. Commit changes

### Frontend Development
1. Make changes in `frontend/`
2. Browser auto-refreshes
3. Check console for errors
4. Commit changes

## Troubleshooting

### Backend Won't Start
```bash
# Check Python version
python --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check port 5000 is free
netstat -ano | findstr :5000  # Windows
lsof -i :5000                 # Mac/Linux
```

### Frontend Won't Start
```bash
# Clear cache
rm -rf node_modules package-lock.json
npm install

# Clear Next.js cache
rm -rf .next
npm run dev
```

### API Connection Issues
1. Verify .env file has correct credentials
2. Check API key format (no spaces, correct encoding)
3. Verify account has API access enabled
4. Check network connectivity

## Testing

### Backend Tests (Coming Soon)
```bash
cd backend
pytest
```

### Frontend Tests (Coming Soon)
```bash
cd frontend
npm test
```

## Production Deployment (Future)

### Backend (Flask)
- Use Gunicorn or uWSGI
- Deploy to Heroku, Railway, or VPS
- Use PostgreSQL instead of SQLite
- Enable HTTPS/SSL

### Frontend (Next.js)
- Build: `npm run build`
- Deploy to Vercel or Netlify
- Configure environment variables
- Set up CDN for assets

## Support

For issues or questions:
1. Check `/docs` folder
2. Review API documentation
3. Check logs for error messages
4. Verify API credentials
5. Test connectivity to platforms

## Next Steps

1. ✅ Set up backend and frontend
2. ⏳ Connect investment accounts
3. ⏳ Sync portfolio data
4. ⏳ Run agent analysis
5. ⏳ Build portfolio dashboard
6. ⏳ Implement recommendations view
