# 🌍 Global Market Intelligence Hub

A comprehensive, interactive web application built with Streamlit that provides profound insights, live-simulated metrics, and detailed analytics for major global stock indices across various geographic regions. 

## 🚀 Features

- **Global Coverage**: Explores major stock indices across North America, Europe, Asia-Pacific, Middle East, Africa, and Latin America (e.g., S&P 500, Nikkei 225, FTSE 100).
- **Detailed Analytics**: Dive deep into market caps, constituents, sector breakdowns, top holdings, methodology, and trading hours for each respective index.
- **Interactive Visualizations**: Powered by Plotly, featuring interactive charts and subplots to understand market compositions and historical trends.
- **Sleek UI Design**: A custom dark-mode, neon-styled interface with Orbitron typography to provide a premium, futuristic "Intelligence Hub" user experience.
- **Scoring System**: Unique algorithm to determine the strength/score of the index based on yield, volatility, market cap, and age.

## 🛠️ Technology Stack

- **Web Framework**: [Streamlit](https://streamlit.io/)
- **Data Manipulation**: [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Charting & Visualization**: [Plotly](https://plotly.com/python/) (Express and Graph Objects)

## 📦 Deployment on Streamlit Community Cloud (streamlit.app)

This project is fully ready for deployment on [Streamlit Community Cloud](https://share.streamlit.io/). I have explicitly added a `requirements.txt` so Streamlit's servers know exactly what dependencies to fetch.

### Steps to Deploy:
1. Ensure this project folder is pushed to a **GitHub** repository.
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/) and log in with GitHub.
3. Click on **New app**.
4. Select your newly pushed GitHub repository and branch.
5. Set the **Main file path** to `main.py`.
6. Click **Deploy!**

Streamlit Cloud will automatically install the libraries specified in `requirements.txt` and launch your robust dashboard.

## 💻 Running Locally

To run the application locally on your machine, follow these steps:

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app**:
   ```bash
   streamlit run main.py
   ```
   *The app will be accessible at `http://localhost:8501/`.*

## 📄 Data Attributes Profiled
For each stock index, the application evaluates:
- Country & Region
- Ticker & Exchange
- Underlying Methodology & Rebalancing Frequency
- Top Holdings & Sector Breakdowns
- All-Time Highs & Volatility Metrics
- Dividend Yields & Simulated Market Status
