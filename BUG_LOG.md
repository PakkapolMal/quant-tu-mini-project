# Bug Log

## Bug 1: Missing quantity multiplication in `portfolio_value()`

### วิธีทำให้เกิดบั๊ก / Steps to reproduce the bug
Run the simulator on `events.csv` (or call `portfolio_value()` after buying multiple shares of a stock, such as `event_id = 2` where 10 shares of `AAA` are bought at 100 THB each).

### ผลที่คาดหวัง / Expected result
At `event_id = 2`, `portfolio_value` should be `9999` (`cash = 8999`, `AAA` holding value `100 * 10 = 1000`, with a `1` THB transaction fee).

### ผลที่พบก่อนแก้ / Observed result before the fix
At `event_id = 2`, `portfolio_value` is `9099` (`cash = 8999` plus only `100` instead of `100 * 10`).

### สาเหตุและวิธีแก้ / Cause and fix
In `Simulator.portfolio_value()` (`simulator.py`), the `quantity` variable in the generator expression was unused, so the method only summed `self.prices[symbol]` instead of `self.prices[symbol] * quantity`. Multiply each stock's latest price by its held quantity when calculating the portfolio value.

### Test ที่ใช้ตรวจ / Verification test
`SimulatorTests.test_portfolio_value` in `test_simulator.py`: sets `A` to 1000 THB, buys 5 shares, and checks that `portfolio_value` equals `9999` (`cash = 4999` + `1000 * 5`).

## Bug 2: Transaction fee added instead of deducted on `SELL`

### วิธีทำให้เกิดบั๊ก / Steps to reproduce the bug
Run the simulator on `events.csv` and execute a `SELL` transaction (such as `event_id = 4`, selling 4 shares of `AAA` at 110 THB each).

### ผลที่คาดหวัง / Expected result
After `event_id = 4`, `cash` should be `9438` (`8999` previous cash + `110 * 4 = 440` sell value - `1` THB fee).

### ผลที่พบก่อนแก้ / Observed result before the fix
After `event_id = 4`, `cash` was `9440`, showing that the `1` THB fee was added to `cash` instead of deducted.

### สาเหตุและวิธีแก้ / Cause and fix
In `Simulator.process_event()` (`simulator.py`), `proceeds` was calculated as `value + fee` and added to `self.cash`, causing the fee to be added rather than deducted. Fix: calculate `proceeds` as `value - fee` so that resulting cash is verified against the net proceeds and `self.cash` increases by `value - fee`.

### Test ที่ใช้ตรวจ / Verification test
`SimulatorTests.test_sell_transaction` in `test_simulator.py`: buys 5 shares of `A` at 1000 THB, updates price to 100 THB, sells 4 shares, and checks that `cash` equals `5398` (`4999 + 400 - 1`) and `portfolio_value` equals `5498`.

## Bug 3: Negative cash on `BUY` when `cash` equals `value`

### วิธีทำให้เกิดบั๊ก / Steps to reproduce the bug
Not triggered by the starter `events.csv`. Reproduce by executing a `BUY` order where `self.cash == price * quantity` (for example, `cash = 10000`, buying 100 shares at 100 THB each with a 1 THB fee). Found by tracing the `BUY` logic against the rules in `README.md`.

### ผลที่คาดหวัง / Expected result
The `BUY` order should be rejected whenever `cash < value + fee`, leaving `cash` and `holdings` unchanged.

### ผลที่พบก่อนแก้ / Observed result before the fix
When `cash == value`, the `BUY` order was accepted and `cash` became `-1` after deducting the transaction fee.

### สาเหตุและวิธีแก้ / Cause and fix
In `Simulator.process_event()` (`simulator.py`), the `BUY` branch checked `if self.cash < value:` without including `fee`, even though `value + fee` was deducted afterward. Fix: change the check to `if self.cash < value + fee:`.

### Test ที่ใช้ตรวจ / Verification test
`SimulatorTests.test_buy_on_negative_cash` in `test_simulator.py`: sets `A` to 2000 THB, attempts to buy 5 shares (`value = 10000`, `value + fee = 10001`), and verifies the `BUY` is `rejected` with `cash = 10000` and empty `holdings`.
