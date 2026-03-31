# Main Streamlit Dashboard
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Mandi Price Dashboard", layout="wide")

# Load data
df = pd.read_csv("data/5year_all_india_mandi_data.csv")

st.title("🌾 Mandi Price Dashboard")
st.markdown("---")

# Sidebar navigation
page = st.sidebar.radio("Navigate", ["📊 Overview", "📈 Analysis", "🔍 Search", "🤖 Prediction"])

if page == "📊 Overview":
    st.subheader("Dataset Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Records", f"{len(df):,}")
    with col2:
        st.metric("Commodities", df['commodity'].nunique())
    with col3:
        st.metric("States", df['state'].nunique())
    with col4:
        st.metric("Mandis", df['mandi'].nunique())
    
    st.markdown("---")
    st.write("**Data Preview:**")
    st.dataframe(df.head(10), use_container_width=True)

elif page == "📈 Analysis":
    st.subheader("Price Analysis")
    
    tab1, tab2, tab3 = st.tabs(["By Commodity", "By State", "Statistics"])
    
    with tab1:
        commodity = st.selectbox("Select Commodity", sorted(df['commodity'].unique()))
        filtered = df[df['commodity'] == commodity]
        
        st.subheader(f"Price Trends for {commodity}")
        st.line_chart(filtered.groupby('date')['modal_price'].mean())
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Avg Price", f"₹{filtered['modal_price'].mean():.2f}")
        with col2:
            st.metric("Min Price", f"₹{filtered['min_price'].min():.2f}")
        with col3:
            st.metric("Max Price", f"₹{filtered['max_price'].max():.2f}")
    
    with tab2:
        state = st.selectbox("Select State", sorted(df['state'].unique()))
        filtered = df[df['state'] == state]
        
        st.subheader(f"Price Trends for {state}")
        st.line_chart(filtered.groupby('date')['modal_price'].mean())
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Avg Price", f"₹{filtered['modal_price'].mean():.2f}")
        with col2:
            st.metric("Commodities", filtered['commodity'].nunique())
        with col3:
            st.metric("Arrival (Tonnes)", f"{filtered['arrival_tonnes'].sum():,}")
    
    with tab3:
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Top 10 Commodities by Avg Price:**")
            top_commodities = df.groupby('commodity')['modal_price'].mean().nlargest(10)
            st.bar_chart(top_commodities)
        
        with col2:
            st.write("**Top 10 States by Avg Price:**")
            top_states = df.groupby('state')['modal_price'].mean().nlargest(10)
            st.bar_chart(top_states)

elif page == "🔍 Search":
    st.subheader("Search & Filter Data")
    
    col1, col2 = st.columns(2)
    
    with col1:
        search_commodity = st.selectbox("Filter by Commodity", ["All"] + sorted(df['commodity'].unique()))
    
    with col2:
        search_state = st.selectbox("Filter by State", ["All"] + sorted(df['state'].unique()))
    
    # Filter data
    filtered = df
    if search_commodity != "All":
        filtered = filtered[filtered['commodity'] == search_commodity]
    if search_state != "All":
        filtered = filtered[filtered['state'] == search_state]
    
    st.write(f"**Found {len(filtered):,} records**")
    st.dataframe(filtered, use_container_width=True)
    
    # Summary statistics
    if len(filtered) > 0:
        st.subheader("Summary")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Avg Modal Price", f"₹{filtered['modal_price'].mean():.2f}")
        with col2:
            st.metric("Avg Price Spread", f"₹{filtered['price_spread'].mean():.2f}")
        with col3:
            st.metric("Total Arrivals", f"{filtered['arrival_tonnes'].sum():,} T")
        with col4:
            st.metric("Avg Volatility", filtered['volatility'].mode()[0] if len(filtered) > 0 else "N/A")

elif page == "🤖 Prediction":
    st.subheader("Price Prediction Model")
    
    st.write("Predict modal price based on min and max price")
    
    col1, col2 = st.columns(2)
    
    with col1:
        min_price = st.number_input("Enter Minimum Price (₹)", min_value=0.0, value=1000.0)
    
    with col2:
        max_price = st.number_input("Enter Maximum Price (₹)", min_value=0.0, value=5000.0)
    
    if st.button("🔮 Predict"):
        from sklearn.linear_model import LinearRegression
        from sklearn.model_selection import train_test_split
        
        df_clean = df.dropna(subset=['min_price', 'max_price', 'modal_price'])
        X = df_clean[['min_price', 'max_price']]
        y = df_clean['modal_price']
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model = LinearRegression()
        model.fit(X_train, y_train)
        
        prediction = model.predict([[min_price, max_price]])[0]
        r2 = model.score(X_test, y_test)
        
        st.success(f"**Predicted Modal Price: ₹{prediction:.2f}**")
        st.info(f"Model Accuracy (R² Score): {r2:.4f}")