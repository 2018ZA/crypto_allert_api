"""Фильтр стратегии и NULL-поля в /api/trades (общая te_trades с R1)."""
import pytest

from api.schemas import TradeItem
from api.services.trades_service import _build_where, _f, _normalize_strategy


def test_default_is_strategy_1():
    assert _normalize_strategy(None) == "s1_score"
    assert _normalize_strategy("R1_PANIC_REBOUND") == "r1_panic_rebound"
    assert _normalize_strategy("all") is None
    with pytest.raises(ValueError):
        _normalize_strategy("x")


def test_where_has_strategy_clause():
    sql, params = _build_where(symbol=None, status=None, pnl=None, from_time=None, to_time=None,
                               strategy_type="r1_panic_rebound")
    assert "sc.strategy_type = :strategy_type" in sql and params["strategy_type"] == "r1_panic_rebound"
    sql, params = _build_where(symbol=None, status=None, pnl=None, from_time=None, to_time=None)
    assert "strategy_type" not in sql


def test_null_fields_allowed():
    assert _f(None) is None and _f(1) == 1.0
    item = TradeItem(id=1, symbol="BTCUSDT", direction="LONG", status="closed", open_time="2026-01-01T00:00:00Z",
                     entry_price=1.0, quantity=1.0, size_usd=1.0, open_score=None, stop_loss=None,
                     take_profit=None, strategy_type="r1_panic_rebound", close_reason="TIME_EXIT")
    assert item.stop_loss is None
