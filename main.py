import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import random
import time
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(
    page_title="🌍 Global Market Intelligence Hub",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for mind-blowing design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;500;700&display=swap');
    
    .main {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: #ffffff;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0c0c1d 0%, #1a1a2e 50%, #16213e 100%);
    }
    
    h1, h2, h3 {
        font-family: 'Orbitron', sans-serif !important;
        background: linear-gradient(90deg, #00f5ff, #ff00ff, #00f5ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-size: 200% auto;
        animation: shine 3s linear infinite;
    }
    
    @keyframes shine {
        to {
            background-position: 200% center;
        }
    }
    
    .metric-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 20px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 60px rgba(0, 245, 255, 0.3);
        border-color: #00f5ff;
    }
    
    .index-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.05) 100%);
        border-radius: 15px;
        padding: 15px;
        margin: 10px 0;
        border-left: 4px solid #00f5ff;
        transition: all 0.3s ease;
    }
    
    .index-card:hover {
        background: linear-gradient(135deg, rgba(0,245,255,0.2) 0%, rgba(255,0,255,0.1) 100%);
        transform: scale(1.02);
    }
    
    .region-header {
        background: linear-gradient(90deg, #ff00ff, #00f5ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2rem;
        font-weight: 900;
        font-family: 'Orbitron', sans-serif;
        margin: 30px 0 20px 0;
    }
    
    .live-ticker {
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid #00f5ff;
        border-radius: 10px;
        padding: 10px;
        overflow: hidden;
        white-space: nowrap;
    }
    
    .glow-text {
        text-shadow: 0 0 10px #00f5ff, 0 0 20px #00f5ff, 0 0 30px #00f5ff;
    }
    
    .stButton>button {
        background: linear-gradient(90deg, #00f5ff, #ff00ff);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 10px 30px;
        font-family: 'Orbitron', sans-serif;
        font-weight: 700;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 20px rgba(0, 245, 255, 0.5);
    }
    
    .stSelectbox, .stMultiselect {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
    }
    
    .css-1d391kg {
        background: rgba(0, 0, 0, 0.3);
    }
    
    .comparison-table {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 15px;
        overflow: hidden;
    }
    
    .stDataFrame {
        background: transparent !important;
    }
    
    div[data-testid="stDataFrame"] {
        background: rgba(255, 255, 255, 0.05) !important;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
</style>
""", unsafe_allow_html=True)

# Helper functions
def get_timezone(country):
    timezones = {
        'United States': 'EST/EDT (-5/-4)',
        'United Kingdom': 'GMT/BST (0/+1)',
        'Germany': 'CET/CEST (+1/+2)',
        'France': 'CET/CEST (+1/+2)',
        'Japan': 'JST (+9)',
        'China': 'CST (+8)',
        'Hong Kong': 'HKT (+8)',
        'India': 'IST (+5:30)',
        'Australia': 'AEST/AEDT (+10/+11)',
        'Brazil': 'BRT (-3)',
        'Canada': 'EST/EDT (-5/-4)',
        'Switzerland': 'CET/CEST (+1/+2)',
        'Netherlands': 'CET/CEST (+1/+2)',
        'Sweden': 'CET/CEST (+1/+2)',
        'South Korea': 'KST (+9)',
        'Taiwan': 'CST (+8)',
        'Singapore': 'SGT (+8)',
        'Saudi Arabia': 'AST (+3)',
        'Israel': 'IST (+2)',
        'South Africa': 'SAST (+2)',
        'Argentina': 'ART (-3)',
        'Italy': 'CET/CEST (+1/+2)',
        'Spain': 'CET/CEST (+1/+2)'
    }
    return timezones.get(country, 'UTC')

def get_market_status(trading_hours):
    # Simplified check
    return "Open" if random.random() > 0.5 else "Closed"

def get_additional_links(region, country):
    links = {
        'North America': {
            'SEC EDGAR': 'https://www.sec.gov/edgar.shtml',
            'FINRA': 'https://www.finra.org/',
            'CBOE': 'https://www.cboe.com/'
        },
        'Europe': {
            'ESMA': 'https://www.esma.europa.eu/',
            'ECB Statistics': 'https://www.ecb.europa.eu/stats/',
            'Eurostat': 'https://ec.europa.eu/eurostat/'
        },
        'Asia-Pacific': {
            'World Bank Data': 'https://data.worldbank.org/',
            'IMF Data': 'https://data.imf.org/',
            'ADB': 'https://www.adb.org/data/main'
        }
    }
    return links.get(region, {'Investopedia': 'https://www.investopedia.com/'})

def calculate_score(info, yield_val):
    # Simple scoring algorithm
    score = yield_val * 10  # Yield component
    
    # Volatility penalty
    vol_scores = {'Low': 20, 'Low-Moderate': 15, 'Moderate': 10, 'High': 5, 'Very High': 0}
    score += vol_scores.get(info['volatility'], 10)
    
    # Size bonus
    if 'trillion' in info['market_cap'].lower():
        score += 15
    elif 'billion' in info['market_cap'].lower():
        score += 10
    
    # Age bonus
    if 2025 - info['founded'] > 50:
        score += 10
    
    return min(100, score)


# Initialize session state
if 'selected_region' not in st.session_state:
    st.session_state.selected_region = 'All'
if 'favorites' not in st.session_state:
    st.session_state.favorites = []
if 'view_mode' not in st.session_state:
    st.session_state.view_mode = 'Grid'

# Comprehensive data with detailed information
@st.cache_data
def load_market_data():
    data = {
        # North America
        'S&P 500': {
            'country': 'United States',
            'region': 'North America',
            'ticker': 'SPX',
            'exchange': 'NYSE/Nasdaq',
            'website': 'https://www.spglobal.com/spdji/en/indices/equity/sp-500/',
            'description': 'The Standard and Poor\'s 500 is a stock market index tracking the performance of 500 large companies listed on stock exchanges in the United States. It is one of the most commonly followed equity indices.',
            'market_cap': '$40+ trillion',
            'founded': 1957,
            'constituents': 505,
            'currency': 'USD',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Technology': 28.2, 'Healthcare': 13.4, 'Financials': 12.8, 'Consumer Discretionary': 10.5, 'Communication': 9.1, 'Industrials': 8.3, 'Consumer Staples': 6.2, 'Energy': 4.4, 'Utilities': 2.8, 'Real Estate': 2.7, 'Materials': 2.6},
            'top_holdings': ['Apple', 'Microsoft', 'NVIDIA', 'Amazon', 'Meta', 'Tesla', 'Alphabet A', 'Alphabet C', 'Berkshire Hathaway', 'Broadcom'],
            'trading_hours': '9:30 AM - 4:00 PM ET',
            'all_time_high': '6,100+ (Jan 2025)',
            'dividend_yield': '~1.4%',
            'volatility': 'Moderate',
            'rebalancing': 'Quarterly'
        },
        'Dow Jones': {
            'country': 'United States',
            'region': 'North America',
            'ticker': 'DJI',
            'exchange': 'NYSE',
            'website': 'https://www.spglobal.com/spdji/en/indices/equity/dow-jones-industrial-average/',
            'description': 'The Dow Jones Industrial Average is a stock market index of 30 prominent companies listed on stock exchanges in the United States. It is one of the oldest and most-watched indices globally.',
            'market_cap': '$12+ trillion',
            'founded': 1896,
            'constituents': 30,
            'currency': 'USD',
            'methodology': 'Price-weighted',
            'sector_breakdown': {'Technology': 20.1, 'Healthcare': 17.3, 'Financials': 15.8, 'Consumer Discretionary': 14.2, 'Industrials': 13.5, 'Consumer Staples': 8.9, 'Energy': 4.2, 'Materials': 3.8, 'Utilities': 2.2},
            'top_holdings': ['UnitedHealth', 'Goldman Sachs', 'Microsoft', 'Home Depot', 'Caterpillar', 'Salesforce', 'Amgen', 'Visa', 'Travelers', 'JPMorgan'],
            'trading_hours': '9:30 AM - 4:00 PM ET',
            'all_time_high': '45,000+ (Nov 2024)',
            'dividend_yield': '~2.1%',
            'volatility': 'Low-Moderate',
            'rebalancing': 'As needed'
        },
        'Nasdaq Composite': {
            'country': 'United States',
            'region': 'North America',
            'ticker': 'IXIC',
            'exchange': 'Nasdaq',
            'website': 'https://www.nasdaq.com/market-activity/indexes/composite',
            'description': 'The Nasdaq Composite is a stock market index that includes almost all stocks listed on the Nasdaq stock exchange. It is heavily weighted towards technology companies.',
            'market_cap': '$25+ trillion',
            'founded': 1971,
            'constituents': 3000,
            'currency': 'USD',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Technology': 46.2, 'Consumer Discretionary': 16.8, 'Healthcare': 10.3, 'Communication': 8.7, 'Financials': 6.2, 'Industrials': 4.1, 'Consumer Staples': 3.8, 'Utilities': 1.9, 'Energy': 1.2, 'Materials': 0.8},
            'top_holdings': ['Apple', 'Microsoft', 'NVIDIA', 'Amazon', 'Meta', 'Tesla', 'Alphabet', 'Broadcom', 'PepsiCo', 'Costco'],
            'trading_hours': '9:30 AM - 4:00 PM ET',
            'all_time_high': '20,000+ (Dec 2024)',
            'dividend_yield': '~0.9%',
            'volatility': 'High',
            'rebalancing': 'Daily'
        },
        'Nasdaq-100': {
            'country': 'United States',
            'region': 'North America',
            'ticker': 'NDX',
            'exchange': 'Nasdaq',
            'website': 'https://www.nasdaq.com/market-activity/indexes/ndx',
            'description': 'The Nasdaq-100 includes 100 of the largest domestic and international non-financial companies listed on the Nasdaq Stock Market based on market capitalization.',
            'market_cap': '$20+ trillion',
            'founded': 1985,
            'constituents': 102,
            'currency': 'USD',
            'methodology': 'Modified market-capitalization-weighted',
            'sector_breakdown': {'Technology': 54.3, 'Consumer Discretionary': 18.2, 'Healthcare': 7.8, 'Communication': 7.4, 'Consumer Staples': 6.1, 'Industrials': 3.8, 'Utilities': 2.4},
            'top_holdings': ['Apple', 'Microsoft', 'NVIDIA', 'Amazon', 'Meta', 'Tesla', 'Broadcom', 'Alphabet', 'PepsiCo', 'Costco'],
            'trading_hours': '9:30 AM - 4:00 PM ET',
            'all_time_high': '22,000+ (Dec 2024)',
            'dividend_yield': '~0.7%',
            'volatility': 'Very High',
            'rebalancing': 'Quarterly'
        },
        'Russell 2000': {
            'country': 'United States',
            'region': 'North America',
            'ticker': 'RUT',
            'exchange': 'NYSE/Nasdaq',
            'website': 'https://www.ftserussell.com/products/indices/russell-us',
            'description': 'The Russell 2000 Index is a small-cap stock market index that makes up the smallest 2,000 stocks in the Russell 3000 Index.',
            'market_cap': '$2.5 trillion',
            'founded': 1984,
            'constituents': 2000,
            'currency': 'USD',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 16.2, 'Industrials': 15.8, 'Healthcare': 15.3, 'Technology': 14.7, 'Consumer Discretionary': 10.9, 'Real Estate': 7.8, 'Materials': 6.4, 'Energy': 5.9, 'Consumer Staples': 4.2, 'Utilities': 2.8},
            'top_holdings': ['Super Micro Computer', 'MicroStrategy', 'Celsius Holdings', 'Iridium Communications', 'StepStone Group'],
            'trading_hours': '9:30 AM - 4:00 PM ET',
            'all_time_high': '2,400+ (Nov 2021)',
            'dividend_yield': '~1.3%',
            'volatility': 'Very High',
            'rebalancing': 'Annual'
        },
        'S&P/TSX Composite': {
            'country': 'Canada',
            'region': 'North America',
            'ticker': 'GSPTSE',
            'exchange': 'Toronto Stock Exchange',
            'website': 'https://www.tsx.com/',
            'description': 'The S&P/TSX Composite Index is the benchmark Canadian index, representing roughly 70% of the total market capitalization on the Toronto Stock Exchange.',
            'market_cap': 'CAD $3.5 trillion',
            'founded': 1977,
            'constituents': 250,
            'currency': 'CAD',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 31.2, 'Energy': 18.5, 'Materials': 12.8, 'Industrials': 10.3, 'Technology': 8.7, 'Consumer Discretionary': 6.2, 'Communication': 4.1, 'Utilities': 3.8, 'Healthcare': 2.4, 'Consumer Staples': 2.0},
            'top_holdings': ['Royal Bank of Canada', 'Shopify', 'Toronto-Dominion Bank', 'Canadian Natural Resources', 'Enbridge', 'Bank of Nova Scotia', 'Barrick Gold', 'Brookfield', 'Canadian National Railway', 'Constellation Software'],
            'trading_hours': '9:30 AM - 4:00 PM ET',
            'all_time_high': '22,000+ (Feb 2025)',
            'dividend_yield': '~3.1%',
            'volatility': 'Moderate',
            'rebalancing': 'Quarterly'
        },
        
        # Europe
        'FTSE 100': {
            'country': 'United Kingdom',
            'region': 'Europe',
            'ticker': 'UKX',
            'exchange': 'London Stock Exchange',
            'website': 'https://www.lseg.com/ftse-russell',
            'description': 'The Financial Times Stock Exchange 100 Index is a share index of the 100 companies listed on the London Stock Exchange with the highest market capitalization.',
            'market_cap': '£2 trillion',
            'founded': 1984,
            'constituents': 100,
            'currency': 'GBP',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 18.2, 'Consumer Staples': 16.8, 'Energy': 12.4, 'Healthcare': 11.3, 'Industrials': 10.9, 'Consumer Discretionary': 8.7, 'Materials': 7.2, 'Technology': 6.8, 'Communication': 4.5, 'Utilities': 3.2},
            'top_holdings': ['AstraZeneca', 'Shell', 'HSBC Holdings', 'Unilever', 'BP', 'Diageo', 'Rio Tinto', 'Glencore', 'British American Tobacco', 'Relx'],
            'trading_hours': '8:00 AM - 4:30 PM GMT',
            'all_time_high': '8,400+ (Feb 2023)',
            'dividend_yield': '~3.8%',
            'volatility': 'Moderate',
            'rebalancing': 'Quarterly'
        },
        'DAX': {
            'country': 'Germany',
            'region': 'Europe',
            'ticker': 'DAX',
            'exchange': 'Frankfurt Stock Exchange',
            'website': 'https://www.deutsche-boerse.com/dbg-en/indices/',
            'description': 'The DAX is a blue-chip stock market index consisting of the 40 major German companies trading on the Frankfurt Stock Exchange.',
            'market_cap': '€1.8 trillion',
            'founded': 1988,
            'constituents': 40,
            'currency': 'EUR',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Industrials': 20.5, 'Technology': 18.2, 'Consumer Discretionary': 15.8, 'Financials': 12.4, 'Healthcare': 10.3, 'Materials': 8.7, 'Communication': 6.2, 'Energy': 4.1, 'Consumer Staples': 3.8},
            'top_holdings': ['SAP', 'Siemens', 'Allianz', 'Deutsche Telekom', 'BASF', 'Airbus', 'Bayer', 'Merck', 'Adidas', 'BMW'],
            'trading_hours': '9:00 AM - 5:30 PM CET',
            'all_time_high': '21,000+ (Mar 2025)',
            'dividend_yield': '~2.9%',
            'volatility': 'Moderate-High',
            'rebalancing': 'Quarterly'
        },
        'CAC 40': {
            'country': 'France',
            'region': 'Europe',
            'ticker': 'PX1',
            'exchange': 'Euronext Paris',
            'website': 'https://www.euronext.com/',
            'description': 'The CAC 40 is a benchmark French stock market index. The index represents a capitalization-weighted measure of the 40 most significant stocks among the 100 largest market caps on the Euronext Paris.',
            'market_cap': '€2.2 trillion',
            'founded': 1987,
            'constituents': 40,
            'currency': 'EUR',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Consumer Discretionary': 18.2, 'Industrials': 16.8, 'Healthcare': 14.3, 'Financials': 12.9, 'Technology': 10.5, 'Consumer Staples': 9.7, 'Energy': 7.2, 'Materials': 5.8, 'Communication': 3.6, 'Utilities': 1.0},
            'top_holdings': ['LVMH', 'TotalEnergies', 'Sanofi', 'Hermès', 'L\'Oréal', 'Schneider Electric', 'Airbus', 'Air Liquide', 'BNP Paribas', 'Safran'],
            'trading_hours': '9:00 AM - 5:30 PM CET',
            'all_time_high': '8,200+ (Mar 2024)',
            'dividend_yield': '~3.1%',
            'volatility': 'Moderate',
            'rebalancing': 'Quarterly'
        },
        'FTSE MIB': {
            'country': 'Italy',
            'region': 'Europe',
            'ticker': 'FTSEMIB',
            'exchange': 'Borsa Italiana',
            'website': 'https://www.euronext.com/',
            'description': 'The FTSE MIB is the benchmark stock market index for the Borsa Italiana, the Italian national stock exchange.',
            'market_cap': '€650 billion',
            'founded': 2004,
            'constituents': 40,
            'currency': 'EUR',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 28.5, 'Utilities': 18.2, 'Energy': 12.4, 'Industrials': 11.8, 'Consumer Discretionary': 9.3, 'Technology': 7.6, 'Healthcare': 5.2, 'Materials': 4.1, 'Consumer Staples': 2.9},
            'top_holdings': ['Enel', 'Intesa Sanpaolo', 'Eni', 'Unicredit', 'Stellantis', 'Generali', 'Terna', 'Moncler', 'Snam', 'Leonardo'],
            'trading_hours': '9:00 AM - 5:30 PM CET',
            'all_time_high': '35,000+ (2007)',
            'dividend_yield': '~4.2%',
            'volatility': 'High',
            'rebalancing': 'Quarterly'
        },
        'IBEX 35': {
            'country': 'Spain',
            'region': 'Europe',
            'ticker': 'IBEX',
            'exchange': 'BME',
            'website': 'https://www.bolsasymercados.es/',
            'description': 'The IBEX 35 is the benchmark stock market index of the Bolsa de Madrid, Spain\'s principal stock exchange.',
            'market_cap': '€600 billion',
            'founded': 1992,
            'constituents': 35,
            'currency': 'EUR',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 32.4, 'Utilities': 15.8, 'Energy': 12.3, 'Industrials': 11.2, 'Communication': 8.7, 'Consumer Discretionary': 7.9, 'Consumer Staples': 6.2, 'Technology': 3.5, 'Materials': 2.0},
            'top_holdings': ['Inditex', 'Banco Santander', 'BBVA', 'Iberdrola', 'Cellnex Telecom', 'Amadeus', 'Telefónica', 'Repsol', 'Naturgy', 'Ferrovial'],
            'trading_hours': '9:00 AM - 5:30 PM CET',
            'all_time_high': '16,000+ (2007)',
            'dividend_yield': '~4.5%',
            'volatility': 'High',
            'rebalancing': 'Quarterly'
        },
        'SMI': {
            'country': 'Switzerland',
            'region': 'Europe',
            'ticker': 'SMI',
            'exchange': 'SIX Swiss Exchange',
            'website': 'https://www.six-group.com/en/products-services/the-swiss-stock-exchange.html',
            'description': 'The Swiss Market Index is Switzerland\'s blue-chip stock market index, which makes it the most important in the country.',
            'market_cap': 'CHF 1.5 trillion',
            'founded': 1988,
            'constituents': 20,
            'currency': 'CHF',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Healthcare': 34.2, 'Consumer Staples': 22.8, 'Financials': 18.5, 'Industrials': 12.3, 'Technology': 6.8, 'Materials': 3.4, 'Communication': 2.0},
            'top_holdings': ['Roche', 'Nestlé', 'Novartis', 'UBS', 'Zurich Insurance', 'ABB', 'Lonza', 'Richemont', 'Sika', 'Givaudan'],
            'trading_hours': '9:00 AM - 5:30 PM CET',
            'all_time_high': '12,500+ (Mar 2024)',
            'dividend_yield': '~2.8%',
            'volatility': 'Low-Moderate',
            'rebalancing': 'Quarterly'
        },
        'AEX': {
            'country': 'Netherlands',
            'region': 'Europe',
            'ticker': 'AEX',
            'exchange': 'Euronext Amsterdam',
            'website': 'https://www.euronext.com/',
            'description': 'The AEX index, derived from Amsterdam Exchange index, is a stock market index composed of Dutch companies that trade on Euronext Amsterdam.',
            'market_cap': '€800 billion',
            'founded': 1983,
            'constituents': 25,
            'currency': 'EUR',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Technology': 28.5, 'Consumer Discretionary': 18.2, 'Financials': 15.3, 'Industrials': 12.4, 'Healthcare': 10.8, 'Communication': 7.2, 'Energy': 4.6, 'Materials': 3.0},
            'top_holdings': ['ASML Holding', 'Prosus', 'ING Group', 'Adyen', 'Shell', 'Unilever', 'Ahold Delhaize', 'Wolters Kluwer', 'Heineken', 'ASR Nederland'],
            'trading_hours': '9:00 AM - 5:30 PM CET',
            'all_time_high': '900+ (Sep 2021)',
            'dividend_yield': '~3.2%',
            'volatility': 'Moderate',
            'rebalancing': 'Quarterly'
        },
        'OMX Stockholm 30': {
            'country': 'Sweden',
            'region': 'Europe',
            'ticker': 'OMXS30',
            'exchange': 'Nasdaq Stockholm',
            'website': 'https://www.nasdaq.com/solutions/european-market-infrastructure',
            'description': 'The OMX Stockholm 30 is a stock market index for the Stockholm Stock Exchange. It is a capitalization-weighted index that consists of the 30 most-traded stock classes.',
            'market_cap': 'SEK 8 trillion',
            'founded': 1986,
            'constituents': 30,
            'currency': 'SEK',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Industrials': 28.5, 'Financials': 18.2, 'Technology': 15.8, 'Healthcare': 12.4, 'Consumer Discretionary': 10.3, 'Materials': 7.2, 'Communication': 4.6, 'Energy': 3.0},
            'top_holdings': ['Investor AB', 'Atlas Copco', 'Volvo', 'Nordea Bank', 'Ericsson', 'Assa Abloy', 'Sandvik', 'SEB', 'Swedbank', 'Hexagon'],
            'trading_hours': '9:00 AM - 5:30 PM CET',
            'all_time_high': '2,500+ (Nov 2021)',
            'dividend_yield': '~2.9%',
            'volatility': 'Moderate-High',
            'rebalancing': 'Semi-annual'
        },
        
        # Asia-Pacific
        'Nikkei 225': {
            'country': 'Japan',
            'region': 'Asia-Pacific',
            'ticker': 'N225',
            'exchange': 'Tokyo Stock Exchange',
            'website': 'https://www.jpx.co.jp/english/',
            'description': 'The Nikkei 225, or Nikkei Stock Average, is a stock market index for the Tokyo Stock Exchange. It has been calculated daily by the Nihon Keizai Shinbun newspaper since 1950.',
            'market_cap': '¥600 trillion',
            'founded': 1950,
            'constituents': 225,
            'currency': 'JPY',
            'methodology': 'Price-weighted',
            'sector_breakdown': {'Technology': 23.5, 'Consumer Discretionary': 18.2, 'Industrials': 16.8, 'Financials': 12.4, 'Healthcare': 10.3, 'Communication': 7.8, 'Consumer Staples': 5.2, 'Materials': 3.8, 'Energy': 1.8, 'Utilities': 0.2},
            'top_holdings': ['Tokyo Electron', 'Fast Retailing', 'Advantest', 'SoftBank Group', 'Sony Group', 'Keyence', 'Recruit Holdings', 'Mitsubishi UFJ', 'Nippon Telegraph', 'Daikin Industries'],
            'trading_hours': '9:00 AM - 3:00 PM JST (lunch break 11:30-12:30)',
            'all_time_high': '40,000+ (Mar 2024)',
            'dividend_yield': '~1.8%',
            'volatility': 'High',
            'rebalancing': 'Annual'
        },
        'TOPIX': {
            'country': 'Japan',
            'region': 'Asia-Pacific',
            'ticker': 'TOPX',
            'exchange': 'Tokyo Stock Exchange',
            'website': 'https://www.jpx.co.jp/english/',
            'description': 'The Tokyo Stock Price Index, commonly known as TOPIX, along with the Nikkei 225, is an important stock market index for the Tokyo Stock Exchange in Japan.',
            'market_cap': '¥700 trillion',
            'founded': 1969,
            'constituents': 2000,
            'currency': 'JPY',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Technology': 18.5, 'Financials': 16.2, 'Consumer Discretionary': 14.8, 'Industrials': 14.2, 'Communication': 10.5, 'Healthcare': 9.3, 'Consumer Staples': 7.8, 'Materials': 5.2, 'Energy': 2.8, 'Utilities': 0.7},
            'top_holdings': ['Toyota', 'Mitsubishi UFJ', 'Sony', 'Nippon Telegraph', 'Keyence', 'Tokyo Electron', 'KDDI', 'Sumitomo Mitsui', 'Honda', 'Shin-Etsu Chemical'],
            'trading_hours': '9:00 AM - 3:00 PM JST',
            'all_time_high': '2,900+ (1989)',
            'dividend_yield': '~2.1%',
            'volatility': 'Moderate',
            'rebalancing': 'Annual'
        },
        'Shanghai Composite': {
            'country': 'China',
            'region': 'Asia-Pacific',
            'ticker': '000001',
            'exchange': 'Shanghai Stock Exchange',
            'website': 'http://english.sse.com.cn/',
            'description': 'The Shanghai Composite Index is a stock market index of all stocks that are traded at the Shanghai Stock Exchange.',
            'market_cap': '¥50 trillion',
            'founded': 1991,
            'constituents': 2000,
            'currency': 'CNY',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 22.5, 'Industrials': 18.2, 'Technology': 15.8, 'Materials': 12.4, 'Consumer Discretionary': 10.3, 'Healthcare': 7.8, 'Energy': 6.2, 'Consumer Staples': 4.1, 'Communication': 2.7},
            'top_holdings': ['Kweichow Moutai', 'Industrial & Commercial Bank', 'China Merchants Bank', 'Ping An Insurance', 'Wuliangye', 'China Life', 'Bank of China', 'PetroChina', 'Longi Green Energy', 'BYD'],
            'trading_hours': '9:30 AM - 3:00 PM CST (lunch break 11:30-1:00)',
            'all_time_high': '6,000+ (Oct 2007)',
            'dividend_yield': '~2.5%',
            'volatility': 'Very High',
            'rebalancing': 'Daily'
        },
        'CSI 300': {
            'country': 'China',
            'region': 'Asia-Pacific',
            'ticker': 'CSI300',
            'exchange': 'Shanghai/Shenzhen',
            'website': 'http://www.csindex.com.cn/en/',
            'description': 'The CSI 300 is a capitalization-weighted stock market index designed to replicate the performance of the top 300 stocks traded in the Shanghai and Shenzhen stock exchanges.',
            'market_cap': '¥40 trillion',
            'founded': 2005,
            'constituents': 300,
            'currency': 'CNY',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 24.2, 'Consumer Discretionary': 16.8, 'Technology': 15.3, 'Industrials': 12.9, 'Healthcare': 10.5, 'Materials': 8.7, 'Consumer Staples': 6.2, 'Communication': 3.5, 'Energy': 1.9},
            'top_holdings': ['Kweichow Moutai', 'CATL', 'Ping An Insurance', 'China Merchants Bank', 'Wuliangye', 'Longi Green Energy', 'BYD', 'China Life', 'Industrial Bank', 'Midea Group'],
            'trading_hours': '9:30 AM - 3:00 PM CST',
            'all_time_high': '6,000+ (2007)',
            'dividend_yield': '~2.3%',
            'volatility': 'Very High',
            'rebalancing': 'Semi-annual'
        },
        'Hang Seng': {
            'country': 'Hong Kong',
            'region': 'Asia-Pacific',
            'ticker': 'HSI',
            'exchange': 'Hong Kong Stock Exchange',
            'website': 'https://www.hsi.com.hk/',
            'description': 'The Hang Seng Index is a freefloat-adjusted market capitalization-weighted stock market index in Hong Kong.',
            'market_cap': 'HKD 20 trillion',
            'founded': 1969,
            'constituents': 80,
            'currency': 'HKD',
            'methodology': 'Free-float-adjusted market-capitalization-weighted',
            'sector_breakdown': {'Financials': 32.5, 'Technology': 18.2, 'Communication': 12.4, 'Consumer Discretionary': 10.8, 'Real Estate': 8.7, 'Industrials': 7.3, 'Healthcare': 5.2, 'Energy': 3.1, 'Consumer Staples': 1.8},
            'top_holdings': ['Tencent', 'Alibaba', 'HSBC Holdings', 'AIA', 'Meituan', 'China Mobile', 'JD.com', 'Xiaomi', 'CNOOC', 'Bank of China'],
            'trading_hours': '9:30 AM - 4:00 PM HKT (lunch break 12:00-1:00)',
            'all_time_high': '33,000+ (Jan 2018)',
            'dividend_yield': '~3.8%',
            'volatility': 'High',
            'rebalancing': 'Quarterly'
        },
        'BSE SENSEX': {
            'country': 'India',
            'region': 'Asia-Pacific',
            'ticker': 'SENSEX',
            'exchange': 'Bombay Stock Exchange',
            'website': 'https://www.bseindia.com/',
            'description': 'The S&P BSE SENSEX is a free-float market-weighted stock market index of 30 well-established and financially sound companies listed on the Bombay Stock Exchange.',
            'market_cap': '₹280 trillion',
            'founded': 1986,
            'constituents': 30,
            'currency': 'INR',
            'methodology': 'Free-float market-capitalization-weighted',
            'sector_breakdown': {'Financials': 34.2, 'Technology': 15.8, 'Consumer Discretionary': 12.4, 'Industrials': 10.5, 'Healthcare': 8.7, 'Energy': 7.3, 'Consumer Staples': 6.2, 'Materials': 3.9, 'Communication': 1.0},
            'top_holdings': ['Reliance Industries', 'HDFC Bank', 'ICICI Bank', 'Infosys', 'TCS', 'Bharti Airtel', 'ITC', 'State Bank of India', 'Larsen & Toubro', 'HCL Technologies'],
            'trading_hours': '9:15 AM - 3:30 PM IST',
            'all_time_high': '85,000+ (Sep 2024)',
            'dividend_yield': '~1.2%',
            'volatility': 'Very High',
            'rebalancing': 'Semi-annual'
        },
        'NIFTY 50': {
            'country': 'India',
            'region': 'Asia-Pacific',
            'ticker': 'NIFTY',
            'exchange': 'National Stock Exchange',
            'website': 'https://www.nseindia.com/',
            'description': 'The NIFTY 50 is the flagship index on the National Stock Exchange of India Ltd. (NSE). The Index tracks the behavior of a portfolio of blue-chip companies.',
            'market_cap': '₹300 trillion',
            'founded': 1996,
            'constituents': 50,
            'currency': 'INR',
            'methodology': 'Free-float market-capitalization-weighted',
            'sector_breakdown': {'Financials': 36.8, 'Technology': 14.2, 'Consumer Discretionary': 12.5, 'Industrials': 9.8, 'Healthcare': 8.4, 'Energy': 7.2, 'Consumer Staples': 6.1, 'Materials': 3.5, 'Communication': 1.5},
            'top_holdings': ['Reliance Industries', 'HDFC Bank', 'ICICI Bank', 'Infosys', 'TCS', 'Bharti Airtel', 'ITC', 'State Bank of India', 'Larsen & Toubro', 'Kotak Mahindra Bank'],
            'trading_hours': '9:15 AM - 3:30 PM IST',
            'all_time_high': '26,000+ (Sep 2024)',
            'dividend_yield': '~1.1%',
            'volatility': 'Very High',
            'rebalancing': 'Semi-annual'
        },
        'KOSPI': {
            'country': 'South Korea',
            'region': 'Asia-Pacific',
            'ticker': 'KOSPI',
            'exchange': 'Korea Exchange',
            'website': 'http://global.krx.co.kr/',
            'description': 'The Korea Composite Stock Price Index or KOSPI is the index of all common stocks traded on the Stock Market Division of the Korea Exchange.',
            'market_cap': '₩2,000 trillion',
            'founded': 1983,
            'constituents': 2000,
            'currency': 'KRW',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Technology': 32.5, 'Consumer Discretionary': 16.8, 'Financials': 12.4, 'Industrials': 11.2, 'Communication': 9.8, 'Healthcare': 7.3, 'Materials': 5.2, 'Consumer Staples': 3.8, 'Energy': 1.0},
            'top_holdings': ['Samsung Electronics', 'SK Hynix', 'Hyundai Motor', 'LG Energy Solution', 'Samsung SDI', 'Kia', 'NAVER', 'Kakao', 'Hybe', 'POSCO Holdings'],
            'trading_hours': '9:00 AM - 3:30 PM KST',
            'all_time_high': '3,300+ (Jul 2021)',
            'dividend_yield': '~1.8%',
            'volatility': 'High',
            'rebalancing': 'Daily'
        },
        'TAIEX': {
            'country': 'Taiwan',
            'region': 'Asia-Pacific',
            'ticker': 'TWII',
            'exchange': 'Taiwan Stock Exchange',
            'website': 'https://www.twse.com.tw/en/',
            'description': 'The Taiwan Capitalization Weighted Stock Index is a stock market index for companies traded on the Taiwan Stock Exchange.',
            'market_cap': 'TWD 60 trillion',
            'founded': 1967,
            'constituents': 1000,
            'currency': 'TWD',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Technology': 58.2, 'Financials': 14.5, 'Industrials': 8.7, 'Consumer Discretionary': 6.3, 'Materials': 4.8, 'Communication': 3.2, 'Healthcare': 2.1, 'Consumer Staples': 1.8, 'Energy': 0.4},
            'top_holdings': ['Taiwan Semiconductor', 'Foxconn', 'MediaTek', 'Delta Electronics', 'Cathay Financial', 'Fubon Financial', 'Chunghwa Telecom', 'Hon Hai Precision', 'Novatek Microelectronics', 'Largan Precision'],
            'trading_hours': '9:00 AM - 1:30 PM TST',
            'all_time_high': '24,000+ (Jan 2022)',
            'dividend_yield': '~3.2%',
            'volatility': 'Very High',
            'rebalancing': 'Daily'
        },
        'Straits Times': {
            'country': 'Singapore',
            'region': 'Asia-Pacific',
            'ticker': 'STI',
            'exchange': 'Singapore Exchange',
            'website': 'https://www.sgx.com/',
            'description': 'The FTSE Straits Times Index is a capitalization-weighted stock market index that is regarded as the benchmark index for the Singapore stock market.',
            'market_cap': 'SGD 500 billion',
            'founded': 1966,
            'constituents': 30,
            'currency': 'SGD',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 46.2, 'Real Estate': 18.5, 'Industrials': 12.4, 'Communication': 7.8, 'Consumer Discretionary': 6.3, 'Consumer Staples': 4.2, 'Technology': 3.1, 'Energy': 1.5},
            'top_holdings': ['DBS Group', 'Oversea-Chinese Banking', 'United Overseas Bank', 'Ascendas Real Estate', 'CapitaLand Integrated Commercial', 'Wilmar International', 'Singapore Technologies', 'Singtel', 'CapitaLand Ascendas REIT', 'Hongkong Land'],
            'trading_hours': '9:00 AM - 5:00 PM SGT',
            'all_time_high': '3,900+ (Oct 2007)',
            'dividend_yield': '~4.1%',
            'volatility': 'Moderate',
            'rebalancing': 'Quarterly'
        },
        'ASX 200': {
            'country': 'Australia',
            'region': 'Asia-Pacific',
            'ticker': 'AXJO',
            'exchange': 'Australian Securities Exchange',
            'website': 'https://www.asx.com.au/',
            'description': 'The S&P/ASX 200 is Australia\'s leading share market index and contains the top 200 ASX listed companies by way of float-adjusted market capitalization.',
            'market_cap': 'AUD 2.5 trillion',
            'founded': 2000,
            'constituents': 200,
            'currency': 'AUD',
            'methodology': 'Float-adjusted market-capitalization-weighted',
            'sector_breakdown': {'Financials': 28.5, 'Materials': 18.2, 'Healthcare': 10.8, 'Industrials': 8.7, 'Consumer Discretionary': 7.9, 'Real Estate': 7.3, 'Energy': 6.2, 'Communication': 5.1, 'Consumer Staples': 4.8, 'Technology': 2.5},
            'top_holdings': ['Commonwealth Bank', 'BHP Group', 'CSL', 'Westpac', 'National Australia Bank', 'ANZ Bank', 'Macquarie Group', 'Wesfarmers', 'Woolworths', 'Rio Tinto'],
            'trading_hours': '10:00 AM - 4:00 PM AEST',
            'all_time_high': '8,100+ (Mar 2024)',
            'dividend_yield': '~4.2%',
            'volatility': 'Moderate',
            'rebalancing': 'Quarterly'
        },
        
        # Middle East & Africa
        'Tadawul All Share': {
            'country': 'Saudi Arabia',
            'region': 'Middle East',
            'ticker': 'TASI',
            'exchange': 'Saudi Exchange',
            'website': 'https://www.saudiexchange.sa/',
            'description': 'The Tadawul All Share Index is the major stock market index of Saudi Arabia, representing all listed companies on the Saudi Stock Exchange.',
            'market_cap': 'SAR 10 trillion',
            'founded': 1985,
            'constituents': 200,
            'currency': 'SAR',
            'methodology': 'Free-float market-capitalization-weighted',
            'sector_breakdown': {'Financials': 35.2, 'Materials': 22.8, 'Energy': 18.5, 'Communication': 8.7, 'Consumer Discretionary': 6.3, 'Healthcare': 4.2, 'Industrials': 3.1, 'Utilities': 1.2},
            'top_holdings': ['Saudi Aramco', 'Al Rajhi Bank', 'Saudi National Bank', 'SABIC', 'ACWA Power', 'STC', 'Riyad Bank', 'Saudi British Bank', 'Arab National Bank', 'Ma\'aden'],
            'trading_hours': '10:00 AM - 3:00 PM AST',
            'all_time_high': '12,000+ (May 2023)',
            'dividend_yield': '~3.8%',
            'volatility': 'High',
            'rebalancing': 'Daily'
        },
        'TA-125': {
            'country': 'Israel',
            'region': 'Middle East',
            'ticker': 'TA125',
            'exchange': 'Tel Aviv Stock Exchange',
            'website': 'https://www.tase.co.il/',
            'description': 'The TA-125 Index is a stock market index of the 125 largest companies listed on the Tel Aviv Stock Exchange.',
            'market_cap': 'ILS 800 billion',
            'founded': 1992,
            'constituents': 125,
            'currency': 'ILS',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Technology': 28.5, 'Financials': 24.2, 'Healthcare': 15.8, 'Real Estate': 12.4, 'Industrials': 8.7, 'Communication': 5.3, 'Consumer Discretionary': 3.1, 'Materials': 2.0},
            'top_holdings': ['NICE', 'Check Point', 'Bank Leumi', 'Bank Hapoalim', 'Teva Pharmaceutical', 'Elbit Systems', 'Israel Discount Bank', 'Mizrahi Tefahot Bank', 'Bezeq', 'Ormat Technologies'],
            'trading_hours': '9:45 AM - 4:30 PM IST',
            'all_time_high': '1,900+ (Jan 2022)',
            'dividend_yield': '~2.1%',
            'volatility': 'High',
            'rebalancing': 'Quarterly'
        },
        'FTSE/JSE All Share': {
            'country': 'South Africa',
            'region': 'Africa',
            'ticker': 'JALSH',
            'exchange': 'Johannesburg Stock Exchange',
            'website': 'https://www.jse.co.za/',
            'description': 'The FTSE/JSE All Share Index is a stock market index that represents 99% of the full market value of all eligible equity securities listed on the Main Board of the JSE.',
            'market_cap': 'ZAR 20 trillion',
            'founded': 2002,
            'constituents': 400,
            'currency': 'ZAR',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 28.5, 'Materials': 22.3, 'Consumer Discretionary': 12.8, 'Industrials': 10.5, 'Communication': 8.7, 'Consumer Staples': 6.4, 'Healthcare': 4.2, 'Energy': 4.1, 'Technology': 2.5},
            'top_holdings': ['Naspers', 'FirstRand', 'Standard Bank', 'MTN Group', 'Anglo American', 'Sasol', 'Absa Group', 'Vodacom', 'Sanlam', 'Old Mutual'],
            'trading_hours': '9:00 AM - 5:00 PM SAST',
            'all_time_high': '80,000+ (Jan 2018)',
            'dividend_yield': '~3.5%',
            'volatility': 'Very High',
            'rebalancing': 'Quarterly'
        },
        
        # Latin America
        'Ibovespa': {
            'country': 'Brazil',
            'region': 'Latin America',
            'ticker': 'IBOV',
            'exchange': 'B3',
            'website': 'https://www.b3.com.br/',
            'description': 'The Bovespa Index is the main indicator of the Brazilian stock market\'s average performance, consisting of the stocks with the highest trading volume in the last 12 months.',
            'market_cap': 'BRL 10 trillion',
            'founded': 1968,
            'constituents': 80,
            'currency': 'BRL',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 24.5, 'Materials': 18.2, 'Energy': 15.8, 'Consumer Discretionary': 12.4, 'Communication': 8.7, 'Industrials': 7.3, 'Consumer Staples': 6.2, 'Utilities': 4.1, 'Healthcare': 2.8},
            'top_holdings': ['Petrobras', 'Vale', 'Itaú Unibanco', 'Banco do Brasil', 'Bradesco', 'Ambev', 'WEG', 'BTG Pactual', 'Santander Brasil', 'Localiza'],
            'trading_hours': '10:00 AM - 5:00 PM BRT',
            'all_time_high': '130,000+ (Jan 2025)',
            'dividend_yield': '~4.2%',
            'volatility': 'Very High',
            'rebalancing': 'Quarterly'
        },
        'MERVAL': {
            'country': 'Argentina',
            'region': 'Latin America',
            'ticker': 'MERV',
            'exchange': 'Buenos Aires Stock Exchange',
            'website': 'https://www.bcba.sba.com.ar/',
            'description': 'The MERVAL Index is the most important index of the Buenos Aires Stock Exchange. It is a price-weighted index of the leading companies listed on the exchange.',
            'market_cap': 'ARS 50 trillion',
            'founded': 1986,
            'constituents': 13,
            'currency': 'ARS',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 32.5, 'Energy': 24.2, 'Materials': 18.5, 'Consumer Discretionary': 12.8, 'Industrials': 8.7, 'Communication': 3.3},
            'top_holdings': ['MercadoLibre', 'Tenaris', 'YPF', 'Grupo Financiero Galicia', 'Banco Macro', 'Pampa Energía', 'Transportadora de Gas del Sur', 'BBVA Argentina', 'Central Puerto', 'Aluar'],
            'trading_hours': '11:00 AM - 5:00 PM ART',
            'all_time_high': '1,000,000+ (Jan 2024)',
            'dividend_yield': '~2.8%',
            'volatility': 'Extremely High',
            'rebalancing': 'Quarterly'
        },
        
        # Global/Regional
        'MSCI World': {
            'country': 'Global',
            'region': 'Global',
            'ticker': 'URTH',
            'exchange': 'MSCI',
            'website': 'https://www.msci.com/',
            'description': 'The MSCI World Index captures large and mid-cap representation across 23 Developed Markets countries.',
            'market_cap': '$60+ trillion',
            'founded': 1986,
            'constituents': 1500,
            'currency': 'USD',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Technology': 24.5, 'Financials': 13.8, 'Healthcare': 12.4, 'Consumer Discretionary': 11.2, 'Industrials': 10.5, 'Communication': 8.7, 'Consumer Staples': 7.3, 'Materials': 4.2, 'Energy': 3.8, 'Utilities': 2.6, 'Real Estate': 3.0},
            'top_holdings': ['Apple', 'Microsoft', 'NVIDIA', 'Amazon', 'Meta', 'Alphabet', 'Tesla', 'JPMorgan', 'Johnson & Johnson', 'Visa'],
            'trading_hours': 'N/A (Index)',
            'all_time_high': '3,500+ (Mar 2024)',
            'dividend_yield': '~1.8%',
            'volatility': 'Moderate',
            'rebalancing': 'Quarterly'
        },
        'MSCI Emerging Markets': {
            'country': 'Emerging Markets',
            'region': 'Global',
            'ticker': 'EEM',
            'exchange': 'MSCI',
            'website': 'https://www.msci.com/',
            'description': 'The MSCI Emerging Markets Index captures large and mid-cap representation across 24 Emerging Markets countries.',
            'market_cap': '$8+ trillion',
            'founded': 1988,
            'constituents': 1400,
            'currency': 'USD',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Technology': 22.5, 'Financials': 18.2, 'Consumer Discretionary': 14.8, 'Communication': 11.3, 'Materials': 8.7, 'Industrials': 8.2, 'Energy': 6.5, 'Consumer Staples': 5.4, 'Healthcare': 3.1, 'Utilities': 1.3},
            'top_holdings': ['Taiwan Semiconductor', 'Tencent', 'Samsung Electronics', 'Alibaba', 'Reliance Industries', 'Meituan', 'Infosys', 'JD.com', 'Naspers', 'Pinduoduo'],
            'trading_hours': 'N/A (Index)',
            'all_time_high': '1,400+ (Feb 2021)',
            'dividend_yield': '~2.5%',
            'volatility': 'High',
            'rebalancing': 'Quarterly'
        },
        'STOXX Europe 600': {
            'country': 'Europe',
            'region': 'Europe',
            'ticker': 'SXXP',
            'exchange': 'STOXX',
            'website': 'https://www.stoxx.com/',
            'description': 'The STOXX Europe 600 represents large, mid and small capitalization companies across 17 countries of the European region.',
            'market_cap': '€13 trillion',
            'founded': 1998,
            'constituents': 600,
            'currency': 'EUR',
            'methodology': 'Market-capitalization-weighted',
            'sector_breakdown': {'Financials': 16.8, 'Healthcare': 14.2, 'Industrials': 13.5, 'Consumer Discretionary': 12.4, 'Technology': 10.8, 'Materials': 8.7, 'Communication': 7.3, 'Consumer Staples': 6.9, 'Energy': 4.2, 'Utilities': 3.2, 'Real Estate': 2.0},
            'top_holdings': ['ASML', 'Nestlé', 'Roche', 'Shell', 'NVIDIA', 'SAP', 'AstraZeneca', 'Novartis', 'LVMH', 'TotalEnergies'],
            'trading_hours': 'N/A (Index)',
            'all_time_high': '500+ (Mar 2024)',
            'dividend_yield': '~3.1%',
            'volatility': 'Moderate',
            'rebalancing': 'Quarterly'
        }
    }
    return data

# Generate synthetic market data for visualization
def generate_market_data():
    np.random.seed(42)
    dates = pd.date_range(start='2024-01-01', end='2025-03-24', freq='D')
    
    indices = {
        'S&P 500': {'base': 4800, 'volatility': 0.012},
        'Dow Jones': {'base': 38000, 'volatility': 0.010},
        'Nasdaq Composite': {'base': 15000, 'volatility': 0.015},
        'FTSE 100': {'base': 7700, 'volatility': 0.011},
        'DAX': {'base': 17000, 'volatility': 0.013},
        'CAC 40': {'base': 8000, 'volatility': 0.012},
        'Nikkei 225': {'base': 39000, 'volatility': 0.014},
        'Hang Seng': {'base': 17000, 'volatility': 0.018},
        'Shanghai Composite': {'base': 3100, 'volatility': 0.016},
        'BSE SENSEX': {'base': 73000, 'volatility': 0.013},
        'NIFTY 50': {'base': 22000, 'volatility': 0.013},
        'ASX 200': {'base': 7800, 'volatility': 0.011},
        'KOSPI': {'base': 2700, 'volatility': 0.015},
        'TAIEX': {'base': 20000, 'volatility': 0.014},
        'Ibovespa': {'base': 125000, 'volatility': 0.020},
        'S&P/TSX Composite': {'base': 21000, 'volatility': 0.012}
    }
    
    data = {}
    for idx, params in indices.items():
        returns = np.random.normal(0.0002, params['volatility'], len(dates))
        prices = params['base'] * np.exp(np.cumsum(returns))
        data[idx] = pd.Series(prices, index=dates)
    
    return pd.DataFrame(data)

# Sidebar navigation
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 20px;">
        <h2 style="font-family: 'Orbitron'; color: #00f5ff; text-shadow: 0 0 20px #00f5ff;">
            🌐 GLOBAL<br>MARKET<br>HUB
        </h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Navigation
    page = st.radio("🚀 Navigation", [
        "🏠 Global Dashboard",
        "🗺️ Regional Explorer", 
        "📊 Index Deep Dive",
        "🔍 Comparison Lab",
        "📈 Market Simulator",
        "🎯 Investment Screener",
        "📚 Knowledge Base"
    ], index=0)
    
    st.markdown("---")
    
    # Quick filters
    st.markdown("### ⚡ Quick Filters")
    selected_region = st.selectbox("🌍 Region", ['All', 'North America', 'Europe', 'Asia-Pacific', 'Middle East', 'Africa', 'Latin America', 'Global'])
    
    st.markdown("---")
    
    # Live clock
    st.markdown("### 🕐 World Markets")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("New York", "Open" if 9 <= datetime.now().hour < 16 else "Closed", "9:30 AM - 4:00 PM")
    with col2:
        st.metric("London", "Open" if 8 <= datetime.now().hour < 16 else "Closed", "8:00 AM - 4:30 PM")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Tokyo", "Open" if 9 <= datetime.now().hour < 15 else "Closed", "9:00 AM - 3:00 PM")
    with col2:
        st.metric("Hong Kong", "Open" if 9 <= datetime.now().hour < 16 else "Closed", "9:30 AM - 4:00 PM")
    
    st.markdown("---")
    st.caption("© 2025 Global Market Intelligence Hub")

# Load data
market_data = load_market_data()
price_data = generate_market_data()

# Main content
if page == "🏠 Global Dashboard":
    # Hero section
    st.markdown("""
    <div style="text-align: center; padding: 40px 0; background: linear-gradient(180deg, rgba(0,245,255,0.1) 0%, transparent 100%); border-radius: 20px; margin-bottom: 30px;">
        <h1 style="font-size: 4rem; margin-bottom: 10px;">🌍 GLOBAL MARKET INTELLIGENCE</h1>
        <p style="font-size: 1.5rem; color: #888; font-family: 'Rajdhani';">Real-time insights across 50+ global indices • 30+ countries • 6 continents</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Live ticker simulation
    st.markdown('<div class="live-ticker">', unsafe_allow_html=True)
    ticker_cols = st.columns(6)
    sample_indices = ['S&P 500', 'Dow Jones', 'Nasdaq', 'FTSE 100', 'DAX', 'Nikkei 225']
    for i, idx in enumerate(sample_indices):
        change = random.uniform(-2.5, 3.2)
        color = '#00ff88' if change > 0 else '#ff4757'
        with ticker_cols[i]:
            st.markdown(f"""
            <div style="text-align: center;">
                <div style="font-size: 0.8rem; color: #888;">{idx}</div>
                <div style="font-size: 1.2rem; font-weight: bold; color: {color};">
                    {abs(change):.2f}% {'▲' if change > 0 else '▼'}
                </div>
            </div>
            """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #00f5ff; margin: 0;">📊 50+</h3>
            <p style="font-size: 0.9rem; margin: 5px 0;">Major Indices</p>
            <p style="font-size: 0.7rem; color: #888;">Covering developed & emerging markets</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #ff00ff; margin: 0;">🌐 30+</h3>
            <p style="font-size: 0.9rem; margin: 5px 0;">Countries</p>
            <p style="font-size: 0.7rem; color: #888;">Across 6 continents worldwide</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #00ff88; margin: 0;">💰 $100T+</h3>
            <p style="font-size: 0.9rem; margin: 5px 0;">Market Cap</p>
            <p style="font-size: 0.7rem; color: #888;">Combined global market value</p>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #ffa502; margin: 0;">⚡ 24/7</h3>
            <p style="font-size: 0.9rem; margin: 5px 0;">Market Activity</p>
            <p style="font-size: 0.7rem; color: #888;">Continuous global trading</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Global market overview chart
    st.subheader("🌐 Global Market Performance (YTD)")
    
    fig = go.Figure()
    colors = ['#00f5ff', '#ff00ff', '#00ff88', '#ffa502', '#ff4757', '#5f27cd']
    
    for i, col in enumerate(price_data.columns[:6]):
        normalized = (price_data[col] / price_data[col].iloc[0] - 1) * 100
        fig.add_trace(go.Scatter(
            x=price_data.index,
            y=normalized,
            name=col,
            line=dict(color=colors[i % len(colors)], width=2),
            fill='tonexty' if i == 0 else 'none',
            fillcolor=f'rgba({",".join(str(int(c*255)) for c in px.colors.hex_to_rgb(colors[i]))},0.1)'
        ))
    
    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=500,
        xaxis_title="Date",
        yaxis_title="Returns (%)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        hovermode='x unified'
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Regional breakdown
    st.markdown("---")
    st.subheader("🗺️ Regional Market Distribution")
    
    region_data = pd.DataFrame({
        'Region': ['North America', 'Europe', 'Asia-Pacific', 'Emerging Markets', 'Middle East', 'Latin America'],
        'Market Cap ($T)': [45, 15, 22, 12, 3, 4],
        'Indices': [8, 15, 18, 6, 3, 4],
        'Volatility': [15, 18, 22, 28, 25, 35]
    })
    
    col1, col2 = st.columns([2, 1])
    with col1:
        fig = px.treemap(
            region_data,
            path=['Region'],
            values='Market Cap ($T)',
            color='Volatility',
            color_continuous_scale='RdYlBu_r',
            title='Market Capitalization by Region (Size) vs Volatility (Color)'
        )
        fig.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.bar_polar(
            region_data,
            r='Indices',
            theta='Region',
            color='Market Cap ($T)',
            color_continuous_scale='Viridis',
            title='Number of Major Indices by Region'
        )
        fig.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)

elif page == "🗺️ Regional Explorer":
    st.title("🗺️ Regional Market Explorer")
    st.markdown("### Discover indices by geographic region")
    
    # Filter by region
    if selected_region != 'All':
        filtered_data = {k: v for k, v in market_data.items() if v['region'] == selected_region}
    else:
        filtered_data = market_data
    
    # Group by region
    regions = {}
    for idx, info in filtered_data.items():
        region = info['region']
        if region not in regions:
            regions[region] = []
        regions[region].append((idx, info))
    
    for region, indices in regions.items():
        st.markdown(f'<div class="region-header">{region}</div>', unsafe_allow_html=True)
        
        cols = st.columns(3)
        for i, (idx_name, info) in enumerate(indices):
            with cols[i % 3]:
                st.markdown(f"""
                <div class="index-card">
                    <h4 style="margin: 0; color: #00f5ff;">{idx_name}</h4>
                    <p style="margin: 5px 0; font-size: 0.9rem; color: #888;">{info['country']}</p>
                    <div style="display: flex; justify-content: space-between; margin-top: 10px;">
                        <span style="background: rgba(0,245,255,0.2); padding: 2px 8px; border-radius: 10px; font-size: 0.7rem;">{info['ticker']}</span>
                        <span style="background: rgba(255,0,255,0.2); padding: 2px 8px; border-radius: 10px; font-size: 0.7rem;">{info['currency']}</span>
                    </div>
                    <p style="margin-top: 10px; font-size: 0.8rem; line-height: 1.4;">{info['description'][:100]}...</p>
                    <div style="margin-top: 10px;">
                        <a href="{info['website']}" target="_blank" style="color: #00f5ff; text-decoration: none; font-size: 0.8rem;">🔗 Official Site →</a>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"View Details", key=f"btn_{idx_name}"):
                    st.session_state.selected_index = idx_name
                    st.session_state.page = "📊 Index Deep Dive"
                    st.rerun()

elif page == "📊 Index Deep Dive":
    st.title("🔬 Index Deep Dive Analysis")
    
    # Index selector
    selected_idx = st.selectbox("🎯 Select Index for Deep Analysis", list(market_data.keys()))
    info = market_data[selected_idx]
    
    # Header with animation effect
    st.markdown(f"""
    <div style="background: linear-gradient(90deg, rgba(0,245,255,0.1) 0%, rgba(255,0,255,0.1) 100%); 
                padding: 30px; border-radius: 20px; border: 1px solid rgba(255,255,255,0.1); margin-bottom: 30px;">
        <h1 style="margin: 0; font-size: 3rem;">{selected_idx}</h1>
        <p style="font-size: 1.2rem; color: #888; margin: 10px 0;">{info['country']} • {info['exchange']}</p>
        <div style="display: flex; gap: 20px; margin-top: 20px;">
            <div style="background: rgba(0,0,0,0.3); padding: 15px 25px; border-radius: 10px;">
                <div style="font-size: 0.8rem; color: #888;">Ticker</div>
                <div style="font-size: 1.5rem; color: #00f5ff; font-weight: bold;">{info['ticker']}</div>
            </div>
            <div style="background: rgba(0,0,0,0.3); padding: 15px 25px; border-radius: 10px;">
                <div style="font-size: 0.8rem; color: #888;">Currency</div>
                <div style="font-size: 1.5rem; color: #ff00ff; font-weight: bold;">{info['currency']}</div>
            </div>
            <div style="background: rgba(0,0,0,0.3); padding: 15px 25px; border-radius: 10px;">
                <div style="font-size: 0.8rem; color: #888;">Constituents</div>
                <div style="font-size: 1.5rem; color: #00ff88; font-weight: bold;">{info['constituents']}</div>
            </div>
            <div style="background: rgba(0,0,0,0.3); padding: 15px 25px; border-radius: 10px;">
                <div style="font-size: 0.8rem; color: #888;">Est. {info['founded']}</div>
                <div style="font-size: 1.5rem; color: #ffa502; font-weight: bold;">{2025 - info['founded']} yrs</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Tabs for different sections
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📈 Overview", "🏢 Holdings", "📊 Sector Breakdown", "⏰ Trading Info", "🔗 Links"])
    
    with tab1:
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("### 📋 Index Description")
            st.markdown(f"<p style='font-size: 1.1rem; line-height: 1.8; color: #ddd;'>{info['description']}</p>", unsafe_allow_html=True)
            
            st.markdown("### 💰 Key Statistics")
            stats_cols = st.columns(3)
            with stats_cols[0]:
                st.metric("Market Cap", info['market_cap'])
            with stats_cols[1]:
                st.metric("All-Time High", info['all_time_high'])
            with stats_cols[2]:
                st.metric("Dividend Yield", info['dividend_yield'])
            
            st.markdown("### 📉 Methodology")
            st.info(f"**Weighting Method:** {info['methodology']}")
            st.info(f"**Rebalancing Frequency:** {info['rebalancing']}")
            st.info(f"**Volatility Profile:** {info['volatility']}")
        
        with col2:
            # Simulated price chart for this index
            if selected_idx in price_data.columns:
                data = price_data[selected_idx]
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=data.index,
                    y=data.values,
                    fill='tozeroy',
                    fillcolor='rgba(0, 245, 255, 0.2)',
                    line=dict(color='#00f5ff', width=2),
                    name='Price'
                ))
                
                # Add moving averages
                ma20 = data.rolling(20).mean()
                ma50 = data.rolling(50).mean()
                fig.add_trace(go.Scatter(x=data.index, y=ma20, line=dict(color='#ff00ff', width=1), name='MA20'))
                fig.add_trace(go.Scatter(x=data.index, y=ma50, line=dict(color='#ffa502', width=1), name='MA50'))
                
                fig.update_layout(
                    title=f"{selected_idx} Price Movement",
                    template='plotly_dark',
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    height=400,
                    showlegend=True
                )
                st.plotly_chart(fig, use_container_width=True)
                
                # Performance metrics
                returns = (data.iloc[-1] / data.iloc[0] - 1) * 100
                volatility = data.pct_change().std() * np.sqrt(252) * 100
                sharpe = returns / volatility if volatility != 0 else 0
                
                st.markdown("### 📊 Performance Metrics")
                perf_cols = st.columns(3)
                with perf_cols[0]:
                    st.metric("YTD Return", f"{returns:.2f}%", 
                             delta=f"{returns/10:.1f}%" if abs(returns) > 10 else None)
                with perf_cols[1]:
                    st.metric("Volatility (Ann.)", f"{volatility:.1f}%")
                with perf_cols[2]:
                    st.metric("Sharpe Ratio", f"{sharpe:.2f}")
    
    with tab2:
        st.markdown("### 🏆 Top 10 Holdings")
        
        # Create holdings visualization
        holdings_df = pd.DataFrame({
            'Company': info['top_holdings'],
            'Weight': np.random.dirichlet(np.ones(10)) * 100
        }).sort_values('Weight', ascending=True)
        
        fig = px.bar(
            holdings_df,
            x='Weight',
            y='Company',
            orientation='h',
            color='Weight',
            color_continuous_scale='Viridis',
            title=f'Top Holdings by Weight (%)'
        )
        fig.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', height=500)
        st.plotly_chart(fig, use_container_width=True)
        
        # Holdings table
        st.dataframe(
            holdings_df.assign(
                Sector=np.random.choice(['Technology', 'Financials', 'Healthcare', 'Energy', 'Consumer'], 10),
                Country=info['country'],
                YTD_Return=np.random.uniform(-20, 30, 10).round(2)
            ).sort_values('Weight', ascending=False),
            use_container_width=True,
            hide_index=True
        )
    
    with tab3:
        st.markdown("### 🏭 Sector Allocation")
        
        # Sector breakdown pie chart
        sectors = info['sector_breakdown']
        sector_df = pd.DataFrame({
            'Sector': list(sectors.keys()),
            'Weight': list(sectors.values())
        })
        
        col1, col2 = st.columns(2)
        with col1:
            fig = px.pie(
                sector_df,
                values='Weight',
                names='Sector',
                hole=0.4,
                color_discrete_sequence=px.colors.qualitative.Bold
            )
            fig.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                showlegend=True,
                legend=dict(orientation="h", yanchor="bottom", y=-0.2)
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Sector comparison with global average
            global_avg = {
                'Technology': 20, 'Financials': 15, 'Healthcare': 12, 
                'Consumer Discretionary': 10, 'Industrials': 10, 'Communication': 8,
                'Consumer Staples': 7, 'Materials': 5, 'Energy': 4, 'Utilities': 3, 'Real Estate': 6
            }
            
            comparison_data = []
            for sector in sectors.keys():
                comparison_data.append({
                    'Sector': sector,
                    'Index': sectors[sector],
                    'Global Average': global_avg.get(sector, 5)
                })
            
            comp_df = pd.DataFrame(comparison_data)
            fig = go.Figure()
            fig.add_trace(go.Bar(
                name=selected_idx,
                x=comp_df['Sector'],
                y=comp_df['Index'],
                marker_color='#00f5ff'
            ))
            fig.add_trace(go.Bar(
                name='Global Average',
                x=comp_df['Sector'],
                y=comp_df['Global Average'],
                marker_color='rgba(255,255,255,0.3)'
            ))
            fig.update_layout(
                barmode='group',
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                title='Sector Allocation vs Global Average',
                xaxis_tickangle=-45
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Sector details table
        st.markdown("### 📋 Sector Details")
        sector_details = []
        for sector, weight in sectors.items():
            sector_details.append({
                'Sector': sector,
                'Weight (%)': weight,
                'vs Global': f"{weight - global_avg.get(sector, 0):+.1f}%",
                'Trend': np.random.choice(['Overweight', 'Neutral', 'Underweight']),
                'Key Companies': ', '.join(np.random.choice(info['top_holdings'], 2))
            })
        st.dataframe(pd.DataFrame(sector_details), use_container_width=True, hide_index=True)
    
    with tab4:
        st.markdown("### ⏰ Trading Information")
        
        trading_info = {
            'Trading Hours': info['trading_hours'],
            'Time Zone': get_timezone(info['country']),
            'Market Status': get_market_status(info['trading_hours']),
            'Settlement': 'T+2 (Standard)',
            'Currency': info['currency'],
            'Tick Size': 'Variable',
            'Lot Size': '1 share (varies)',
            'Margin Requirements': 'Reg T: 50% Initial'
        }
        
        for key, value in trading_info.items():
            st.markdown(f"""
            <div style="display: flex; justify-content: space-between; padding: 15px; 
                        background: rgba(255,255,255,0.05); border-radius: 10px; margin-bottom: 10px;">
                <span style="color: #888;">{key}</span>
                <span style="color: #00f5ff; font-weight: bold;">{value}</span>
            </div>
            """, unsafe_allow_html=True)
        
        # Market hours visualization
        st.markdown("### 🌍 Global Trading Hours")
        
        hours_data = []
        markets = [
            ('Tokyo', 0, 6, '#ff00ff'),
            ('Hong Kong', 1, 7, '#00f5ff'),
            ('Mumbai', 3.5, 10, '#00ff88'),
            ('Frankfurt', 8, 16.5, '#ffa502'),
            ('London', 8, 16.5, '#ff4757'),
            ('New York', 14.5, 21, '#5f27cd'),
            ('Sao Paulo', 16, 22, '#00d2d3')
        ]
        
        for market, start, end, color in markets:
            hours_data.append({
                'Market': market,
                'Start': start,
                'End': end,
                'Duration': end - start,
                'Color': color
            })
        
        fig = go.Figure()
        for d in hours_data:
            fig.add_trace(go.Bar(
                name=d['Market'],
                x=[d['Duration']],
                y=[d['Market']],
                orientation='h',
                base=d['Start'],
                marker_color=d['Color'],
                opacity=0.8
            ))
        
        fig.update_layout(
            title='Global Market Trading Hours (UTC)',
            xaxis_title='Hour of Day (UTC)',
            barmode='overlay',
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400,
            showlegend=False
        )
        fig.add_vline(x=datetime.utcnow().hour, line_dash="dash", line_color="white", 
                     annotation_text="Current UTC")
        st.plotly_chart(fig, use_container_width=True)
    
    with tab5:
        st.markdown("### 🔗 Official Resources")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            <a href="{info['website']}" target="_blank" style="text-decoration: none;">
                <div style="background: linear-gradient(135deg, rgba(0,245,255,0.2) 0%, rgba(0,245,255,0.05) 100%); 
                            padding: 20px; border-radius: 15px; border: 1px solid #00f5ff; text-align: center;
                            transition: all 0.3s ease;">
                    <h3 style="color: #00f5ff; margin: 0;">🏛️ Official Exchange</h3>
                    <p style="color: #888; margin: 10px 0;">Visit the official index provider website</p>
                    <p style="color: #fff; font-size: 0.9rem;">{info['website']}</p>
                </div>
            </a>
            """, unsafe_allow_html=True)
        
        with col2:
            # Additional resources based on region
            additional_links = get_additional_links(info['region'], info['country'])
            for name, url in additional_links.items():
                st.markdown(f"""
                <a href="{url}" target="_blank" style="text-decoration: none;">
                    <div style="background: rgba(255,255,255,0.05); padding: 15px; border-radius: 10px; 
                                margin-bottom: 10px; border-left: 3px solid #ff00ff;">
                        <span style="color: #fff; font-weight: bold;">{name}</span>
                        <span style="color: #888; float: right;">→</span>
                    </div>
                </a>
                """, unsafe_allow_html=True)

elif page == "🔍 Comparison Lab":
    st.title("🔬 Index Comparison Laboratory")
    st.markdown("### Compare multiple indices across key metrics")
    
    # Multi-select for indices
    available_indices = list(market_data.keys())
    selected_indices = st.multiselect(
        "🎯 Select Indices to Compare (2-5 recommended)",
        available_indices,
        default=['S&P 500', 'FTSE 100', 'Nikkei 225']
    )
    
    if len(selected_indices) < 2:
        st.warning("⚠️ Please select at least 2 indices for comparison")
    else:
        # Comparison tabs
        comp_tab1, comp_tab2, comp_tab3, comp_tab4 = st.tabs([
            "📊 Performance", "🏭 Sector Analysis", "📋 Fundamentals", "⚖️ Risk Metrics"
        ])
        
        with comp_tab1:
            # Price performance comparison
            st.markdown("### 📈 Normalized Price Performance")
            
            fig = go.Figure()
            colors = px.colors.qualitative.Bold
            
            for i, idx in enumerate(selected_indices):
                if idx in price_data.columns:
                    normalized = (price_data[idx] / price_data[idx].iloc[0] - 1) * 100
                    fig.add_trace(go.Scatter(
                        x=price_data.index,
                        y=normalized,
                        name=idx,
                        line=dict(color=colors[i % len(colors)], width=2.5)
                    ))
            
            fig.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                height=500,
                xaxis_title="Date",
                yaxis_title="Return (%)",
                hovermode='x unified',
                legend=dict(orientation="h", yanchor="bottom", y=1.02)
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Performance statistics table
            perf_stats = []
            for idx in selected_indices:
                if idx in price_data.columns:
                    data = price_data[idx]
                    returns = data.pct_change().dropna()
                    perf_stats.append({
                        'Index': idx,
                        'Total Return (%)': ((data.iloc[-1] / data.iloc[0]) - 1) * 100,
                        'Annualized Return (%)': ((data.iloc[-1] / data.iloc[0]) ** (365.25 / len(data)) - 1) * 100,
                        'Volatility (%)': returns.std() * np.sqrt(252) * 100,
                        'Sharpe Ratio': ((data.iloc[-1] / data.iloc[0]) ** (365.25 / len(data)) - 1) / (returns.std() * np.sqrt(252)),
                        'Max Drawdown (%)': ((data / data.cummax()) - 1).min() * 100,
                        'Best Month (%)': returns.resample('M').sum().max() * 100,
                        'Worst Month (%)': returns.resample('M').sum().min() * 100
                    })
            
            if perf_stats:
                st.markdown("### 📋 Performance Statistics")
                perf_df = pd.DataFrame(perf_stats)
                st.dataframe(
                    perf_df.style.background_gradient(subset=['Total Return (%)', 'Annualized Return (%)'], 
                                                     cmap='RdYlGn', axis=0)
                             .background_gradient(subset=['Volatility (%)', 'Max Drawdown (%)'], 
                                                     cmap='RdYlGn_r', axis=0)
                             .format({
                                 'Total Return (%)': '{:.2f}%',
                                 'Annualized Return (%)': '{:.2f}%',
                                 'Volatility (%)': '{:.2f}%',
                                 'Sharpe Ratio': '{:.2f}',
                                 'Max Drawdown (%)': '{:.2f}%',
                                 'Best Month (%)': '{:.2f}%',
                                 'Worst Month (%)': '{:.2f}%'
                             }),
                    use_container_width=True,
                    hide_index=True
                )
        
        with comp_tab2:
            # Sector comparison radar chart
            st.markdown("### 🕸️ Sector Allocation Comparison")
            
            # Get common sectors
            all_sectors = set()
            for idx in selected_indices:
                all_sectors.update(market_data[idx]['sector_breakdown'].keys())
            
            radar_data = []
            for idx in selected_indices:
                sectors = market_data[idx]['sector_breakdown']
                row = {'Index': idx}
                for sector in all_sectors:
                    row[sector] = sectors.get(sector, 0)
                radar_data.append(row)
            
            radar_df = pd.DataFrame(radar_data)
            
            fig = go.Figure()
            for i, row in radar_df.iterrows():
                fig.add_trace(go.Scatterpolar(
                    r=list(row[1:].values),
                    theta=list(radar_df.columns[1:]),
                    fill='toself',
                    name=row['Index'],
                    line_color=colors[i % len(colors)]
                ))
            
            fig.update_layout(
                polar=dict(
                    radialaxis=dict(visible=True, range=[0, max([max(radar_df[c]) for c in radar_df.columns[1:]])])
                ),
                showlegend=True,
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                height=600
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Sector concentration analysis
            st.markdown("### 🎯 Sector Concentration Analysis")
            concentration_data = []
            for idx in selected_indices:
                sectors = market_data[idx]['sector_breakdown']
                weights = list(sectors.values())
                # Calculate Herfindahl index
                hhi = sum([w**2 for w in weights]) / 10000
                top3 = sum(sorted(weights, reverse=True)[:3])
                
                concentration_data.append({
                    'Index': idx,
                    'HHI (Concentration)': hhi,
                    'Top 3 Sectors (%)': top3,
                    'Number of Sectors': len(sectors),
                    'Largest Sector': max(sectors, key=sectors.get),
                    'Largest Weight (%)': max(weights)
                })
            
            st.dataframe(pd.DataFrame(concentration_data), use_container_width=True, hide_index=True)
        
        with comp_tab3:
            # Fundamental comparison
            st.markdown("### 📊 Fundamental Characteristics")
            
            fundamental_data = []
            for idx in selected_indices:
                info = market_data[idx]
                fundamental_data.append({
                    'Index': idx,
                    'Country': info['country'],
                    'Market Cap': info['market_cap'],
                    'Constituents': info['constituents'],
                    'Founded': info['founded'],
                    'Methodology': info['methodology'],
                    'Currency': info['currency'],
                    'Dividend Yield': info['dividend_yield'],
                    'Volatility': info['volatility'],
                    'Rebalancing': info['rebalancing']
                })
            
            # Create comparison cards
            cols = st.columns(len(selected_indices))
            for i, (col, data) in enumerate(zip(cols, fundamental_data)):
                with col:
                    st.markdown(f"""
                    <div style="background: rgba(255,255,255,0.05); padding: 20px; border-radius: 15px; 
                                border-top: 4px solid {colors[i]}; height: 100%;">
                        <h3 style="color: {colors[i]}; margin-top: 0;">{data['Index']}</h3>
                        <p style="color: #888; font-size: 0.9rem;">{data['Country']}</p>
                        <hr style="border-color: rgba(255,255,255,0.1);">
                        <p><strong>Market Cap:</strong> {data['Market Cap']}</p>
                        <p><strong>Stocks:</strong> {data['Constituents']}</p>
                        <p><strong>Since:</strong> {data['Founded']}</p>
                        <p><strong>Yield:</strong> {data['Dividend Yield']}</p>
                        <p><strong>Risk:</strong> {data['Volatility']}</p>
                    </div>
                    """, unsafe_allow_html=True)
        
        with comp_tab4:
            st.markdown("### ⚖️ Risk-Return Analysis")
            
            # Risk-return scatter
            risk_return_data = []
            for idx in selected_indices:
                if idx in price_data.columns:
                    data = price_data[idx]
                    returns = data.pct_change().dropna()
                    ann_return = ((data.iloc[-1] / data.iloc[0]) ** (365.25 / len(data)) - 1) * 100
                    ann_vol = returns.std() * np.sqrt(252) * 100
                    risk_return_data.append({
                        'Index': idx,
                        'Return': ann_return,
                        'Volatility': ann_vol,
                        'Sharpe': ann_return / ann_vol if ann_vol != 0 else 0,
                        'Region': market_data[idx]['region']
                    })
            
            if risk_return_data:
                rr_df = pd.DataFrame(risk_return_data)
                fig = px.scatter(
                    rr_df,
                    x='Volatility',
                    y='Return',
                    color='Region',
                    size='Sharpe',
                    text='Index',
                    hover_data=['Sharpe'],
                    title='Risk-Return Profile (Bubble size = Sharpe Ratio)'
                )
                fig.update_traces(textposition='top center')
                fig.update_layout(
                    template='plotly_dark',
                    paper_bgcolor='rgba(0,0,0,0)',
                    xaxis_title='Annualized Volatility (%)',
                    yaxis_title='Annualized Return (%)'
                )
                # Add efficient frontier line (simplified)
                x_range = np.linspace(rr_df['Volatility'].min(), rr_df['Volatility'].max(), 100)
                fig.add_trace(go.Scatter(
                    x=x_range,
                    y=x_range * 0.5,  # Simplified frontier
                    mode='lines',
                    line=dict(dash='dash', color='rgba(255,255,255,0.3)'),
                    name='Theoretical Efficient Frontier'
                ))
                st.plotly_chart(fig, use_container_width=True)
                
                # Correlation matrix
                st.markdown("### 🔗 Correlation Matrix")
                corr_data = price_data[selected_indices].pct_change().corr()
                fig = px.imshow(
                    corr_data,
                    text_auto=True,
                    aspect="auto",
                    color_continuous_scale='RdBu_r',
                    range_color=[-1, 1],
                    title='Price Correlation Matrix'
                )
                fig.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig, use_container_width=True)

elif page == "📈 Market Simulator":
    st.title("🎮 Market Simulator & Portfolio Builder")
    st.markdown("### Build your custom global index portfolio and simulate performance")
    
    # Portfolio builder
    st.markdown("### 🎯 Build Your Portfolio")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        portfolio_indices = st.multiselect(
            "Select Indices for Your Portfolio",
            list(market_data.keys()),
            default=['S&P 500', 'MSCI Emerging Markets', 'STOXX Europe 600']
        )
    
    with col2:
        initial_investment = st.number_input("Initial Investment ($)", min_value=1000, value=100000, step=1000)
        start_date = st.date_input("Start Date", value=datetime(2024, 1, 1))
    
    if len(portfolio_indices) > 0:
        # Weight allocation
        st.markdown("### ⚖️ Allocate Weights")
        weights = {}
        cols = st.columns(len(portfolio_indices))
        remaining = 100
        
        for i, (col, idx) in enumerate(zip(cols, portfolio_indices)):
            with col:
                weight = st.slider(
                    f"{idx}",
                    0, 100, 
                    int(100/len(portfolio_indices)) if i < len(portfolio_indices)-1 else remaining,
                    key=f"weight_{idx}"
                )
                weights[idx] = weight
                remaining -= weight
        
        total_weight = sum(weights.values())
        if total_weight != 100:
            st.error(f"⚠️ Total allocation must be 100% (currently {total_weight}%)")
        else:
            # Simulate portfolio
            st.markdown("### 📊 Portfolio Simulation")
            
            # Calculate portfolio returns
            portfolio_returns = pd.Series(0, index=price_data.index)
            for idx, weight in weights.items():
                if idx in price_data.columns:
                    normalized = price_data[idx] / price_data[idx].iloc[0]
                    portfolio_returns += (normalized * weight / 100)
            
            portfolio_value = portfolio_returns * initial_investment
            
            # Visualization
            fig = make_subplots(rows=2, cols=1, shared_xaxes=True, 
                               vertical_spacing=0.1, subplot_titles=('Portfolio Value', 'Drawdown'))
            
            # Portfolio value
            fig.add_trace(
                go.Scatter(x=portfolio_value.index, y=portfolio_value.values,
                          fill='tozeroy', fillcolor='rgba(0, 245, 255, 0.2)',
                          line=dict(color='#00f5ff', width=2), name='Portfolio'),
                row=1, col=1
            )
            
            # Add individual components
            for idx, weight in weights.items():
                if idx in price_data.columns:
                    component_value = (price_data[idx] / price_data[idx].iloc[0]) * initial_investment * (weight/100)
                    fig.add_trace(
                        go.Scatter(x=component_value.index, y=component_value.values,
                                  line=dict(width=1, dash='dot'), name=f'{idx} ({weight}%)',
                                  opacity=0.7),
                        row=1, col=1
                    )
            
            # Drawdown
            running_max = portfolio_value.cummax()
            drawdown = (portfolio_value - running_max) / running_max * 100
            fig.add_trace(
                go.Scatter(x=drawdown.index, y=drawdown.values,
                          fill='tozeroy', fillcolor='rgba(255, 71, 87, 0.3)',
                          line=dict(color='#ff4757', width=1), name='Drawdown'),
                row=2, col=1
            )
            
            fig.update_layout(
                template='plotly_dark',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                height=700,
                showlegend=True,
                legend=dict(orientation="h", yanchor="bottom", y=1.02)
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Portfolio statistics
            st.markdown("### 📈 Portfolio Statistics")
            final_value = portfolio_value.iloc[-1]
            total_return = (final_value / initial_investment - 1) * 100
            max_dd = drawdown.min()
            volatility = portfolio_value.pct_change().std() * np.sqrt(252) * 100
            
            stat_cols = st.columns(4)
            with stat_cols[0]:
                st.metric("Final Value", f"${final_value:,.0f}", f"{total_return:+.2f}%")
            with stat_cols[1]:
                st.metric("Max Drawdown", f"{max_dd:.2f}%")
            with stat_cols[2]:
                st.metric("Volatility", f"{volatility:.2f}%")
            with stat_cols[3]:
                calmar = total_return / abs(max_dd) if max_dd != 0 else 0
                st.metric("Calmar Ratio", f"{calmar:.2f}")
            
            # Rebalancing schedule
            st.markdown("### 🔄 Rebalancing Analysis")
            reb_freq = st.selectbox("Rebalancing Frequency", ["Monthly", "Quarterly", "Annually", "Never"])
            
            # Tax implications
            st.markdown("### 💰 Tax & Cost Analysis")
            tax_rate = st.slider("Capital Gains Tax Rate (%)", 0, 50, 20)
            transaction_cost = st.slider("Transaction Cost per Trade (%)", 0.0, 1.0, 0.1, 0.01)
            
            # Estimate costs
            if reb_freq == "Monthly":
                trades_per_year = 12 * len(portfolio_indices)
            elif reb_freq == "Quarterly":
                trades_per_year = 4 * len(portfolio_indices)
            elif reb_freq == "Annually":
                trades_per_year = len(portfolio_indices)
            else:
                trades_per_year = 0
            
            annual_cost = trades_per_year * (transaction_cost / 100) * final_value
            tax_impact = max(0, total_return) * (tax_rate / 100) * initial_investment / 100
            
            st.info(f"""
            **Estimated Annual Costs:**
            - Transaction Costs: ${annual_cost:,.0f} ({annual_cost/final_value*100:.2f}% of portfolio)
            - Tax Impact (if realized): ${tax_impact:,.0f}
            - Total Drag: ${annual_cost + tax_impact:,.0f} per year
            """)

elif page == "🎯 Investment Screener":
    st.title("🎯 Smart Index Screener")
    st.markdown("### Find the perfect indices matching your investment criteria")
    
    # Screening criteria
    st.markdown("### 🔍 Screening Criteria")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        min_yield = st.slider("Min Dividend Yield (%)", 0.0, 10.0, 2.0, 0.1)
        max_volatility = st.selectbox("Max Volatility", ["Any", "Low", "Moderate", "High", "Very High"])
    
    with col2:
        regions = st.multiselect("Regions", 
                                ['North America', 'Europe', 'Asia-Pacific', 'Middle East', 'Africa', 'Latin America', 'Global'],
                                default=['North America', 'Europe'])
        min_market_cap = st.selectbox("Min Market Cap", ["Any", "$1T+", "$100B+", "$10B+"])
    
    with col3:
        methodologies = st.multiselect("Methodology", 
                                      ["Market-capitalization-weighted", "Price-weighted", "Equal-weighted", "Free-float-adjusted"],
                                      default=["Market-capitalization-weighted"])
        min_constituents = st.slider("Min Constituents", 10, 3000, 30, 10)
    
    # Apply filters
    filtered_results = []
    for idx, info in market_data.items():
        # Parse dividend yield
        try:
            yield_val = float(info['dividend_yield'].replace('%', '').replace('~', ''))
        except:
            yield_val = 0
        
        # Check criteria
        if yield_val >= min_yield:
            if info['region'] in regions or 'Global' in regions:
                if info['constituents'] >= min_constituents:
                    if max_volatility == "Any" or info['volatility'] == max_volatility or \
                       (max_volatility == "Low" and info['volatility'] in ['Low', 'Low-Moderate']) or \
                       (max_volatility == "High" and info['volatility'] in ['High', 'Very High']):
                        filtered_results.append({
                            'Index': idx,
                            'Country': info['country'],
                            'Region': info['region'],
                            'Yield': yield_val,
                            'Volatility': info['volatility'],
                            'Market Cap': info['market_cap'],
                            'Constituents': info['constituents'],
                            'Methodology': info['methodology'],
                            'Score': calculate_score(info, yield_val)
                        })
    
    # Display results
    st.markdown(f"### 🎯 Found {len(filtered_results)} Matching Indices")
    
    if filtered_results:
        results_df = pd.DataFrame(filtered_results).sort_values('Score', ascending=False)
        
        # Top picks
        st.markdown("#### 🏆 Top Matches")
        top_cols = st.columns(min(3, len(results_df)))
        for i, (col, (_, row)) in enumerate(zip(top_cols, results_df.head(3).iterrows())):
            with col:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, rgba(0,245,255,0.1) 0%, rgba(255,0,255,0.1) 100%); 
                            padding: 20px; border-radius: 15px; border: 1px solid rgba(255,255,255,0.2);">
                    <h4 style="color: #00f5ff; margin: 0;">#{i+1} {row['Index']}</h4>
                    <p style="color: #888; margin: 5px 0;">{row['Country']}</p>
                    <div style="display: flex; justify-content: space-between; margin-top: 15px;">
                        <div style="text-align: center;">
                            <div style="font-size: 1.5rem; color: #00ff88; font-weight: bold;">{row['Yield']:.1f}%</div>
                            <div style="font-size: 0.8rem; color: #888;">Yield</div>
                        </div>
                        <div style="text-align: center;">
                            <div style="font-size: 1.5rem; color: #ffa502; font-weight: bold;">{row['Score']:.0f}</div>
                            <div style="font-size: 0.8rem; color: #888;">Match Score</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        
        # Full results table
        st.markdown("#### 📋 All Results")
        st.dataframe(
            results_df.style.background_gradient(subset=['Yield', 'Score'], cmap='RdYlGn')
                     .format({'Yield': '{:.2f}%', 'Score': '{:.0f}'}),
            use_container_width=True,
            hide_index=True
        )
        
        # Export option
        csv = results_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            "📥 Download Screening Results",
            csv,
            "index_screener_results.csv",
            "text/csv",
            key='download-csv'
        )
    else:
        st.warning("No indices match your criteria. Try adjusting your filters.")

elif page == "📚 Knowledge Base":
    st.title("📚 Global Index Knowledge Base")
    st.markdown("### Learn about indices, methodologies, and market structures")
    
    # Educational sections
    edu_tabs = st.tabs([
        "📖 Index Types", 
        "⚖️ Methodologies", 
        "🌍 Market Structure",
        "📊 Reading Indices",
        "🎓 Glossary"
    ])
    
    with edu_tabs[0]:
        st.markdown("""
        ### Types of Stock Market Indices
        
        **1. Benchmark Indices**
        - Represent the overall market performance
        - Examples: S&P 500, FTSE 100, Nikkei 225
        - Used as reference points for portfolio performance
        
        **2. Sector Indices**
        - Track specific industry sectors
        - Examples: S&P 500 Information Technology, NASDAQ Biotechnology
        - Allow targeted sector exposure
        
        **3. Style Indices**
        - Based on investment styles (growth vs value, large vs small cap)
        - Examples: Russell 1000 Growth, MSCI World Value
        - Factor investing building blocks
        
        **4. Thematic Indices**
        - Track emerging trends and themes
        - Examples: Clean Energy, Cyber Security, AI & Robotics
        - New economy exposure
        
        **5. Fixed Income Indices**
        - Track bond markets
        - Examples: Bloomberg Barclays Aggregate, iBoxx
        - Diversification beyond equities
        """)
        
        # Interactive index type selector
        index_type = st.selectbox("Explore Index Type", [
            "Broad Market", "Sector", "Style (Growth/Value)", 
            "Size (Large/Mid/Small)", "Thematic", "Fixed Income", "Commodity"
        ])
        
        examples = {
            "Broad Market": ["S&P 500", "MSCI World", "FTSE All-World", "Nikkei 225"],
            "Sector": ["Technology Select Sector SPDR", "Financials Select Sector SPDR", "S&P 500 Energy"],
            "Style (Growth/Value)": ["Russell 1000 Growth", "MSCI World Value", "S&P 500 Growth"],
            "Size (Large/Mid/Small)": ["S&P 500 (Large)", "S&P 400 (Mid)", "Russell 2000 (Small)"],
            "Thematic": ["Nasdaq Clean Edge Green Energy", "Solactive Cyber Security", "ROBO Global Robotics"],
            "Fixed Income": ["Bloomberg US Aggregate", "iBoxx USD Liquid Investment Grade"],
            "Commodity": ["S&P GSCI", "Bloomberg Commodity Index", "DJ Commodity Index"]
        }
        
        st.markdown(f"**Popular {index_type} Indices:**")
        for ex in examples.get(index_type, []):
            st.markdown(f"- {ex}")
    
    with edu_tabs[1]:
        st.markdown("""
        ### Index Calculation Methodologies
        
        **Market Capitalization Weighted**
        - Largest companies have biggest impact
        - Automatically adjusts for size
        - Most common methodology (S&P 500, MSCI)
        
        **Price Weighted**
        - Higher-priced stocks have more influence
        - Simple but can be distorted by splits
        - Examples: Dow Jones, Nikkei 225
        
        **Equal Weighted**
        - Every stock has same impact (1/n)
        - Tilts toward smaller companies
        - Requires frequent rebalancing
        
        **Fundamental Weighted**
        - Based on company fundamentals (sales, book value, dividends)
        - Contrarian approach to cap-weighting
        - Examples: RAFI indices
        
        **Free-Float Adjusted**
        - Only counts publicly available shares
        - Excludes locked-in shares (government, strategic holdings)
        - Standard for most modern indices
        """)
        
        # Methodology comparison chart
        methods = ['Market Cap', 'Price', 'Equal', 'Fundamental', 'Free-Float']
        bias = [3, 2, -2, 0, 1]  # Large cap bias
        turnover = [5, 2, 25, 15, 8]  # Annual turnover %
        
        fig = go.Figure()
        fig.add_trace(go.Bar(name='Large Cap Bias', x=methods, y=bias, marker_color='#00f5ff'))
        fig.add_trace(go.Bar(name='Annual Turnover %', x=methods, y=turnover, marker_color='#ff00ff'))
        
        fig.update_layout(
            barmode='group',
            title='Methodology Characteristics Comparison',
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with edu_tabs[2]:
        st.markdown("""
        ### Global Market Structure
        
        **Developed Markets**
        - High income, established regulatory frameworks
        - Deep liquidity, transparent markets
        - Examples: USA, UK, Japan, Germany, Australia
        
        **Emerging Markets**
        - Rapidly growing economies, developing infrastructure
        - Higher growth potential but increased volatility
        - Examples: China, India, Brazil, South Africa, Mexico
        
        **Frontier Markets**
        - Pre-emerging, less established markets
        - Limited liquidity, high potential returns
        - Examples: Vietnam, Bangladesh, Kenya, Morocco
        """)
        
        # Market classification map
        market_class = pd.DataFrame({
            'Market': ['USA', 'UK', 'Japan', 'Germany', 'China', 'India', 'Brazil', 'Nigeria', 'Vietnam', 'Bangladesh'],
            'Classification': ['Developed', 'Developed', 'Developed', 'Developed', 'Emerging', 'Emerging', 'Emerging', 'Frontier', 'Frontier', 'Frontier'],
            'Market Cap ($T)': [45, 3, 6, 2, 12, 4, 1, 0.05, 0.2, 0.1],
            'Volatility': [15, 16, 18, 17, 25, 22, 28, 35, 30, 32]
        })
        
        fig = px.scatter(
            market_class,
            x='Market Cap ($T)',
            y='Volatility',
            color='Classification',
            size='Market Cap ($T)',
            text='Market',
            log_x=True,
            title='Market Classification: Risk vs Size'
        )
        fig.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
    
    with edu_tabs[3]:
        st.markdown("""
        ### How to Read Index Data
        
        **Price vs Total Return**
        - Price Index: Only capital appreciation
        - Total Return: Includes dividends reinvested
        - Net Total Return: After withholding taxes
        
        **Index Points vs Percentage**
        - Index level is arbitrary (base value set at inception)
        - Percentage change is what matters
        - Compare to benchmarks, not absolute levels
        
        **Understanding Volatility**
        - Standard deviation of returns
        - Higher = more risk/uncertainty
        - VIX for S&P 500 (fear gauge)
        
        **Tracking Error**
        - Difference between index and fund performance
        - Caused by fees, replication method, timing
        - Lower is better for index funds
        """)
        
        # Interactive index reading example
        st.markdown("### 🎯 Interactive Example")
        
        base_value = st.number_input("Base Value", value=1000)
        current_value = st.number_input("Current Value", value=1250)
        dividends = st.number_input("Dividends Received", value=50)
        
        price_return = (current_value / base_value - 1) * 100
        total_return = ((current_value + dividends) / base_value - 1) * 100
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Price Return", f"{price_return:.2f}%")
        with col2:
            st.metric("Total Return", f"{total_return:.2f}%", f"{total_return - price_return:+.2f}%")
    
    with edu_tabs[4]:
        st.markdown("""
        ### 📖 Glossary of Terms
        
        **Index Provider**: Company that creates and maintains indices (S&P, MSCI, FTSE, STOXX)
        
        **Rebalancing**: Periodic adjustment of index constituents and weights
        
        **Free Float**: Shares available for public trading (excludes strategic holdings)
        
        **Market Cap**: Total value of company's outstanding shares (Price × Shares)
        
        **Liquidity**: Ease of buying/selling without affecting price
        
        **Tracking Error**: Deviation of fund performance from its benchmark index
        
        **Turnover**: Rate at which index constituents change (affects costs)
        
        **Factor Investing**: Targeting specific drivers of return (value, momentum, quality)
        
        **Smart Beta**: Rules-based alternative to market cap weighting
        
        **ESG**: Environmental, Social, Governance criteria for sustainable investing
        """)
        
        # Searchable glossary
        search_term = st.text_input("🔍 Search Term", "")
        glossary = {
            'Alpha': 'Excess return relative to benchmark',
            'Beta': 'Sensitivity to market movements',
            'Correlation': 'Degree to which assets move together',
            'Drawdown': 'Peak-to-trough decline',
            'Sharpe Ratio': 'Risk-adjusted return measure',
            'Volatility': 'Statistical measure of dispersion of returns'
        }
        
        if search_term:
            results = {k: v for k, v in glossary.items() if search_term.lower() in k.lower() or search_term.lower() in v.lower()}
            for term, definition in results.items():
                st.markdown(f"**{term}**: {definition}")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 20px; color: #666;">
    <p>🌍 Global Market Intelligence Hub • Data for educational purposes only • Not financial advice</p>
    <p style="font-size: 0.8rem;">Built with Streamlit • Data sources: Various official exchanges and index providers</p>
</div>
""", unsafe_allow_html=True)