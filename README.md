📊 Stock Price Prediction App
🚀 Project Overview

This project is a Streamlit-based stock prediction app that allows users to enter any stock ticker symbol (e.g., AAPL, TSLA, MSFT, RELIANCE) and predicts the next trading day’s closing price.

The app:
✅ Fetches 5 years of historical stock data using yfinance
✅ Adds technical indicators (100-day & 200-day moving averages)
✅ Trains a Linear Regression model dynamically in-app
✅ Predicts next-day closing price
✅ Visualizes historical stock trends with moving averages & predicted point

🛠️ Tech Stack

Frontend & Deployment: Streamlit

Data Source: Yahoo Finance API

Data Analysis: Pandas, NumPy

Machine Learning: Scikit-learn (Linear Regression)

Visualization: Matplotlib

📂 Project Structure
stock-predictor/
│-- app.py               # Main Streamlit app
│-- requirements.txt     # Python dependencies
│-- README.md            # Project documentation
│-- .gitignore           # Ignore unnecessary files

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/yourusername/stock-predictor.git
cd stock-predictor

2️⃣ Create Virtual Environment (Optional but Recommended)
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run the App
streamlit run app.py

📊 How It Works

User enters a stock ticker symbol (e.g., AAPL).

The app downloads 5 years of stock data from Yahoo Finance.

Data is preprocessed & moving averages are computed.

A Linear Regression model is trained on past data.

The app predicts the next trading day’s closing price.

Results are displayed with a historical price chart + prediction point.

📈 Example Output

Raw stock data (last 5 rows)

Features used for prediction: Open, High, Low, Volume, MA100, MA200

Predicted next-day close price

Interactive plot:

Historical Close Prices

100-day & 200-day Moving Averages

Next-day prediction (red dot)

(You can add a screenshot of your app here for recruiters!)

🌐 Deployment

You can deploy this app for free using:

Streamlit Cloud

Render

Heroku

🎯 Key Learnings

Building end-to-end stock predictors with real-world data

Feature engineering (moving averages) for stock analysis

Linear Regression for time-series prediction

Streamlit for quick and interactive ML deployment

👨‍💻 Author

Anzar Ul hAQ


