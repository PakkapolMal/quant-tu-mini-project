"""Quant TU QE starter: fix three bugs and add the --fee option.

Run: python simulator.py --input events.csv
Output: one JSON object per event, written to standard output.
"""
import argparse
import csv
import json
import re
import sys

INITIAL_CASH = 10000
TRANSACTION_FEE = 1
REQUIRED_COLUMNS = {'event_id', 'type', 'symbol', 'price', 'quantity'}


def positive_integer(value):
    """Return a positive integer, or None for invalid input."""
    if type(value) is int:
        return value if value > 0 else None
    if isinstance(value, str) and re.fullmatch(r'[+-]?[0-9]+', value.strip()):
        number = int(value.strip())
        return number if number > 0 else None
    return None

def non_negative_integer(value):
    """Return a non-negative integer, or None for invalid input."""
    if type(value) is int:
        return value if value >= 0 else None
    if isinstance(value, str) and re.fullmatch(r'[+-]?[0-9]+', value.strip()):
        number = int(value.strip())
        return number if number >= 0 else None
    return None


class Simulator:
    def __init__(self, fee=None):
        self.cash = INITIAL_CASH
        self.fee = TRANSACTION_FEE if fee is None else fee
        self.holdings = {}
        self.prices = {}

    def portfolio_value(self):
        return self.cash + sum(
            # self.prices[symbol]   << bug 1: quantity wans't multiplied
            self.prices[symbol] * quantity
            for symbol, quantity in self.holdings.items()
        )

    def snapshot(self):
        """Return an independent copy of the current public state."""
        return {
            'cash': self.cash,
            'holdings': self.holdings.copy(),
            'prices': self.prices.copy(),
            'portfolio_value': self.portfolio_value(),
        }

    def process_event(self, event):
        """Process one event. Rejected events must not change state."""
        kind = event['type'].strip().upper()
        symbol = event['symbol'].strip()
        accepted = False

        if kind == 'PRICE':
            price = positive_integer(event['price'])
            if price is None:
                reason = 'Price must be a positive integer.'
            else:
                self.prices[symbol] = price
                accepted, reason = True, 'Price updated.'
        elif kind in {'BUY', 'SELL'}:
            quantity = positive_integer(event['quantity'])
            if quantity is None:
                reason = 'Quantity must be a positive integer.'
            elif symbol not in self.prices:
                reason = 'No valid price is available for this stock.'
            else:
                value = self.prices[symbol] * quantity
                held = self.holdings.get(symbol, 0)
                if kind == 'BUY':
                    # if self.cash < value:             << bug 3: cash would be negative if cash = value because of fee
                    if self.cash < value + self.fee:
                        reason = 'Insufficient cash including the transaction fee.'
                    else:
                        self.cash -= value + self.fee
                        self.holdings[symbol] = held + quantity
                        accepted, reason = True, 'Buy executed.'
                else:
                    # proceeds = value + fee            << bug 2: proceeds shouldn't be checked against cash because it includes holding value
                    if held < quantity:
                        reason = 'Insufficient shares.'
                    # elif self.cash + proceeds < 0:    << bug 2: check fee against cash instead
                    elif self.cash + value - self.fee < 0:
                        reason = 'Insufficient cash to cover the transaction fee.'
                    else:
                        # self.cash += proceeds         << bug 2: cash increases by (value - fee), not proceeds = (value + fee)
                        self.cash += value - self.fee
                        remaining = held - quantity
                        if remaining:
                            self.holdings[symbol] = remaining
                        else:
                            self.holdings.pop(symbol, None)
                        accepted, reason = True, 'Sell executed.'
        else:
            reason = 'Unknown event type.'

        return {
            'event_id': event['event_id'],
            'type': kind,
            'symbol': symbol,
            'status': 'accepted' if accepted else 'rejected',
            'reason': reason,
            'cash': self.cash,
            'holdings': self.holdings.copy(),
            'portfolio_value': self.portfolio_value(),
        }


def read_events(path):
    """Read in file order; do not look ahead for future prices."""
    with open(path, newline='', encoding='utf-8-sig') as handle:
        reader = csv.DictReader(handle)
        if not REQUIRED_COLUMNS.issubset(reader.fieldnames or []):
            raise ValueError('Missing required CSV columns.')
        yield from reader


def run_file(path, fee=None):
    """Start a fresh simulation and return results in input order."""
    simulator = Simulator(fee)
    return [simulator.process_event(event) for event in read_events(path)]


def main(argv=None):
    fee = None
    parser = argparse.ArgumentParser(description='Replay trading events from CSV.')
    parser.add_argument('--input', required=True, help='Path to the input CSV file.')
    parser.add_argument('--fee', type=int, help='Set transaction fee (default=1).')
    args = parser.parse_args(argv)

    try:
        if args.fee is not None:
            if non_negative_integer(args.fee) is not None:
                fee = non_negative_integer(args.fee)
            else:
                raise ValueError("Fee needs to be 0 or more integer.")
        results = run_file(args.input, fee)
    except (OSError, ValueError, csv.Error) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    for result in results:
        print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
