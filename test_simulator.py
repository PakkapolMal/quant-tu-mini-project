"""One example test. Add your own tests below or in new test_*.py files."""
import unittest
from simulator import Simulator


class SimulatorTests(unittest.TestCase):
    def test_initial_state(self):
        self.assertEqual(Simulator().snapshot(), {
            'cash': 10000,
            'holdings': {},
            'prices': {},
            'portfolio_value': 10000,
        })

    def test_portfolio_value(self):
        sim = Simulator()
        sim.process_event({
            'event_id': 1,
            'type': 'PRICE',
            'symbol': 'A',
            'price': 1000
        })
        sim.process_event({
            'event_id': 2,
            'type': 'BUY',
            'symbol': 'A',
            'quantity': 5
        })
        self.assertEqual(sim.snapshot(), {
            'cash': 4999,
            'holdings': {'A': 5},
            'prices': {'A': 1000},
            'portfolio_value': 9999
        })

    def test_sell_transaction(self):
        sim = Simulator()
        sim.process_event({
            'event_id': 1,
            'type': 'PRICE',
            'symbol': 'A',
            'price': 1000
        })
        sim.process_event({
            'event_id': 2,
            'type': 'BUY',
            'symbol': 'A',
            'quantity': 5
        })
        sim.process_event({
            'event_id': 3,
            'type': 'PRICE',
            'symbol': 'A',
            'price': 100
        })
        sim.process_event({
            'event_id': 4,
            'type': 'SELL',
            'symbol': 'A',
            'quantity': 4
        })
        self.assertEqual(sim.snapshot(), {
            'cash': 5398,
            'holdings': {'A': 1},
            'prices': {'A': 100},
            'portfolio_value': 5498
        })

    def test_buy_on_negative_cash(self):
        sim = Simulator()
        sim.process_event({
            'event_id': 1,
            'type': 'PRICE',
            'symbol': 'A',
            'price': 2000
        })
        result = sim.process_event({
            'event_id': 2,
            'type': 'BUY',
            'symbol': 'A',
            'quantity': 5
        })
        self.assertEqual(result, {
            # validate after second transaction
            'cash': 10000, 
            'event_id': 2, 
            'holdings': {}, 
            'portfolio_value': 10000, 
            'reason': 'Insufficient cash including the transaction fee.', 
            'status': 'rejected', 
            'symbol': 'A', 
            'type': 'BUY'
        })

    def test_custom_fee(self):
        sim = Simulator(fee=2000)
        sim.process_event({
            'event_id': 1,
            'type': 'PRICE',
            'symbol': 'A',
            'price': 2000
        })
        sim.process_event({
            'event_id': 2,
            'type': 'BUY',
            'symbol': 'A',
            'quantity': 4
        })
        sim.process_event({
            'event_id': 2,
            'type': 'SELL',
            'symbol': 'A',
            'quantity': 1
        })
        self.assertEqual(sim.snapshot(), {
            'cash': 0,
            'holdings': {'A': 3},
            'prices': {'A': 2000},
            'portfolio_value': 6000
        })


if __name__ == '__main__':
    unittest.main()
