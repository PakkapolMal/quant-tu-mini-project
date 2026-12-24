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
Verified against the expected sample output table in `README.md` (unit test to be added).

## Bug 2: [ชื่อปัญหา / Short title]

### วิธีทำให้เกิดบั๊ก / Steps to reproduce the bug
[...]

### ผลที่คาดหวัง / Expected result
[...]

### ผลที่พบก่อนแก้ / Observed result before the fix
[...]

### สาเหตุและวิธีแก้ / Cause and fix
[...]

### Test ที่ใช้ตรวจ / Verification test
[...]

## Bug 3: [ชื่อปัญหา / Short title]

### วิธีทำให้เกิดบั๊ก / Steps to reproduce the bug
[...]

### ผลที่คาดหวัง / Expected result
[...]

### ผลที่พบก่อนแก้ / Observed result before the fix
[...]

### สาเหตุและวิธีแก้ / Cause and fix
[...]

### Test ที่ใช้ตรวจ / Verification test
[...]
