import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from textual.worker import WorkerState

from stockstui.main import StocksTUI
from stockstui.data_providers import market_provider


class TestRuntimePriceRefresh(unittest.TestCase):
    def test_price_refresh_keeps_only_latest_pending_request(self):
        app = SimpleNamespace(
            _closing=False, _price_request_serial=0,
            _current_price_worker=None, _pending_price_request=None,
            _fetch_prices=MagicMock(),
        )
        app._start_price_request = lambda request: StocksTUI._start_price_request(app, request)
        first = StocksTUI.fetch_prices(app, ["AAPL"], False, "first")
        StocksTUI.fetch_prices(app, ["MSFT"], False, "second")
        StocksTUI.fetch_prices(app, ["GOOG"], True, "third")
        StocksTUI.fetch_prices(app, ["GOOG"], False, "third")
        assert app._fetch_prices.call_count == 1
        assert app._pending_price_request == (["GOOG"], True, "third", False, 4)
        app._fetch_prices.return_value = MagicMock()
        StocksTUI.on_price_worker_state_changed(
            app, SimpleNamespace(worker=first, state=WorkerState.SUCCESS)
        )
        assert app._fetch_prices.call_count == 2
        app._fetch_prices.assert_called_with(["GOOG"], True, "third", False, 4)
        assert app._pending_price_request is None


    def test_closing_does_not_dispatch_pending_price_refresh(self):
        app = SimpleNamespace(
            _closing=True, _current_price_worker=object(),
            _pending_price_request=(["AAPL"], False, "all", False, 1),
            _start_price_request=MagicMock(),
        )
        StocksTUI.on_price_worker_state_changed(
            app, SimpleNamespace(worker=app._current_price_worker, state=WorkerState.SUCCESS)
        )
        assert app._pending_price_request is None
        app._start_price_request.assert_not_called()


    def test_complete_quote_does_not_access_lazy_fast_info(self):
        ticker = MagicMock()
        ticker.info = {
            "currency": "USD", "exchange": "NYSE", "regularMarketPrice": 150,
            "regularMarketPreviousClose": 149, "regularMarketDayLow": 148,
            "regularMarketDayHigh": 151, "volume": 1000, "open": 149,
            "sharesOutstanding": 1000000,
        }
        ticker.fast_info.get.side_effect = AssertionError("Unexpected lazy lookup")
        with patch.object(market_provider.yf, "Ticker", return_value=ticker), patch.object(
            market_provider, "_publish_slow_price"
        ) as publish, patch.object(market_provider, "_calculate_info_expiry", return_value=None):
            market_provider._fetch_and_cache_slow_data(["RUNTIME_TEST"])
        ticker.fast_info.get.assert_not_called()
        publish.assert_called_once()
        assert publish.call_args.args[2]["previous_close"] == 149

    def test_outstanding_shares_precede_float_fallback(self):
        ticker = MagicMock()
        ticker.info = {
            "currency": "USD", "exchange": "NYSE", "regularMarketPrice": 150,
            "regularMarketPreviousClose": 149, "regularMarketDayLow": 148,
            "regularMarketDayHigh": 151, "volume": 1000, "open": 149,
            "floatShares": 500000,
        }
        ticker.fast_info = {"shares": 1000000}
        with patch.object(market_provider.yf, "Ticker", return_value=ticker), patch.object(
            market_provider, "_publish_slow_price"
        ) as publish, patch.object(market_provider, "_calculate_info_expiry", return_value=None):
            market_provider._fetch_and_cache_slow_data(["RUNTIME_TEST"])
        publish.assert_called_once()
        data = publish.call_args.args[2]
        assert data["shares"] == 1000000
        assert data["market_cap"] == 150000000
