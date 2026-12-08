# 📈 Stock Market Analytics Dashboard (NSE)

An interactive **Stock Market Analytics Dashboard** built using Python, Flask, Pandas, yfinance, and Plotly. This project helps users explore historical stock market data, analyse price movements, track trading volumes, and understand stock performance through interactive visualisations.

The dashboard provides an easy-to-use web interface where users can select NSE-listed stocks and analyse their historical performance.

---

## 🚀 Project Overview

The Stock Market Analytics Dashboard is designed to simplify stock market data analysis through interactive charts and financial indicators.

It retrieves historical stock market data using the Yahoo Finance API through the `yfinance` Python library and presents the results on a local web application.

### 🎯 Project Objectives

- 📊 Analyse historical stock market data.
- 📈 Visualise stock price movements.
- 🔍 Calculate important financial indicators.
- 📉 Analyse trading volume patterns.
- 💹 Compare stock prices with moving averages.
- 🌐 Build an interactive web-based analytics dashboard.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| 🐍 Python | Data processing and backend development |
| 🌐 Flask | Web application framework |
| 📊 Pandas | Data cleaning and analysis |
| 📈 Plotly | Interactive charts and visualisations |
| 💹 yfinance | Historical stock market data |
| 🎨 HTML | Webpage structure |
| 🎨 CSS | Dashboard styling |
| ⚡ JavaScript | Interactive webpage functionality |
| 💻 VS Code | Development environment |

---

## ✨ Key Features

### 1. 📌 Stock Selection
Select different NSE stocks from the dashboard.

Supported stocks in the current application:
- Reliance Industries
- Tata Consultancy Services (TCS)
- Infosys
- HDFC Bank
- ICICI Bank
- Wipro
- ITC
- Tata Motors

### 2. 📅 Historical Data Analysis
Analyse historical stock data using different time periods:
- 3 Months
- 6 Months
- 1 Year
- 2 Years
- 5 Years

### 3. 📊 Key Performance Indicators (KPIs)

The dashboard calculates:

- **Latest Closing Price:** Most recent available closing price.
- **Total Return:** Percentage change over the selected period.
- **Annualised Volatility:** Historical price volatility calculated using daily returns.
- **Average Trading Volume:** Average number of shares traded.

### 4. 📈 Interactive Stock Price Chart

Visualise historical closing prices along with:
- 20-Day Moving Average (MA20)
- 50-Day Moving Average (MA50)

### 5. 📉 Trading Volume Analysis

Explore historical trading volume to understand changes in market activity.

### 6. 📋 Stock Data Table

View recent stock market records, including:
- Date
- Opening Price
- Highest Price
- Lowest Price
- Closing Price
- Trading Volume

---

## 📂 Project Structure

```text
Stock-Market-Analytics-NSE/
│
├── app.py                 # Flask application and analytics logic
│
├── requirements.txt       # Python dependencies
│
├── README.md              # Project documentation
│
└── .gitignore             # Files excluded from Git
```

---

## ⚙️ Installation and Setup

Follow these steps to run the project on your local machine.

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Stock-Market-Analytics-NSE.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Stock-Market-Analytics-NSE
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

### Step 5: Open the Dashboard

Open your browser and visit:

```text
http://127.0.0.1:5000
```

🎉 Your Stock Market Analytics Dashboard is now running!

---

## 📦 Requirements

Add the following dependencies to `requirements.txt`:

```text
Flask
yfinance
pandas
```

Install them using:

```bash
pip install -r requirements.txt
```

---

## 📊 Dashboard Preview

Add screenshots of your running application in this section.

Once you capture a screenshot, save it inside a folder named `screenshots`.

Example:

```text
screenshots/
    dashboard.png
```

Then display it in this README using:

```markdown
![Stock Market Analytics Dashboard](screenshots/dashboard.png)
```

---

## 🧮 Analytical Calculations

### 1. Total Return

Measures the percentage change in stock price over the selected period.

```python
total_return = (
    (latest_price / initial_price) - 1
) * 100
```

### 2. Moving Average

The moving average helps identify historical price trends.

```python
df["MA20"] = df["Close"].rolling(20).mean()

df["MA50"] = df["Close"].rolling(50).mean()
```

### 3. Annualised Volatility

Estimates historical annualised price volatility using daily returns.

```python
daily_returns = df["Close"].pct_change()

volatility = (
    daily_returns.std() * (252 ** 0.5)
) * 100
```

---

## 🔮 Future Enhancements

The project can be extended with additional analytics capabilities:

- 📊 Integration with SQL databases.
- 📑 Excel-based financial reporting.
- 📈 Power BI interactive dashboards.
- 🤖 Machine Learning-based stock price forecasting.
- 📉 Comparative analysis of multiple stocks.
- 📱 Responsive mobile-friendly dashboard.
- 📥 Export historical stock data to CSV and Excel.
- 🔔 Custom stock price alerts.

---

## ⚠️ Disclaimer

This project is developed for **educational and analytical purposes only**.

- Market data is retrieved through Yahoo Finance using yfinance.
- Data availability, accuracy, and delays depend on the data provider.
- Historical performance does not guarantee future results.
- This dashboard does not provide investment recommendations or execute trades.

---

## 👨‍💻 Author

**Raman Zanwar**

🎓 Computer Science Engineering Student  
💻 Interested in Data Analytics, Python, Machine Learning, and Business Intelligence.

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ Star on GitHub!

**Built with Python, Data Analytics, and a passion for financial technology.** 🚀
