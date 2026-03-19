#!/usr/bin/env python3
"""
cli.py — Binance Futures Trading Bot CLI
-----------------------------------------
Usage examples:

  Market order:
    python cli.py place --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

  Limit order:
    python cli.py place --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

  View open orders:
    python cli.py orders --symbol BTCUSDT

  View position:
    python cli.py position --symbol BTCUSDT

  Cancel order:
    python cli.py cancel --symbol BTCUSDT --order-id 123456789
"""

import argparse
import json
import logging
import os
import sys
from dotenv import load_dotenv

from bot.client import BinanceClient
from bot.orders import place_order, cancel_order, get_open_orders, get_position
from bot.validators import validate_inputs
from bot.logging_config import setup_logger

# ── Bootstrap ────────────────────────────────────────────────────────────────
load_dotenv()
setup_logger()
log = logging.getLogger(__name__)


# ── Helpers ──────────────────────────────────────────────────────────────────
def _print_json(data: dict | list):
    print(json.dumps(data, indent=2))


def _success(msg: str):
    print(f"\n✅  {msg}\n")


def _error(msg: str):
    print(f"\n❌  {msg}\n", file=sys.stderr)


# ── Sub-command handlers ──────────────────────────────────────────────────────
def cmd_place(args, client):
    validate_inputs(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price,
    )
    order = place_order(
        client=client,
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price,
    )
    _success("Order placed successfully")
    _print_json(order)
    log.info("Order placed: %s", order)


def cmd_orders(args, client):
    orders = get_open_orders(client, symbol=args.symbol)
    if not orders:
        print(f"\n📭  No open orders for {args.symbol}\n")
    else:
        _success(f"{len(orders)} open order(s) for {args.symbol}")
        _print_json(orders)


def cmd_position(args, client):
    position = get_position(client, symbol=args.symbol)
    _success(f"Position for {args.symbol}")
    _print_json(position)


def cmd_cancel(args, client):
    result = cancel_order(client, symbol=args.symbol, order_id=args.order_id)
    _success(f"Order {args.order_id} cancelled")
    _print_json(result)
    log.info("Order cancelled: %s", result)


# ── Argument Parser ───────────────────────────────────────────────────────────
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        description="🤖 Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )

    sub = parser.add_subparsers(dest="command", required=True)

    # --- place ---
    p_place = sub.add_parser("place", help="Place a new futures order")
    p_place.add_argument("--symbol",   required=True,            help="Trading pair e.g. BTCUSDT")
    p_place.add_argument("--side",     required=True,            help="BUY or SELL")
    p_place.add_argument("--type",     required=True,            help="MARKET or LIMIT")
    p_place.add_argument("--quantity", required=True, type=float, help="Order size")
    p_place.add_argument("--price",    type=float,               help="Limit price (LIMIT orders only)")

    # --- orders ---
    p_orders = sub.add_parser("orders", help="List open orders for a symbol")
    p_orders.add_argument("--symbol", required=True, help="Trading pair e.g. BTCUSDT")

    # --- position ---
    p_pos = sub.add_parser("position", help="Show current position for a symbol")
    p_pos.add_argument("--symbol", required=True, help="Trading pair e.g. BTCUSDT")

    # --- cancel ---
    p_cancel = sub.add_parser("cancel", help="Cancel an open order")
    p_cancel.add_argument("--symbol",   required=True, help="Trading pair e.g. BTCUSDT")
    p_cancel.add_argument("--order-id", required=True, type=int, dest="order_id",
                          help="Order ID to cancel")

    return parser


# ── Entry point ───────────────────────────────────────────────────────────────
def main():
    parser = build_parser()
    args   = parser.parse_args()

    try:
        client = BinanceClient().get_client()
    except EnvironmentError as e:
        _error(str(e))
        sys.exit(1)

    handlers = {
        "place":    cmd_place,
        "orders":   cmd_orders,
        "position": cmd_position,
        "cancel":   cmd_cancel,
    }

    try:
        handlers[args.command](args, client)
    except Exception as e:
        _error(str(e))
        log.error("Command '%s' failed: %s", args.command, str(e))
        sys.exit(1)


if __name__ == "__main__":
    main()
