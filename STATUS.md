# Project Status

## Built

- Python CLI for KDP paperback spine width, 0.125-inch outer bleed, and full-wrap cover canvas dimensions in inches and pixels.
- Black-and-white white/cream and standard/premium color paper formulas; configurable trim size and DPI; readable and JSON output.
- Pytest coverage, MIT license, and usage documentation.

## Run

Requires Python 3.9 or newer. From this folder:

```bash
python3 kdp_spine_calc.py 240 --paper bw-white
python3 kdp_spine_calc.py 240 --paper bw-cream --trim 5.5 8.5 --dpi 300 --json
```

Run tests with `python3 -m pytest`.

## Verification

- Package wheel built successfully with `python3 -m pip wheel --no-deps --no-build-isolation .`.
- `python3 -m pytest -q`: 12 passed.
- Sample JSON CLI run for 240 pages on cream paper returned a 0.6000-inch spine and a 3855 × 2775 pixel canvas at 300 DPI.
- Python compilation check passed.

## Known gaps

- Does not generate a cover file or validate interior manuscripts and artwork.
- Does not enforce KDP's changing maximum page counts or all trim/paper eligibility rules.
- Formula values and submission requirements should be checked against the current KDP cover template before publishing.
