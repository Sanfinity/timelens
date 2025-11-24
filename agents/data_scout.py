from utils.logger import logger
import yfinance as yf
import pandas as pd

class DataScout:
    """
    Data Ingestion Agent: Fetches real-time data for Stocks, Crypto, Bonds, FDs, and Mutual Funds.
    """
    def __init__(self):
        self.name = "Data Scout"
        logger.info(f"{self.name} Initialized")

    async def get_stock_data(self, symbol: str, period: str = "1mo") -> pd.DataFrame:
        """
        Fetches historical stock data using yfinance.
        """
        logger.info(f"Fetching stock data for {symbol} over {period}")
        try:
            ticker = yf.Ticker(symbol)
            history = ticker.history(period=period)
            if history.empty:
                logger.warning(f"No data found for {symbol}")
                return pd.DataFrame()
            return history
        except Exception as e:
            logger.error(f"Error fetching data for {symbol}: {e}")
            return pd.DataFrame()

    async def get_current_price(self, symbol: str) -> float:
        """
        Fetches the current price of a stock/crypto.
        """
        logger.info(f"Fetching current price for {symbol}")
        try:
            ticker = yf.Ticker(symbol)
            price = ticker.info.get('regularMarketPrice') or ticker.info.get('currentPrice')
            if price is None:
                 # Fallback to history if info is missing (common with yfinance sometimes)
                history = ticker.history(period="1d")
                if not history.empty:
                    price = history['Close'].iloc[-1]
            
            return price if price else 0.0
        except Exception as e:
            logger.error(f"Error fetching price for {symbol}: {e}")
            return 0.0

    # TODO: Implement methods for Bonds, FDs, MFs (Mock or API)
