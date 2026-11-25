# KDP Paperback Spine Calculator

A small, local Python command-line tool that calculates paperback spine width, outer bleed, and the full-wrap cover canvas size in inches and pixels. It supports four KDP paper/print options and defaults to a 6 × 9 inch trim size at 300 DPI.

## Requirements

Python 3.9 or newer. The calculator itself uses only the Python standard library.

## Run it

From this folder:

```bash
python3 kdp_spine_calc.py 240
```

Choose a paper option:

```bash
python3 kdp_spine_calc.py 240 --paper bw-cream
```

Paper options are `bw-white` (default), `bw-cream`, `color-standard`, and `color-premium`. Set another trim size and resolution with `--trim WIDTH HEIGHT` and `--dpi`; dimensions are in inches:

```bash
python3 kdp_spine_calc.py 240 --paper color-standard --trim 5.5 8.5 --dpi 300
```

Use `--json` for machine-readable output, or `--help` to see all options. Page counts below 24 and non-positive trim dimensions or DPI are rejected.

## Calculation notes

Spine width uses these KDP paperback coefficients:

| Paper/print option | Spine width per page |
| --- | ---: |
| Black & white, white paper | 0.002252 in |
| Black & white, cream paper | 0.0025 in |
| Standard color | 0.002347 in |
| Premium color | 0.002252 in |

The full-wrap canvas adds the spine between two trim-width panels and adds 0.125 inch of bleed to each outside edge (top, bottom, left, and right). Pixel dimensions are rounded up to whole pixels. Confirm dimensions against the current KDP cover template and submission requirements before publishing; the calculator does not validate a manuscript or generate a cover file.

## Tests

Install pytest if needed, then run:

```bash
python3 -m pytest
```

## License and credit

Released under the MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.
