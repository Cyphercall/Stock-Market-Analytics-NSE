
from flask import Flask, render_template_string, request, jsonify
import yfinance as yf
import pandas as pd
import json

app = Flask(__name__)

# NSE stock symbols
STOCKS = {
    "RELIANCE": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "INFOSYS": "INFY.NS",
    "HDFC BANK": "HDFCBANK.NS",
    "ICICI BANK": "ICICIBANK.NS",
    "WIPRO": "WIPRO.NS",
    "ITC": "ITC.NS",
    "TATA MOTORS": "TMPV.NS"
}

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NSE Stock Market Analytics</title>

    <script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>

    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: Arial, sans-serif;
        }

        body {
            background: #f3f6fb;
            color: #172033;
        }

        header {
            background: #14213d;
            color: white;
            padding: 24px 5%;
        }

        header h1 {
            margin-bottom: 8px;
        }

        header p {
            color: #cbd5e1;
        }

        .container {
            width: 90%;
            max-width: 1300px;
            margin: 30px auto;
        }

        .controls {
            background: white;
            padding: 20px;
            border-radius: 12px;
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
            align-items: center;
            margin-bottom: 22px;
            box-shadow: 0 3px 12px #0000000c;
        }

        select, button {
            padding: 12px 16px;
            border-radius: 7px;
            border: 1px solid #d5dce8;
            font-size: 15px;
        }

        button {
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
        }

        button:hover {
            background: #1d4ed8;
        }

        .cards {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 18px;
            margin-bottom: 22px;
        }

        .card, .panel {
            background: white;
            padding: 22px;
            border-radius: 12px;
            box-shadow: 0 3px 12px #0000000c;
        }

        .card h3 {
            color: #64748b;
            font-size: 14px;
            margin-bottom: 14px;
        }

        .card p {
            font-size: 25px;
            font-weight: bold;
        }

        .panel {
            margin-bottom: 22px;
        }

        .panel h2 {
            font-size: 19px;
            margin-bottom: 15px;
        }

        #priceChart, #volumeChart {
            width: 100%;
            height: 400px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 12px;
        }

        th, td {
            padding: 13px;
            text-align: center;
            border-bottom: 1px solid #e5e7eb;
        }

        th {
            background: #eff4fb;
        }

        #message {
            color: #dc2626;
            margin-bottom: 15px;
        }

        .note {
            color: #64748b;
            font-size: 12px;
            margin-top: 15px;
        }

        @media(max-width: 850px) {
            .cards {
                grid-template-columns: repeat(2, 1fr);
            }
        }

        @media(max-width: 500px) {
            .cards {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>

<body>

<header>
    <h1>Stock Market Analytics Dashboard</h1>
    <p>NSE Stock Market Analysis | Python | Flask | Plotly</p>
</header>

<div class="container">

    <div class="controls">
        <label for="stock"><b>Select Stock:</b></label>

        <select id="stock">
            {% for stock in stocks %}
            <option value="{{ stock }}">{{ stock }}</option>
            {% endfor %}
        </select>

        <label for="period"><b>Period:</b></label>

        <select id="period">
            <option value="3mo">3 Months</option>
            <option value="6mo">6 Months</option>
            <option value="1y" selected>1 Year</option>
            <option value="2y">2 Years</option>
            <option value="5y">5 Years</option>
        </select>

        <button onclick="loadDashboard()">Analyse Stock</button>
    </div>

    <p id="message"></p>

    <div class="cards">
        <div class="card">
            <h3>Latest Closing Price</h3>
            <p id="price">--</p>
        </div>

        <div class="card">
            <h3>Total Return</h3>
            <p id="returns">--</p>
        </div>

        <div class="card">
            <h3>Annualised Volatility</h3>
            <p id="volatility">--</p>
        </div>

        <div class="card">
            <h3>Average Trading Volume</h3>
            <p id="volume">--</p>
        </div>
    </div>

    <div class="panel">
        <h2>Stock Price & Moving Averages</h2>
        <div id="priceChart"></div>
    </div>

    <div class="panel">
        <h2>Trading Volume Analysis</h2>
        <div id="volumeChart"></div>
    </div>

    <div class="panel">
        <h2>Recent Stock Data</h2>

        <table>
            <thead>
                <tr>
                    <th>Date</th>
                    <th>Open</th>
                    <th>High</th>
                    <th>Low</th>
                    <th>Close</th>
                    <th>Volume</th>
                </tr>
            </thead>
            <tbody id="dataTable"></tbody>
        </table>

        <p class="note">
            Data is retrieved from Yahoo Finance through yfinance.
            Market data may be delayed or revised.
        </p>
    </div>

</div>

<script>
async function loadDashboard() {

    const stock = document.getElementById("stock").value;
    const period = document.getElementById("period").value;
    const message = document.getElementById("message");

    message.textContent = "Loading stock data...";

    try {
        const response = await fetch(
            `/api/data?stock=${encodeURIComponent(stock)}&period=${period}`
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to load stock data");
        }

        const dates = result.data.map(row => row.Date);
        const close = result.data.map(row => row.Close);
        const ma20 = result.data.map(row => row.MA20);
        const ma50 = result.data.map(row => row.MA50);
        const volumes = result.data.map(row => row.Volume);

        document.getElementById("price").textContent =
            "₹" + result.metrics.latest_price.toFixed(2);

        document.getElementById("returns").textContent =
            result.metrics.total_return.toFixed(2) + "%";

        document.getElementById("volatility").textContent =
            result.metrics.volatility.toFixed(2) + "%";

        document.getElementById("volume").textContent =
            Math.round(result.metrics.average_volume).toLocaleString("en-IN");

        Plotly.newPlot("priceChart", [
            {
                x: dates,
                y: close,
                name: "Closing Price",
                type: "scatter",
                mode: "lines"
            },
            {
                x: dates,
                y: ma20,
                name: "20-Day Moving Average",
                type: "scatter",
                mode: "lines"
            },
            {
                x: dates,
                y: ma50,
                name: "50-Day Moving Average",
                type: "scatter",
                mode: "lines"
            }
        ], {
            xaxis: { title: "Date" },
            yaxis: { title: "Price (₹)" },
            template: "plotly_white",
            legend: { orientation: "h" },
            margin: { t: 20 }
        }, {responsive: true});

        Plotly.newPlot("volumeChart", [{
            x: dates,
            y: volumes,
            type: "bar",
            name: "Trading Volume"
        }], {
            xaxis: { title: "Date" },
            yaxis: { title: "Volume" },
            template: "plotly_white",
            margin: { t: 20 }
        }, {responsive: true});

        const recent = result.data.slice(-10).reverse();

        document.getElementById("dataTable").innerHTML =
            recent.map(row => `
                <tr>
                    <td>${row.Date}</td>
                    <td>${row.Open.toFixed(2)}</td>
                    <td>${row.High.toFixed(2)}</td>
                    <td>${row.Low.toFixed(2)}</td>
                    <td>${row.Close.toFixed(2)}</td>
                    <td>${row.Volume.toLocaleString("en-IN")}</td>
                </tr>
            `).join("");

        message.textContent = "";

    } catch (error) {
        message.textContent = error.message;
    }
}

loadDashboard();
</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML, stocks=STOCKS.keys())


@app.route("/api/data")
def get_stock_data():

    stock = request.args.get("stock", "RELIANCE")
    period = request.args.get("period", "1y")

    if stock not in STOCKS:
        return jsonify({"error": "Invalid stock selected"}), 400

    if period not in ["3mo", "6mo", "1y", "2y", "5y"]:
        return jsonify({"error": "Invalid period selected"}), 400

    try:
        ticker = STOCKS[stock]

        df = yf.download(
            ticker,
            period=period,
            interval="1d",
            auto_adjust=True,
            progress=False,
            threads=False
        )

        if df.empty:
            return jsonify({
                "error": "No stock data found. Please try again later."
            }), 404

        # Handle both normal and multi-level column formats
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        required = ["Open", "High", "Low", "Close", "Volume"]

        for column in required:
            if column not in df.columns:
                return jsonify({
                    "error": f"Missing data column: {column}"
                }), 500

        df = df[required].dropna().copy()

        if len(df) < 2:
            return jsonify({
                "error": "Not enough data to calculate analytics."
            }), 404

        # Technical indicators
        df["MA20"] = df["Close"].rolling(window=20).mean()
        df["MA50"] = df["Close"].rolling(window=50).mean()

        # Financial metrics
        latest_price = float(df["Close"].iloc[-1])

        total_return = (
            (df["Close"].iloc[-1] / df["Close"].iloc[0]) - 1
        ) * 100

        daily_returns = df["Close"].pct_change().dropna()

        volatility = daily_returns.std() * (252 ** 0.5) * 100

        average_volume = df["Volume"].mean()

        # Prepare data for webpage
        output = df.reset_index()

        date_column = output.columns[0]

        output["Date"] = pd.to_datetime(
            output[date_column]
        ).dt.strftime("%Y-%m-%d")

        output = output.where(pd.notna(output), None)

        records = output[
            ["Date", "Open", "High", "Low", "Close", "Volume", "MA20", "MA50"]
        ].to_dict(orient="records")

        # Convert numpy values into standard Python values
        clean_records = []

        for row in records:
            clean_row = {}

            for key, value in row.items():
                if pd.isna(value):
                    clean_row[key] = None
                elif key == "Date":
                    clean_row[key] = str(value)
                else:
                    clean_row[key] = float(value)

            clean_records.append(clean_row)

        return jsonify({
            "stock": stock,
            "metrics": {
                "latest_price": float(latest_price),
                "total_return": float(total_return),
                "volatility": float(volatility),
                "average_volume": float(average_volume)
            },
            "data": clean_records
        })

    except Exception as error:
        return jsonify({
            "error": "Unable to retrieve stock data: " + str(error)
        }), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
