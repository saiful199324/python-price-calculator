# Python price calculator

Calculate a line total using integer cents and Python 3.10 or later.
No packages are required.

```python
from calculator import total_cents

print(total_cents(499, 3))  # 1497 cents
```

Prices must be nonnegative and quantities must be positive.
Run the tests with `python -m unittest -v`.
