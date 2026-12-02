# Dividend Growth Model

The Gordon growth model values a dividend-paying stock in one line:
**fair value = next year's dividend / (required return - growth rate)**.
This CLI prints the fair value and a sensitivity table so you can see how
fast the answer moves when your growth or return assumption changes.

## Usage

```bash
python gordon.py --dividend 5 --growth 0.03 --return 0.08
# Fair value: 100.00
```

`--dividend` is next year's dividend (D1). If you only know this year's
dividend D0, use D1 = D0 x (1 + g). Python standard library only.
