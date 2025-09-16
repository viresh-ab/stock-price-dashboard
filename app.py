import streamlit as st
import yfinance as yf
import datetime
import plotly.graph_objs as go

# Streamlit App Title
st.set_page_config(page_title="📈 Stock Price Dashboard", layout="wide")
st.title("📈 Stock Price Dashboard")

# Sidebar for input
st.sidebar.header("Stock Settings")

# Predefined stock options (you can add more)
stock_options = {
    "Apple (AAPL)": "AAPL",
    "Microsoft (MSFT)": "MSFT",
    "Tesla (TSLA)": "TSLA",
    "Amazon (AMZN)": "AMZN",
    "Google (GOOGL)": "GOOGL",
    "Reliance (RELIANCE.NS)": "RELIANCE.NS",
    "Infosys (INFY.NS)": "INFY.NS",
    "Tata Motors (TATAMOTORS.NS)": "TATAMOTORS.NS"
}

# Dropdown selection
stock_name = st.sidebar.selectbox("Select Stock:", list(stock_options.keys()))
ticker = stock_options[stock_name]

# Date range selection
today = datetime.date.today()
start_date = st.sidebar.date_input("Start Date", today - datetime.timedelta(days=365))
end_date = st.sidebar.date_input("End Date", today)

# Fetch Data
st.subheader(f"Stock Data for {stock_name} ({ticker})")
try:
    data = yf.download(ticker, start=start_date, end=end_date)

    if not data.empty:
        st.write(f"Showing results from **{start_date}** to **{end_date}**")

        # Display data table
        st.dataframe(data.tail(10))

        # Line Chart
        st.subheader("📊 Closing Price Trend")
        st.line_chart(data['Close'])

        # Candlestick Chart
        st.subheader("🕯️ Candlestick Chart")
        fig = go.Figure(data=[go.Candlestick(
            x=data.index,
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close']
        )])
        fig.update_layout(xaxis_rangeslider_visible=False, height=600)
        st.plotly_chart(fig, use_container_width=True)

    else:
        st.warning("No data found. Please check the ticker symbol or date range.")

except Exception as e:
    st.error(f"Error fetching data: {e}")
