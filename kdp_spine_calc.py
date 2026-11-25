"""Calculate KDP paperback spine and full-cover dimensions."""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass


BLEED_INCHES = 0.125
MINIMUM_PAGE_COUNT = 24


@dataclass(frozen=True)
class Paper:
    name: str
    spine_inches_per_page: float


PAPERS = {
    "bw-white": Paper("Black & white, white paper", 0.002252),
    "bw-cream": Paper("Black & white, cream paper", 0.0025),
    "color-standard": Paper("Standard color", 0.002347),
    "color-premium": Paper("Premium color", 0.002252),
}


@dataclass(frozen=True)
class CoverDimensions:
    page_count: int
    paper_type: str
    trim_width_inches: float
    trim_height_inches: float
    dpi: int
    spine_width_inches: float
    bleed_each_outer_edge_inches: float
    cover_width_inches: float
    cover_height_inches: float
    cover_width_pixels: int
    cover_height_pixels: int


def calculate_cover(
    page_count: int,
    paper_type: str,
    trim_width_inches: float = 6.0,
    trim_height_inches: float = 9.0,
    dpi: int = 300,
) -> CoverDimensions:
    """Return spine and full-wrap cover dimensions for a KDP paperback."""
    if page_count < MINIMUM_PAGE_COUNT:
        raise ValueError(f"page count must be at least {MINIMUM_PAGE_COUNT}")
    if paper_type not in PAPERS:
        raise ValueError(f"unsupported paper type: {paper_type}")
    if (
        not math.isfinite(trim_width_inches)
        or not math.isfinite(trim_height_inches)
        or trim_width_inches <= 0
        or trim_height_inches <= 0
    ):
        raise ValueError("trim width and height must be greater than zero")
    if dpi <= 0:
        raise ValueError("DPI must be greater than zero")

    spine_width = page_count * PAPERS[paper_type].spine_inches_per_page
    cover_width = (2 * trim_width_inches) + spine_width + (2 * BLEED_INCHES)
    cover_height = trim_height_inches + (2 * BLEED_INCHES)

    return CoverDimensions(
        page_count=page_count,
        paper_type=paper_type,
        trim_width_inches=trim_width_inches,
        trim_height_inches=trim_height_inches,
        dpi=dpi,
        spine_width_inches=spine_width,
        bleed_each_outer_edge_inches=BLEED_INCHES,
        cover_width_inches=cover_width,
        cover_height_inches=cover_height,
        cover_width_pixels=math.ceil(cover_width * dpi),
        cover_height_pixels=math.ceil(cover_height * dpi),
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Calculate KDP paperback spine width and full-wrap cover canvas size."
    )
    parser.add_argument(
        "page_count",
        type=int,
        help=f"interior page count (minimum {MINIMUM_PAGE_COUNT})",
    )
    parser.add_argument(
        "--paper",
        choices=PAPERS,
        default="bw-white",
        help="paper/print option (default: bw-white)",
    )
    parser.add_argument(
        "--trim",
        nargs=2,
        type=float,
        metavar=("WIDTH", "HEIGHT"),
        default=(6.0, 9.0),
        help="trim size in inches (default: 6 9)",
    )
    parser.add_argument("--dpi", type=int, default=300, help="output resolution (default: 300)")
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = calculate_cover(
            args.page_count,
            args.paper,
            args.trim[0],
            args.trim[1],
            args.dpi,
        )
    except ValueError as exc:
        parser.error(str(exc))

    if args.json:
        print(json.dumps(asdict(result), indent=2))
        return 0

    print(f"Paper: {PAPERS[result.paper_type].name}")
    print(f"Pages: {result.page_count}")
    print(f"Spine width: {result.spine_width_inches:.4f} in")
    print(f"Bleed: {result.bleed_each_outer_edge_inches:.3f} in on each outer edge")
    print(
        "Full cover canvas: "
        f"{result.cover_width_inches:.4f} x {result.cover_height_inches:.4f} in"
    )
    print(
        f"At {result.dpi} DPI: "
        f"{result.cover_width_pixels} x {result.cover_height_pixels} px"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
