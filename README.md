# Python price calculator

Calculate a line total using integer cents and Python 3.10 or later.
No packages are required.

```python
from calculator import total_cents

print(total_cents(499, 3))  # 1497 cents
print(total_cents(499, 3, discount=10))  # 1347 cents
```

Prices must be nonnegative and quantities must be positive.
The optional discount is a whole percentage from 0 to 100. The calculator
rounds the discounted line total once, with half cents rounded up.

Run the tests with `python -m unittest -v`.
