#!/usr/bin/env python3
"""Gordon growth model valuation: fair value + sensitivity table.

Fair value = D1 / (r - g), where D1 is next year's dividend,
r the required return and g the perpetual growth rate.

Usage:
    python gordon.py --dividend 5 --growth 0.03 --return 0.08
"""
import argparse


def fair_value(dividend, growth, required):
    """dividend = next year's dividend (D1)."""
    if required <= growth:
        raise ValueError("Required return must be greater than growth rate")
    return dividend / (required - growth)


def main():
    p = argparse.ArgumentParser(description="Gordon growth model: dividend stock fair value.")
    p.add_argument("--dividend", type=float, required=True, help="Next year's dividend (D1)")
    p.add_argument("--growth", type=float, default=0.03, help="Perpetual growth rate, e.g. 0.03")
    p.add_argument("--return", dest="required", type=float, default=0.08,
                   help="Required return, e.g. 0.08")
    args = p.parse_args()

    value = fair_value(args.dividend, args.growth, args.required)
    print(f"D1={args.dividend}  g={args.growth:.1%}  r={args.required:.1%}")
    print(f"Fair value: {value:.2f}\n")

    print("Sensitivity — fair value by growth (rows) and required return (cols):")
    growths = [0.00, 0.01, 0.02, 0.03, 0.04, 0.05]
    reqs = [0.06, 0.07, 0.08, 0.09, 0.10]
    print(f"{'g \\ r':>7}" + "".join(f"{r:>9.0%}" for r in reqs))
    for g in growths:
        row = f"{g:>7.0%}"
        for r in reqs:
            row += f"{fair_value(args.dividend, g, r):>9.2f}" if r > g else f"{'--':>9}"
        print(row)


if __name__ == "__main__":
    main()
