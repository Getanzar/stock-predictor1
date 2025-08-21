import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# --- 1. Data Loading Function with Caching ---
@st.cache_data
def load_data(ticker):
    """Fetches historical stock data for the given ticker."""
    stock = yf.Ticker(ticker)
    df = stock.history(period="5y") # Fetches 5 years of historical data
    if not df.empty:
        df['Date'] = df.index
    return df

# --- 2. Data Preprocessing and Feature Engineering Function ---
def preprocess_data(df):
    """Preprocesses data and adds technical indicators."""
    df_processed = df.copy()
    # Handle potential missing values with forward fill
    df_processed.fillna(method='ffill', inplace=True)

    # Feature Engineering - Adding moving averages
    df_processed['MA100'] = df_processed['Close'].rolling(window=100).mean()
    df_processed['MA200'] = df_processed['Close'].rolling(window=200).mean()
    
    # Drop rows with NaN values created by rolling means
    df_processed.dropna(inplace=True)
    return df_processed

# --- Streamlit App Interface ---
st.title("Simple Stock Price Prediction App")

# User input for the stock ticker
ticker_symbol = st.text_input("Enter Stock Ticker (e.g., AAPL, GOOGL, MSFT):", "AAPL").upper()

if ticker_symbol:
    # Load the data
    data = load_data(ticker_symbol)

    if data.empty:
        st.error("Could not retrieve data for the ticker. Please check the symbol.")
    else:
        st.subheader(f"Raw Stock Data for {ticker_symbol}")
        st.write("Displaying the last 5 entries of the dataset.")
        st.write(data.tail())

        # Preprocess data
        processed_data = preprocess_data(data)

        # --- 3. Model Training and Prediction (Corrected Time-Series Approach) ---
        st.subheader("Stock Price Prediction")

        # Define features and target
        features = ['Open', 'High', 'Low', 'Volume', 'MA100', 'MA200']
        target = 'Close'

        # Correctly split data for time-series forecasting
        X = processed_data[features].iloc[:-1] # All data except the last row for training
        y = processed_data[target].iloc[:-1]   # All data except the last row for training

        # The data to predict on is the very last row available
        X_to_predict = processed_data[features].iloc[[-1]]

        st.write("Features being used for the next day's prediction:")
        st.write(X_to_predict)

        # Initialize and train the Linear Regression model
        model = LinearRegression()
        model.fit(X, y)

        # Make a prediction
        prediction = model.predict(X_to_predict)

        st.subheader("Predicted Close Price for the Next Trading Day:")
        st.markdown(f"**${prediction[0]:.2f}**")

        # --- 4. Visualization with Prediction ---
        st.subheader("Historical Data with Forecast")
        
        # Get the date for the prediction
        last_date = processed_data.index[-1]
        prediction_date = last_date + pd.Timedelta(days=1)

        fig, ax = plt.subplots(figsize=(14, 7))
        ax.plot(processed_data.index, processed_data['Close'], label='Close Price')
        ax.plot(processed_data.index, processed_data['MA100'], label='100-Day MA', linestyle='--')
        ax.plot(processed_data.index, processed_data['MA200'], label='200-Day MA', linestyle='--')
        
        # Plot the prediction as a distinct point
        ax.scatter(prediction_date, prediction[0], color='red', zorder=5, s=100, label='Predicted Next Day Close')
        
        ax.set_title(f'{ticker_symbol} Stock Price History & Prediction')
        ax.set_xlabel('Date')
        ax.set_ylabel('Stock Price (USD)')
        ax.legend()
        ax.grid(True)
        
        st.pyplot(fig)