from binance.client import Client
import os


class BinanceClient:
    """
    Initializes and manages the Binance Spot Testnet client.
    Testnet URL: https://testnet.binance.vision
    Reads API credentials from environment variables.
    """

    TESTNET_URL = "https://testnet.binance.vision/api"

    def __init__(self):
        api_key = os.getenv("API_KEY")
        api_secret = os.getenv("API_SECRET")

        if not api_key or not api_secret:
            raise EnvironmentError(
                "API_KEY and API_SECRET must be set in your environment variables."
            )

        self.client = Client(
            api_key,
            api_secret,
            testnet=True
        )
        self.client.recvWindow = 60000

    def get_client(self):
        return self.client
