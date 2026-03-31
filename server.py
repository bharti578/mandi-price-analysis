from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import warnings

warnings.filterwarnings('ignore')

app = Flask(__name__)
CORS(app)

# Load data once at startup
df = pd.read_csv('data/5year_all_india_mandi_data.csv')
df_clean = df.dropna(subset=['min_price', 'max_price', 'modal_price'])

# Train model once at startup
X = df_clean[['min_price', 'max_price']]
y = df_clean['modal_price']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'OK', 'message': 'Mandi Price API is running'}), 200

@app.route('/api/data/summary', methods=['GET'])
def get_summary():
    """Get dataset summary"""
    return jsonify({
        'total_records': len(df),
        'total_commodities': df['commodity'].nunique(),
        'total_states': df['state'].nunique(),
        'date_range': f"{df['date'].min()} to {df['date'].max()}"
    }), 200

@app.route('/api/commodities', methods=['GET'])
def get_commodities():
    """Get all available commodities"""
    commodities = sorted(df['commodity'].unique().tolist())
    return jsonify({'commodities': commodities}), 200

@app.route('/api/states', methods=['GET'])
def get_states():
    """Get all available states"""
    states = sorted(df['state'].unique().tolist())
    return jsonify({'states': states}), 200

@app.route('/api/prices/commodity/<commodity>', methods=['GET'])
def get_prices_by_commodity(commodity):
    """Get price data for a specific commodity"""
    filtered = df[df['commodity'] == commodity]
    
    if filtered.empty:
        return jsonify({'error': f'Commodity {commodity} not found'}), 404
    
    return jsonify({
        'commodity': commodity,
        'average_price': float(filtered['modal_price'].mean()),
        'min_price': float(filtered['min_price'].min()),
        'max_price': float(filtered['max_price'].max()),
        'record_count': len(filtered),
        'states': filtered['state'].unique().tolist()
    }), 200

@app.route('/api/prices/state/<state>', methods=['GET'])
def get_prices_by_state(state):
    """Get price data for a specific state"""
    filtered = df[df['state'] == state]
    
    if filtered.empty:
        return jsonify({'error': f'State {state} not found'}), 404
    
    return jsonify({
        'state': state,
        'average_price': float(filtered['modal_price'].mean()),
        'min_price': float(filtered['min_price'].min()),
        'max_price': float(filtered['max_price'].max()),
        'record_count': len(filtered),
        'commodities': filtered['commodity'].unique().tolist()
    }), 200

@app.route('/api/prices/top-commodities', methods=['GET'])
def get_top_commodities():
    """Get top commodities by average price"""
    top_10 = df.groupby('commodity')['modal_price'].mean().nlargest(10)
    return jsonify({
        'top_commodities': top_10.to_dict()
    }), 200

@app.route('/api/prices/top-states', methods=['GET'])
def get_top_states():
    """Get top states by average price"""
    top_10 = df.groupby('state')['modal_price'].mean().nlargest(10)
    return jsonify({
        'top_states': top_10.to_dict()
    }), 200

@app.route('/api/prices/volatility', methods=['GET'])
def get_volatility():
    """Get volatility distribution"""
    volatility_counts = df['volatility'].value_counts().to_dict()
    return jsonify({
        'volatility_distribution': volatility_counts
    }), 200

@app.route('/api/predict', methods=['POST'])
def predict_price():
    """Predict modal price based on min and max price"""
    data = request.get_json()
    
    if not data or 'min_price' not in data or 'max_price' not in data:
        return jsonify({'error': 'Please provide min_price and max_price'}), 400
    
    try:
        min_price = float(data['min_price'])
        max_price = float(data['max_price'])
        
        predicted_price = model.predict([[min_price, max_price]])[0]
        
        return jsonify({
            'min_price': min_price,
            'max_price': max_price,
            'predicted_modal_price': float(predicted_price),
            'model_r2_score': float(model.score(X_test, y_test))
        }), 200
    except ValueError:
        return jsonify({'error': 'Invalid price values'}), 400

@app.route('/api/analyze', methods=['GET'])
def get_analysis():
    """Get comprehensive price analysis"""
    analysis = {
        'average_modal_price': float(df['modal_price'].mean()),
        'median_modal_price': float(df['modal_price'].median()),
        'average_price_spread': float(df['price_spread'].mean()),
        'average_price_spread_pct': float(df['price_spread_pct'].mean()),
        'commodities_count': df['commodity'].nunique(),
        'states_count': df['state'].nunique(),
        'mandis_count': df['mandi'].nunique()
    }
    return jsonify(analysis), 200

@app.route('/api/data/search', methods=['GET'])
def search_data():
    """Search data by commodity and state"""
    commodity = request.args.get('commodity')
    state = request.args.get('state')
    
    filtered = df
    if commodity:
        filtered = filtered[filtered['commodity'].str.lower() == commodity.lower()]
    if state:
        filtered = filtered[filtered['state'].str.lower() == state.lower()]
    
    if filtered.empty:
        return jsonify({'error': 'No data found'}), 404
    
    results = filtered.groupby('commodity').agg({
        'modal_price': ['mean', 'min', 'max'],
        'min_price': 'mean',
        'max_price': 'mean'
    }).round(2).to_dict()
    
    return jsonify({'results': results}), 200

if __name__ == '__main__':
    print("🚀 Starting Mandi Price API...")
    print("📊 API running on http://localhost:5000")
    print("📖 Swagger docs not available, use API endpoints directly")
    app.run(debug=True, host='0.0.0.0', port=5000)
