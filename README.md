# 🌾 Mandi Price Analysis Project

A complete data analytics and visualization project for Indian Agricultural Mandi prices using Flask API and Streamlit Dashboard.

## 📁 Project Structure

```
project/
├── data/
│   └── 5year_all_india_mandi_data.csv    # Dataset
├── app.py                                 # Streamlit Dashboard
├── server.py                              # Flask API
├── analysis.py                            # Data Analysis Script
├── model.py                               # ML Model Training
├── requirements.txt                       # Dependencies
└── README.md                              # This file
```

## 🚀 Installation

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

Or manually:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit flask flask-cors
```

## 🏃 How to Run

### Option 1: Streamlit Dashboard Only
```bash
streamlit run app.py
```
Opens at: `http://localhost:8501`

### Option 2: Flask API Only
```bash
python server.py
```
Runs at: `http://localhost:5000`

### Option 3: Both (Recommended)
Run in two separate terminals:

**Terminal 1 (Flask API):**
```bash
python server.py
```

**Terminal 2 (Streamlit Dashboard):**
```bash
streamlit run app.py
```

### Option 4: Run Data Analysis
```bash
python analysis.py
```

### Option 5: Train ML Model
```bash
python model.py
```

## 📊 Features

### Streamlit Dashboard (app.py)
- **📊 Overview**: Dataset summary and statistics
- **📈 Analysis**: Price trends by commodity and state
- **🔍 Search**: Filter and search data
- **🤖 Prediction**: Predict modal prices using ML model

### Flask API Endpoints (server.py)

#### Health Check
- `GET /api/health` - Health status

#### Data Summary
- `GET /api/data/summary` - Overall dataset summary
- `GET /api/commodities` - List all commodities
- `GET /api/states` - List all states

#### Price Data
- `GET /api/prices/commodity/<commodity>` - Price data for a commodity
- `GET /api/prices/state/<state>` - Price data for a state
- `GET /api/prices/top-commodities` - Top 10 commodities by avg price
- `GET /api/prices/top-states` - Top 10 states by avg price
- `GET /api/prices/volatility` - Volatility distribution

#### Analysis
- `GET /api/analyze` - Comprehensive price analysis
- `GET /api/data/search?commodity=X&state=Y` - Search data

#### Prediction
- `POST /api/predict` - Predict modal price
  - Request body: `{"min_price": 1000, "max_price": 5000}`

## 🔧 API Examples

### Get Commodity Prices
```bash
curl http://localhost:5000/api/prices/commodity/Chilli
```

### Get State Prices
```bash
curl http://localhost:5000/api/prices/state/Punjab
```

### Predict Price
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"min_price": 1000, "max_price": 5000}'
```

### Top Commodities
```bash
curl http://localhost:5000/api/prices/top-commodities
```

## 📊 Dataset Info

- **Total Records**: 55,860
- **Date Range**: 2021-2026
- **Commodities**: 33 (Chilli, Rice, Wheat, etc.)
- **States**: 20 (All major states)
- **Mandis**: Multiple markets per state

## 🤖 ML Model

- **Algorithm**: Linear Regression
- **Features**: Min Price, Max Price
- **Target**: Modal Price
- **Test Size**: 20%
- **Model Location**: `model.py`

## 📈 Analysis Features

- Price trends over time
- Commodity-wise analysis
- State-wise analysis
- Volatility analysis
- Price spread analysis
- Year-over-year trends

## ⚙️ Configuration

### Change Port Numbers
Edit `server.py` line 113:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

## 📝 Notes

- All prices are in Indian Rupees (₹)
- Quantities are in specified units (Quintal, kg, etc.)
- Some data points may have null values
- API includes CORS support for cross-origin requests

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find and kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Module Not Found
Ensure virtual environment is activated and all packages are installed:
```bash
pip install -r requirements.txt
```

### File Not Found
Make sure you're running commands from the project directory:
```bash
cd C:\Users\gagan\Desktop\live_project\project
```

## 📧 Support

For issues or questions, check the project files or review the code comments.

---

**Happy Analyzing! 🌾📊**
