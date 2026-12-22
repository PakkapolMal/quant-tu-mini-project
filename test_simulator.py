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


if __name__ == '__main__':
    unittest.main()
