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

    async def get_crypto_data(self, symbol: str) -> float:
        """Fetches current price for a cryptocurrency (e.g., BTC-USD)."""
        if not symbol.endswith("-USD"):
            symbol += "-USD"
        return await self.get_current_price(symbol)

    async def get_bond_data(self, symbol: str = "AGG") -> dict:
        """
        Fetches bond ETF data as a proxy for bond market.
        Default: AGG (iShares Core U.S. Aggregate Bond ETF)
        """
        logger.info(f"Fetching bond data for {symbol}")
        try:
            price = await self.get_current_price(symbol)
            ticker = yf.Ticker(symbol)
            yield_val = ticker.info.get('yield', 0.0)
            return {"price": price, "yield": yield_val, "name": ticker.info.get('shortName', 'Bond ETF')}
        except Exception as e:
            logger.error(f"Error fetching bond data: {e}")
            return {}

    async def get_mutual_fund_data(self, symbol: str) -> dict:
        """Fetches Mutual Fund data."""
        logger.info(f"Fetching MF data for {symbol}")
        try:
            price = await self.get_current_price(symbol)
            ticker = yf.Ticker(symbol)
            return {
                "nav": price,
                "category": ticker.info.get('category', 'Unknown'),
                "ytd_return": ticker.info.get('ytdReturn', 0.0)
            }
        except Exception as e:
            logger.error(f"Error fetching MF data: {e}")
            return {}

    async def get_fundamentals(self, symbol: str) -> dict:
        """
        Fetches fundamental data (P/E, EPS, Market Cap, etc.).
        """
        logger.info(f"Fetching fundamentals for {symbol}")
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            return {
                "market_cap": info.get('marketCap', 'N/A'),
                "pe_ratio": info.get('trailingPE', 'N/A'),
                "forward_pe": info.get('forwardPE', 'N/A'),
                "eps": info.get('trailingEps', 'N/A'),
                "dividend_yield": info.get('dividendYield', 'N/A'),
                "52w_high": info.get('fiftyTwoWeekHigh', 'N/A'),
                "52w_low": info.get('fiftyTwoWeekLow', 'N/A'),
                "sector": info.get('sector', 'Unknown'),
                "industry": info.get('industry', 'Unknown')
            }
        except Exception as e:
            logger.error(f"Error fetching fundamentals: {e}")
            return {}

    async def get_technicals(self, symbol: str) -> dict:
        """
        Calculates technical indicators (RSI, MACD, SMA).
        """
        logger.info(f"Calculating technicals for {symbol}")
        try:
            # Fetch 6 months of data to ensure enough for 200 SMA
            hist = await self.get_stock_data(symbol, period="1y")
            if hist.empty:
                return {}
            
            close = hist['Close']
            
            # SMA
            sma_50 = close.rolling(window=50).mean().iloc[-1]
            sma_200 = close.rolling(window=200).mean().iloc[-1]
            
            # RSI (14)
            delta = close.diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / loss
            rsi = 100 - (100 / (1 + rs)).iloc[-1]
            
            # MACD (12, 26, 9)
            exp1 = close.ewm(span=12, adjust=False).mean()
            exp2 = close.ewm(span=26, adjust=False).mean()
            macd = exp1 - exp2
            signal = macd.ewm(span=9, adjust=False).mean()
            
            return {
                "sma_50": sma_50,
                "sma_200": sma_200,
                "rsi_14": rsi,
                "macd": macd.iloc[-1],
                "macd_signal": signal.iloc[-1]
            }
        except Exception as e:
            logger.error(f"Error calculating technicals: {e}")
            return {}
